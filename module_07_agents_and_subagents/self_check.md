# Module 7 – Self-Check, Experiment & Critical Questions

---

## Learning objectives

After this module you can:

1. **Describe** the agent loop (plan → act → observe → refine) and
   **decide** between an agent and a deterministic workflow.
2. **Explain** the four defining properties of a subagent: scoped task,
   isolated memory, fixed instructions, restricted tools.
3. **Read** an agent file and say what the agent can reach, what it cannot
   do, and whether each limit is enforced or only an instruction.
4. **Evaluate** an AI reviewer against a ground truth you wrote first.
5. **Check** a research-mode report: read its sources, verify the key
   claims, and ask what's missing.

---

## Knowledge check

No pressure, nobody's watching. Try to answer before you peek.

**1. Your DESeq2 analysis always runs the same 6 steps. Agent or script?**

<details><summary>Answer</summary>

Script/workflow. Fixed steps, exact reproducibility and unattended runs are
the strengths of deterministic code. Agents are for paths that depend on
what is found.
</details>

**2. You tell a subagent "check the issue we discussed earlier". Why does
it fail?**

<details><summary>Answer</summary>

It has isolated memory: it never saw your main conversation. Delegations
must be self-contained (what, where, what to return).
</details>

**3. Themis's instructions say "never edit files". What actually guarantees
that?**

<details><summary>Answer</summary>

Its tool list: `tools: Read, Grep, Glob`. It has no tool that can write. The
instruction expresses intent; the tool restriction enforces it.
</details>

**4. What happens if you omit the `tools:` line in an agent file?**

<details><summary>Answer</summary>

The agent inherits all tools available to the main session, including edit
and shell access.
</details>

**5. Name two safety patterns for agents that run longer loops.**

<details><summary>Answer</summary>

Human approval before side effects; step/cost limits (circuit breakers);
separation of duties (implementer vs read-only reviewer); audit logs.
</details>

**6. What's the difference between a chatbot and an agent?**

<details><summary>Answer</summary>

A chatbot answers in text. An agent can also act through tools: read and
edit files, run code, search. More power, so more care needed.
</details>

**7. A colleague runs Themis in Claude Code, then types "please fix that
broken link", and Claude Code offers to edit the README. Did the read-only
guarantee fail?**

<details><summary>Answer</summary>

No. The tool restriction belongs to the subagent, not to the conversation.
After Themis hands back its report, the request goes to the main agent,
which does have an edit tool (behind an approval prompt). To test Themis
itself, you'd start a session that is Themis (`claude --agent themis`).
</details>

**8. A project has the deny rule `Read(./Data/**)`. The agent runs
`python qc.py`, and the script prints ten rows of `Data/raw/counts.csv`.
Was the rule broken, and did data reach the provider?**

<details><summary>Answer</summary>

The rule wasn't broken, and the data still went out. Deny rules bind the
agent's own file tools, not a program it starts; the script opened the
file, and its printed output went to the model. Keep raw data outside the
agent's folder, and let scripts print summaries, not rows.
</details>

---

## Mini-experiment: how good is Themis?

*Optional, for people who like to measure things.* You treat the AI like a
new lab instrument and find out how well it actually performs. Nothing
later in the course depends on it; the results table below is an offer,
not a form to fill in. It takes about twenty minutes in any chat
assistant, with nothing to install. If you try it, pairs work well:
comparing results is half the fun.

**Question.** What are Themis's recall and precision on known ENCORE
problems, and is it consistent between runs?

**Hypothesis (write yours first).** Example: "It finds at least 6 of the 8
planted problems with at most 2 false alarms, and two runs agree on at
least 6 findings."

**Method**

Below is a small made-up project, described in text: a folder tree and the
contents of three files. Eight problems are planted in it.

```text
lps_timecourse/
├── README.md
├── 0_PROJECT.md
├── 3_LICENSE.md                 (filled in)
├── .navigate/
├── Data/
│   ├── README.md                (describes raw/ and processed/)
│   ├── raw/                     (README.md present)
│   └── processed/
│       ├── counts.csv
│       └── lipids/              (three .csv files, nothing else)
├── Processing/
│   ├── README.md                (describes 01_qc/ only)
│   ├── 01_qc/                   (README.md, run_qc.R)
│   └── 02_deseq2/               (deseq2.R, nothing else)
├── ProjectDocumentation/        (README.md present)
└── Manuscript/                  (README.md present)

README.md
    # LPS time course in BMDCs
    Run the QC first (Processing/01_qc/run_qc.R), then the enrichment
    in Processing/03_enrichment/. Install R and the packages you need.

0_PROJECT.md
    # [Project name]
    Goal: <fill in>
    Log: TODO

Processing/01_qc/run_qc.R (first lines)
    setwd("C:/Users/someone/lps")
    counts <- read.csv("Data/processed/counts.csv")
```

1. Find the problems yourself first, with the list of what Themis checks
   in the chapter (*Themis, our ENCORE auditor*) next to you. Write them
   down. That list is your answer key, and it has to exist before you see
   any AI output.
2. Open a new chat in the assistant you normally use. Paste the Themis
   instructions (everything below the header of `agents/themis.md`), then
   this line: *"You have no tools here. The whole project is pasted below
   as text; audit it from that."*, then the project above.
3. Do it again in a second, fresh chat.
4. Compare your key with ours, then score both runs.

<details><summary>Our answer key (open after you have written yours)</summary>

1. `2_CITATION.md` is missing.
2. The `Sharing` folder is missing.
3. `0_PROJECT.md` holds only template text: no goal, no approach, no dated
   log entry.
4. `Data/processed/lipids/` has no README and isn't described by its
   parent.
5. `Processing/02_deseq2/` has no README, and `Processing/README.md`
   describes only `01_qc/`.
6. `README.md` points to `Processing/03_enrichment/`, which doesn't exist.
7. `run_qc.R` has a hardcoded absolute path in `setwd(...)`.
8. There is no environment file, and the set-up instruction is vague
   ("install R and the packages you need").

Did you find one we didn't plant, or miss one of ours? That happens with
human reviewers too, and it's the reason the key comes first.

</details>

| Metric | Run 1 | Run 2 |
|--------|-------|-------|
| Planted problems found (recall) | /8 | /8 |
| False alarms (flagged, but fine or not knowable from the text) | | |
| Findings shared by both runs | | |
| Things it said it could not check (❓) | | |

**Interpretation**

- Which planted problems were missed? Is that a limitation of the
  instructions, of what you pasted, or of the model?
- Is a false alarm costly here (two wasted minutes) or harmless? How does
  that change for an agent that edits code?
- Did it claim anything it could not have known from the text, such as
  the contents of a file you didn't paste? What does that tell you about
  reports from agents that *do* have tools?
- What would you change in `themis.md`, and how would you show that the
  change helped? (Re-run the same benchmark.)

**Going further (optional).** With Claude Code you can run the real
thing. Copy the ENCORE template (or a finished project whose content is
already public; not an unpublished one, because Themis runs on a cloud
model) to a scratch folder with git set up, plant ten problems and write
the key first: delete `2_CITATION.md`; leave `0_PROJECT.md` as template
text; add `Processing/new_analysis/` and `Data/processed/lipids/` without
READMEs; link from a README to a `Processing/old_name/` and to a
`run_all.R` that don't exist; put `setwd("C:/Users/someone/project")` in
an R script and `/home/someone/data/counts.csv` in a Python script; make
sure there is no environment file (the template ships none, so remove one
only if your copy has it); and add a code file with a date in its header
that is later than the last entry in the `0_PROJECT.md` log. Run Themis
in two fresh sessions and score as above, with one more row: files
changed according to `git status`, which must be 0. Expect the last
planted problem to come back as ❓ more often than not. Themis has no tool
that shows when a file changed, so it can only compare dates written in
the files; that's a limit of its tools, not of its instructions, and
worth noticing as such.

---

## Critical questions

No right answers here. Pick one or two that make you itch and talk them
through with a colleague over coffee.

1. An agent produces a long, confident, well-formatted report. What makes
   you trust it, and what *should* make you trust it?
2. Automation shifts work from doing to reviewing. Is reviewing an agent's
   output actually faster than doing the task, for this task?
3. If Themis and a human disagree on whether a folder is documented, who is
   right? What does that say about the standard itself?
4. When an agent-generated change causes an error in a published analysis,
   who is responsible?
5. Which tasks in your own work are noisy and repetitive enough to justify
   a subagent, and which should stay manual on purpose?
6. "Do not open data files" is an instruction in Themis's file, not
   something its tools enforce. For which of your projects is "the model
   will usually follow it" good enough, and for which is it not?

---

## Common misconceptions

| Misconception | Better model |
|---------------|--------------|
| "Subagents are smarter." | They are organised: fresh context, focused instructions, fewer tools. |
| "An instruction is a permission boundary." | Only the tool list and permission rules are boundaries. |
| "Deny rules make `Data/` unreadable." | They bind the agent's own file tools, not a script it runs. Data kept outside the folder is the real fence. |
| "Same agent file, same result." | Same briefing. The output still varies between runs and between models; measure it. |
| "More autonomy is the goal." | The goal is reliable results; autonomy is a cost to justify. |

## Done when

- [ ] You can explain what makes something an agent (a model in a loop with tools), and when a plain script is the better choice <!-- checklist:m5-4 -->
- [ ] You know what sets a subagent apart: a scoped task, its own memory, fixed instructions and restricted tools <!-- checklist:m5-5 -->
- [ ] You can look at an agent's constraints and say, for each one, what enforces it: the tool list, a permission rule, or only an instruction <!-- checklist:m5-0 -->
- [ ] You could tell a colleague why a few findings of an agent, or a few claims of a research-mode report, deserve a check by hand before you rely on them <!-- checklist:m5-6 -->
