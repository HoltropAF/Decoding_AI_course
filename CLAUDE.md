# Decoding AI course

A course that teaches colleagues in a lipidomics and immunology lab to *use*
AI well: how it roughly works, its limits and debates, daily use and good
prompting. Eleven modules in four parts (ten chapters and an optional team hackathon) plus an orientation, built into one HTML dashboard.

## Rules

- Work only on the `development` branch. `main` changes only through a pull
  request at release time. Don't push unless asked.
- Commits follow Conventional Commits; releases follow the steps in
  `CONTRIBUTING.md`.
- Course text follows `course/chapter_recipe.md`: running prose like a
  textbook chapter by a colleague, no paragraphs opening with a bold label,
  few bullet lists, one "In short" box per main part. The course is
  informational: every chapter ends with a `## Try it: …` section, an
  invitation that needs nothing installed (a chat assistant or paper), with
  at most one optional "Going further" paragraph. "Done when" items are
  about what the reader understands, never about tasks completed.
- Every change raises the version: `python course/bump_version.py patch
  "<what changed>"` for a fix or a change, `minor` for a new feature,
  `major` for a restructure. It updates `VERSION`, the README title and
  `CHANGELOG.md` and rebuilds the dashboard; commit those with the change.
- Run `python -m unittest discover -s course/tests` before committing.
- A module's `id` in `course/build_dashboard.py` is a storage key, not its
  number; never change an existing id (see `DECISIONS.md`).
- The wiki is written in `docs/wiki/`.
- New use-case tips go in an `> **In practice: <title>.**` box: the
  situation, what to do, what to check.
- After changing course content, rebuild with
  `python course/build_dashboard.py` and commit the rebuilt
  `course/dashboard.html` with it.
- When you add a skill or agent to the course text, also add it to that
  module's Examples (`skills/` or `agents/` plus a page in `docs/`, and
  register it in `course/build_dashboard.py`).
- No real data, secrets or internal hostnames anywhere.

## Status files

Read these first; update them at the end of a session with `/wrap-up`.
`DECISIONS.md` explains why things are the way they are; read it before
changing structure.

@ROADMAP.md
@CHANGELOG.md
