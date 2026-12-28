# Roadmap

Where the course stands and where it's going. *Now* is the to-do list.
Finished items move to `CHANGELOG.md`; the reasons behind choices go in
`DECISIONS.md`.

## Now

- [x] Add the "In practice" box type and the first use case (plan before
      you build, Module 4).
- [x] Add the running-start use case (Module 7), the `wrap-up` example
      skill, and this repository as a worked example (Module 9).
- [ ] Set up the project hook that blocks commits on `main`
      (`.claude/settings.json` and `.claude/hooks/protect_main.py`) and
      the project copy of the `wrap-up` skill (`.claude/skills/wrap-up/`).
- [x] Full check against sources (`audit/`), two chapters split, three
      pages promoted to modules, four parts, a course you read with things
      to try, README and wiki source rewritten.
- [ ] Review the changes of the December 2026 round, then release v2.0.0:
      merge into `development`, then `development` into `main`, and tag.
- [ ] After the release, copy `docs/wiki/` to the wiki and delete the five
      old wiki pictures (`docs/img/a_home.png` to `e_in_practice.png`).
- [ ] Run the optional pieces once on a real machine: the two scripts in
      `course/local_models/` and `local_agent.py` against Ollama, and the
      Module 8 look-up server against Reactome. They were tested against
      stand-ins only.
- [ ] Hackathon: choose and check datasets for tracks A and D, or build a
      synthetic pair, two weeks before the event.

## Next

- [ ] More "In practice" use cases across the modules, one at a time.
- [ ] Collect all "In practice" boxes on one dashboard page.

## Later

- [ ] A chapter-reviewer subagent that checks a new chapter against
      `course/chapter_recipe.md`, once chapters are written more often.
      If it's added, it also goes into Module 9's Examples.
