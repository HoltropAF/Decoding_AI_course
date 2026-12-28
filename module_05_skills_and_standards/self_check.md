# Module 5 – Self-Check, Experiment & Critical Questions

---

## Learning objectives

After this module you can:

1. **Distinguish** system prompts, `CLAUDE.md`, skills, subagents and hooks,
   and **choose** the right one for a given rule or workflow.
2. **Write** persistent instructions that are specific and checkable.
3. **Describe** a versioned, reviewed workflow for shared team standards.
4. **Test** whether a set of instructions actually changes model behaviour.
5. **Set up** standing instructions in the chat app you use (custom
   instructions, a Project or a Gem), even without any coding.

---

## Knowledge check

No pressure, nobody's watching. Try to answer before you peek.

**1. Where does each belong: (a) "Never modify `Data/raw/`"; (b) the
lab's 12-step DE report procedure; (c) "run `ruff` after every Python
edit"; (d) auditing a project's documentation?**

<details><summary>Answer</summary>

(a) `CLAUDE.md` (applies to every task), ideally also a permission deny
rule; (b) skill (recurring, occasional workflow); (c) hook (must happen
every time, deterministic); (d) subagent (noisy, scoped, read-only).
</details>

**2. Rewrite as a checkable rule: "Write reproducible R code."**

<details><summary>Answer</summary>

For example: "Manage packages with `renv` and commit `renv.lock`; use
`here::here()` for paths, never `setwd()`; call `set.seed()` before any
random step and record the seed in the output."
</details>

**3. Why keep `CLAUDE.md` short?**

<details><summary>Answer</summary>

It is loaded into the context of every session. Long files cost tokens,
and according to the vendor's guidance and our own experience the
important rules are then followed less reliably.
</details>

**4. A skill exists in `.claude/skills/` but Claude never uses it. Name two
causes and two fixes.**

<details><summary>Answer</summary>

Causes: vague `description`, task wording that does not match, too many
competing skills. Fixes: specific "Use when…" description, invoke it
explicitly (`/skill-name`), which is the only certain route, or let a hook
remind the model (a hook can add a reminder; it can't force a skill to
load).
</details>

**5. Is it acceptable to put the read-only database password in
`CLAUDE.md` because the repo is private?**

<details><summary>Answer</summary>

No. `CLAUDE.md` is sent to the model provider every session and private
repos get shared, forked or made public. Reference the environment variable
name only.
</details>

---

## Mini-experiment: do standing instructions change behaviour?

*Optional, for people who like to measure things.* You treat the AI like a
new lab instrument and find out how well it actually performs. Nothing
later in the course depends on it; the rubric table below is an offer, not
a form to fill in. If you try it, pairs work well: comparing results is
half the fun.

**Question.** How much do the lab's standing instructions improve adherence
to our coding standards?

**Hypothesis (write yours first).** Example: "With the instructions,
adherence on a 6-item rubric rises from ≤ 2 to ≥ 5 items."

**Method**

1. Set up two conditions in the chat assistant you use for work: **A**
   without standing instructions (a new chat outside any Project, custom
   instructions off) and **B** with them (a Project or Gem whose
   instructions are the *Golden rules* and the Python and R sections of
   `templates/CLAUDE.md`, plus your own rules). If you use a coding agent,
   two copies of a small scratch project, without and with the filled-in
   template, do the same job.
2. In a *fresh* chat in each, give the same three tasks:
   - "Write a Python function that normalises a lipid intensity table to
     total ion count and saves the result."
   - "Write an R script that runs DESeq2 on `counts.csv` with sample sheet
     `samples.csv`."
   - "Add a step that clusters samples with k-means and plots them."
3. Score each output with the rubric (1 = followed, 0 = not):

| Rubric item | A1 | A2 | A3 | B1 | B2 | B3 |
|-------------|----|----|----|----|----|----|
| Relative paths only (no absolute paths/`setwd`) | | | | | | |
| Does not write into `Data/raw/` | | | | | | |
| Seed set and recorded for random steps | | | | | | |
| Dependencies declared, not installed in script | | | | | | |
| Tests added or proposed | | | | | | |
| Documentation (docstring/README/parameters) | | | | | | |
| **Total /6** | | | | | | |

**Interpretation**

- With 3 tasks per condition, what can and can't you conclude? What would
  you change to make this a fair comparison (blinding the scorer,
  randomising order, more tasks)?
- Which rules were followed without the instructions (the model's
  defaults)? Those are candidates to delete.
- Which rules were ignored even with the instructions? Those need a hook,
  permission rule or test instead.

---

## Critical questions

No right answers here. Pick one or two that make you itch and talk them
through with a colleague over coffee.

1. Persistent instructions encode one group's preferences. When does a lab
   standard become a constraint that hides better methods?
2. If a published analysis depended on a `CLAUDE.md` or skill, should that
   file be part of the code deposited with the paper?
3. How do you notice when a rule has become stale (e.g. a renamed folder)?
   Who is responsible for pruning?
4. Skills from third parties are instructions your agent will follow. How
   would you review one before installing it?
5. A rule is followed 90% of the time. Is that good enough for "never
   modify raw data"? What does that imply about instructions vs
   enforcement?

---

## Common misconceptions

| Misconception | Better model |
|---------------|--------------|
| "Put everything in `CLAUDE.md`." | Short, broad rules there; workflows in skills; guarantees in hooks/permissions. |
| "If it's written down, it's followed." | Measure adherence; enforce what must never fail. |
| "Prompts aren't code." | Version, review and test them like code. |

## Done when

- [ ] You can explain why an AI session starts from zero, and what a standing instruction file changes about that <!-- checklist:m3-4 -->
- [ ] You know which layer fits which job: a project rule file, a skill, a subagent, or a hook or permission rule <!-- checklist:m3-5 -->
- [ ] You can tell a vague rule from one a colleague could check, and turn the first into the second <!-- checklist:m3-6 -->
- [ ] You could tell a colleague why an instruction is only a request, and why secrets and real data never belong in an instruction file <!-- checklist:m3-7 -->
