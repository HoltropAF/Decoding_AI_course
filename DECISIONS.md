# Decisions

Why the course is the way it is. Newest first; one entry per choice, with
the reason.

## 2026-12-28 · The version goes up with every change

A fix or a change raises the third number, a new feature the second, a
restructure the first, on `development`, each with its own dated line in
the changelog. `course/bump_version.py` does the bookkeeping.
**Why:** the dashboard shows its version, so two people can tell at a
glance whether they are looking at the same course, and the changelog
stays a list of small, dated steps instead of one long "unreleased" pile.

## 2026-12-28 · Four parts, eleven modules

Understand it (Modules 1–3), Use it well (4–6), Go further (7–9), In
biology (10), then the optional team event (11). Three Extra reading pages
became modules: Inside the model, AI in papers, grants and review, and AI
built for biology.
**Why:** the parts make a longer course feel smaller, so pages that most
readers never found can sit where they belong. The order follows how you
get to know a tool: the theory and how it is built, then using it for
your own work, then what is possible beyond a chat window, then our own
field. After Part 2 a newcomer has finished something whole.

## 2026-12-27 · Module ids are not module numbers

The course grew from six modules to eleven: two chapters were split and
three pages promoted. In `course/build_dashboard.py` the new modules have
ids of their own (`m1b`, `m1c`, `m2b`, `m2c`, `m5b`); the original ones
kept theirs (`m1` to `m6`) and only got new numbers.
**Why:** the id is the key a reader's ticks and notes are saved under. If
the ids had moved with the numbers, everyone's Module 2 notes would have
shown up under a different chapter. Readers only ever see the number.
The split itself: both chapters were two to three times the recipe's
length, and each had a natural seam (how it works / using it safely; how
to ask / how to check).

## 2026-12-27 · Information and questions first; nothing to install

The course is read, not done. Each chapter ends with *Try it*, an
invitation to play in a chat assistant or on paper; the "Done when" lists
ask what you understand, not what you completed. Local models
and coding tools appear as ideas in the chapters and as one optional
*Going further* per chapter; the how-to for local models lives on one
Extra reading page.
**Why:** hardly anyone did the installs or the exercises, and they weren't
being checked. The goal of the course is understanding and judgement, and
that comes from reading it and arguing about it; trying things is a way to
see a point for yourself, not a requirement. The hackathon stays hands-on,
because that is what it is for, and it is optional.

## 2026-12-27 · The wiki's source lives in the repository

`docs/wiki/` holds the wiki pages and their pictures; the wiki is a copy.
**Why:** the wiki had drifted from the course. In the repository it changes
in the same commit as the thing it describes.
**Since 28 December 2026** the copy is made by `.github/workflows/wiki.yml`
whenever the pages change on `main`, so nobody has to remember it.

## 2026-10-13 · Status files instead of a prompt log

A decisions log and the changelog, read in by `CLAUDE.md` and updated with the `wrap-up` skill.
**Why:** a log of every prompt grows long and is rarely reread; a new
session needs to know where things stand and why, not every message that
led there.
**Since 28 December 2026** the roadmap, the audit and the old reviews are no
longer in the repository, which holds only what the course needs. They are
still in its history, up to version 2.2.4.

## 2026-10-13 · Protect the release branch

Contributors work on `development` and use the release workflow in
`CONTRIBUTING.md` for `main`. The project-local hook is planned and is
not included in a fresh checkout.
**Why:** instructions are requests, and this rule must never fail. The
writing style needs judgment, and the recipe already holds it, so there's
no separate writing skill.

## 2026-10-13 · Plan mode is taught in Module 4

The "plan before you build" use case sits right after chain-of-thought;
Modules 8 and 9 point back to it.
**Why:** it's chain-of-thought for a whole task, and the chat version
("ask me questions, then give me a plan") works for everyone from week 2,
without coding tools.

## 2026-10-13 · Use cases get their own box type

`> **In practice: <title>.**`: the situation, what to do, what to check.
**Why:** tips say *what*; a use case shows *when* and *how to check it*,
and one recognisable box makes them easy to find and collect later.

## 2026-10-13 · Work on `development`, release to `main`

Day-to-day work on `development`; `main` gets merge commits (no squash) at
release time, tagged `vX.Y.Z`.
**Why:** participants clone `main`, so it must only hold released
versions. Squash merges would break the shared history and cause conflicts
at the next release.
