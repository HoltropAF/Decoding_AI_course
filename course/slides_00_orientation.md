---
marp: true
theme: default
paginate: true
size: 16:9
header: 'Decoding AI'
footer: 'Orientation'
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

# Decoding AI
## From LLM mechanics to read-only agents, with an optional hackathon

Orientation session

<!--
Welcome. This session takes about 30 minutes. Goal: everyone knows the route
through the course, that it is a course you read, and the privacy ground
rules, before touching any tool.
-->

---

## Why this course exists

- AI tools are already used in the lab, mostly ad hoc and individually
- Results vary: impressive one day, confidently wrong the next
- Unpublished data ends up in chat windows without anyone deciding that
- Good prompts and workflows live in one person's chat history

**Aim:** use these tools as a *method*: understood, measured, documented
and shared.

<!--
Ask the room: who has used ChatGPT, Claude or Copilot for work in the past
month? Who has pasted real data? Keep it non-judgmental. The point is that
we have no shared practice yet.
-->

---

## What you'll be able to do

This course is about **using** AI well, not building it. By the end you can:

1. **Explain** roughly how AI works, and why it fails the way it does
2. **Join the debates**: privacy, bias, copyright, energy, authorship
3. **Spot the limits**: invented facts, flattery, outdated knowledge
4. **Use it** in your daily work: which tool, which data, which task
5. **Prompt** so you get reliable, checkable answers
6. **Read** a claim about AI in biology, and know what to ask of it

No programming and no installing: you read it, and anything you'd like to try works in a chat assistant or on paper.

<!--
This is the promise of the course. Modules 1 to 6 are the heart; Modules 7
to 9 show how to get more out of the tools, with technical parts people can
skim, and Module 10 is about the models built for biology itself. Ask the
room which of the six they care about most.
-->

---

## The route: Parts 1 and 2, the core

| Part | # | Module | You leave with |
|------|---|--------|----------------|
| 1 · Understand it | 1 | Foundations | A picture of how an LLM works, and why it makes things up |
|  | 2 | Using AI safely | A data-classification habit; a view on the debates |
|  | 3 | Inside the model | Knowing that a model's explanation isn't a readout |
| 2 · Use it well | 4 | Prompting & Context | A prompt you can explain, test and reuse |
|  | 5 | Making it reliable | The habit of testing an answer before you rely on it |
|  | 6 | AI in papers, grants and review | What journals and funders allow, and an AI use log |

New to AI? These six modules are a complete course: about four hours of
reading. Module 3 is the most technical; it's fine to skim.

<!--
Four parts, eleven modules; this slide shows the first two parts and the
next one the rest. Part 1 is the theory, including how a model is built;
Part 2 is about your own work. Emphasise that every module builds on the
previous one. Modules can be done alone, but the discussion questions work
much better in a group. Suggest a rhythm: one module every one to two
weeks. Say that Module 3 describes research and can be skimmed, and that
its part 4 is the one with practical consequences.
-->

---

## The route: Parts 3 and 4, and the team event

| Part | # | Module | You leave with |
|------|---|--------|----------------|
| 3 · Go further | 7 | Skills & Standards | Standing instructions for your own work |
|  | 8 | MCP & Data | Knowing what a connected tool can reach |
|  | 9 | Agents & Subagents | Being able to review what an agent may do, and did |
| 4 · In biology | 10 | AI built for biology | Five questions for the next "foundation model" paper |
| Team event (optional) | 11 | Hackathon | A team project with an honest evaluation |

Modules 1–10: 15–60 min of reading each, on your own or followed by a
2-hour group session. Module 11: optional, teams of 2–4.

<!--
Part 3 shows what is possible beyond a chat window; people can read it just
to know what exists. Part 4 is about the models built for biology itself:
proteins, single cells, spectra and antigens. Modules 1 to 10 are about six
hours of reading in total, Parts 1 and 2 about four; more if you try things
and do the self-checks. The longest chapters, Modules 1 and 2, take about
an hour to read and the shortest, Module 6, about a quarter of an hour;
tell people in advance which ones are long. The hackathon after Module 10
is an optional closing event, and the course is complete without it.
-->

---

## How each module works

1. **Chapter**: read it like a textbook chapter, 15–60 min
2. **Extra reading** (or **Examples**): optional, in the modules that have them
3. **Try it**: optional, 10–20 min to play with in a chat assistant or on paper
4. **Self-check**: questions, critical questions, an optional mini-experiment
5. **Wrap-up**: what you understand now, and your notes, in the dashboard

Slides like these are an optional recap, linked at the end of each chapter.
Nothing is graded. The self-checks are for *you*.

<!--
Open course/dashboard.html in a browser and click through one module.
Point out the little "Pause and think" questions in each chapter, and that
progress is stored only in their own browser. Say it out loud: the course
is about understanding these tools and questioning what they tell you.
Reading is the course; Try it is an invitation, and the chapter is complete
without it. Nothing has to be installed; where a Try it can be taken further
with a terminal or a coding tool, an optional "Going further" at its end
says how.
-->

---

## The scientific stance

We treat an LLM like a new instrument:

- What does it measure (generate), and how?
- What are its **error modes** and **error rates**?
- What is the **ground truth** and the **baseline**?
- Is it **reproducible**: same input, same output, next month?
- Is it **documented** well enough for a methods section?

Every module offers a small, optional experiment that measures one of these.

<!--
This is the core message of the course. Compare with introducing a new mass
spectrometer: nobody would publish data from it without calibration,
QC samples and documented settings. Same here.
-->

---

## Privacy ground rules (from day one)

> Cloud model = your data leaves the machine. Settings only decide what
> happens after.

| Data class | Example | Cloud LLM? |
|------------|---------|-----------|
| Public | GEO dataset, published paper | Yes |
| Internal | Protocols, code without data, grant drafts | Approved account, no training use |
| Confidential | Unpublished DEGs, lipid matrices, manuscript drafts | Only approved contracts, else **local** |
| Restricted | Patient/donor data, DUA data | **Never** |

Everything the course invites you to try uses **public or synthetic data**.

<!--
Non-negotiable. Ask everyone to check their AI account privacy settings
this week (Module 2's *Where does my data go?* has the checklist).
-->

---

## What you need

- A browser, and the course dashboard (`course/dashboard.html`)
- A chat assistant: ChatGPT, Claude, Gemini or Microsoft Copilot,
  whichever your work account allows
- Pen and paper, if you'd like to try things without an assistant

That's all. **Nothing to install, no programming.**

Curious to go further (a model on your own laptop, a coding agent)? Each
Try it ends with an optional "Going further", and the Extra reading page
*Local models, one step further* has the how-to.

<!--
Ask people to check with IT which chat assistant their work account may
use, and to bring a laptop or tablet. If someone asks about Ollama, Python
or Claude Code: all optional, none of it is needed to follow the course.
-->

---

## Course-wide resources

- `course/dashboard.html` – route, chapters, checklists and notes
- `course/glossary.md` – terms used throughout
- **References** – all papers and sources behind the course, searchable
- `course/templates/ai_use_log.md` – record AI use in your projects
- `course/templates/ai_output_verification_checklist.md` – check AI output
  before you trust it

<!--
The two templates are useful immediately, before finishing the course.
Encourage people to start an AI use log in their current project today.
-->

---

## House rules (the friendly kind)

- **There are no stupid questions.** Half of us are learning this as we go
- **Break things.** Use copies and fake data, then go wild
- **Reading is the course.** Trying things and the experiments are
  optional: play with them if you like
- **Bring a real problem** from your own work to each session
- **Share what failed** as well as what worked; negative results count here too
- **Snacks are encouraged**

<!--
Set the tone: this is learning together among colleagues and friends, not a
course with an exam. Nobody is graded. The point is that everyone ends up
comfortable and careful with these tools.
-->

---

## New to all of this? Start with the basics

Modules 1 and 2 open with **the foundations, in plain language**:

- What AI, machine learning, generative AI and LLMs are (and aren't)
- How an LLM is made, and why it sometimes makes things up
- Cloud vs local, and which data may go where
- Seven myths, quickly busted

No background needed. If you can explain a western blot to your family, you're fine.

<!--
Reassure the people who feel they are behind. The basics page is the first
step of Module 1 in the dashboard.
-->

---

<!-- _class: lead -->

# Next: Module 1
## Foundations

Before the session: read the Module 1 chapter, and check the privacy
settings of the AI accounts you already use

<!--
Close with logistics: date of Module 1, how far to read before it, where
to ask questions.
-->
