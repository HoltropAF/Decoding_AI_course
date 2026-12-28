# Fix log – Module 5 (Agents & Subagents) and Module 6 (Hackathon)

Audit file: audit/details/modules_5_6.md (27 findings). Files touched: 18 edited, 1 new
(`module_05_agents_and_subagents/exercises/local_agent.py`). Nothing committed, dashboard not rebuilt.

Sources re-checked on 2026-12-27: code.claude.com/docs/en/sub-agents, /permissions, /data-usage (fetched);
PubMed for Hsieh 2020, Helft 2015, Liebisch 2020; GitHub ENCORE template root listing; `ollama` Python package
0.6.5 (installed, API inspected); pydantic 2 (schema run); PyPI for `pygoslin`. docs.ollama.com and
pmc.ncbi.nlm.nih.gov are NOT reachable from this session; Ollama facts rest on search summaries + the brief.

## Audit findings

### ERROR
1. Local-model script has no `num_ctx` — FIXED. Script sets `options={"num_ctx": 16384}` (flag `--num-ctx`),
   tool results capped at ~8,000 chars, doc explains why and says check `ollama ps`.
2. Local-model script: prompt names tools it lacks, audits the wrong folder — FIXED. Project folder is an
   argument, agent file resolved relative to the script (`--agent`), added `find_files` and `search` tools, and
   a note appended to the instructions mapping Read/Glob/Grep to the script's tools (and saying it cannot see
   modification times). Script saved as `exercises/local_agent.py`.
3. `Write(./Data/**)` deny rule — FIXED (README part 3 + new slide). Rule removed, Bash rules in the space
   form, prose explains Read/Edit only, best-effort for Bash, scripts and MCP servers not covered; dated
   AI-researched box; new Pause-and-think.
4. "Make Themis refuse to edit" test — FIXED in README exercise (now in optional "Going further"),
   `exercises/build_custom_subagent.md` step 4 + done-when, `docs/themis-in-detail.md`, slides, and a new
   knowledge-check question 7. All use `claude --agent <name>` and explain that the main session can edit.
   `course/facilitator_guide.md:88` still has the old demo → see "Needs change elsewhere".
5. Track B chunk size vs embedding model — FIXED. ~300–450 tokens for `mxbai-embed-large` (512 limit),
   500–1,000 at most for `nomic-embed-text` with "check `ollama show`", `truncate` false, added to Pitfalls.

### STALE
6. "Some Claude-Code-style tools can be pointed at a local model" — FIXED, hedged and dated (README part 3 and
   `docs/agents-local-model.md`). The command `ollama launch claude` is printed once, on the optional page
   only, with "when we checked in December 2026".
7. "Restart Claude Code once" — NOT IN MY FILES (course/build_dashboard.py M5_INTRO). The same fact is now
   stated correctly in `docs/themis-in-detail.md`. → "Needs change elsewhere".
8. ChromaDB telemetry — FIXED (Track B), hedged with version and date.

### INCONSISTENT
9. Slides say "Four tracks" — FIXED: "Five tracks", row E, a "Needs" column, speaker note.
10. Evaluation-plan deadline — FIXED. One rule everywhere: draft the week before, finalise in `plan.md` on
    Day 1 before the 10:00 mentor review (README x4, self_check heading + done-when, slides x2).
11. "section 6" for the naming convention — FIXED in agents/README.md and build_custom_subagent.md (by title).
12. Agent register — Argus row was ALREADY FIXED; convention sentence FIXED (Akan / Yoruba split); versions
    FIXED: `# version:` YAML comment in both agent files (Themis 1.1, Argus 1.0) and in the register.
13. "doc 4, Part B" — FIXED.
14. Prerequisite points to missing install instructions — FIXED: `docs/themis-in-detail.md` has a new
    "Running it yourself (optional)" section (macOS/Linux + PowerShell copy commands, `/agents`, invocation,
    `claude --agent themis`); the exercise page links the official Claude Code quickstart.
15. Broken cross-references from tracks — FIXED: Track A ("Module 1 docs, section 3.1" → by description),
    Track E ("Module 2, section 6" → *How do I test a prompt?*), Track C ("sandboxing" → explained in the
    track with a `docker run --network none` pattern; criterion softened), Track C ("Module 1 helpers" →
    names `scrub_paths`, says it is a snippet to copy).
16. "Every track uses all five modules" — FIXED (README parts 2, 3, 7; table rows); Rule 8 rewritten (Themis
    or by hand; Track B on a document-free clone).
17. Slides vs chapter — FIXED: M5 slides now have 5 objectives, a research-mode slide, a building-block
    slide, a cloud/deny-rule slide; M6 slides have all 8 rules.

### UNSUPPORTED
18. "Suppressed SREBP2-dependent cholesterol synthesis" — FIXED (Track D). Now "a shift in cholesterol
    metabolism" plus a paragraph citing Hsieh et al. 2020 (opposing MyD88 vs TRIF–interferon arms, macrophage
    data) and Helft et al. 2015 (GM-CSF BMDC cultures are mixed). I only claim what the PubMed abstracts
    support; the arm-by-arm direction for sterols specifically is NOT asserted. Track A got one sentence too.

### MINOR
19. `Cer d18:1/16:0` — FIXED in Track A (x3), Track D, exercise page: `Cer 18:1;O2/16:0`, old form named,
    Goslin/`pygoslin` in Pitfalls, Liebisch 2020 linked.
20. Telemetry sentence — FIXED (three variables, what each does, link, date).
21. "Behaves the same way every time" — FIXED (chapter x2, slides, new misconception row); added that
    subagents load `CLAUDE.md`; `model: inherit` explained. Model NOT pinned in the agent files (would name a
    model that dates quickly).
22. Anatomy fields — FIXED: `maxTurns` in the anatomy block, in both agent files (60) and the skeleton (40);
    MCP tools mentioned for omitted `tools`; link to the docs for the rest.
23. Themis stale-log check — FIXED: rule rewritten to compare dates written in files, else ❓; self-check and
    Themis page say this is a tool limit.
24. 0_GETTINGSTARTED formats / environment file — FIXED (`.docx, .html, .tex, .txt`, confirmed on GitHub;
    planted problem reworded).
25. Pydantic `≥1` — FIXED with `Field(min_length=1)` (and 1–3 on `hypotheses`), imports added; schema run.
26. Ollama default context — FIXED (Track B wording with the < 24 GB tier).
27. "ChatGPT custom instructions" / Dutch — FIXED lightly: "in English, and in any other language your lab
    writes in". Custom-instructions wording left (it is fine).

### "Unverified" list in the audit
- Rule 5 watermark sentence — reworded to match the shared facts (Gemini since 2024; Anthropic and OpenAI
  announced theirs in 2026; points to Module 1).
- Hackathon etymology — "a few days later" → "within the same month" (not re-fetched).
- Model tags (2024 models) — hard-coded tags removed from Tracks A–D prose ("pick a current tool-capable
  model, record its tag"); the script keeps `qwen2.5:14b` as default and the doc says it is only an example.
- No concrete datasets — handled as instructed: README part 1, Track A and Track D now say plainly that the
  organisers pre-select and check accessions two weeks ahead or supply a synthetic pair. No accession invented.
- AutoGPT / Russell & Norvig / ReAct / mythology — left as is (audit found them consistent).

## New material checked (added since the audit)
- "In practice: one AI to plan, another to code" — checked, cross-references (Module 2 debate, plan mode)
  resolve; no change.
- Worked example about this repository — ERROR found and fixed: it said a hook blocks commits on `main`.
  No `.claude/` folder or hook exists in the repo; ROADMAP.md lists it as an open item. Text now says so
  (dated December 2026) and uses it to make the instruction-vs-hook point.

## Other changes (directions A and B)
- M5 chapter: "You need" no longer lists Claude Code or an ENCORE copy; exercise time 90 min → 20 min.
- M5 exercise (README) replaced by "Exercise: read an agent file like a reviewer": what can Themis reach,
  which of its six constraints are enforced vs only instructions (hidden answer), what would you change,
  plus the research-mode check (3 claims). Running Themis / building a subagent is "Going further (optional)".
  Heading changed from `## Exercises` to `## Exercise: …` (matches the recipe; parser still finds it).
- `exercises/build_custom_subagent.md` retitled "Going further (optional)"; Part 1 flagged as a paper exercise.
- M5 self_check: objectives 3 and 4 reworded; mini-experiment now runs in any chat assistant on a made-up
  project printed in the page (8 planted problems, hidden key); the Claude Code version is an optional
  paragraph. Two knowledge-check questions and one critical question added.
- M5 "Done when" (IDs kept, order and count unchanged, TEXT changed — saved ticks will carry over to the new
  wording): m5-0 was "Themis installed and visible in /agents" → "agent file read; you can say what enforces
  each constraint"; m5-1 "Themis run…" → "three claims of a research report (or three Themis findings)
  checked"; m5-2 unchanged; m5-3 "own subagent committed" → "a helper designed on paper; building optional".
- M6 "Done when": m6-0 and m6-3 reworded (IDs kept).
- `docs/agents-local-model.md` rewritten as clearly optional reading; one pointer to
  course/local_models_further.md from the chapter and one from this page.
- `exercises/local_agent.py` (new). TESTED: compiles; all four tools run on a scratch project (path-escape
  attempts blocked, regex errors reported, long files paged, `.git` skipped); the real `ollama` client 0.6.5
  converts the four functions to tool schemas; the full loop was run through the real client against a fake
  local HTTP server that returned tool calls, an unknown tool, a path escape and a final report; the step
  limit stops the loop. NOT TESTED: any real model (no Ollama here).
- M6: no general Ollama/Python install list any more; no "Module 1 and 2 scripts must run". Tracks A–D each
  open with a "Before the day" paragraph of their own prerequisites; Track E has one saying "nothing to
  install". Track table and slide table gained a "needs" column; Track E added to the opening story, the
  module table, the pause-and-think, the rules (3, 4), the judging note, objectives and the plan template.
- Track B: warns that "runs in Ollama" is not proof of local (cloud models exist).

## Needs change elsewhere
1. `course/build_dashboard.py` M5_INTRO: "after restarting Claude Code once if it was already open" → "(if it
   isn't found, restart Claude Code once)"; "The last part shows the same idea without any cloud service, in
   about fifty lines of Python" → optional reading, ~200-line script at `exercises/local_agent.py`. Also the
   m5 card `"time": "~2.5 h"` (now roughly 1.5 h) and the materials title "Running an agent with a local
   model" (suggest adding "(optional)"). Then rebuild the dashboard.
2. `course/facilitator_guide.md:88`: "Demo: ask Themis to fix something and show git status" → use
   `claude --agent themis`; the Module 5 session plan should follow the new reading exercise.
3. `course/slides_00_orientation.md:82`: "Themis + your own read-only subagent" → "reading an agent file;
   checking a research report".
4. `course/references.md`: add Hsieh et al. 2020 (Cell Metab 32:128–143, doi:10.1016/j.cmet.2020.05.003) and
   Helft et al. 2015 (Immunity 42:1197–1211, doi:10.1016/j.immuni.2015.05.018). Liebisch 2020 is there.
5. `course/legacy_checklist_ticks.json`: entry `build_custom_subagent.md#2` no longer matches the reworded
   item ("Run as its own session … it declines to edit …"). Harmless, but old ticks for it will not migrate.
6. `ROADMAP.md`: the hook that blocks commits on `main` is still open; when it lands, the dated sentence in
   Module 5 part 2 (worked example) should be updated.
7. Module 5 and Module 6 refer to Module 1 by section title (*Where does my data go?*, the synthetic
   stand-in example, `scrub_paths`) and to Module 2's "pathway example" and *How do I test a prompt?*. If the
   Module 1 split or the Module 2 exercise rewrite renames these, check the references.
8. `course/local_models_further.md` is now linked from Module 5 and Track B as the starting point for local
   models; its "It's okay" box still says "the Module 1 exercise walks you through it".
9. Organisers (not a file): pre-select and verify datasets for Tracks A and D, or build the synthetic pair.
   The course now promises this two weeks before the event.
10. Two tests in `course/tests` fail for reasons outside my files (a link in docs/…COMBINED_REVIEW… to the
    removed `module_01…/exercises/test_ollama_local.py`). Links in Modules 5 and 6 all resolve.

## Still uncertain (hedged in the text)
- Ollama default context tiers and the 64k recommendation for Claude Code: from search summaries and the
  brief; docs.ollama.com unreachable. Written with "about", dated.
- `ollama launch claude`: seen in search results for Ollama's own pages, not on the page itself. Printed once,
  dated, with "look at Ollama's page for the current steps".
- "Not a set-up Anthropic supports" → written as "as far as we could tell".
- What exactly Ollama drops when the window overflows (system prompt or not): written as "earliest parts …
  depending on the set-up, the instructions themselves".
- `nomic-embed-text` effective window in Ollama (2,048 vs 8,192): text says to check with `ollama show`.
- ChromaDB "no telemetry from 1.5.4": one official page via search; dated in the text.
- Sterol synthesis direction per signalling arm after LPS: not asserted; only "opposing arms" (abstract).
- `maxTurns: 60` for Themis/Argus is my choice of number; a very large project may need more.
- 16 GB RAM as "a sensible minimum" for Track B is a rule of thumb, not a measured requirement.
