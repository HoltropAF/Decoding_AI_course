---
marp: true
theme: default
paginate: true
size: 16:9
header: 'Decoding AI · Module 9'
footer: 'Agents & Subagents'
style: |
  section { font-family: 'Segoe UI', 'Helvetica Neue', Arial, sans-serif; font-size: 26px; color: #1d2b36; background: #fbfcfc; }
  h1, h2 { color: #0f4c5c; }
  section.lead { background: #0f4c5c; color: #f4f8f8; }
  section.lead h1, section.lead h2 { color: #ffffff; }
  section.lead header, section.lead footer { color: #b9d3d6; }
  table { font-size: 20px; }
  code { font-size: 0.8em; }
  pre { font-size: 0.9em; }
  blockquote { border-left: 6px solid #e07a2f; color: #3a4a55; }
  .small { font-size: 19px; }
---

<!-- _class: lead -->
<!-- _paginate: false -->

# Module 9
## Agents & Subagents

Scoped, auditable delegation, and when not to use it

<!--
Recap: model (M1) + structured prompts (M3) + persistent rules (M5) + tools
(M6). Today we put them in a loop.
-->

---

## Learning objectives

1. Describe the agent loop; decide agent vs workflow
2. Explain the four properties of a subagent
3. Read an agent file: what can it reach, what can't it do, what enforces that?
4. Evaluate an AI reviewer against a ground truth you wrote first
5. Check a research-mode report: sources, key claims, what's missing

---

## An agent is a model in a loop with tools

```
   goal ─► PLAN ─► SELECT TOOL ─► EXECUTE ─► OBSERVE ─► done? ─► report
             ▲                                           │ no
             └───────────────────────────────────────────┘
```

Coding agents (Claude Code and others) read, search, run and edit inside this loop.
Background: ReAct (Yao et al. 2023).

---

## Agents you may already use: research modes

A question in, a long cited report out. Useful, and confident by default.

- **Read the plan**: what did it search, which pages did it read?
- **Check the claims you'll use**: open the cited source for three or four
- **Ask what's missing**: "what evidence argues against this?"
- **Mind the data rules**: your question and attachments go to the provider

---

## Agent or workflow?

| Deterministic workflow | Agent |
|------------------------|-------|
| Steps known and fixed (QC → align → count → DESeq2) | Path depends on what is found (debugging, auditing) |
| Exact reproducibility required | Judgment over messy inputs |
| Runs unattended at scale | A human reviews the result |

Often best: a **script that calls an LLM at one step** (Module 4).

<!--
Push back on the hype here. Most lab pipelines should stay deterministic.
-->

---

## Subagents: four properties

1. **Scoped task**: one job ("audit ENCORE structure")
2. **Isolated memory**: fresh context; does not see your chat
3. **Fixed instructions**: a versioned file, the same briefing for everyone
4. **Restricted tools**: only what the job needs

Same briefing ≠ same output: results still vary between runs and models.

---

## Why: noise reduction

![Subagent keeps the main context clean h:320](../figures/subagent_context.svg)

The 200 reads never enter your context. Your main session stays sharp.

---

## Instructions vs boundaries

> "Never edit files" in the prompt is a **request**.
> `tools: Read, Grep, Glob` is a **guarantee**.

| Tier | Tools | Risk |
|------|-------|------|
| Read-only | read, list, search | Low (still transmitted to cloud) |
| Write | edit, create | Medium (git can undo) |
| Execute / external | shell, network, push, DB writes | High |

Omit `tools:` → the agent inherits **everything**.

---

## Themis: the ENCORE auditor

- Top-level: `Data`, `Manuscript`, `Processing`, `ProjectDocumentation`,
  `Sharing`, `.navigate`; `README.md`, `0_PROJECT.md`, `2_CITATION.md`, `3_LICENSE.md`
- Empty placeholders and template text
- Undocumented subfolders (recursive)
- **Broken references** (highest priority)
- Absolute paths, vague environments, missing goals, stale log
- Reports in chat; declines to fix; marks uncertainty ❓

<!--
Open agents/themis.md and show the front matter, constraints, procedure and
output format. ENCORE: van Kampen et al., Nat Commun 2024.
-->

---

## Which building block?

![Decision guide for choosing a building block h:380](../figures/which_building_block.svg)

Known steps → script · every task → `CLAUDE.md` · must never fail → hook ·
outside data → MCP · recurring recipe → skill · big separate job → subagent

---

## What an agent sends to the cloud

Everything it reads, and everything its commands print. Fence it off:

```json
{ "permissions": { "deny": [
    "Read(./Data/**)", "Edit(./Data/**)",
    "Read(./.env)", "Read(**/*secret*)",
    "Bash(git push *)", "Bash(curl *)"
] } }
```

- File rules are `Read(...)` and `Edit(...)`; a `Write(...)` path rule does nothing
- Rules bind the agent's own tools, **not a script it runs**
- The real fence: data that isn't in the agent's folder

<!--
Syntax as in the Claude Code permissions documentation, December 2026.
Ask the room: the agent runs qc.py, which prints ten data rows. Was a rule
broken? Did data leave? (No; yes.)
-->

---

## Safety patterns

- Start **read-only, report-only**
- **Human approval** before side effects
- **Step and cost limits** (circuit breakers)
- **Separation of duties**: implementer ≠ reviewer
- **Untrusted input** never meets side-effect tools in the same step
- **Audit trail**: agent files in git; record which version produced what

---

## Try it: read an agent file like a reviewer

Optional. About 20 minutes, on paper. Nothing to install.

1. Open `agents/themis.md`. What can it reach?
2. Six constraints: which are **enforced**, which are only **instructions**?
3. What would you change for your own project?
4. Ten minutes left: check three claims of a research-mode report

Going further, with Claude Code: run Themis; test the refusal with
`claude --agent themis`; build your own (`exercises/build_custom_subagent.md`).

<!--
Nobody has to have tried this. Read the header together and ask what
people noticed. The usual surprise: "do not open data files" is only an
instruction. Read can open anything. Also: asking the main session to "fix
it" after an audit does not test Themis; the main agent can edit.
-->

---

## Mini-experiment: how good is Themis?

- Optional, for those who like to measure things
- A small made-up project with 8 planted problems (write your answer key first!)
- Paste Themis's instructions and the project into a chat, twice, fresh chats
- Recall, false alarms, agreement between runs
- Optional with Claude Code: the real thing on an ENCORE template copy

Steps in `self_check.md`.

<!--
This is the same evaluation logic the hackathon will require: ground truth
before results, then measure.
-->

---

## Critical questions

- A long, confident, well-formatted report: what makes you trust it, and what *should*?
- Is reviewing the agent's output faster than doing the task?
- Themis and a human disagree. Who is right?
- An agent-made change breaks a published analysis. Who is responsible?

---

<!-- _class: lead -->

# Done when

You can explain what an agent is, and when a script is better · you know what sets a subagent apart · you can tell an enforced limit from an instruction · you know why a few findings always get a check by hand

**Next:** Module 11 – Hackathon
