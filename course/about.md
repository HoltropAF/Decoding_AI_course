# About this course

Everything about the course itself is on this one page: what it is and who
made it, how to find your way through it, and where its limits are. Read
part 2 before you start; the rest can wait until you're curious.

## 1. What is this course?

### What it's for

**Decoding AI**, *the AI whisperer's guide to intelligence*, is a
free, self-paced course about using AI tools well in a lab that works on
lipidomics, metabolomics, RNA-seq and systems immunology. The goal is not
to build AI, but to use it well. It starts at zero (what is AI, what is a
token?) and works through prompting and making the tools work for you. It
is a course you read, to understand AI and to question it, with things to
try along the way if you like, and an optional hackathon at the end for
teams who want to combine it all in a research project. It is meant to be
shared, as colleagues and friends: no exams, no grades, no stupid
questions.

By the end, you should be able to:

1. **Explain how AI works**, roughly: what a language model does when you
   press Enter, and why that makes it good at some things and bad at others
   (Module 1, parts 1 and 2).
2. **Join the current conversations**: privacy, watermarks and the EU rules,
   bias, copyright, energy use, authorship and what journals and funders
   expect (Modules 2 and 6).
3. **Know the limitations**: when AI invents things, agrees with you too
   easily, explains itself with a story that isn't what it did, or is
   simply out of date, and how to check (Modules 1, 3 and 5).
4. **Use it in your daily work**: which tool for which job, and what data
   may go where (Module 2), plus how to make tools follow your rules, look
   things up and do small jobs for you (Modules 7 to 9).
5. **Prompt well**: get what you want out of AI, reliably (Modules 4 and 5).
6. **Read a claim about AI in biology**: what protein and single-cell
   language models are, and which questions to ask of the next "foundation
   model" paper (Module 10).

You don't need to be able to program, and you don't need to install
anything: a browser and a chat assistant are enough. The course is about
understanding these tools and questioning what they tell you, more than
about operating them. You read it, and where you feel like trying
something, each module ends with a *Try it* you can play with in a normal
chat app or on paper. Where a module goes technical, it says so.

### Why I made it

AI tools showed up in our lab the way they show up everywhere: one person
at a time, each with their own tricks, and with very different ideas about
what is safe to paste into a chat window. Some of us got real value out of
them; others tried once, got a confidently wrong answer, and gave up.

Working with lipidomics and metabolomics data every day, I see both sides:
these tools can save hours on code, pipelines and documentation, and they
can just as easily invent a pathway, a lipid ID or a reference. I wanted us
to learn this together and properly: understand what these models actually
do, know where our unpublished data may and may not go, share the prompts
and setups that work, and keep the same healthy scepticism we apply to any
new method in the lab. This course is my attempt to make that easy and,
hopefully, a bit fun.

### Who made it

**Anne Floor Holtrop**, bioinformatician at Amsterdam UMC, working in the
Epidemiology & Data Science department
([EDS](https://www.vumc.nl/research/overzicht/epidemiologie-en-data-science-eds.htm))
and the Core Facility Metabolomics
([CFM](https://www.amc.nl/web/core-facility-metabolomics.htm)).
I specialise in analysing lipidomics and metabolomics datasets with
bioinformatic pipelines, and I'm developing a diagnostic pipeline for
screening lysosomal storage diseases. I mostly work in R and Python.

- GitHub: [github.com/HoltropAF](https://github.com/HoltropAF)
- LinkedIn: [linkedin.com/in/afholtrop](https://www.linkedin.com/in/afholtrop/)
- Google Scholar: [publications](https://scholar.google.com/citations?user=GmIyf_wAAAAJ)

Questions, ideas or corrections: reach out via GitHub or in our lab group.

### How it was made

This course was written largely with generative AI: mostly with Claude,
with help from ChatGPT, Gemini and Ollama (local models), and reviewed by
the course organisers. Facts and references were checked against sources,
but the text has not yet been checked by a domain expert; a
bioinformatician and an immunologist reading their parts would catch things
a model doesn't. Like any AI-assisted work, it can still contain mistakes.
Check what matters to you, and tell us when something looks off. Consider
it the first thing to question: we are practising what we preach about disclosing AI
use (see the AI log in part 2).

> **In short**
> - A free, self-paced course to read about using AI well in our lab, best talked over together; no programming and no installation needed.
> - Made largely with AI and checked against sources, so check what matters and report what looks off.

---

## 2. How do I use it?

### The route

Start with the Orientation, then do Modules 1 to 10 in order. They come in
four parts. Part 1, *Understand it* (Modules 1 to 3), is the theory,
including how a model is built, and Part 2, *Use it well* (Modules 4 to
6), is about your own work: together they are the heart of the course.
Part 3, *Go further* (Modules 7 to 9), shows what is possible beyond a
chat window, with technical parts you can skim. Part 4, *In biology*
(Module 10), is about the models built for biology itself. Brand new to
AI? Module 1 opens with the foundations, all the words in plain language,
and Parts 1 and 2 are a complete course; Module 3 is the most technical
of them and can be skimmed. Read the
modules alone or talk them through in group sessions of about two hours
(more fun, and you can compare what you noticed); one module every week or
two is a comfortable pace. A chapter takes 15 to 60 minutes to read,
depending on the module. Modules 1 to 10 are about six hours of
reading together, and Parts 1 and 2 about four; more if you try
things and do the self-checks.
Module 11, the hackathon, is an optional closing event: teams of two to
four combine everything in one research project. The course is complete
without it.

### Inside a module

Every module takes you through the same steps, in this order:

| Step | What it is |
|------|-----------|
| **Chapter** | The story of the topic. Read this first. |
| **Extra reading** | Optional pages that go deeper, plus templates and reference files, in the modules that have them. In Modules 7 and 9 this step is called *Examples*: ready-made skills and agents to read. |
| **Try it** | An invitation: something to play with for ten to twenty minutes in a chat assistant or on paper, always on public or made-up data. Nothing to install, and the chapter is complete without it. A second tab, *Measure it*, has a small experiment for those who like numbers. |
| **Self-check** | A deck of flashcards to go through, and a few questions to talk over with a colleague. |
| **Wrap-up** | Tick off what you understand now, read back your saved notes, add new ones. |

<!-- speak: A table of the steps in every module. The chapter tells the story; read it first. Extra reading has optional pages that go deeper, and templates and reference files. Try it is an invitation: something to play with for ten to twenty minutes in a chat assistant or on paper, on public or made-up data, with nothing to install, and the chapter is complete without it. A second tab there, Measure it, has a small experiment for those who like numbers. The self-check is a deck of flashcards to go through, with a few questions to talk over. And the wrap-up is where you tick off what you understand now and read back and add to your notes. -->

Some Try it sections end with a short "Going further" for those who'd like to
try the same thing with a terminal, a coding tool or a model on their own
laptop. It is there for the curious, and you can skip it without missing
anything.

The *Next* button at the bottom of each step takes you through them in
order, and each chapter's *Looking ahead* links to optional slides with the
same ideas as a quick recap. Each chapter reads like a chapter of a
friendly textbook: an opening story, parts that each end with a short
recap, little questions to think about, and a summary at the end. You'll
meet a few kinds of boxes. Try this one:

<details class="think"><summary>Pause and think: if a model writes a reference with a perfect-looking DOI, is the paper real?</summary>

Not necessarily. Models generate what a reference *looks like*, so always
click the DOI. That's what these boxes are for: think first, then open the
answer.

</details>

> **Coffee note:** little asides like this one are scattered through the
> chapters: an anecdote, a bit of honesty, a reminder that it's fine not to
> know everything.

Stuck on a word? Hover over (or tap) any word with a dotted underline for
a quick definition, or open the Dictionary. Prefer listening? Press
**Read aloud** on any page; the space bar pauses it.

### Two habits worth starting now

The first is a short AI log. When you use AI in a real project, write one
line: the date, the tool and version, what you used it for, and what you
checked. It takes ten seconds and makes the disclosure in your paper easy;
a template is in `course/templates/ai_use_log.md`.

The second is to check before you trust. Before AI output goes into an
analysis, a figure or a manuscript, ask yourself five things:

1. Did I check every fact and reference against a source I opened myself?
2. Did every number come from code I can run, not from the model's text?
3. Do I understand the code, and do the tests pass?
4. Did I record the model, version and prompt?
5. Was I allowed to send this data to this tool?

If the answer to any of the first three is no, it's a draft, not a result.
The full checklist is in `course/templates/ai_output_verification_checklist.md`.

### Running a group session

Anyone who has read a module can run a session about it. A session is a
conversation about the chapter, and two hours work well like this: a short
check-in (10 min), the slides as a shared recap (25 min, everyone has read
the chapter beforehand), a worked example on screen that includes at least
one failure (15 min), trying it together in pairs (25 min), putting what
the pairs saw side by side (10 min), and then the critical questions
together (30 min), which is what the session is really for. The last five
minutes are for wrapping up. Nobody has to install anything or to have
tried anything beforehand.
More tips per module are in `course/facilitator_guide.md`.

### Your progress, feedback and problems

Your ticks and notes are saved in this
browser, on this device only. They are never uploaded, shared or graded. A
different browser, computer or phone starts empty, and clearing your
browser data erases them, so use **Copy summary** on the dashboard now and
then if you want to keep them. Keep unpublished results and patient
information out of your notes.

Found a mistake, a typo or something that doesn't work? Use **Report a
problem** at the bottom of the menu (it records the course version, shown
next to the title, so we know which edition you read); your reports are collected in this
browser, and when you have a few, you export them and send them to the
course organiser. Wrote a prompt, skill or subagent that works well? Share
it in the group or as a pull request on the course repository: that is how
the course gets better. Missing a word in the Dictionary? Ask, and we'll
add it. All course material lives in one Git repository, and this
dashboard is generated from it; it is meant for training within our lab
and among friends.

> **In short**
> - Orientation, then Modules 1 to 10 in order; each module goes chapter, extra reading, Try it, self-check, wrap-up. The hackathon is an optional closing event.
> - Start two habits now: a one-line AI log, and five questions before you trust an output.
> - Your progress stays in this browser; report problems from the menu.

---

## 3. What are its limits?

A course that teaches you to look critically at AI output should be honest
about its own limits. Here they are.

### What may be out of date

AI changes monthly. Model names, prices, software commands and especially
the watermarking and EU-rules part describe the autumn of 2026 (each
carries its own date); the boxes marked
*AI-researched* are the most time-sensitive. The course also leans towards
one vendor: the technical parts of Modules 7 to 9 are built around Claude
Code. The ideas transfer to other tools, but try those too.

The parts below change fastest. Each has a "last checked" date; whoever
looks after the course rechecks them on the schedule shown, updates the
text and the date, and notes the change on the
[References](references.md) page.

| What | Where | Last checked | Recheck |
|------|-------|--------------|---------|
| The tools: what each is good at, account types, privacy terms | Extra reading, *Which tool for which job?* | 8 October 2026 (three notes re-checked 27 December 2026) | Every 6 months |
| Account types, retention and zero data retention | Module 2, *Where does my data go?* | 8 October 2026 | Every 6 months |
| Watermarks, provenance labels and the EU AI Act | Module 2, *Can you tell what AI made?* | 27 December 2026 | Every 6 months, and after new EU guidance |
| The dates of the EU AI Act (including the 2026 "AI Omnibus" amendment) | Module 2, Timeline, Dictionary, References | 27 December 2026 | After any new EU amendment or guidance |
| Model names, sizes and Ollama commands | Extra reading, *Local models, one step further* | 27 December 2026 | Every 6 months |
| Claude Code features, settings and commands | Modules 7–9 | 27 December 2026 | Every 6 months |
| MCP setup and the list of adopters | Module 8 | 27 December 2026 | Yearly |
| Journal and funder rules on AI | Module 6, *AI in papers, grants and review* | 27 December 2026 | Every 6 months (five of them changed in 2026) |
| History facts (dates, names) | All modules | 10 October 2026 | Only when a source changes |
| Links on the References page | References | 8 October 2026 (the papers again on 27 December 2026) | Yearly (check for dead links) |

<!-- speak: A table of the parts that change fastest, with the date they were last checked and how often to recheck them. The tools and their account types and privacy terms, the watermark and EU rules, model names and commands, and Claude Code features are rechecked every six months. The dates of the EU AI Act after any new amendment. MCP setup and the reference links once a year. History facts only when a source changes. -->

Who looks after it is still to be named (see *Still to be arranged*,
below). Until then, use **Report a problem** to flag anything outdated.

### What the course can't promise

The data rules are advice, not policy: the four data classes are sensible
defaults, not official Amsterdam UMC rules, so check with your data steward
or data protection officer, and use the tools and accounts the institution
has approved. The optional mini-experiments use 5 to 10 runs so they fit in a
session; they show the *kind* of error a tool makes, not a precise error
rate. Automatic checks have limits too: scripts can catch invented genes,
but not whether a gene truly belongs to a pathway, and that stays a human
job. And the read-aloud voices: the built-in ones run on your computer, but
the "online" voices in Microsoft Edge send the text to Microsoft, which is
fine for this course, not for your own unpublished documents.

### Still to be arranged

- Which chat assistants a work account may use is for IT to say; ask
  before the first session.
- The course itself needs no software. The optional "Going further" parts
  do: those in Modules 7 to 9 use Claude Code, which needs a paid account
  (who provides it is still open), and installing anything on a work laptop
  may need IT approval.
- Hackathon dates, mentors and schedule are placeholders.
- Someone to look after the course and recheck the time-sensitive parts
  (see *What may be out of date*).

Seen something else? Use **Report a problem** in the menu.

> **In short**
> - Time-sensitive parts carry a "last checked" date and a recheck schedule.
> - The data rules are advice, the experiments are small, and automatic checks don't replace you.
