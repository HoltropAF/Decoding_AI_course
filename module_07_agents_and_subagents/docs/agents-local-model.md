# Running an agent with a local model

This page is optional reading. Nothing in the course asks you to install or
run what's on it. It's here for one reason: an agent can sound like magic,
and seeing the whole thing as a short Python script takes the magic out.
Themis and Argus run in Claude Code, but the idea needs no particular
product and no cloud service: a fixed system prompt, a fresh context, a
short list of read-only tools, a step limit, and a report at the end.

Read the loop below even if you never run it. If you do want to run it,
you need a local model set up first; the Extra reading page
[Local models, one step further](../../course/local_models_further.md)
is where that starts.

### The whole agent in one loop

The complete script is
[`exercises/local_agent.py`](../exercises/local_agent.py), about 200 lines
with comments. This is its heart, lightly shortened:

```python
def run_subagent(task, root, agent_file, model, num_ctx=16_384, max_steps=40):
    tools = make_tools(root)                    # four read-only functions
    messages = [{"role": "system", "content": load_instructions(agent_file)},  # fixed instructions
                {"role": "user", "content": task}]                             # fresh, isolated context
    for _ in range(max_steps):                                                 # circuit breaker
        reply = ollama.chat(model=model, messages=messages,
                            tools=list(tools.values()),
                            options={"num_ctx": num_ctx})   # the context window, set on purpose
        messages.append(reply.message)
        if not reply.message.tool_calls:
            return reply.message.content                    # only the report goes back
        for call in reply.message.tool_calls:
            fn = tools.get(call.function.name)
            try:
                result = fn(**call.function.arguments) if fn else "Unknown tool"
            except Exception as exc:                        # report errors to the model
                result = f"Error: {exc}"
            messages.append({"role": "tool", "tool_name": call.function.name,
                             "content": str(result)})
    return "Stopped: step limit reached before the report was finished."
```

Every property of a subagent from the chapter is in there. The fixed
instructions are loaded from the same version-controlled agent file that
Claude Code uses (`agents/themis.md` by default, `--agent` for another),
minus its header. The isolated memory is the new `messages` list that each
call starts with, and only the final text is returned, so the noisy tool
results stay inside `run_subagent`. The restricted tools are four small
functions: `list_dir`, `find_files`, `read_file` and `search`. Each one
refuses any path outside the project folder, and there is no function that
writes, deletes or runs anything, so the model has nothing to misuse. And
`max_steps` is the circuit breaker.

### What a script like this gets wrong at first

An earlier version of this page had three mistakes, and they are worth
knowing because they're the mistakes everyone makes with a first agent.

The first was the context window. Ollama gives a model a small window
unless you ask for more: about 4,000 tokens on a machine with less than
24 GB of graphics memory, which means on most laptops. The Themis
instructions alone are roughly 2,000 tokens, and one long README is
several thousand more. When the window is full, the earliest parts of
the conversation are dropped without a warning: the first files the agent
read, its own earlier findings and, depending on the set-up, the
instructions themselves. The agent then carries on, confidently, with
holes in what it knows. That's why the
loop sets `num_ctx` in every call and why each tool result is capped at
about 8,000 characters. A bigger window costs memory, so check with
`ollama ps` what you actually got.

The second was a mismatch between the briefing and the tools. The agent
files were written for Claude Code and say "use Grep" and "check with
Glob". The first script offered only a directory listing and a file
reader, so half the audit couldn't be done as written, and a small model
in that position tends to invent a tool name or skip the check without
saying so. The script now has a search tool and a file finder, and adds
one paragraph to the instructions that says which tool stands in for
which. It also tells the model what it can't do: it has no way to see
when a file was last changed.

The third was a hard-coded path, so the script only worked from one
folder and could only audit this course. It now takes the project to
audit as an argument:

```bash
python local_agent.py /path/to/project
python local_agent.py /path/to/project --agent ../agents/argus.md
```

<details class="think"><summary>Pause and think: the Themis file says "do not open data files". In this script, what enforces that?</summary>

Nothing. `read_file` opens any text file inside the project folder,
`Data/` included. The path check enforces "stay inside the project"; the
data rule is still only a sentence in the instructions, exactly as in
Claude Code. If you wanted it enforced, you would add it where the path
check is: a few lines in the tool that refuse anything under `Data/`.
That is the general lesson of the chapter in miniature. Whatever must
hold goes into code or configuration, and the prompt is for everything
else.

</details>

### What you need, if you want to try it

A local model that supports tool calling, pulled in Ollama, and the
`ollama` Python package (`pip install ollama`). The script's default model
tag is only an example from when this page was written; pick a current
model whose page in the Ollama library lists tool support, and pass it
with `--model`. For Argus, a model trained on code does better. Make sure
the model you pick is a local one: Ollama also offers models that run in
its cloud, and with those your files leave the machine after all.

How far this was tested: the script compiles, and its tools and its loop
were run against a stand-in for the model (checked December 2026 with
version 0.6.5 of the `ollama` package). It was not run against a real
local model for this edition, so treat the model's behaviour as yours to
check.

Expect weaker results than from a large cloud model. Local models that
fit on a laptop are less reliable at long, multi-step work, find the
obvious problems sooner than the subtle ones, and sometimes stop early
with a tidy-looking report. Try it first on a small public project where
you already know the answers. For projects and code you can't send to the
cloud it can still be worth having.

### And Claude Code itself on a local model?

That is possible too. Since early 2026 Ollama can stand in for the service
Claude Code talks to, and its documentation describes how to start Claude
Code against a local model (the command was `ollama launch claude` when we
checked in December 2026; look at Ollama's own Claude Code page for the
current steps). Themis and Argus then run unchanged, but on the local
model: nothing leaves your machine, the reasoning is no longer Claude's,
and Ollama's guide asks for a context window of 64,000 tokens or more,
which takes a strong graphics card. As far as we could tell it is
Ollama's integration, not a set-up Anthropic itself supports, so if
something behaves oddly there, the place to look is Ollama's
documentation.
