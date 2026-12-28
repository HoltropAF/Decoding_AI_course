---
marp: true
theme: default
paginate: true
size: 16:9
header: 'Decoding AI · Module 2'
footer: 'Using AI safely'
style: |
  section { font-family: 'Segoe UI', 'Helvetica Neue', Arial, sans-serif; font-size: 26px; color: #1d2b36; background: #fbfcfc; }
  h1, h2 { color: #0f4c5c; }
  section.lead { background: #0f4c5c; color: #f4f8f8; }
  section.lead h1, section.lead h2 { color: #ffffff; }
  section.lead header, section.lead footer { color: #b9d3d6; }
  table { font-size: 20px; }
  code { font-size: 0.85em; }
  blockquote { border-left: 6px solid #e07a2f; color: #3a4a55; }
  .small { font-size: 19px; }
---

<!-- _class: lead -->
<!-- _paginate: false -->

# Module 2
## Using AI safely

Where our data goes, what may go where, and what AI leaves behind

<!--
Session plan (about 90 min): 5 min recap of Module 1, 35 min slides,
20 min to try it together (classify ten items in pairs; a look at one
account's settings for those who want), 30 min discussion of where people
disagreed.
-->

---

## Learning objectives

1. Compare cloud and local models for a concrete lab task
2. Classify a dataset and choose an allowed tool
3. Share the structure of your data instead of the data, and explain why
   removing identifiers does not lower the class
4. Explain what an AI watermark can and cannot show, and why disclosure
   stays your job

<!--
Ask participants to rate themselves 1-5 on each objective in the dashboard
now. They rate again at the end.
-->

---

## Four ways you'll meet AI

| | What it is | Example |
|---|---|---|
| **Chatbot** | An app you type into | claude.ai, ChatGPT, Gemini |
| **API** | Code talking to a model | Your Python script (Module 4) |
| **Agent** | A model that can also *do* things: read files, run code | Claude Code (Modules 7–9) |
| **Local** | A model running on your own laptop | Llama via Ollama (optional) |

Cloud = the company's computer. Local = yours.

<!--
The cloud vs local split is the most important practical idea of the
course. Everything about privacy follows from it.
-->

---

## Where your data goes

![Cloud vs local h:330](../figures/cloud_vs_local.svg)

Only the right-hand side keeps unpublished data on your machine.

---

## What happens to a cloud prompt

1. **Transmission** to the provider (always)
2. **Processing** on their servers (always)
3. Retention / logging (settings, contract)
4. Training use (settings, contract)
5. Possible human review (abuse monitoring)

Zero Data Retention (ZDR) removes 3–4 for covered features. It does **not** remove 1–2.

<!--
Details and the account-type table are in part 1 of the chapter.
Stress that coding agents read files on their own initiative; those files are
transmitted too.
-->

---

## Cloud vs local

| | Cloud flagship | Local model |
|---|---|---|
| Data leaves machine | **Yes** | No |
| Complex multi-step reasoning | Strongest | Weaker |
| Extraction / reformatting | Excellent | Often close |
| Reproducibility | Provider may update | You pin the weights |
| Cost | Per token | Hardware |

Hybrid: cloud model writes code on **synthetic** data → you run it locally on real data.

<!--
Hardware rule of thumb: 7-8B model ~6-8 GB RAM/VRAM; 14B ~10-12 GB; 32B+
needs a workstation GPU or 32 GB+ Apple Silicon. Nobody has to install
anything; the how-to is on the Extra reading page "Local models, one step
further". Mention that Ollama now also offers cloud-hosted models, so
"Ollama" alone no longer means local.
-->

---

## Classify before you paste

| Class | Example | Cloud LLM |
|-------|---------|-----------|
| Public | GEO data, published papers | ✅ |
| Internal | Code, protocols | ✅ with training opt-out |
| Confidential | Unpublished DEGs, lipid matrices, drafts | Approved contract only, else local |
| Restricted | Patient/donor data, DUA data | ❌ never |

When in doubt: one class higher. Removing the IDs does **not** lower the class.

<!--
Quick exercise: give three examples from participants' own work and classify
them together.
-->

---

## Five habits

1. Classify before you paste
2. Send **structure**, not values (columns, types, 5 synthetic rows)
3. Strip identifiers and paths from logs and tracebacks
4. Check your account privacy settings (and note the date)
5. Never put secrets in prompts; rotate anything that leaked

<!--
Show the pseudonymise/scrub_paths helpers from the chapter (*Sharing the
minimum*), and stress that pseudonymised patient data stays restricted.
-->

---

## Which tool? First the data, then the task

![Decision tree for choosing an AI tool h:400](../figures/which_ai_decision_tree.svg)

<!--
Walk through it top-down. The order is the point: the data question always
comes first. Restricted data never goes to a cloud tool; confidential data
only to a local model or an institution-approved tool (check which ones we
actually have). Only then does the task decide the tool.
-->

---

## Can you tell what AI made?

| | What it is | Survives copy-paste? |
|---|---|---|
| **Watermark** | Hidden pattern in the word choices, added by the AI company | Yes, weakens with editing |
| **Content Credentials** | Signed label in a file's metadata (images, files) | No, a screenshot removes it |
| **"AI checker"** | Software guessing from writing style | Unreliable and biased |

EU AI Act, Art. 50 (from 2 Aug 2026): Gemini since 2024 · Claude from Aug 2026 (worldwide) · ChatGPT announced Oct 2026 (EU; opt-in elsewhere).

<!--
Key point: the watermark is invisible; only the company holding the secret
key can check it. Local models add none. Systems already on the market
had until 2 Dec 2026 to add the marking. Sources and details: Module 2
chapter, part 2. Liang et al. 2023 for detector bias against
non-native writers.
-->

---

## What it means for us

- A watermark shows **likely AI involvement**, not authorship or correctness
- **Disclosure stays our job**: journals expect it, watermark or not
- **Never** judge a colleague or student with an AI checker
- Figures: look for Content Credentials; absence proves nothing

<!--
Discussion starter: should anyone be able to check watermarks, or only
the companies and selected organisations? (Critical question 5.)
-->

---

## Practice: classify before you paste

On paper, in pairs, about 20 minutes:

- Ten items from lab life (a draft methods section, a traceback with a
  sample ID, donor RNA-seq with the codes replaced, …)
- For each: which class, and what would you do?
- Then open one AI account you use and go through the settings checklist;
  note the date

The interesting part is where you and your neighbour disagree.

<!--
No installation. Item 7 (pseudonymised donor data) and item 10 (aggregated
unpublished result) usually start the best discussions.
-->

---

## Mini-experiment: structure or data?

- Make a small made-up lipid table (nothing real)
- Chat A: the task + a *description* of the table
- Chat B: the same task + the table pasted in
- Compare the code: does it run, are missing values handled, what did the
  model assume?

Write your hypothesis **before** you run it. Details: `self_check.md`.

<!--
One run per condition is an anecdote; that is part of the lesson.
-->

---

## Critical questions

- Is "anonymised" patient lipidomics really anonymous?
- Can someone reproduce your AI-assisted analysis after the model is updated?
- Who decides the trade-off between privacy and capability?
- Who should be allowed to check a watermark?

<!--
Pick two for group discussion (10 min). The others are in self_check.md.
-->

---

<!-- _class: lead -->

# Done when

You can explain the four data classes · where your text goes and which settings matter · why removing IDs doesn't lower the class · what a watermark can and cannot show

**Next:** Module 4 – Prompting & Context

<!--
Ask for the confidence re-rating in the dashboard. The Try it section and
the mini-experiment are there for whoever is curious; next time, ask what
people noticed, not who did what.
-->
