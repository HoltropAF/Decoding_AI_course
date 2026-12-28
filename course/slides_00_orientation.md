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

No programming and no installing: you read it, and anything you'd like to try works in a chat assistant or on paper.

<!--
This is the promise of the course. Modules 1 to 4 are the heart; Modules 5
to 7 show how to get more out of the tools, with technical parts people can
skim. Ask the room which of the five they care about most.
-->

---

## The route

| Part | # | Module | You leave with |
|------|---|--------|----------------|
| 1 · Understand | 1 | Foundations | A picture of how an LLM works, and why it makes things up |
|  | 2 | Using AI safely | A data-classification habit; a view on the debates |
| 2 · Use it well | 3 | Prompting & Context | A prompt you can explain, test and reuse |
|  | 4 | Making it reliable | The habit of testing an answer before you rely on it |
| 3 · Go further | 5 | Skills & Standards | Standing instructions for your own work |
|  | 6 | MCP & Data | Knowing what a connected tool can reach |
|  | 7 | Agents & Subagents | Being able to review what an agent may do, and did |
| Team event (optional) | 8 | Hackathon | A team project with an honest evaluation |

Modules 1–7: 30–70 min of reading each, on your own or followed by a
2-hour group session. Module 8: optional, teams of 2–4.

<!--
Emphasise that every module builds on the previous one. Modules can be done
alone, but the discussion questions work much better in a group. Suggest a
rhythm: one module every one to two weeks. Modules 1 to 7 are roughly five
to six hours of reading in total, Parts 1 and 2 roughly three to four;
more if you try things and do the self-checks. The longest chapters take
about 70 minutes to read; tell people in advance which ones those are. The
hackathon after Module 7 is an optional closing event, and the course is
complete without it.
-->

---

## How each module works

1. **Chapter**: read it like a textbook chapter, 30–70 min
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
