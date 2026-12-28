# Changelog

All notable changes to the course are listed here, newest first.
Versions follow `MAJOR.MINOR.PATCH` as described in
[CONTRIBUTING.md](CONTRIBUTING.md).

## [2.3.0] - 2026-12-28

- Moving drawings with the cell from the logo and a robot: on the start and finish pages, in Modules 1, 3, 4, 5, 10 and 11, in the wiki and on the README

## [2.2.6] - 2026-12-28

- Smaller picture files, same pictures

## [2.2.5] - 2026-12-28

- Removed what the course doesn't need: the roadmap, the audit, old reviews and planning notes, and unused pictures. They stay in the history, up to version 2.2.4.

## [2.2.4] - 2026-12-28

- The wiki has a new layout: a header on every page, screenshots of one size in rows, and long parts that fold open. It is copied to GitHub automatically when it changes on main.

## [2.2.3] - 2026-12-28

- Documentation brought up to date for the release: the orientation, About page, course README and slides describe the flashcard self-check and the "Measure it" tab.

## [2.2.2] - 2026-12-28

- Self-check: a short paragraph above the cards says what the chapter was about and invites you to try without the text.

## [2.2.1] - 2026-12-28

- Self-check: all questions to talk over are shown; the "More questions" fold is gone.

## [2.2.0] - 2026-12-28

- Self-check: a deck of cards and a short list to talk over. The common misconceptions joined the deck as "True or not?" cards, the deck has a Start over button, and the mini-experiment moved to the Try it step as "Measure it (optional)".

## [2.1.0] - 2026-12-28

- Self-check: the questions are a deck of flashcards. One card at a time, turn it to see the answer, then on to the next, with a pile to go on the left and a pile done on the right.

## [2.0.1] - 2026-12-28

- Start page: the part cards are the whole route. A card opens the first module in that part you haven't read yet; the second row of module cards is gone.

## [2.0.0] - 2026-12-28

The course restructured: eleven modules in four parts, a course you read
with things to try, and a full check against its sources.

### Changed
- **Eleven modules in four parts**, shown on the start page and in the
  menu. Part 1, *Understand it*: 1 Foundations, 2 Using AI safely,
  3 Inside the model. Part 2, *Use it well*: 4 Prompting & Context,
  5 Making it reliable, 6 AI in papers, grants and review. Part 3, *Go
  further*: 7 Skills & Standards, 8 MCP & Data, 9 Agents & Subagents.
  Part 4, *In biology*: 10 AI built for biology. Then the optional team
  hackathon (11). Parts 1 and 2 are a complete course for someone new to
  AI.
- How that came about: the two longest chapters were split (the old
  Module 1 into Foundations and Using AI safely, the old prompting module
  into Prompting & Context and Making it reliable), and three Extra
  reading pages became modules (Inside the model, AI in papers, grants
  and review, AI built for biology). Folders are renamed to match the
  numbers. Progress and notes saved in the dashboard stay with their
  chapters.
- **A course you read, with things to try.** Nothing has to be installed
  and nothing has to be done: each chapter ends with a *Try it* section
  (it used to be *Exercise*), an invitation to play for ten to twenty
  minutes in a chat assistant or on paper. The "Done when" lists are about
  what you understand, the mini-experiments are for those who like to
  measure, and the hackathon is an optional closing event. Local models
  leave the main route: running one yourself is described only on the
  *Local models, one step further* page, and the two scripts moved to
  `course/local_models/`.
- Module 2's tool-by-tool comparison (ChatGPT, Claude, Copilot, Gemini and
  the specialists) moved to a new Extra reading page, *Which tool for
  which job?*, so the part that ages fastest is updated in one place. The
  chapter keeps how to choose: first the data, then the task.
- Honest time estimates, based on reading: Modules 1 to 10 are about six
  hours of reading, Parts 1 and 2 about four.
- "Extra reading" is one shelf of five reference pages (Prompt cookbook,
  Limits & workarounds, Which tool for which job?, Local models, Timeline);
  the separate "Deep dives" shelf is gone.
- A calmer start page and menu. The route is one card per part, with the
  chosen part's modules underneath. In the menu one group is open at a
  time, including "General". Returning visitors get a Continue button at
  the top, and the "made with AI" note runs along the bottom of the whole
  window.
- The self-check is one page that talks you through it in three steps
  (what should have stuck, check yourself, talk about it or try it)
  instead of six separate toggles.
- The facilitator guide centres on discussion and the critical questions.
- The README follows the layout of my other projects, with new
  screenshots; the wiki's source now lives in `docs/wiki/`.

### Fixed
A full check of the course against current sources (see `audit/`) found
132 problems in version 1.0 and 33 more in the newer reading pages. The
ones that mattered most:
- Module 8 (MCP): the server example no longer ran with the current MCP
  software; it is rewritten and is now a real, tested file. Corrected what
  `claude mcp add` does, which permission rules have any effect, and what
  "read-only" and plan mode do and don't guarantee.
- Module 2: "Ollama" no longer always means local; pseudonymised data is
  still personal data; the watermark and EU AI Act timeline (also in the
  Timeline, Dictionary and References).
- Modules 4 and 5: the "good" prompt called every gene up-regulated, and the
  few-shot example put target genes in the wrong pathway.
- Module 9: the "Themis refuses to edit" test now addresses the subagent;
  the local-agent script sets its context size and is a real file.
- Hackathon: five tracks everywhere, one deadline for the evaluation plan,
  prerequisites per track, a corrected chunk size in Track B, and a
  sourced, less certain cholesterol paragraph in Track D.
- *AI in papers, grants and review*: five of the cited journal and funder
  policies changed during 2026.
- The second script crashed on a missing model, on `OLLAMA_HOST` written
  as `host:port`, and on the table R's `write.csv()` produces.
- About two dozen cross-references that pointed at sections that no longer
  existed, and numbers that differed between files.

### Added
- A third colour scheme in Preferences, **Solarized dark**, next to Light
  and Dark: the palette from the code editor, with each module taking one
  of its accent colours and the figures redrawn to match.
- Tests for the optional pathway script and for every relative link, and a
  GitHub workflow that runs the dashboard check and the tests on each push.
- `requirements-dev.txt` with the versions the tests were run with.

- Rewrote the participant README with offline setup, a route through the
  modules, and five annotated dashboard screenshots.
- Added a system map and dashboard build overview to the contributing guide.
- Moved the course review and unverified background notes into `docs/`
  and removed the old dashboard mockups and repository generation prompt.

### Added earlier, before the restructure
- `CHANGELOG.md` and `CONTRIBUTING.md` with the commit convention and
  release steps.
- "In practice" box type for use cases: a real situation, what to do and
  what to check.
- Module 2: let the AI ask clarifying questions before it starts, and an
  "In practice: plan before you build" box on plan mode. The plan-mode
  tips in Modules 4 and 5 now point back to it.
- Module 2: "Think out loud, then let the AI sort it": dictate your
  thinking, then let the AI organise it into topics, decisions, questions
  and to-dos, with a dated note comparing dictation tools (including
  Wispr Flow).
- Module 2: being interviewed by the AI (the flipped interaction), "The
  yes-man reflex" on sycophancy in part 3, "Ask a panel of readers"
  (let the AI read your draft as three different readers), and a coffee note on whether politeness
  matters.
- Module 2: "In practice: plan in one session, build in another", with
  the plan as a `PLAN.md` handover file.
- Module 3: "In practice: give every new chat a running start" (roadmap,
  decisions and changelog read in by `CLAUDE.md`), a fifth example skill
  `wrap-up`, and a stretch step in the exercise.
- Module 5: "In practice: one AI to plan, another to code", with the
  coding agent reviewing the plan before it builds.
- Module 5: this repository as a worked example of choosing building
  blocks.
- `CLAUDE.md`, `ROADMAP.md` and `DECISIONS.md` for working on the course
  itself.
- Finish page: a confetti celebration (with a button to fire it again) and
  "One last piece of advice": help or automation, once or always,
  generative or predictive, and the ladder from rule to generative AI.
- Module 1: myths 6 and 7 ("It reads everything you give it", "The longer
  the chat, the better it knows me"); the myths are now seven.
- Module 2: "Working around the limits", a table of thirteen limitations
  with how you notice them and what to do, plus three worked sections:
  thirty papers without losing the middle, calculating in code, and code
  for an older package version.
- A "Limits & workarounds" cheat-sheet page in the menu, built from the
  same table.
- A "Prompt cookbook" (`course/templates/prompt_cookbook.md`), also in the
  menu: about twenty reusable prompts from the course, from a session
  starter to a wrap-up, to copy into your own file. Module 2's coffee note
  points to it.
  It starts from situations ("I have a pile of papers to get through"):
  in the dashboard you pick a situation on the left and get a short sketch
  and the suggested prompt on the right, with a copy button, the parts to
  fill in highlighted, and a button to save it as your own file.
- A "Copy" button on every code block in the dashboard.
- Arrow up and down move through the situations in the Prompt cookbook
  and through the words in the Dictionary's look-up view, also while the
  cursor is in the search box.
- "Extra reading" under "General" in the menu, laid out like a module:
  numbered steps for the Prompt cookbook, Limits & workarounds and the
  Timeline, with Next buttons. The pages no longer have their own menu items.
- Four new Extra reading pages on more advanced topics: "Inside the
  model" (interpretability and whether a reasoning model's thinking is
  faithful), "AI built for biology" (protein and single-cell language
  models, AI for spectra and antigens, how to read the next foundation
  model paper), "Local models, one step further" (quantisation levels,
  context length and the KV cache, licences, testing on your own task)
  and "AI in papers, grants and review" (journal and funder rules).
  Modules 1, 2, 5 and 6 and hackathon track B link to them where the
  topic comes up. Their sources are in the References.
- "Inside the model" and "AI built for biology" end with an optional
  deep-dive part that reads the key papers closely: methods, data, the
  numbers and the limitations (sparse autoencoders, circuit tracing,
  faithfulness tests; ESM-2, ESM3, and the two single-cell benchmarks).
- A second menu item next to Extra reading, "Deep dives", for optional,
  more technical pages: "Inside the model" and "Local models, one step
  further" moved there. Extra reading keeps the nice-to-haves: Prompt
  cookbook, Limits & workarounds, AI built for biology, AI in papers,
  grants and review, and the Timeline.
- Step bars that are wider than the screen get arrow buttons at both
  ends, scroll with the mouse wheel, and fade on the side with more steps.

### Changed earlier, before the restructure
- Improved dashboard keyboard focus, reduced-motion scrolling and the
  contrast of destructive actions. Failed report saves keep the draft.
- The offline build now stops on missing SVG figures and the Windows
  launcher reports build failures.
- Chapter checklist ticks now persist across reloads.
- Added keyboard-accessible figure enlargement and improved narrow-screen
  reflow, Dictionary focus and the contrast of instructional accents.
- Failed note saves keep the draft, and invalid or failed progress
  imports preserve the progress already saved in the browser.
- Download feedback distinguishes a request from an available file, and
  failed preference saves offer a retry.
- Dashboard builds include a source fingerprint and a check mode that
  detects stale or missing HTML without modifying it.
- Published dashboards can link to their exact source commit. Recorded
  a tested build environment and optional tool versions, and added
  a course attribution note.
- The dashboard uses one progress store for startup, saves, backups and
  reset. A failed reset keeps the existing progress and offers a retry.
- Checklist ticks follow their items after reordering, including saved
  ticks from older dashboard builds.
- Exercise extraction and dictionary linking share a fence-aware heading
  parser. Browser and viewer downloads use a tested adapter.
- Separated the Dictionary view from the dashboard. Direct term links open
  the requested entry even with a saved card or list layout.
- Separated the Wrap-up view from the dashboard. Checklist changes keep
  the current focus and any note draft in place.
- Separated chapter rendering and section controls from the dashboard
  routing, reading-progress, and notes state.
- Added a shared lesson-step contract. Invalid routes, phases, kinds, and
  document payloads now fail the dashboard build.
- The optional Ollama HTTP and SDK adapters share completion handling
  and report interrupted streams as failures.
- Separated course Markdown formatting, document links, and checklist
  controls so each can be tested independently.
- Version numbers now use three parts: `1.0` became `1.0.0`.
- The dashboard shows at 75% on computer screens by default; Preferences
  has a "Page size" setting (75%, 90%, 100%). Phones stay at full size.
- The network picture in the menu is now a background layer behind the
  menu instead of a block at the bottom.
- Less space between the chapter parts of an open module in the menu, so
  the menu fits on the screen.

### Removed
- The certificate on the finish page.

## [1.0.0] - 2026-10-13

First release of Decoding AI: six modules, the course dashboard,
glossary, facilitator guide and reference material. Released as `v1.0`.
