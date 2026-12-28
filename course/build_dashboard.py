#!/usr/bin/env python3
"""Build course/dashboard.html from the course Markdown files.

Browsers do not let a double-clicked HTML file read other files from disk,
so this script packs the content of every slide deck, guide, try-it page,
self-check and resource into the dashboard. Participants only need to open
course/dashboard.html; no server or installation is required.

Run after changing any course file:

    python course/build_dashboard.py

Uses only the Python standard library. Markdown is rendered in the browser
by marked (MIT licence), which is bundled from course/vendor/marked.min.js,
so the dashboard works offline and contacts no other websites.
"""

from __future__ import annotations

import argparse
import base64
import hashlib
import json
import posixpath
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "course" / "dashboard_template.html"
OUTPUT = ROOT / "course" / "dashboard.html"
SOURCE_PIN = ROOT / "course" / "dashboard_source.json"
PLACEHOLDER = "__COURSE_DATA__"
INLINE_SCRIPTS = {
    "__PROGRESS_STORE__": "course/dashboard_progress.js",
    "__DOWNLOAD_ADAPTER__": "course/dashboard_downloads.js",
    "__DICTIONARY_VIEW__": "course/dashboard_dictionary.js",
    "__WRAP_UP_VIEW__": "course/dashboard_wrapup.js",
    "__CHAPTER_VIEW__": "course/dashboard_chapter.js",
    "__MARKDOWN_VIEW__": "course/dashboard_markdown.js",
}
VERSION = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
STEP_CONTRACT = json.loads((ROOT / "course" / "dashboard_step_kinds.json").read_text(encoding="utf-8"))

# --------------------------------------------------------------------------- #
# Introductions shown at the top of each module's Extra reading step.
M2_INTRO = """This page holds the prompt template from part 2, *What goes into a good prompt?*, as a JSON file that a script can fill in: the five-part briefing with placeholders in `{curly braces}`, example values for our LPS experiment, and the schema the answer has to follow. Read it once from top to bottom and find the five parts; then copy it and fill in the example values for an experiment of your own. If you don't write code, it works just as well as a checklist to copy into a chat.

While you read, think about why some lines are there. Why is there an `untrusted_content_warning` (Module 5, *Prompt injection: it's not a bug, it's a feature*)? Why is there a place for `unassigned_genes` (the honest exit)? And what would you write in the changelog if you changed it and made it version 1.1.0?"""

M3_INTRO = r"""These are five skills to copy and adapt. A skill is a recipe the assistant only pulls out when a task calls for it, so you can keep several without cluttering every conversation. Omics analysis makes the assistant work like an experienced computational bioinformatician: design first, quality control second, statistics that fit the experiment. Research review does the opposite of agreeing with you: it questions your plan before you build it. Clean commits keeps your git history readable, which matters even more once an agent edits your code. The prompt builder turns a rambling brief or voice note into a clean prompt for another AI. And wrap-up ends a work session by updating the project's roadmap, decisions and changelog, so the next session doesn't start from zero.

Each part below explains what the skill makes the assistant do, and ends with the complete skill file. Starting one takes a minute. Make a folder with the skill's name, save the file in it as `SKILL.md` (for example `omics-analysis/SKILL.md`), and put that folder in `~/.claude/skills/` (on Windows `C:\Users\<you>\.claude\skills\`) for all your projects, or in `.claude/skills/` inside a project. Claude Code then uses it by itself when a task matches; type `/omics-analysis` to be sure. No Claude Code? Paste the text below the `---` header into a Project in Claude, ChatGPT or Copilot.

How skills work, and how they differ from `CLAUDE.md` and subagents, is in the chapter (part 2). The lab's `CLAUDE.md` template is in the Try it step, where you can turn it into your project's own."""

M4_INTRO = """This is an example configuration file for connecting AI tools to data through MCP, with the four servers described in part 2, *How do I configure a server?*: a read-only filesystem server in a sealed container, the small Reactome lookup server, a lab-internal service reached with a read-only token, and a fetch server for public web pages. It's meant for reading and adapting, not for installing as it is; the paths and names are examples. The second page is the small look-up server itself, for the curious; you don't need to run it.

Read the comments, and for each server work out three things: what it can read, whether it could change anything, and where what it reads ends up. Then hold it against the security checklist in part 3. Which server would you leave out for your own project, and why? Notice that `Data/` appears nowhere, and that keys come from environment variables (`${VAR}`), never from the file itself."""

M5_INTRO = r"""These are two subagents to copy, read and pass along. Both are built exactly the way the chapter describes: one clear job, a fresh context, fixed instructions in a single file, and only the tools that job needs. Themis checks whether a project follows the ENCORE structure and is properly documented, the boring audit nobody has time for before submission. Argus reads research code the way a careful colleague would, looking for bugs that change results, duplicated code and anything that makes an analysis hard to reproduce. Both only read and report: neither has a tool that could change a file.

Each part below explains what the agent checks, what it reports and what it leaves alone, and ends with the complete agent file. Starting one takes a minute. Copy that file and save it as `<name>.md` (for example `argus.md`) in `~/.claude/agents/` (on Windows `C:\Users\<you>\.claude\agents\`) for all your projects, or in `.claude/agents/` inside a project to share it with that project. Then ask Claude Code for it by name, for example *"Use argus to review scripts/02_deseq2.R"*. No Claude Code? Paste the text below the `---` header into a Project in Claude, ChatGPT or Copilot.

The last part is optional: the same idea without any cloud service, as a short Python script for those who run a model on their own laptop. How agents work in general, and why they are built this way, is in the chapter (*What is a subagent?* and *Anatomy of an agent file*)."""

M6_INTRO = """Five tracks to choose from, each with its own briefing: objective, background, inputs, required features, a suggested architecture, milestones, success criteria and stretch goals. Track E needs no coding at all. Read all five quickly with your team before you choose; pick the one that matches your curiosity and your team's mix of skills, then read that one properly.

While you read your track, look hard at the success criteria. Which of them can you actually measure in two days, what will you compare against (your ground truth or baseline), and what would count as an honest "it didn't work"? Those answers go straight into your evaluation plan."""

# Course structure. Objectives, "done when" items, the experiment question and
# the first critical question are read from each module's self_check.md, so
# edit them there. Everything else about the structure is configured here.
# --------------------------------------------------------------------------- #
MODULES = [
    {
        "id": "m0", "num": "00", "title": "Orientation", "time": "10 min",
        "summary": "What the course is for, how it works, the one ground rule, and what you need to get started.",
        "objectives": [],
        "done": [
            {"id": "m0-0", "text": "Welcome page read (or the orientation session attended)"},
            {"id": "m0-1", "text": "Privacy settings of my AI accounts checked"},
            {"id": "m0-2", "text": "I know which chat assistant I may use for work"},
        ],
        "steps": [
            {"key": "guide", "label": "Welcome", "kind": "doc", "phase": "learn", "path": "course/orientation.md"},
            {"key": "slides", "label": "Slides", "kind": "slides", "phase": "extra", "path": "course/slides_00_orientation.md", "recap": True},
            {"key": "progress", "label": "Wrap-up", "kind": "progress", "phase": "reflect"},
        ],
    },
    {
        "id": "m1", "num": "01", "title": "Foundations", "time": "~50 min",
        "recap": "what AI is, how a language model writes one token at a time, how it learned, and why that makes it invent things",
        "summary": "What AI is, how a language model writes and learns, and why that makes it brilliant at some things and unreliable at others.",
        "dir": "module_01_foundations",
        "exercise_files": [],
    },
    {
        # Split off from Module 1 in v2.0.0. The id is not "m2" on purpose: ids are
        # storage keys for progress and notes, so the later modules keep theirs.
        "id": "m1b", "num": "02", "title": "Using AI safely", "time": "~50 min",
        "recap": "where your data goes when you press Enter, which data may go to which tool, and the debates around AI, from watermarks to authorship",
        "summary": "Where your data goes, which data may go where, which tool to pick, and the debates around AI, from watermarks to authorship.",
        "dir": "module_02_using_ai_safely",
        "exercise_files": [],
    },
    {
        # Promoted from an Extra reading page in v2.0.0.
        "id": "m1c", "num": "03", "title": "Inside the model", "time": "~30 min",
        "recap": "what researchers find when they look inside a model, and why its account of its own reasoning isn't a readout of what it did",
        "summary": "What researchers find when they look inside a model, and why its explanations of its own reasoning aren't a readout.",
        "dir": "module_03_inside_the_model",
        "exercise_files": [],
    },
    {
        "id": "m2", "num": "04", "title": "Prompting & Context", "time": "~45 min",
        "recap": "why the way you ask matters, what goes into a good prompt, and how to give the model the context it needs",
        "summary": "Prompt engineering: why the way you ask matters, what goes into a good prompt, and how to give the model the right context.",
        "dir": "module_04_prompting_and_context",
        "exercise_files": [],
        "materials": [
            ("Prompt template (JSON)", "templates/structured_bio_prompt.json"),
        ],
        "materials_intro": M2_INTRO,
    },
    {
        # Split off from Module 4 in v2.0.0; see the note at m1b about ids.
        "id": "m2b", "num": "05", "title": "Making it reliable", "time": "~35 min",
        "recap": "testing a prompt, getting answers a script can check, the yes-man reflex, prompt injection, and the limits every AI tool shares",
        "summary": "How to test a prompt, get answers a script can check, keep a model honest, and work around the limits every AI tool shares.",
        "dir": "module_05_making_it_reliable",
        "exercise_files": [],
    },
    {
        # Promoted from an Extra reading page in v2.0.0.
        "id": "m2c", "num": "06", "title": "AI in papers, grants and review", "time": "~20 min",
        "recap": "what journals and funders allow when you write, apply or review with AI, and the habits that keep you on the right side",
        "summary": "What journals and funders allow when you write, apply or review with AI, and the habits that keep you on the right side.",
        "dir": "module_06_ai_in_papers_and_grants",
        "exercise_files": [],
    },
    {
        "id": "m3", "num": "07", "title": "Skills & Standards", "time": "~25 min",
        "recap": "standing instructions: writing your rules down once, so that every chat and every colleague starts from them",
        "summary": "Write your instructions once, so every AI session (and every colleague) starts from the same rules.",
        "dir": "module_07_skills_and_standards",
        "exercise_files": ["templates/CLAUDE.md"],
        "materials": [
            ("Omics analysis", "docs/skill-omics-analysis.md", {"append": "skills/omics-analysis/SKILL.md", "as": "The skill file"}),
            ("Research review", "docs/skill-research-review.md", {"append": "skills/research-review/SKILL.md", "as": "The skill file"}),
            ("Clean commits", "docs/skill-clean-commits.md", {"append": "skills/clean-commits/SKILL.md", "as": "The skill file"}),
            ("Prompt builder", "docs/skill-prompt-builder.md", {"append": "skills/prompt-builder/SKILL.md", "as": "The skill file"}),
            ("Wrap-up", "docs/skill-wrap-up.md", {"append": "skills/wrap-up/SKILL.md", "as": "The skill file"}),
        ],
        "materials_label": "Examples",
        "materials_toggles": True,
        "materials_intro": M3_INTRO,
    },
    {
        "id": "m4", "num": "08", "title": "MCP & Data", "time": "~30 min",
        "recap": "how an AI tool looks things up in files and databases, what a connection can reach, and what \"read-only\" does and doesn't promise",
        "summary": "How AI tools look things up in your files and databases, and how to keep that safe: read-only, least privilege.",
        "dir": "module_08_mcp_and_data",
        "exercise_files": ["mcp_servers/sample_mcp_config.json"],
        "materials": [
            ("Sample MCP configuration", "mcp_servers/sample_mcp_config.json"),
            ("The pathway look-up server (optional)", "mcp_servers/pathway_server.py"),
        ],
        "materials_intro": M4_INTRO,
    },
    {
        "id": "m5", "num": "09", "title": "Agents & Subagents", "time": "~40 min",
        "recap": "agents and subagents: what they are, when one is worth having, and how to check their work",
        "summary": "AI that does small jobs for you: research modes, agents and subagents, how to choose, and how to check their work.",
        "dir": "module_09_agents_and_subagents",
        "exercise_files": ["exercises/build_custom_subagent.md"],
        "materials": [
                        ("Themis: the ENCORE auditor", "docs/themis-in-detail.md", {"append": "agents/themis.md", "as": "The agent file"}),
            ("Argus: the code reviewer", "docs/argus.md", {"append": "agents/argus.md", "as": "The agent file"}),
            ("Running an agent with a local model (optional)", "docs/agents-local-model.md", {"append": "exercises/local_agent.py", "as": "The script"}),
        ],
        "materials_label": "Examples",
        "materials_toggles": True,
        "materials_intro": M5_INTRO,
    },
    {
        # Promoted from an Extra reading page in v2.0.0.
        "id": "m5b", "num": "10", "title": "AI built for biology", "time": "~30 min",
        "recap": "models built for proteins, cells and spectra, and how to read the next \"foundation model\" paper",
        "summary": "Protein and single-cell language models, AI for spectra and antigens, and how to read the next \"foundation model\" paper.",
        "dir": "module_10_ai_built_for_biology",
        "exercise_files": [],
    },
    {
        "id": "m6", "num": "11", "title": "Hackathon", "time": "2 days · teams of 2–4",
        "summary": "Apply everything to RNA-seq, lipidomics and dendritic cell biology, and evaluate it honestly.",
        "dir": "module_11_hackathon_and_projects",
        "exercise_files": [],
        "materials": [
            ("Track A · Multi-omics synthesis", "track_a_multiomics_synthesis/README.md"),
            ("Track B · Local immunology RAG", "track_b_local_immunology_rag/README.md"),
            ("Track C · Pipeline debugger", "track_c_pipeline_debugger/README.md"),
            ("Track D · DC hypothesis engine", "track_d_dendritic_cell_hypothesis/README.md"),
            ("Track E · Lab AI playbook (no coding)", "track_e_lab_ai_playbook/README.md"),
        ],
        "materials_label": "Tracks", "hackathon": True,
        "materials_intro": M6_INTRO,
        "experiment": "Your project is the experiment: what are your primary outcome, ground truth, baseline and success threshold?",
        "selfcheck_label": "Evaluation plan",
        "no_exercise": True,
    },
]

# The route in four parts. A part groups modules on the start page and in the menu;
# it changes nothing about ids, numbers or saved progress.
PARTS = [
    {"id": "start", "label": "Start here", "blurb": "What the course is for and how it works.", "modules": ["m0"]},
    {"id": "p1", "label": "Part 1 · Understand it", "blurb": "What AI is, how it works, and what is safe to do with it.", "modules": ["m1", "m1b", "m1c"]},
    {"id": "p2", "label": "Part 2 · Use it well", "blurb": "How to ask, how to check what comes back, and what the rules are when you write with it.", "modules": ["m2", "m2b", "m2c"]},
    {"id": "p3", "label": "Part 3 · Go further", "blurb": "Standing instructions, connected data and agents: what is possible beyond a chat window.", "modules": ["m3", "m4", "m5"]},
    {"id": "p4", "label": "Part 4 · In biology", "blurb": "Models built for sequences, cells and spectra, and how to read the papers about them.", "modules": ["m5b"]},
    {"id": "close", "label": "Team event", "blurb": "An optional two-day hackathon in small teams, for those who want to build something.", "modules": ["m6"]},
]

RESOURCES = [
    ("about", "About this course", "course/about.md", "What the course is and who made it, how to use it, and where its limits are."),
    ("references", "References", "course/references.md", "All papers, policies and sources behind the course, searchable."),
    ("tools", "Which tool for which job?", "course/which_tool.md", "ChatGPT, Claude, Copilot, Gemini and the specialists: what each is good at and what to watch out for."),
    ("cookbook", "Prompt cookbook", "course/templates/prompt_cookbook.md", "The prompts from the course you'll use again and again, ready to copy into your own file."),
    ("local", "Local models, one step further", "course/local_models_further.md", "Choosing a quantisation, why long texts get silently cut off, licences, and testing a model on your own task."),
    ("timeline", "Timeline", "course/timeline.md", "The history behind the course in one line, from 1948 to today, with a source for every event."),
]

# The "Limits & workarounds" page is the table from Module 5, part 2, so it's maintained in one place.
LIMITS_SOURCE = "module_05_making_it_reliable/README.md"
LIMITS_INTRO = """# Limits & workarounds

Every AI tool has the same handful of weak spots, and almost every one has a simple way around it. This is the cheat sheet; the story behind it is in Module 5, part 2 (*Working around the limits*), where the three that need a full prompt are worked out: thirty papers without losing the middle, calculating in code, and code for an older package version.

"""


def limits_page() -> dict:
    """The limitations table from Module 5, as its own page."""
    lines = read(LIMITS_SOURCE).splitlines()
    start = lines.index("#### Working around the limits")
    table = [l for l in lines[start + 1:next(i for i in range(start + 1, len(lines)) if lines[i].startswith("#### "))]
             if l.startswith("|")]
    return {"id": "limits", "title": "Limits & workarounds",
            "summary": "The weak spots every AI tool shares, how you notice them, and what to do instead.",
            "doc": doc("course/limits.md", "Limits & workarounds", text=LIMITS_INTRO + "\n".join(table) + "\n")}


# Where exported problem reports should go. Leave empty to only offer copy/download.
CONTACT_EMAIL = ""

LANG = {".py": "python", ".json": "json", ".R": "r", ".sh": "bash", ".md": "markdown"}


def read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


def as_code(rel: str, text: str) -> str:
    """Wrap a file in a fenced block (longer fence if it contains ```)."""
    fence = "````" if "```" in text else "```"
    lang = LANG.get(Path(rel).suffix, "")
    return f"{fence}{lang}\n{text.rstrip()}\n{fence}\n"


def section(text: str, pattern: str) -> str:
    """Return a '## ' section whose heading matches pattern, without trailing rule."""
    lines = text.splitlines()
    span = next(((start, end) for start, end in h2_spans(lines)
                 if re.search(pattern, lines[start], re.I)), None)
    if span is None:
        return ""
    start, end = span
    body = "\n".join(lines[start:end]).rstrip()
    return re.sub(r"\n-{3,}\s*$", "", body).rstrip() + "\n"


def strip_md(s: str) -> str:
    return re.sub(r"\*+|`", "", s).strip()


def parse_self_check(text: str, module_id: str) -> dict:
    objectives = []
    obj = section(text, r"^## Learning objectives")
    for block in re.split(r"\n(?=\d+\. )", obj):
        m = re.match(r"\d+\. (.*)", block, re.S)
        if m:
            objectives.append(strip_md(" ".join(m.group(1).split())))

    items = [strip_md(m.group(1)) for m in re.finditer(r"^- \[ \] (.+(?:\n {6}.+)*)", section(text, r"^## Done when"), re.M)]
    done, used_ids = [], set()
    for i, item in enumerate(items):
        marker = re.search(r" <!-- checklist:([a-z0-9-]+) -->", item)
        if not marker or not marker[1].startswith(module_id + "-") or marker[1] in used_ids:
            raise SystemExit(f"{module_id}: add a unique checklist ID to Done when item {i + 1}")
        used_ids.add(marker[1])
        label = " ".join((item[:marker.start()] + item[marker.end():]).split())
        done.append({"id": marker[1], "text": label})

    experiment = ""
    exp = section(text, r"^## Mini-experiment")
    m = re.search(r"\*\*Question\.\*\*\s*(.+?)(?:\n\n|$)", exp, re.S)
    if m:
        experiment = strip_md(" ".join(m.group(1).split()))

    question = ""
    crit = section(text, r"^## Critical questions")
    m = re.search(r"^1\. (.+?)(?=\n\d+\. |\n\n|$)", crit, re.M | re.S)
    if m:
        question = strip_md(" ".join(m.group(1).split()))
    return {"objectives": objectives, "done": done, "experiment": experiment, "question": question}


def parse_glossary(rel: str = "course/glossary.md") -> list[dict]:
    """Turn the glossary tables into dictionary entries: term, definition, category, modules."""
    entries, category = [], ""
    for line in read(rel).splitlines():
        if line.startswith("## "):
            category = line[3:].strip()
            continue
        m = re.match(r"^\| \*\*(.+?)\*\* \| (.+?) \|(?: (.+?) \|)?\s*$", line)
        if m:
            entries.append({"term": m.group(1), "def": m.group(2).strip(), "cat": category,
                            "where": (m.group(3) or "1").strip()})
    entries = sorted(entries, key=lambda e: re.sub(r"[^a-z0-9]", "", e["term"].lower()))
    add_glossary_details(entries)
    return entries


def add_glossary_details(entries: list[dict], rel: str = "course/glossary_details.md") -> None:
    """Merge the examples and 'see also' links from glossary_details.md into the entries."""
    if not (ROOT / rel).exists():
        return
    norm = lambda t: re.sub(r"[`*]", "", t).strip().lower()
    by_term = {norm(e["term"]): e for e in entries}
    current = None
    for line in read(rel).splitlines():
        if line.startswith("### "):
            current = by_term.get(norm(line[4:]))
            if current is None:
                print(f"  warning: glossary_details.md term not in glossary: {line[4:].strip()}")
        elif current is not None and line.startswith("More:"):
            current["more"] = line[len("More:"):].strip()
        elif current is not None and line.startswith("Figure:"):
            path, _, cap = line[len("Figure:"):].partition("|")
            if not (ROOT / path.strip()).is_file():
                raise SystemExit(f"Dictionary figure not found: {path.strip()} (under {current['term']})")
            current["fig"], current["figcap"] = path.strip(), cap.strip()
        elif current is not None and line.startswith("Example:"):
            current["ex"] = line[len("Example:"):].strip()
        elif current is not None and line.startswith("See also:"):
            names = [x.strip() for x in line[len("See also:"):].split(";") if x.strip()]
            for name in names:
                if norm(name) not in by_term:
                    print(f"  warning: unknown 'see also' term {name!r} (under {current['term']})")
            current["see"] = [by_term[norm(n)]["term"] for n in names if norm(n) in by_term]
    missing = [e["term"] for e in entries if "ex" not in e]
    if missing:
        print(f"  note: {len(missing)} dictionary terms have no example yet: {', '.join(missing[:8])}" + (" ..." if len(missing) > 8 else ""))


# Scenes (figures/scenes) are pictures, not diagrams: this type tells the page to keep their colours.
SCENE_TYPE = "image/svg+xml;charset=utf-8"


def scene(name: str) -> str:
    return f"data:{SCENE_TYPE};base64," + base64.b64encode(read(f"figures/scenes/{name}.svg").encode("utf-8")).decode("ascii")


def embed_figures(md: str, rel: str) -> str:
    """Inline SVG figures as data URIs so the dashboard works without other files."""
    def repl(m: re.Match) -> str:
        alt, src = m.group(1), m.group(2)
        path = ((ROOT / rel).parent / src).resolve()
        if not path.is_file():
            raise SystemExit(f"Figure not found: {src} (in {rel})")
        alt = re.sub(r"\s*\b(?:w|h|width|height):\S+", "", alt).strip()
        data = base64.b64encode(path.read_text(encoding="utf-8").encode("utf-8")).decode("ascii")
        title = m.group(3) or ""
        kind = SCENE_TYPE if path.parent.name == "scenes" else "image/svg+xml"
        return f"![{alt}](data:{kind};base64,{data}{title})"
    return re.sub(r"!\[([^\]]*)\]\(([^)\s]+\.svg)(\s+\"[^\"]*\")?\)", repl, md)


def doc(rel: str, title: str, raw: bool = False, text: str | None = None) -> dict:
    rel = posixpath.normpath(rel)
    content = text if text is not None else read(rel)
    if raw or not rel.endswith(".md"):
        content = as_code(rel, content)
    else:
        content = embed_figures(content, rel)
    return {"title": title, "path": rel, "md": content}


def material(d: str, m: tuple) -> dict:
    """An extra-reading document. A third element "raw" shows the file as code;
    a dict {"append": file, "as": title} adds that file as the page's last numbered part."""
    opt = m[2] if len(m) > 2 else None
    if opt == "raw" or (isinstance(opt, dict) and opt.get("raw")):
        out = doc(f"{d}/{m[1]}", m[0], raw=True)
        if isinstance(opt, dict) and opt.get("blurb"):
            out["blurb"] = opt["blurb"]
        return out
    out = doc(f"{d}/{m[1]}", m[0])
    if isinstance(opt, dict) and opt.get("blurb"):
        out["blurb"] = opt["blurb"]
    if isinstance(opt, dict) and opt.get("general"):
        out["general"] = True
    if isinstance(opt, dict) and opt.get("append"):
        rel = f"{d}/{opt['append']}"
        n = len(re.findall(r"(?m)^## ", out["md"])) + 1
        out["md"] = out["md"].rstrip() + f"\n\n---\n\n## {n}. {opt.get('as', 'The file')}\n\nThis is the complete file (`{opt['append']}`), ready to copy.\n\n" + as_code(rel, read(rel))
    return out


def rebase_links(md: str, source: str, target: str) -> str:
    """Rewrite relative links written for one file so they still resolve from another."""
    src_dir, dst_dir = posixpath.dirname(source), posixpath.dirname(target)

    def repl(m: re.Match) -> str:
        href = m.group(2)
        if re.match(r"(?:[a-z][a-z0-9+.-]*:|#|/)", href, re.I):
            return m.group(0)
        path, sep, anchor = href.partition("#")
        moved = posixpath.relpath(posixpath.normpath(posixpath.join(src_dir, path)), dst_dir)
        return f"{m.group(1)}({moved}{sep}{anchor}{m.group(3) or ''})"
    return re.sub(r"(\[[^\]]*\])\(([^)\s]+)(\s+\"[^\"]*\")?\)", repl, md)


def examples_page(d: str, cfg: dict) -> dict:
    """One chapter-like page: the introduction, then every example as a numbered, foldable part."""
    parts = [f"# {cfg.get('materials_label', 'Examples')}\n\n" + cfg.get("materials_intro", "").strip()]
    for n, m in enumerate(cfg["materials"], 1):
        opt = m[2] if len(m) > 2 and isinstance(m[2], dict) else {}
        body = embed_figures(read(f"{d}/{m[1]}"), f"{d}/{m[1]}")
        body = rebase_links(body, f"{d}/{m[1]}", f"{d}/README.md")
        body = re.sub(r"(?s)^# [^\n]*\n+", "", body)                               # its own title
        body = re.sub(r"(?s)^.*?(?=^## |\Z)", "", body, count=1, flags=re.M) if re.search(r"(?m)^## ", body) else body
        body = re.sub(r"(?m)^## \d+\. What does[^\n]*\n+", "", body)                 # "1. What does X do?"
        body = re.sub(r"(?m)^## (?!#)", "### ", body)                                   # other parts become subsections
        body = re.sub(r"(?m)^---\s*$\n?", "", body).strip()
        if opt.get("append"):
            rel = f"{d}/{opt['append']}"
            body += f"\n\n### {opt.get('as', 'The file')}\n\nThe complete file (`{opt['append']}`), ready to copy.\n\n" + as_code(rel, read(rel))
        parts.append(f"## {n}. {m[0]}\n\n{body}")
    md = "\n\n---\n\n".join(parts) + "\n"
    return {"title": cfg.get("materials_label", "Examples"), "path": f"{d}/README.md", "md": md, "parts": True}


def self_check_parts(text: str) -> dict | None:
    """The named sections of a self-check file, or None when it is not a standard one."""
    sections = dict((title.split(":")[0].strip().lower(), (title, body.strip())) for title, body in h2_sections(text))
    if any(name not in sections for name in ("knowledge check", "critical questions")):
        return None
    return sections


def _section_body(sections: dict, name: str) -> str:
    part = re.sub(r"\n-{3,}\s*$", "", sections[name][1]).strip()
    return re.sub(r"(?m)^(#{3,5}) ", lambda m: "#" + m.group(1) + " ", part)   # one level down


def self_check_page(text: str, recap: str = "") -> str:
    """The self-check on screen: a deck of cards and a short list of questions to talk over.

    The source file keeps its named '## ' sections, because the build reads objectives, the
    experiment question and the "Done when" items from them. On screen the knowledge check and
    the misconceptions become one deck of flashcards (the dashboard turns each bold question
    with its <details> answer into a card), followed by the critical questions. The objectives
    are covered by the Wrap-up list, and the mini-experiment is shown in the Try it step.
    """
    sections = self_check_parts(text)
    if sections is None:
        return text
    cards = _section_body(sections, "knowledge check")
    first_question = re.search(r"(?m)^\*\*\d+\.", cards)
    if first_question:                               # drop the section's own lead-in
        cards = cards[first_question.start():]
    extra = []
    if "common misconceptions" in sections:
        for row in sections["common misconceptions"][1].splitlines():
            cells = [c.strip() for c in row.strip().strip("|").split("|")]
            if len(cells) < 2 or set(cells[0]) <= set("-: ") or cells[0].lower() == "misconception":
                continue
            claim = cells[0].strip('"\u201c\u201d')
            extra.append(f"**True or not? \u201c{claim}\u201d**\n\n<details><summary>Answer</summary>\n\n{cells[1]}\n</details>")
    questions = _section_body(sections, "critical questions")
    numbered = re.split(r"(?m)^(?=\d+\. )", questions)
    lead, items = numbered[0].strip(), numbered[1:]
    shown = "".join(items).rstrip()
    out = ["# Self-check", "",
           (f"You have just read about {recap}. " if recap else "")
           + "Now put the chapter away and see how much of it stayed. Say each answer, out loud or in your head, before you turn the card. "
             "Nothing is graded, and nobody is watching: a card you miss simply points to the part of the chapter worth reading again.", "",
           "### Check yourself", "", cards, "", *sum(([card, ""] for card in extra), []),
           "### To talk over", "",
           lead or "These have no single right answer. Pick one and talk it through with a colleague.", "",
           shown, ""]
    return "\n".join(out) + "\n"


def measure_page(text: str) -> str | None:
    """The mini-experiment as its own page in the Try it step."""
    sections = self_check_parts(text)
    if sections is None or "mini-experiment" not in sections:
        return None
    title = sections["mini-experiment"][0]
    label = title.split(":", 1)[1].strip() if ":" in title else ""
    heading = "# Measure it" + (": " + label if label else "")
    return heading + "\n\n" + _section_body(sections, "mini-experiment") + "\n"


def build_module(cfg: dict) -> dict:
    if "steps" in cfg:  # orientation: fully configured
        steps = []
        for s in cfg["steps"]:
            renderer = STEP_CONTRACT["kinds"].get(s["kind"])
            fields = STEP_CONTRACT["renderers"].get(renderer, {}).get("required", {})
            if "md" in fields and "path" in fields:
                steps.append({**s, "md": embed_figures(read(s["path"]), s["path"])})
            elif fields.get("doc") == "document":
                text = read(s["path"])
                if "section" in s:
                    text = section(text, s["section"])
                steps.append({**s, "doc": doc(s["path"], s["label"], text=text)})
            else:
                steps.append(s)
        return {k: v for k, v in cfg.items() if k != "steps"} | {"steps": steps}

    d = cfg["dir"]
    readme = read(f"{d}/README.md")
    sc = parse_self_check(read(f"{d}/self_check.md"), cfg["id"])
    hackathon = cfg.get("hackathon", False)
    # Read first (information), then try and check (both optional), then reflect.
    steps = []
    if cfg.get("intro"):
        steps.append({"key": "basics", "label": cfg["intro"][0], "kind": "doc", "phase": "learn",
                      "doc": doc(f"{d}/{cfg['intro'][1]}", cfg["intro"][0])})
    ex = section(readme, r"^## (?:Try it|Exercise)\b")
    chapter_md = readme.replace(ex.rstrip(), "").rstrip() + chr(10) if ex else readme
    steps.append({"key": "guide", "label": "Hackathon guide" if hackathon else cfg.get("guide_label", "Chapter"), "kind": "doc", "phase": "learn",
                  "doc": doc(f"{d}/README.md", "Chapter", text=chapter_md)})
    if cfg.get("materials"):
        steps.append({"key": "materials", "label": cfg.get("materials_label", "Extra reading"), "kind": "docs",
                      "phase": "learn",
                      **({"intro": "", "docs": [examples_page(d, cfg)]} if cfg.get("materials_toggles") else
                         {"intro": cfg.get("materials_intro", ""), "docs": [material(d, m) for m in cfg["materials"]]})})
    if not cfg.get("no_exercise"):
        parts = []
        if ex:
            parts.append(doc(f"{d}/README.md", "Try it", text=ex))
        measure = measure_page(read(f"{d}/self_check.md"))
        if measure:
            parts.append(doc(f"{d}/self_check.md", "Measure it (optional)", text=measure))
        for f in cfg["exercise_files"]:
            parts.append(doc(f"{d}/{f}", Path(f).name))
        # The route key stays "exercise" so saved links and progress keep working.
        steps.append({"key": "exercise", "label": "Try it", "kind": "docs", "phase": "practice", "docs": parts})
    steps.append({"key": "selfcheck", "label": cfg.get("selfcheck_label", "Self-check"), "kind": "doc",
                  "phase": "apply" if hackathon else "practice",
                  "doc": doc(f"{d}/self_check.md", cfg.get("selfcheck_label", "Self-check"),
                             text=None if hackathon else self_check_page(read(f"{d}/self_check.md"), cfg.get("recap", "")))})
    # Slides come last, as an optional recap of the chapter.
    steps.append({"key": "slides", "label": "Kick-off slides" if hackathon else "Slides", "kind": "slides",
                  "phase": "extra", "recap": not hackathon, "path": f"{d}/slides.md", "md": embed_figures(read(f"{d}/slides.md"), f"{d}/slides.md")})
    steps.append({"key": "progress", "label": "Wrap-up", "kind": "progress", "phase": "reflect"})

    out = {k: v for k, v in cfg.items() if k not in ("materials", "exercise_files", "materials_label", "materials_intro", "materials_toggles", "intro",
                                                     "selfcheck_label", "no_exercise", "guide_label", "hackathon", "recap")}
    merged = out | sc | {"steps": steps}
    if not merged["experiment"] and cfg.get("experiment"):
        merged["experiment"] = cfg["experiment"]
    return merged


def validate_steps(modules: list[dict], contract: dict) -> None:
    def document(value):
        return isinstance(value, dict) and all(isinstance(value.get(field), str) for field in ("title", "path", "md"))

    valid = {
        "string": lambda value: isinstance(value, str),
        "boolean": lambda value: isinstance(value, bool),
        "document": document,
        "documents": lambda value: isinstance(value, list) and bool(value) and all(map(document, value)),
    }
    for module in modules:
        keys = set()
        for index, step in enumerate(module["steps"]):
            key = step.get("key")
            label = f"{module['id']} step {index + 1} ({key})"
            if not isinstance(key, str) or not re.fullmatch(r"[a-z][a-z0-9-]*", key) or key in keys:
                raise SystemExit(f"{label}: step key must be unique and URL-safe")
            keys.add(key)
            kind = step.get("kind")
            renderer = contract["kinds"].get(kind) if isinstance(kind, str) else None
            if renderer is None:
                raise SystemExit(f"{label}: unknown step kind {kind!r}")
            spec = contract["renderers"].get(renderer)
            if spec is None:
                raise SystemExit(f"{label}: unknown renderer {renderer!r} for step kind {kind!r}")
            if not isinstance(step.get("label"), str) or not step["label"].strip():
                raise SystemExit(f"{label}: step needs a label")
            phase = step.get("phase")
            if not isinstance(phase, str) or phase not in contract["phases"]:
                raise SystemExit(f"{label}: unknown step phase {phase!r}")
            fields = spec["required"] | {field: value for field, value in spec.get("optional", {}).items() if field in step}
            for field, value in fields.items():
                if not valid[value](step.get(field)):
                    raise SystemExit(f"{label}: {field} must be {value}")


def h2_spans(lines: list[str]) -> list[tuple[int, int]]:
    """Find level-two headings outside a backtick or tilde fence."""
    starts = []
    fence = None
    for i, line in enumerate(lines):
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
        if marker:
            token, rest = marker.groups()
            if fence:
                if token[0] == fence[0] and len(token) >= len(fence) and not rest.strip():
                    fence = None
            elif token[0] == "~" or "`" not in rest:
                fence = token
            continue
        if not fence and line.startswith("## "):
            starts.append(i)
    return list(zip(starts, starts[1:] + [len(lines)]))


def h2_sections(md: str) -> list[tuple[str, str]]:
    """(heading, text) for every level-two section outside code fences."""
    lines = md.splitlines()
    return [(lines[start][3:].strip(), "\n".join(lines[start + 1:end]))
            for start, end in h2_spans(lines)]

def term_keys(term: str) -> list[str]:
    """Search keys for a term: the full name, the part before brackets, the abbreviation, each '/' alternative."""
    t = re.sub(r"[`*]", "", term)
    keys = [t]
    m = re.match(r"^(.*?)\s*\((.+)\)\s*$", t)
    if m:
        keys += [m.group(1), m.group(2)]
    for k in list(keys):
        keys += [x.strip() for x in k.split("/")]
    keys = [k.strip() for k in keys if len(k.strip()) >= 3 and k.strip().lower() not in ("the", "and", "data")]
    return list(dict.fromkeys(keys))


def add_course_links(modules: list[dict], dictionary: list[dict]) -> None:
    """For each dictionary term, find the chapter sections that explain it.

    A section scores high when the term is in its heading or a sub-heading, or
    has a 'So what is ...?' concept box; lower for a bold mention or several
    mentions. The best three become 'read more in the course' links.
    """
    docs = []
    for m in modules:
        if m["id"] == "m0":
            continue
        for st in m["steps"]:
            if "doc" in st and st["key"] in ("guide", "basics"):
                label = st["label"]
                for i, (h, body) in enumerate(h2_sections(st["doc"]["md"])):
                    if re.match(r"^(Chapter summary|Summary|Looking ahead|After the hackathon|Key takeaways|\d+\. Quick check)", h):
                        continue
                    docs.append((m, st, label, i, h, body))
    for e in dictionary:
        keys = term_keys(e["term"])
        scored = []
        for (m, st, label, i, h, body) in docs:
            score = 0
            heads3 = "\n".join(l for l in body.splitlines() if l.startswith(("### ", "#### ")))
            for k in keys:
                pat = r"(?<![\w-])" + re.escape(k) + r"(?:s|es)?(?![\w-])"
                flags = 0 if (k.isupper() or len(k) <= 4) else re.I
                if re.search(pat, h, flags):
                    score = max(score, 6)
                if re.search(pat, heads3, flags):
                    score = max(score, 5)
                if re.search(r"So what (?:is|are) (?:a |an |the )?" + pat, body, flags):
                    score = max(score, 5)
                if re.search(r"\*\*" + pat + r"[^*]{0,40}\*\*", body, flags):
                    score = max(score, 3)
                hits = len(re.findall(pat, body, flags))
                if hits >= 3:
                    score = max(score, 2)
                elif hits:
                    score = max(score, 1)
            if score >= 1:
                scored.append((score, m["num"], i, m, st, label, h))
        scored.sort(key=lambda x: (-x[0], x[1], x[2]))
        if scored and scored[0][0] >= 2:
            scored = [x for x in scored if x[0] >= 2]   # mentions in passing only when nothing better exists
        else:
            scored = scored[:2]
        e["links"] = [{"label": f"Module {int(m['num'])} · {label} · {h}", "href": f"#{m['id']}.{st['key']}.{i}"}
                      for sc, _, i, m, st, label, h in scored[:3]]


def dashboard_source(fingerprint: str, pin_source: bool) -> str:
    """Use a recorded revision only when it matches the effective build inputs."""
    if pin_source:
        try:
            revision = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT).decode("ascii").strip()
            committed = subprocess.check_output(["git", "show", "HEAD:course/dashboard.html"], cwd=ROOT).decode("utf-8")
            payload = committed.split('id="course-data">', 1)[1].split("</script>", 1)[0]
            matches = json.loads(payload).get("build_fingerprint") == fingerprint
        except (OSError, subprocess.CalledProcessError, IndexError, ValueError):
            matches = False
        if not matches:
            raise SystemExit("Commit a dashboard built from these inputs before running --pin-source.")
        pin = {"fingerprint": fingerprint, "revision": revision}
        SOURCE_PIN.write_bytes((json.dumps(pin, indent=2) + "\n").encode("utf-8"))

    if not SOURCE_PIN.is_file():
        return ""
    pin = json.loads(SOURCE_PIN.read_text(encoding="utf-8"))
    if not re.fullmatch(r"[a-f0-9]{64}", pin["fingerprint"]) or not re.fullmatch(r"[a-f0-9]{40}", pin["revision"]):
        raise SystemExit("Invalid dashboard source pin.")
    return pin["revision"] if pin["fingerprint"] == fingerprint else ""


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="check the existing dashboard without writing it")
    mode.add_argument("--pin-source", action="store_true", help="pin hosted source links to the matching committed build at HEAD")
    args = parser.parse_args()

    modules = [build_module(m) for m in MODULES]
    validate_steps(modules, STEP_CONTRACT)
    resources = [{"id": r[0], "title": r[1], "summary": r[3], "doc": doc(r[2], r[1])} for r in RESOURCES]
    resources.append(limits_page())
    dictionary = parse_glossary()
    add_course_links(modules, dictionary)
    # dictionary figures: embedded once, shared by every word that uses them
    dict_figs = {e["fig"]: "data:image/svg+xml;base64," + base64.b64encode(read(e["fig"]).encode("utf-8")).decode("ascii")
                 for e in dictionary if e.get("fig")}
    data = {"version": VERSION, "modules": modules, "resources": resources, "step_contract": STEP_CONTRACT,
            "dictionary": dictionary, "dictionary_path": "course/glossary.md", "dict_figs": dict_figs, "scenes": {"start": scene("art-whisperer"), "finish": scene("art-the-whole-lab")},
            "contact": CONTACT_EMAIL, "legacy_ticks": json.loads(read("course/legacy_checklist_ticks.json")), "parts": PARTS}

    template = TEMPLATE.read_text(encoding="utf-8")
    for placeholder in (PLACEHOLDER, *INLINE_SCRIPTS):
        if template.count(placeholder) != 1:
            raise SystemExit(f"Expected one {placeholder} placeholder in {TEMPLATE}")
    scripts = {marker: read(path).rstrip() for marker, path in INLINE_SCRIPTS.items()}
    marked = (ROOT / "course" / "vendor" / "marked.min.js").read_text(encoding="utf-8").replace("</script", r"<\/script")
    # Fingerprint the effective inputs, before adding the fingerprint to the bundle.
    builder = Path(__file__).read_text(encoding="utf-8")
    inputs = json.dumps([builder, template, marked, scripts, data], ensure_ascii=False, separators=(",", ":"))
    data["build_fingerprint"] = hashlib.sha256(inputs.encode("utf-8")).hexdigest()
    data["source_revision"] = dashboard_source(data["build_fingerprint"], args.pin_source)
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    for marker, script in scripts.items():
        template = template.replace(marker, script)
    html = template.replace(PLACEHOLDER, payload).replace("__MARKED__", marked).replace("__VERSION__", VERSION)
    output = html.encode("utf-8")
    if args.check:
        if not OUTPUT.is_file() or OUTPUT.read_bytes() != output:
            raise SystemExit("course/dashboard.html is missing or stale. Run python course/build_dashboard.py.")
        print(f"Dashboard is current (SHA-256 {data['build_fingerprint']}).")
        return
    OUTPUT.write_bytes(output)

    n_docs = sum(len(s.get("docs", [])) + ("doc" in s) + ("md" in s) for m in modules for s in m["steps"])
    print(f"Wrote {OUTPUT.relative_to(ROOT)} (v{VERSION}): {len(modules)} modules, {n_docs} module documents, "
          f"{len(resources)} resources, {len(dictionary)} dictionary terms, {OUTPUT.stat().st_size / 1024:.0f} KB")
    for m in modules:
        if m["id"] != "m0" and (not m["objectives"] or not m["done"]):
            print(f"  warning: {m['id']} has no objectives or done-when items parsed from self_check.md")


if __name__ == "__main__":
    main()
