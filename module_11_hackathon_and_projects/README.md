# Module 11 · Hackathon & Projects

Picture the end of day two. Four teams, one after another on the big
screen. One team shows an agent that reads a DEG list and a lipid change matrix and
links `Sptlc2` going up to ceramides going up, with Reactome identifiers
for every claim. Another team shows a fully local question-answering tool
over twenty immunology papers that never sends a byte off the laptop. A
third team shows something that didn't work, and explains exactly why: the
model invented pathway members in 4 out of 20 test cases, and their
validation caught every one. The fourth team wrote no code at all: they
hand the lab a tested prompt cookbook and a one-page set of AI guidelines,
with the numbers that show which recipes beat a naive prompt. The third
and fourth demos might be the most useful of the day.

That's what this module is for. Modules 1 to 10 were like learning each
instrument in the lab on its own: the privacy rules, the art of a good
briefing, the rules for disclosure, shared standards, safe connections to
data, delegating to agents, and a strong, simple baseline. The hackathon is the first real experiment where you use them
together, in a small team, under a bit of time pressure, on a question our
lab cares about. Expect some things to work beautifully and others to fall
apart in instructive ways. Both are good results, as long as you can show
which is which.

One thing before you read on: the hackathon is an optional closing event,
for those who want to build something. The course is complete without it.
If you read Modules 1 to 10 and stop here, you have everything the course
set out to give you, and you're welcome to read this chapter just to see
what the teams get up to.

> **In this chapter**
> - The biological story the build tracks share: dendritic cells sensing, maturing and migrating
> - How each module comes back in the hackathon
> - The five tracks (one needs no coding at all), the two-day schedule, the rules and the judging
> - What to hand in, where to get help, and what happens afterwards
> - **Time:** about 25 minutes of reading; the event itself is two days (or one long day)
> - **You need:** Modules 1–10 read, a team of 2–4, and a draft evaluation plan (the *Evaluation plan* step in this module). The course so far asked you to install nothing, so the build tracks (A–D) each list their own technical prerequisites; Track E needs only a chat assistant

> **Tip:** pick your track with your team before the day, get your data
> (and, for tracks A–D, your software) working the week before, and agree
> on what "success" means before you build. And bring snacks. This is not
> optional.

---

## 1. The biology: one story, many layers

The four build tracks orbit one biological story that our lab cares about
(and Track E, the playbook, borrows its examples from it): **how
dendritic cells (DCs) sense a stimulus, remodel their transcriptome and
lipid membranes, mature, and migrate to the lymph node to prime T cells.**
It's a story with a lot of moving parts, which is exactly why it suits a
hackathon. A dendritic cell that meets a bacterial signal like LPS switches
on hundreds of genes within hours, reshapes its membranes (ceramides and
cholesterol shift, prostaglandins are made), puts the receptor CCR7 on its
surface, and travels to the nearest lymph node to show what it found to T
cells. Each of those steps leaves traces in a different kind of data:
RNA-seq for the genes, lipidomics for the membranes, imaging and models for
the migration. No single dataset tells the whole story, and that is where AI
tools can help: connecting layers, digging through literature, and taking
the tedious parts off our hands, as long as we check what they tell us.

| Domain | Typical data | AI opportunity |
|--------|--------------|----------------|
| **Transcriptomics (RNA-seq)** | DESeq2/edgeR DEG tables, normalised counts, time courses after TLR stimulation | Functional annotation of DEG clusters; linking DEGs to DC maturation (CD40, CD80/86, CCR7, IL-12) and migration programmes |
| **Lipidomics & metabolomics** | LC-MS feature tables, lipid species/class change matrices, metabolite concentrations | Mapping lipid IDs to classes and pathways (LIPID MAPS, HMDB, Reactome); linking sphingolipid/ceramide, cholesterol and eicosanoid shifts to gene expression |
| **Multi-omics integration** | DEG list + lipid change matrix from the same perturbation | Cross-layer reasoning: enzymes (e.g. `Sptlc2`, `Cers6`, `Ptgs2`, `Hmgcr`) ↔ products (ceramides, prostaglandins, sterols) |
| **Lymph node / spatial dynamics** | Literature, imaging-derived migration parameters, kinetic/agent-based models | Grounded literature synthesis; parameterising and debugging migration/interaction models |

<!-- speak: A table of four biological domains. Transcriptomics: annotate gene clusters and link them to maturation and migration. Lipidomics and metabolomics: map lipids to classes and pathways and link lipid shifts to gene expression. Multi-omics integration: reason across layers, from enzymes to their products. Lymph node dynamics: grounded literature synthesis and help with migration models. -->

**Data rule for the hackathon:** use **public or synthetic data only**
(GEO, ArrayExpress, MetaboLights, Metabolomics Workbench, simulated
matrices). Confidential lab data may only be used in Track B with a fully
local setup, and with PI approval.

Finding suitable public data is harder than it sounds, and it is the
organisers' job, not something to leave to each team's first morning.
RNA-seq of LPS-stimulated mouse bone-marrow-derived DCs is easy to find in
GEO. Lipidomics of dendritic cells is much scarcer (macrophage data are
the usual stand-in), and a *matched* pair, RNA-seq and lipidomics from the
same perturbation, which is what Track A takes as input, is rare in public
repositories. So at least two weeks before the event the organisers
choose one or two datasets per track, open them, check that they load and
that the licence allows reuse, and post the accession numbers with the
track descriptions. Where no suitable public pair turns up, they provide a
small synthetic pair with a few known gene–lipid links built in, and say
clearly that it is synthetic. We deliberately print no accession numbers
here: one that nobody has opened recently is worse than none.

Places to look: GEO and ArrayExpress for RNA-seq (search "bone marrow
derived dendritic cells LPS RNA-seq"), MetaboLights and Metabolomics
Workbench for lipidomics ("dendritic cell lipidomics", "macrophage LPS
lipidomics"), and the Reactome, KEGG, LIPID MAPS, HMDB and Ensembl APIs
for annotation.

<details class="think"><summary>Pause and think: why public or synthetic data only, even though the hackathon is internal?</summary>

Because in two days, under time pressure, people take shortcuts: a quick
paste into a cloud chat to debug something, a file in the wrong folder of a
shared repo, an API key in a commit. With public or synthetic data, none of
those shortcuts can leak anything that matters. It also means every team's
project can be shown, shared and continued afterwards without a data
agreement in the way.

</details>

> **In short**
> - The build tracks work on the same story: DCs sensing, remodelling, maturing and migrating.
> - The organisers pre-select and check the datasets, or provide a synthetic pair; matched RNA-seq and lipidomics data are rare.
> - Each layer of that story lives in different data; AI can help connect them.
> - Public or synthetic data only (Track B: local and with PI approval).

---

## 2. How the hackathon brings the course together

![Bring the team. Four cells with a hard hat, a flask, a checklist and a laurel wreath, and a robot.](../figures/scenes/bring-the-team.svg)

The word itself is younger than many of us: ["hackathon"](https://en.wikipedia.org/wiki/Hackathon), a blend of
*hack* and *marathon*, was first used in 1999, when developers of the
OpenBSD operating system and, within the same month, the company Sun
Microsystems both organised events where programmers built something
together in one intense stretch. Science picked up the format later, with
bioinformatics and open-data hackathons from the 2010s on. The idea has
stayed the same: a small team, a short time, a concrete question, and a
demo at the end. That's what we'll do here.

Each track draws on several of the ten modules, and between them the
tracks use all of it; the track descriptions say which. Before the
event, skim your own notes from Modules 1–10 under *Wrap-up* in each module
(or all at once under *My notes*): they're your starting material.

| Module | What you apply in the hackathon | Where it matters most |
|--------|----------------------------------|-----------------------|
| 1 · Foundations | Know what a model can and can't be trusted with, and why it invents things | All tracks |
| 2 · Using AI safely | Choose cloud or local per data class; scrub identifiers from logs | B (fully local), C (logs), E (guidelines) |
| 3 · Inside the model | Treat a model's explanation of its own answer as a second output: ask for code, quotes or rows you can check, not for a story | All tracks; D (hypotheses with reasons attached) |
| 4 · Prompting & Context | Five-part prompts, delimited inputs, examples, and letting the model ask its questions first | All tracks |
| 5 · Making it reliable | Test sets for prompts, schema-valid output, semantic checks in code, and a human as the last check | A, D (structured reports and hypotheses), E (tested recipes) |
| 6 · AI in papers, grants and review | Note as you go which tool you used for what, as in the AI use log, so the disclosure in your README takes minutes | All tracks (rule 5); E (the guidelines' part on disclosure) |
| 7 · Skills & Standards | The lab `CLAUDE.md` in your team repo; reusable prompt templates under version control | All tracks |
| 8 · MCP & Data | Read-only tools for Reactome, LIPID MAPS, local files; least privilege | A (pathway lookups), D (grounding) |
| 9 · Agents & Subagents | Agent loops with human approval, read-only reviewers, checking a research-mode report, a structure audit before code freeze | C (debugger agent), E (research modes), all (review) |
| 10 · AI built for biology | Compare with the simplest thing that could work, and check for leakage between what you built on and what you test on | Your evaluation plan (the baseline); A, B, D |
| Self-check experiments | Hypothesis first, ground truth, baseline, n and uncertainty | Your evaluation plan |

<!-- speak: A table showing how each module returns in the hackathon. Module 1: knowing what a model can and can't be trusted with. Module 2: choosing cloud or local and scrubbing logs. Module 3: treating a model's explanation as a second output, and asking for steps you can check. Module 4: structured prompts. Module 5: test sets, validation and the human check. Module 6: noting which tool you used for what, so the disclosure is quick. Module 7: the lab instruction file and versioned templates. Module 8: read-only tool connections. Module 9: agents with approval, checking research reports, and a structure audit. Module 10: comparing with the simplest baseline and checking for leakage. And the self-check experiments shape your evaluation plan. -->

> **In short**
> - Every module comes back in at least one track; your module notes are your starting material.
> - The self-check experiments are the model for your evaluation plan.

---

## 3. The tracks

There are five tracks to choose from, and they are of two kinds. Tracks A
to D are build tracks: each needs at least one person in the team who
writes Python, and software that this course never asked anyone to
install, so each track description opens with a *Before the day* list.
Track E needs no coding and no installation at all: it builds and tests
the lab's own playbook for everyday AI use. It is a full track, not a
consolation prize. It is judged on the same criteria, it demos in the same
slot, and what it hands over is the thing most of the lab will use most
often. Pick the track that matches your curiosity, or the problem you'd
actually like to see solved.

| Track | Title | Core skills | Privacy profile | Your team needs |
|-------|-------|-------------|-----------------|-----------------|
| [A](track_a_multiomics_synthesis/README.md) | Multi-omics synthesis agent | MCP, structured output, HTML reporting | Public/synthetic data; cloud or local | Python; a model to call (API key or local model) |
| [B](track_b_local_immunology_rag/README.md) | Local immunology RAG | Local model, embeddings, vector database, Streamlit | **Fully local** | Python; a local-model runner installed and tested; a laptop with enough memory |
| [C](track_c_pipeline_debugger/README.md) | Pipeline debugger | Log parsing, agents, human approval, tests | Synthetic failing pipelines; cloud or local | Python; Snakemake or Nextflow; Docker or conda; a model to call |
| [D](track_d_dendritic_cell_hypothesis/README.md) | DC hypothesis engine | RAG, Pydantic schemas, prediction + evaluation | Public literature; cloud or local | Python; a model to call; a small paper corpus |
| [E](track_e_lab_ai_playbook/README.md) | Lab AI playbook (**no coding**) | Prompt engineering, testing, standing instructions, lab guidelines | Public material; the chat assistants the lab already has | A chat assistant. Nothing to install |

<!-- speak: A table of the five tracks. Track A, the multi-omics synthesis agent, needs Python and a model to call. Track B, the local immunology question-answering tool, is fully local and needs a local-model runner installed and tested. Track C, the pipeline debugger, needs Python, a workflow engine and Docker or conda. Track D, the hypothesis engine, needs Python, a model to call and a small paper corpus. Track E, the lab AI playbook, needs no coding and nothing installed, only a chat assistant. -->

Each track description (in the *Tracks* step) contains: objective,
what you need before the day, background, inputs, required features,
milestones, success criteria and stretch goals.

<details class="think"><summary>Pause and think: your team has two wet-lab people and one bioinformatician. Which track would you pick?</summary>

Any of them can work, but A and D lean most on biological judgment
(interpreting pathways, judging hypotheses), which plays to wet-lab
strengths, while the bioinformatician wires up tools and validation. B needs
someone comfortable installing local software; C needs someone who has
debugged a lot of pipelines. And E is a real option for this team too: it
needs everyone's judgment about what the lab actually does with AI, and
the bioinformatician's instinct for a fair test. A team with no
programmer at all should take E without a second thought. Mixed teams are
deliberate: the biology check is the part AI can't do for you.

</details>

> **In short**
> - Five tracks: multi-omics synthesis, local RAG, pipeline debugger, hypothesis engine, and a no-code lab AI playbook.
> - Tracks A–D need a programmer and software installed before the day; Track E needs neither and counts just the same.
> - Pick by curiosity and by your team's mix of skills.

---

## 4. Format and timing

The rhythm is deliberately simple. Day one is about getting *something*
working from start to finish, however rough: data in, a model doing its job,
a result out. Day two is about making it good and, just as important,
finding out whether it is actually right. The mentor check-in on the first
morning is there to save you from the most common hackathon mistake:
building for a day and a half before deciding how you'll know if it works.
The event takes two consecutive days; it can be compressed into one long
day by dropping the stretch goals.

### Before the event (week before)

A little preparation makes the two days a lot more fun, mostly because
nobody wants to spend the first morning waiting for downloads. Keep in
mind that Modules 1 to 10 were reading and thinking: nobody was asked to
install anything, so don't assume that anyone has.

- Form teams of **2–4**, mixing wet-lab and computational people. Choose a
  track and register it with the organisers.
- Read Modules 1–10, and skim your notes from them.
- Tracks A–D: work through the *Before the day* list at the top of your
  track description, and test it on the laptop you will actually bring.
  Track E: make sure everyone can log in to the chat assistants the lab
  uses. That's all.
- The organisers post the pre-selected datasets (or the synthetic
  stand-ins) two weeks ahead. One person per team checks that the data for
  your track load.
- **Draft the evaluation plan** together (the *Evaluation plan* step in
  this module). You finalise it in `plan.md` on Day 1, before the 10:00
  mentor review.

### Day 1

| Time | Block |
|------|-------|
| 09:00 | Kick-off: rules, tracks, biology refresher (DC maturation & migration, lipid remodelling) |
| 09:30 | Team planning: write `plan.md` (scope, architecture, roles, minimum viable product) and finalise the evaluation plan you drafted |
| 10:00 | **Plan review** with a mentor (10 min per team); no plan passes without its evaluation section |
| 10:30 | Build sprint 1: data in, first LLM call working end-to-end |
| 12:30 | Lunch |
| 13:15 | Build sprint 2: core feature |
| 15:30 | Stand-up: each team 2 minutes (what works, what is blocked) |
| 15:45 | Build sprint 3: validation and tests |
| 17:30 | End of day 1: commit and push; the core should run end-to-end |

### Day 2

| Time | Block |
|------|-------|
| 09:00 | Stand-up |
| 09:15 | Build sprint 4: quality, evaluation against success criteria |
| 12:00 | Lunch |
| 12:45 | Build sprint 5: stretch goals, documentation, demo prep |
| 14:30 | **Code freeze** |
| 14:45 | Demos: 7 min presentation + 3 min questions per team |
| 16:15 | Jury deliberation; retrospective with all participants |
| 16:45 | Results, wrap-up, decide which projects to continue |

> **It's okay:** if your core isn't running at the end of day one. Cut
> scope, not corners. A smaller thing that works and is honestly evaluated
> beats a big thing that might work.

> **In short**
> - Day one: something working end-to-end. Day two: make it good and find out if it's right.
> - Prepare the week before: teams, your track's prerequisites, data loading, and a draft evaluation plan (final on Day 1 before 10:00).

---

## 5. Rules

The rules are few, and mostly about keeping data safe and results honest.

1. **Data:** public or synthetic only, except Track B with a fully local
   stack and PI approval. No patient or donor data, no collaborator data, no
   unpublished manuscripts in any cloud tool.
2. **Secrets:** API keys only in environment variables or a git-ignored
   `.env`. A committed key means immediate rotation and a point deduction.
3. **Repository:** each team works in its own repo (or branch) following the
   ENCORE layout, or at least: `README.md`, `plan.md`, `src/`, `tests/`,
   `data/README.md` (describing the data source, not containing private
   data), and `environment.yml` or `requirements.txt`. For Track E the
   repo holds the cookbook, the guidelines, `plan.md` and the test
   records; no `src/` or environment file is needed.
4. **Reproducibility:** the demo must run from a fresh clone following the
   README. For Track E: a colleague can repeat any of your tests from what
   you wrote down. Record model names and versions, and the date.
5. **AI use is encouraged, and disclosed.** That's the point. Say in your
   README which tools you used for what. Text from some assistants may
   carry an invisible watermark anyway (Gemini's has since 2024; Anthropic
   and OpenAI announced theirs during 2026; Module 2 has the details), but
   the watermark is not the disclosure. Keep the lab's standing
   instructions (Module 7) in your repo, and have someone or something
   that didn't write a piece review it.
6. **Human in the loop:** any agent that edits files, runs commands or
   writes to databases must ask for confirmation (Track C especially).
7. **Honesty:** demo what actually works. Mocked parts must be labelled as
   such.
8. **Audit your repo before code freeze** and put the one-line summary in
   your README. If someone in the team uses Claude Code, let Themis
   (Module 9) do it; otherwise do it by hand with Themis's checklist (the
   *What it checks* list in Module 9's *Examples*), which takes about ten
   minutes for a hackathon repo. Track B teams who use Themis run it on a
   clone that contains no documents, because Themis runs on a cloud model.

> **In short**
> - Safe data, no secrets, a reproducible repo, disclosed AI use.
> - Human approval for agents with side effects; honest demos; a structure audit before freeze.

---

## 6. Judging, deliverables and support

There's nothing to win but feedback and a bit of glory. The judging is
mainly a way to give each team useful comments and to decide which ideas
the lab wants to keep.

| Criterion | Weight | What the jury looks for |
|-----------|--------|-------------------------|
| Scientific value | 25% | Biologically meaningful output; would this help a real analysis? |
| Technical quality | 20% | Works end-to-end, sensible architecture, tests |
| Correctness & validation | 20% | Outputs checked against ground truth/databases; hallucinations measured and controlled |
| Privacy & safety | 15% | Data handling, secrets, least privilege, human approval |
| Reproducibility | 10% | Fresh-clone run, pinned environment, documented models |
| Demo & documentation | 10% | Clear, honest, understandable to a wet-lab scientist |

<!-- speak: A table of judging criteria. Scientific value counts for a quarter. Technical quality and correctness with validation count for a fifth each. Privacy and safety fifteen percent. Reproducibility and the demo with documentation ten percent each. -->

Notice that correctness and validation weigh as much as technical quality.
A team that measures how often its tool is wrong scores better than a team
with a slicker tool that never checked. For Track E the same criteria
apply, read in its own terms: "technical quality" is the quality of the
recipes and of the test design, and "reproducibility" is whether a
colleague could repeat a test from the write-up.

### What to hand in at code freeze

- Repository link with README (how to run, data sources, models used,
  limitations).
- `plan.md` (the original plan plus what changed).
- A short evaluation section: the success criteria from the track
  description and your evaluation plan, and whether each was met, with
  evidence.
- The audit summary line (rule 8).
- Demo slides or a live demo script (7 minutes at most).

### Support

Nobody is expected to know everything. If you're stuck for more than
twenty minutes, ask.

- **Mentors** rotate between teams; book 10-minute slots on the board.
- **Help channel:** post blockers early; include the error message, scrubbed
  of paths and identifiers (Module 2).
- **Fallbacks:** if a cloud API fails, switch to another provider (the
  data are public) or to a local model if your team has one set up; if a
  local model is too weak, reduce scope rather than switching to real
  data.

<details class="think"><summary>Pause and think: your tool works, but you have no ground truth to compare against. What can you still show the jury?</summary>

Quite a lot. Run-to-run consistency (as in the Module 4 experiment). A
small hand-checked sample: ten outputs that you verified in Reactome or the
literature, with the error count. A baseline: what does a classical method
(enrichment analysis, a keyword search) give for the same input? And an
honest limitations paragraph. "We checked 10, 8 were right, here are the 2
that weren't" is a strong result. For why baselines matter so much, see the
single-cell story in [AI built for biology](../module_10_ai_built_for_biology/README.md).

</details>

> **In short**
> - Correctness and validation weigh as much as technical polish.
> - Hand in a reproducible repo, the plan, an evidence-based evaluation and the audit line.
> - Stuck for twenty minutes? Ask a mentor.

---

## 7. Summary and what's next

### Chapter summary

The hackathon is where the course stops being a set of separate skills and
becomes a way of working. The four build tracks follow the same biological
story of dendritic cells sensing a stimulus, remodelling their genes and
membranes, maturing and migrating, and the fifth turns the lab's everyday
AI use into a tested playbook. Between them they draw on every module:
privacy choices, structured prompts with a test set, shared standards,
read-only tool connections and agents with a human in the loop.
The format is simple on purpose. Day one gets something working end to end;
day two makes it good and finds out whether it's right. The rules keep data
safe and results honest, and the judging rewards validation as much as
polish. The most valuable output of the two days might not be a tool at all,
but a clear, evidence-based answer to the question "how well does this
actually work?"

**Key points**

- Public or synthetic data only (Track B: fully local, with PI approval).
- Draft your evaluation plan before the day; finalise it before you build.
- Tracks A–D state their own prerequisites; Track E needs none and counts the same.
- Day one end-to-end, day two quality and evaluation.
- Disclose AI use, keep humans in the loop, demo honestly.
- "It didn't work, and here's the evidence why" is a good result.

### After the hackathon

The hackathon isn't the end of the course; it's where the useful bits get
picked up and carried into our daily work.

- Winning and promising projects get a follow-up slot in a lab meeting.
- Useful skills, agents and prompt templates are contributed back to this
  repository via pull request.
- Retrospective notes go into `module_11_hackathon_and_projects/` as
  `retrospective_<YYYY-MM>.md` to improve the next edition.

Next in this module: the **Tracks** (pick one), the **Evaluation plan**
(draft it as a team before the day, finalise it on Day 1 before 10:00),
and the **kick-off slides** for the first morning.

---

**Previous:** [Module 10 – AI built for biology](../module_10_ai_built_for_biology/README.md)
