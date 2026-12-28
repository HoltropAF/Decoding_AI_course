<p align="center"><img src="images/header-tools.png" width="100%" alt="Optional tools: for the curious, none of it required"></p>

Nothing on this page is needed for the course. Every chapter, Try it and self-check works with a browser and a chat assistant. This page is for the curious, and for teams preparing a hackathon track that needs software.

| If you want to | You need | Start here |
|---|---|---|
| Follow the course | A browser and the course folder | [[Using the course]] |
| Run a language model on your own laptop | Ollama, and for the two scripts Python | [Run a model yourself](#run-a-model-yourself) |
| Try the example skills, connections and agents | Claude Code | [Try the examples in a coding tool](#try-the-examples-in-a-coding-tool) |
| Export the slides | Node.js | [[Running a group]] |
| Change the course | Python and Git | [[Developer guide]] |

On a work laptop, ask IT before you install anything.

## Run a model yourself

Module 2 explains what a local model is and when it matters: the text you type never leaves your computer. If you'd like to see that for yourself, the dashboard page **Extra reading → Local models, one step further** has an optional first run: installing [Ollama](https://ollama.com), downloading one small model, and two scripts in `course/local_models/` that talk to it.

Two things to know before you trust a local model with anything.

**The model forgets long texts without telling you.** On most laptops Ollama gives a model a working memory of about 4,000 tokens unless you ask for more, and drops what doesn't fit without an error. The course scripts set a larger one; if you use the app directly, set it yourself.

**"Ollama" no longer always means "local".** Ollama also offers cloud models that run on its servers. Check that the model you picked is a local one before you paste anything confidential; the Local models page shows how.

## Try the examples in a coding tool

Modules 7 to 9 teach by reading example files: five skills, a sample connection file, and two agents. You can also try them, in [Claude Code](https://code.claude.com) or a similar tool. Each module's Try it ends with a short **Going further** paragraph that says where the files go.

- **Module 7:** copy a skill folder from `module_07_skills_and_standards/skills/` into `~/.claude/skills/`, or use the `CLAUDE.md` template in a scratch project.
- **Module 8:** `module_08_mcp_and_data/mcp_servers/` holds the sample configuration and a small look-up server written for version 2 of the MCP Python software.
- **Module 9:** copy `themis.md` or `argus.md` from `module_09_agents_and_subagents/agents/` into `~/.claude/agents/`, and start one as its own session with `claude --agent themis`.

Use a scratch project with public or made-up data. A coding tool sends every file it reads to its provider, so a copy of a real project is still a real project. Module 2's data rules apply.

These tools change quickly. The steps above were checked in December 2026; if something doesn't match what you see, the tool's own documentation wins, and an [issue](https://github.com/HoltropAF/Decoding_AI_course/issues) is welcome.

## Preparing a hackathon track

Tracks A to D each start with a **Before the day** list of what must run on at least one laptop in the team. Check it the week before, not on the morning. Track E needs none of it.

---

Want to change the course itself? Read the [[Developer guide]]. Back to [[Home]].
