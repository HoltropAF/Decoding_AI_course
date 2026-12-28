<p align="center"><img src="images/header-developer.png" width="100%" alt="Developer guide: how it is built, and how to change it"></p>

This page is for anyone who edits a chapter, updates a fact, or wants to understand how the dashboard is put together. To take the course, start with [[Using the course]].

## How it fits together

![System map: the course files go through build_dashboard.py into one HTML file that opens offline in a browser](../img/system_map.svg)

The course is Markdown: a `README.md` chapter, a `self_check.md` and a `slides.md` in each module folder, plus the shared pages in `course/`. A Python script packs all of it, with the figures, a page template and a Markdown renderer, into one file, `course/dashboard.html`. That file is what participants open. It needs no server and contacts no other website; progress and notes stay in the reader's browser.

| Where | What |
|---|---|
| `module_01_foundations/` to `module_11_hackathon_and_projects/` | One folder per module: chapter, self-check, slides, and example files |
| `course/` | Orientation, Dictionary, references, extra reading, templates, and the dashboard's build script, template and tests |
| `course/local_models/` | The two optional scripts for a local model |
| `figures/` | The drawings, as SVG |
| `docs/` | Images for the README, and this wiki's source and scripts |

## Make a change

You need Python 3.10 or newer and Git. The build uses only Python's standard library.

1. Work on the `development` branch. `main` holds released versions only.
2. Edit the Markdown. Chapters follow [`course/chapter_recipe.md`](https://github.com/HoltropAF/Decoding_AI_course/blob/main/course/chapter_recipe.md): running prose, an *In short* box per part, a no-install `## Try it: …` section at the end, written as an invitation.
3. Rebuild and check:

```bash
python course/build_dashboard.py
python course/build_dashboard.py --check
python -m pip install -r requirements-dev.txt
python -m unittest discover -s course/tests
```

4. Open `course/dashboard.html` and look at the page you changed.
5. Commit the source and the rebuilt dashboard together.

The same checks run on GitHub for every push to `development` and `main`.

## Things that are easy to break

**The parts of a chapter.** The build reads each chapter's `## 1. …` headings as its parts and takes the last `## Try it: …` section out to show it in the Try it step. Keep that shape.

**The self-check.** On screen it is a deck of flashcards (the knowledge check and the misconceptions) and the critical questions, put together by the build; the mini-experiment is shown in the Try it step. The file keeps its named sections. `## Learning objectives`, `## Done when`, `## Mini-experiment` and `## Critical questions` are read by name. **Done when** items say what the reader understands ("You can explain…", "You know…"), never which tasks were completed, and the mini-experiment is presented as optional. Every **Done when** item ends with a hidden marker such as `<!-- checklist:m3-1 -->`; readers' ticks are stored under it, so reword an item freely but never reuse a marker for something else.

**Module ids are not module numbers.** In `course/build_dashboard.py` each module has an `id` and a `num`. The number is what readers see; the id is what their progress is saved under. When two long chapters were split and three reading pages became modules in version 2, the new modules got the ids `m1b`, `m1c`, `m2b`, `m2c` and `m5b` and the others kept theirs, so that nobody's notes moved to another chapter.

**The Dictionary.** `course/glossary.md` holds the terms as table rows, and `course/glossary_details.md` the longer explanation, example, figure and "see also" for each. The build warns when a "see also" name matches no term.

**Dated facts.** Passages about tools, prices and rules carry a "checked on" date. When you re-check one, update the date there and in the table on the About page.

## Releasing

Versions follow `MAJOR.MINOR.PATCH`: a restructure is a major version, a new chapter or feature a minor one, a correction a patch. The number lives in the `VERSION` file. The steps, from changelog to tag, are in [CONTRIBUTING.md](https://github.com/HoltropAF/Decoding_AI_course/blob/main/CONTRIBUTING.md), along with the commit convention.

## The headers

The cell in the logo has a face, and a robot for a friend. The six headers are in `docs/img/headers`. They are SVG files that move by themselves, with their fonts inside, and they stand still for people who have motion turned off.

| Header | What it shows | In the course | On GitHub |
|---|---|---|---|
| `lights-on.svg` | A torch finds the name in scrambled letters | Module 3, part 1 | The README, and [[What's inside]] |
| `whisperer.svg` | The cell whispers through two tin cans | The start page, and Module 4, part 1 | [[Home]] and [[What's inside]] |
| `next-word.svg` | A slot machine guesses the next word | Module 1, *Try it* | [[Using the course]] |
| `says-who.svg` | A stamp on an invented source | Module 5, *Try it* | [[What's inside]] |
| `spot-the-robot.svg` | Four cells and a robot under a microscope | Module 10, part 2 | [[What's inside]] |
| `the-whole-lab.svg` | Four cells with jobs, and the robot | Module 11, part 2, and the finish page | [[What's inside]] |

The versions with their own words are in `figures/scenes`. In a chapter they work like any other picture, but the dashboard keeps their colours and gives them no figure number.

## This wiki

The pages are written in `docs/wiki/`, so they change together with the course, and the wiki on GitHub is a copy. When they change on `main`, `.github/workflows/wiki.yml` copies them over with `docs/wiki_tools/publish.py`. Don't edit the wiki itself: the next copy overwrites it. Every picture is linked by the commit that last changed it, so that nobody keeps seeing an old one.

`docs/wiki_tools/pictures.mjs` takes all the screenshots, at one size. Its first lines say how to run it.

---

Back to [[Home]].
