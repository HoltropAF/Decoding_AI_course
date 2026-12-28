"""local_agent.py - a minimal read-only subagent on a local model (optional).

This is the script from the Extra reading page "Running an agent with a local
model" (../docs/agents-local-model.md). Nothing in the course requires you to
run it. It shows the four properties of a subagent in plain Python: fixed
instructions, a fresh context, a short list of read-only tools, and a step
limit.

Usage (needs Ollama running, a local model that supports tool calling, and
`pip install ollama`):

    python local_agent.py /path/to/project
    python local_agent.py /path/to/project --agent ../agents/argus.md
    python local_agent.py /path/to/project --model <model-tag> --num-ctx 32768

Use it on public or synthetic projects first. Check with `ollama ps` that the
model really runs locally and with the context size you asked for.
"""
from __future__ import annotations

import argparse
import fnmatch
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEFAULT_AGENT = HERE.parent / "agents" / "themis.md"

MAX_CHARS = 8_000        # per tool result, so one file cannot fill the context
MAX_HITS = 200           # per search or file listing
SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "renv", "__pycache__",
             ".snakemake", "work"}

# The agent files were written for Claude Code and name its tools. This note
# tells the model which of *our* tools to use instead.
TOOL_NOTE = """

## Your tools in this session

You are not running in Claude Code. You have exactly four read-only tools:
`list_dir` and `find_files` (use them where the instructions say Glob),
`search` (use it where they say Grep) and `read_file` (where they say Read).
Paths are relative to the project root. Tool results are cut off after
about 8,000 characters; read on with `read_file(path, start_line=...)`.
You cannot see file modification times; if a check needs them, report it
as unsure.
"""


def load_instructions(agent_file: Path) -> str:
    """Return the agent's instructions without the Claude Code front matter."""
    text = agent_file.read_text(encoding="utf-8")
    if text.startswith("---"):
        parts = text.split("---", 2)        # '', front matter, body
        if len(parts) == 3:
            text = parts[2]
    return text.strip() + TOOL_NOTE


def make_tools(root: Path) -> dict:
    """Build the read-only tools, confined to the folder `root`."""
    root = root.resolve()

    def _safe(path: str) -> Path:
        p = (root / path).resolve()
        if p != root and root not in p.parents:
            raise ValueError("Path outside the project root")
        return p

    def _walk(start: Path):
        for p in sorted(start.rglob("*")):
            if not SKIP_DIRS.intersection(p.relative_to(root).parts):
                yield p

    def _rel(p: Path) -> str:
        return p.relative_to(root).as_posix()

    def list_dir(path: str = ".") -> str:
        """List the files (F) and folders (D) directly inside a folder.

        Args:
            path: Folder, relative to the project root. Default: the root.
        """
        entries = sorted(_safe(path).iterdir())
        lines = [f"{'D' if c.is_dir() else 'F'} {_rel(c)}" for c in entries[:MAX_HITS]]
        if len(entries) > MAX_HITS:
            lines.append(f"... {len(entries) - MAX_HITS} more entries not shown")
        return "\n".join(lines) or "(empty folder)"

    def find_files(pattern: str = "*", path: str = ".") -> str:
        """Find files and folders by name, in a folder and everything below it.

        Args:
            pattern: Name pattern with * and ?, for example README* or *.R
            path: Folder to start from, relative to the project root.
        """
        hits = [f"{'D' if p.is_dir() else 'F'} {_rel(p)}"
                for p in _walk(_safe(path)) if fnmatch.fnmatch(p.name, pattern)]
        if len(hits) > MAX_HITS:
            hits = hits[:MAX_HITS] + [f"... {len(hits) - MAX_HITS} more not shown"]
        return "\n".join(hits) or "No matches."

    def read_file(path: str, start_line: int = 1) -> str:
        """Read a text file, from a given line, up to about 8,000 characters.

        Args:
            path: File, relative to the project root.
            start_line: First line to return (1 = the top of the file).
        """
        lines = _safe(path).read_text(encoding="utf-8", errors="replace").splitlines()
        out, size = [], 0
        for number, line in enumerate(lines[max(int(start_line), 1) - 1:],
                                      max(int(start_line), 1)):
            entry = f"{number}: {line}"
            if size + len(entry) > MAX_CHARS:
                out.append(f"... cut off; continue with start_line={number}")
                break
            out.append(entry)
            size += len(entry) + 1
        return "\n".join(out) or "(empty file)"

    def search(pattern: str, file_pattern: str = "*", path: str = ".") -> str:
        """Search file contents for a regular expression; returns file:line: text.

        Args:
            pattern: Regular expression, for example setwd\\( or /home/
            file_pattern: Only search files whose name matches, e.g. *.R
            path: Folder to search in, relative to the project root.
        """
        try:
            regex = re.compile(pattern)
        except re.error as exc:
            return f"Error: not a valid regular expression ({exc})"
        hits = []
        for p in _walk(_safe(path)):
            if not p.is_file() or not fnmatch.fnmatch(p.name, file_pattern):
                continue
            if p.stat().st_size > 2_000_000:          # skip large (data) files
                continue
            try:
                text = p.read_text(encoding="utf-8")
            except (UnicodeDecodeError, OSError):      # binary or unreadable
                continue
            for number, line in enumerate(text.splitlines(), 1):
                if regex.search(line):
                    hits.append(f"{_rel(p)}:{number}: {line.strip()[:200]}")
                    if len(hits) >= MAX_HITS:
                        return "\n".join(hits) + "\n... more matches not shown"
        return "\n".join(hits) or "No matches."

    # No write, delete or run tool exists, so the model cannot ask for one.
    return {"list_dir": list_dir, "find_files": find_files,
            "read_file": read_file, "search": search}


def run_subagent(task: str, root: Path, agent_file: Path = DEFAULT_AGENT,
                 model: str = "qwen2.5:14b", num_ctx: int = 16_384,
                 max_steps: int = 40, chat=None) -> str:
    """Run one agent loop and return only the final report.

    `chat` is the function that talks to the model; by default `ollama.chat`.
    (Passing your own makes the loop testable without a model.)
    """
    if chat is None:
        import ollama                       # only needed when a model is used
        chat = ollama.chat
    tools = make_tools(root)
    messages = [{"role": "system", "content": load_instructions(agent_file)},  # fixed instructions
                {"role": "user", "content": task}]                             # fresh, isolated context
    for _ in range(max_steps):                                                 # circuit breaker
        reply = chat(model=model, messages=messages, tools=list(tools.values()),
                     options={"num_ctx": num_ctx})     # unset, Ollama may use only ~4k tokens
        messages.append(reply.message)
        if not reply.message.tool_calls:
            return reply.message.content or "(the model returned an empty report)"
        for call in reply.message.tool_calls:
            fn = tools.get(call.function.name)
            try:
                result = fn(**call.function.arguments) if fn else (
                    f"Unknown tool. Available: {', '.join(tools)}")
            except Exception as exc:                   # report errors to the model
                result = f"Error: {exc}"
            messages.append({"role": "tool", "tool_name": call.function.name,
                             "content": str(result)[:MAX_CHARS + 200]})
    return "Stopped: step limit reached before the report was finished."


def main() -> None:
    parser = argparse.ArgumentParser(description="Read-only subagent on a local model.")
    parser.add_argument("project", type=Path, help="folder to audit or review")
    parser.add_argument("--agent", type=Path, default=DEFAULT_AGENT,
                        help="agent file with the instructions (default: Themis)")
    parser.add_argument("--model", default="qwen2.5:14b",
                        help="a local Ollama model that supports tool calling")
    parser.add_argument("--num-ctx", type=int, default=16_384,
                        help="context window in tokens (more needs more memory)")
    parser.add_argument("--max-steps", type=int, default=40)
    parser.add_argument("--task", default="Audit this project. The project root is '.'.")
    args = parser.parse_args()
    if not args.project.is_dir():
        parser.error(f"not a folder: {args.project}")
    print(run_subagent(args.task, args.project, args.agent, args.model,
                       args.num_ctx, args.max_steps))


if __name__ == "__main__":
    main()
