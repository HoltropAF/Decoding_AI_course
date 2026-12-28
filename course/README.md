# Course Resources

Everything that spans all modules: the route through the course, slides
for the orientation, shared templates, and background reading.

**The goal of the course:** colleagues know roughly how AI works, the
current debates and the limitations, how to use it in their daily work, and
how to prompt it well. It's about using AI, not building it, and about
understanding and questioning it more than about operating tools: a browser
and a chat assistant are all you need. Nothing has to be installed.

| File | What it is for |
|------|----------------|
| `dashboard.html` | **The course itself:** every chapter, slide deck, guide, Try it, self-check and resource in one page, with your own checklists and notes (stored in your browser only). Generated; do not edit by hand |
| `dashboard_template.html`, `build_dashboard.py` | Layout of the dashboard and the script that packs all course files into it |
| `orientation.md` | The Welcome page of the Orientation in the dashboard: what the course is for, how it works, the ground rule, getting ready |
| `slides_00_orientation.md` | 30-minute opening session: why, the route, the scientific stance, privacy ground rules |
| `about.md` | The About page: what the course is, how to use it, and where its limits are |
| `facilitator_guide.md` | How to run a 2-hour group session centred on discussion; per-module notes and pitfalls |
| `chapter_recipe.md` | How a chapter and its *Try it* section are built; follow it when editing or adding a module |
| `glossary.md`, `glossary_details.md` | Definitions of all terms used in the course, and the longer explanation, example and "see also" for each (the Dictionary) |
| `timeline.md` | The history stories from all modules in one line, each with a source |
| `which_tool.md`, `local_models_further.md` | Two of the five Extra reading pages (with the Prompt cookbook, *Limits & workarounds* and the Timeline): optional reference pages |
| `references.md` | All papers, policies and sources behind the course (the References page in the dashboard) |
| `templates/ai_use_log.md` | Record AI use in your own projects; includes a draft disclosure statement |
| `templates/ai_output_verification_checklist.md` | Check AI output before treating it as a result |

## The route

```
Orientation
   │
   ├─ Part 1 · Understand it    M1 Foundations ─► M2 Using AI safely ─► M3 Inside the model
   │
   ├─ Part 2 · Use it well      M4 Prompting & Context ─► M5 Making it reliable ─► M6 AI in papers, grants and review
   │
   ├─ Part 3 · Go further       M7 Skills & Standards ─► M8 MCP & Data ─► M9 Agents & Subagents
   │
   ├─ Part 4 · In biology       M10 AI built for biology
   │
   └─ Team event (optional)     M11 Hackathon
```

- **Parts 1 and 2** (Modules 1–6) are the core: after Module 6 a newcomer
  knows how AI works, what is safe, how to ask, how to check, and what
  journals and funders allow. Module 3 is the most technical of the six
  and can be skimmed. **Part 3** shows what is possible beyond a chat
  window, and **Part 4** is about the models built for biology itself.
  The parts are defined in `PARTS` in `build_dashboard.py`.
- **Modules 1–10** can be read alone (15 to 60 minutes a chapter) or
  talked through in group sessions of ~2 hours after reading the chapter
  at home. Group sessions are recommended: the critical questions work
  better in a discussion.
- **Module 11** is an optional closing team event (2–4 people per team).
  The course is complete without it.
- Suggested pace: one module every one to two weeks. Modules 1–10 are
  about six hours of reading, and Parts 1 and 2 about four; more if you try things and do the self-checks.
- **What you need:** a browser, the dashboard, and a chat assistant your
  work account allows (ChatGPT, Claude, Gemini or Microsoft Copilot). No
  installation and no programming. Running a model on your own laptop, a
  coding agent and the course scripts are optional extras, described in
  the "Going further" at the end of a *Try it* and on the Extra reading page
  [*Local models, one step further*](local_models_further.md).

## Each module reads like a chapter

Every module is written as a chapter of a small textbook, by a colleague
rather than a committee: an opening story, parts that each end with a
short **In short** recap, little **Pause and think** questions with hidden
answers, coffee notes and tips along the way, and a chapter summary at the
end. The recipe is in [`chapter_recipe.md`](chapter_recipe.md).

| Part, in this order | File | Time |
|------|------|------|
| Chapter (read this first) | `README.md` | 15–60 min reading |
| Extra reading (called *Examples* in Modules 7 and 9) | `docs/`, `templates/`, `skills/`, `agents/`, and the Extra reading pages in `course/` | optional |
| Try it: an invitation to play with one idea in a chat assistant or on paper, nothing to install; its second tab, *Measure it*, is the mini-experiment | the `## Try it: …` section at the end of the README, and `## Mini-experiment` in `self_check.md` | optional, 10–20 min |
| Self-check: a deck of flashcards (the knowledge check and the common misconceptions) and a few questions to talk over | `self_check.md` | optional, 10–15 min |
| Wrap-up: the "done when" list of what you understand now, and your notes | in the dashboard | a few minutes |
| Slides with speaker notes (optional recap, or for a group session) | `slides.md` | ~25 min |

Some *Try it* sections end with an optional "Going further" that uses a terminal,
a coding tool or a local model; the files for it are in the module's
`exercises/` and similar folders. It is not part of the main route.

Module 1 opens with the plain-language foundations (parts 1 and 2 of its
chapter) for anyone new to all of it; later modules add the basics they need
where they need them.

Nothing is graded and nothing is required beyond the reading. The
mini-experiments are optional, for people who like to measure things: they
show the habit of measuring an AI tool before trusting it.

## Opening the dashboard

Double-click `course/dashboard.html`; it opens in your browser. Everything
is inside: pick a module in the sidebar and follow its steps.

- **Read:** the chapter, then extra reading
- **Try (optional):** the Try it step, with a mini-experiment under
  *Measure it* for those who like numbers, and the self-check, a deck of
  flashcards
- **Extra:** the slides, as a recap
- **Reflect:** the Wrap-up step, where you tick off what you understand
  now (the "done when" items), read back your saved notes, and add new ones

Progress, notes and ratings are saved in your browser only; they are not
shared. Everything the dashboard needs is inside the file: it works
offline and makes no requests to other websites.

## Updating the dashboard (for maintainers)

The dashboard contains a copy of all course files. After changing any
slide deck, README, self-check or resource, rebuild it: on Windows,
double-click `course/update_dashboard.bat`, or run:

```bash
python course/build_dashboard.py
```

The script uses only the Python standard library. Objectives, "done when"
items, the experiment question and the first critical question are read
from each module's `self_check.md`. "Done when" items say what the reader
understands ("You can explain…", "You know…"), never which tasks were
completed. Keep the `<!-- checklist:mN-id -->`
marker with its item when moving or editing it. For a new or substantially
different item, add a unique ID prefixed by the module ID, for example
`m1-check-settings`, and never reuse a retired ID for another statement.
Ordinary Markdown checklist entries keep their ticks when reordered
within a document. Changing an ordinary item's wording makes it a new
item for progress tracking.

The version number lives in the `VERSION` file in the repository root.
The build puts it in the dashboard title, the menu, the footer and every
exported summary or problem report. To release a new version, follow the
steps in [CONTRIBUTING.md](../CONTRIBUTING.md#releasing).

The Dictionary is built from `glossary.md` (term, definition, module) and
`glossary_details.md` (an example and "see also" links per term). The build
warns when a "see also" name doesn't match a term.

## Viewing and exporting slides

The slides are Markdown files in [Marp](https://marp.app) format, so they
live in git next to the content they summarise.

- **Preview:** install the "Marp for VS Code" extension and open a
  `slides.md` file; click the preview button.
- **Export to PowerPoint or PDF:**

  ```bash
  npx @marp-team/marp-cli@4.5.1 --allow-local-files module_01_foundations/slides.md --pptx
  npx @marp-team/marp-cli@4.5.1 --allow-local-files module_01_foundations/slides.md --pdf
  ```

  By default the PowerPoint export renders slides as images (not editable
  text). Edit the Markdown and re-export instead of editing the `.pptx`.
- Speaker notes are the HTML comments (`<!-- ... -->`) under each slide and
  appear as presenter notes in the export.

See the [reproducibility guide](../docs/reproducibility.md) for the tested
browser, runtime and optional tool versions.

## Background notes

The [background notes](../docs/background/) folder holds the original course
planning notes and a summary of practitioner sources on context engineering.
They are optional reading; nothing in the modules depends on them.
