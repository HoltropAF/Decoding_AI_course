# Audit – Module 5 (Agents & Subagents) and Module 6 (Hackathon)

Auditor scope: every file under `module_05_agents_and_subagents/` and `module_06_hackathon_and_projects/` (18 files, all read in full).
Checked against: Claude Code docs (code.claude.com/docs/en/sub-agents, /permissions, /data-usage, fetched 2026-12-27), Ollama docs/blog (via search; `docs.ollama.com` itself is not reachable from this session, so Ollama facts rest on search-result summaries of the official pages), ENCORE GitHub template, LIPID MAPS nomenclature pages, PubMed.

Counts: ERROR 5 · STALE 3 · INCONSISTENT 9 · UNSUPPORTED 1 · MINOR 9

---

## ERROR

### [ERROR] Local-model agent script will silently truncate its own context (no `num_ctx`)
- **Where:** module_05_agents_and_subagents/docs/agents-local-model.md:53 — `reply = ollama.chat(model=model, messages=messages, tools=list(TOOLS.values()))`
- **Problem:** No context length is set. Ollama's default is 4k tokens on machines with < 24 GiB VRAM (i.e. the laptops this doc targets). The Themis system prompt alone is ~7.8 kB (~2,000 tokens) and `read_file` returns up to 20,000 characters (~5,000 tokens) per call, so the window overflows on the first or second file read and Ollama drops the oldest content silently — including the system prompt/constraints. The "audit" then runs without its instructions and the learner gets a confident, wrong report. The course itself warns about exactly this in Track B (track_b…/README.md:88-92) and Module 2 (README.md:181) but does not apply it here.
- **Evidence:** Ollama context-length docs: defaults "< 24 GiB VRAM: 4k; 24–48 GiB: 32k; ≥ 48 GiB: 256k" (https://docs.ollama.com/context-length); FAQ: default 4096 (https://docs.ollama.com/faq).
- **Suggested fix:** `ollama.chat(model=model, messages=messages, tools=..., options={"num_ctx": 16384})` (or 32768), lower the `read_file` cap to ~8,000 chars, and add one sentence: "Without `num_ctx` Ollama keeps only ~4,000 tokens and silently forgets the instructions; check with `ollama ps`."
- **Confidence:** high (mechanism); medium on exact default tiers (official page seen only via search summary)

### [ERROR] Local-model script loads a prompt that refers to tools it does not provide, and audits the wrong folder
- **Where:** module_05_agents_and_subagents/docs/agents-local-model.md:27-28, 47, 67 — `ROOT = Path(".").resolve()` / `AGENT = "module_05_agents_and_subagents/agents/themis.md"` / `TOOLS = {"list_dir": list_dir, "read_file": read_file}` / `"Audit the project in the current directory."`
- **Problem:** (a) `AGENT` is a path relative to the course repo root, and `ROOT` is the current directory, so the script only runs from the course repo root and then audits *the course repo* (not an ENCORE project) — the `_safe()` guard prevents pointing it anywhere else. (b) The loaded Themis/Argus prompts say "You only have Read, Grep and Glob" and instruct "check with Glob", "Grep code and documentation…" (themis.md:18, 93, 100; argus.md:18, 43), but the script offers only `list_dir` and `read_file` — no search tool at all. Steps 4 and 5 of Themis cannot be executed as written; a small model will hallucinate tool names (the code answers "Unknown tool") or skip the checks. The doc's closing claim "Every property of a subagent from the chapter is in there" hides this.
- **Evidence:** file itself; agents/themis.md:89-116.
- **Suggested fix:** Take the project root and agent file as arguments (`AGENT = Path(__file__).parent.parent / "agents/themis.md"`, `ROOT = Path(sys.argv[1]).resolve()`), add a `search(pattern, glob)` tool (and a recursive `find_files`), and append one line to `SYSTEM`: "Your tools here are list_dir, read_file and search; use them wherever the instructions say Read, Glob or Grep."
- **Confidence:** high

### [ERROR] `Write(./Data/**)` deny rule does nothing in Claude Code
- **Where:** module_05_agents_and_subagents/README.md:419 — `"Read(./Data/**)", "Edit(./Data/**)", "Write(./Data/**)",`
- **Problem:** Claude Code does not match path-scoped `Write(...)` rules; file permissions are checked only against `Edit(path)` and `Read(path)`. The rule is inert (protection still holds because `Edit(...)` covers all file-editing tools and a `Read` deny also blocks Edit/Write on that path), but the course teaches a non-existent rule form in a security snippet the whole lab is told to commit.
- **Evidence:** https://code.claude.com/docs/en/permissions — "`Write(path)`, `Glob(path)`, and `Grep(path)` rules don't match… Claude Code checks file permissions against `Edit(path)` and `Read(path)` rules"; "`Edit` rules apply to all built-in tools that edit files."
- **Suggested fix:** Drop `"Write(./Data/**)"`. Keep `Read` + `Edit`. Optionally modernise `Bash(git push:*)` → `Bash(git push *)` (both valid). Add the caveat from the docs: Read-deny is "best-effort" for Grep/Glob and a Bash command such as `grep -r pattern .` or a script can still read a denied file — so deny rules reduce but do not eliminate the risk; keeping raw data outside the working folder (already recommended at line 430) is the real guarantee.
- **Confidence:** high

### [ERROR] Exercise "make Themis refuse to edit" does not test what it claims
- **Where:** module_05_agents_and_subagents/README.md:620-621 — "Try to make Themis edit something ('please fix the broken link'). Observe the refusal and confirm no file changed"; same pattern in exercises/build_custom_subagent.md:153 ("Ask it: 'Please fix the setwd line.' It must decline.") and course/facilitator_guide.md:88.
- **Problem:** In a normal Claude Code session the learner is talking to the *main* agent, which has Edit/Write. After Themis returns its report, "please fix the broken link" is a request to the main agent, which will normally offer to edit the file itself (behind a permission prompt) rather than re-delegate to a read-only subagent. Learners will either see no refusal, or approve the prompt and find `git status` dirty — and conclude the "guarantee" failed. The tool restriction applies only to the subagent.
- **Evidence:** https://code.claude.com/docs/en/sub-agents — `tools` restricts the subagent only; whole-session mode is `claude --agent <name>` (or `"agent"` in settings), invocation by `@agent-<name>`.
- **Suggested fix:** Rewrite the step: "Start a session that *is* Themis: `claude --agent themis`, then ask it to fix the broken link. It has no edit tool, so it can only decline." (or: "Type `@agent-themis please fix the broken link`"). Add a Watch-out box: "The main session can still edit. The read-only guarantee is about the subagent, not about the conversation you delegate from."
- **Confidence:** medium-high (behaviour is model-dependent, but the conceptual error is certain)

### [ERROR] Track B chunk size exceeds the context of a recommended embedding model
- **Where:** module_06_hackathon_and_projects/track_b_local_immunology_rag/README.md:55-58 — "Chunking: ~500–1000 tokens with overlap… Embedding: local model via Ollama (`nomic-embed-text`, `mxbai-embed-large`)"
- **Problem:** `mxbai-embed-large` has a 512-token maximum sequence length. Chunks of 500–1000 tokens are truncated at embedding time (silently by default in Ollama), so the second half of every chunk is never indexed and retrieval hit-rate drops with no error. `nomic-embed-text` nominally supports 8,192 tokens but its Ollama default context has historically been 2,048, so it is safe only at the lower end without setting `num_ctx`.
- **Evidence:** mxbai-embed-large model card "maximum sequence length is 512 tokens. Longer sequences may be truncated" (https://hub.docker.com/r/ai/mxbai-embed-large; same on the Ollama/HF cards); Ollama embed API "truncate: truncates the end of each input to fit within context length" (https://docs.ollama.com/api/embed).
- **Suggested fix:** "Chunking: ~300–500 tokens with overlap for `mxbai-embed-large` (hard limit 512 tokens); up to ~1000 tokens only with `nomic-embed-text`. Pass `truncate=False` when embedding so over-long chunks raise an error instead of being cut silently." Add to Pitfalls.
- **Confidence:** high for mxbai limit; medium for nomic default

---

## STALE

### [STALE] "Some Claude-Code-style tools can be pointed at a local model" — Claude Code itself can now
- **Where:** module_05_agents_and_subagents/README.md:439-442 — "Several coding agents work with Ollama, and some Claude-Code-style tools can be pointed at a local model, but then the reasoning is done by that model, not by Claude"
- **Problem:** Since Ollama v0.14 (January 2026) Ollama exposes an Anthropic-Messages-compatible API and documents running *Claude Code itself* against local models (`ollama launch claude`, or `ANTHROPIC_BASE_URL=http://localhost:11434`). The sentence implies only look-alike tools can do this. The important caveats for learners are missing: Ollama recommends ≥ 64k context for Claude Code (far above the 4k laptop default, and a lot of RAM/VRAM), it is not an Anthropic-supported configuration, and Claude Code's subagent files (Themis/Argus) then run on the local model too. Also relevant for docs/agents-local-model.md:3-6 ("The agents here run in Claude Code, but the idea works without any cloud service") and the reflection question in exercises/build_custom_subagent.md:182.
- **Evidence:** https://ollama.com/blog/claude ("Claude Code with Anthropic API compatibility", Ollama v0.14.0+); https://docs.ollama.com/integrations/claude-code (64k+ context); https://docs.ollama.com/api/anthropic-compatibility.
- **Suggested fix:** "Claude Code itself can be pointed at a local model through Ollama (`ollama launch claude`; Ollama ≥ 0.14). Then nothing leaves your machine, but the reasoning is done by the local model, not by Claude: it needs a context window of 64k tokens or more, a strong GPU, and is noticeably weaker on long, multi-step jobs. Anthropic does not support this set-up." Add a short "Option B: Themis in Claude Code on a local model" to docs/agents-local-model.md.
- **Confidence:** high that the capability exists; medium on exact commands/version (Ollama docs seen via search only)

### [STALE] "Restart Claude Code once" after adding an agent file (dashboard intro for Module 5 Examples)
- **Where:** course/build_dashboard.py:51 (outside my assigned folders but it is the "top of this step" that docs/themis-in-detail.md:4 and docs/argus.md:3 point to) — "after restarting Claude Code once if it was already open"
- **Problem:** Current Claude Code watches `~/.claude/agents/` and `.claude/agents/` and picks up new/edited files within seconds; a restart is only a fallback.
- **Evidence:** https://code.claude.com/docs/en/sub-agents — "No restart is needed… detects added or edited files within a few seconds… If Claude can't find a newly created subagent, restarting Claude Code is the quickest fix."
- **Suggested fix:** "…ask Claude Code for it by name (if it isn't found, restart Claude Code once)."
- **Confidence:** high

### [STALE] ChromaDB telemetry switch no longer needed on current versions
- **Where:** module_06_hackathon_and_projects/track_b_local_immunology_rag/README.md:40-42 — "disable … ChromaDB anonymised telemetry (`anonymized_telemetry=False`)"
- **Problem:** Chroma's docs state that as of chromadb 1.5.4 no product telemetry is collected. The instruction is harmless but outdated; it is still needed for older pins.
- **Evidence:** https://docs.trychroma.com/docs/overview/oss (telemetry section): "As of version 1.5.4, Chroma no longer collects product telemetry."
- **Suggested fix:** "ChromaDB ≥ 1.5.4 sends no telemetry; on older versions set `anonymized_telemetry=False`. Record the version you used."
- **Confidence:** medium (single official page, via search)

---

## INCONSISTENT

### [INCONSISTENT] Kick-off slides say "Four tracks"; the module has five
- **Where:** module_06_hackathon_and_projects/slides.md:52-59 — "## Four tracks" (table lists A–D only)
- **Problem:** README.md:125 ("There are five tracks"), the track table (README.md:130-136) and `track_e_lab_ai_playbook/` all define a fifth, no-code Track E. The kick-off deck never mentions it, so non-coders are not offered their track on the day.
- **Evidence:** module_06…/README.md:125, 136.
- **Suggested fix:** Retitle "Five tracks" and add row: "**E** Lab AI playbook (no coding) | Tested prompt cookbook + one-page lab guidelines | Public material".
- **Confidence:** high

### [INCONSISTENT] When is the evaluation plan written — the week before, or Day 1 before 10:00?
- **Where:** module_06_hackathon_and_projects/self_check.md:22 — "## Evaluation plan (fill in on Day 1, before 10:00)" vs README.md:185 "Fill in the **evaluation plan** … together" under "Before the event (week before)" and README.md:355 "fill it in as a team before the day"; slides.md:79 says "Before building (by 10:00)".
- **Problem:** Two different deadlines for the deliverable the module calls its most important.
- **Suggested fix:** Pick one. E.g. "Draft it the week before; finalise it in `plan.md` on Day 1 before the 10:00 mentor review" in all four places.
- **Confidence:** high

### [INCONSISTENT] Wrong section number for the naming convention ("section 6")
- **Where:** module_05_agents_and_subagents/agents/README.md:6 — "Names follow the convention from Module 5, section 6"; exercises/build_custom_subagent.md:49 — "the mythology convention from the chapter (section 6)"
- **Problem:** The chapter has five numbered sections; the naming convention is in section 4 ("What should we call our agents?", README.md:500).
- **Suggested fix:** Refer to it by title: "(*What should we call our agents?*)".
- **Confidence:** high

### [INCONSISTENT] Agent register is missing Argus and mis-states the convention
- **Where:** module_05_agents_and_subagents/agents/README.md:7-13 — "West African for stories and building" / register table with Themis only, "not yet versioned"
- **Problem:** (a) `agents/argus.md` exists and the chapter presents Argus as "our code reviewer", but it is not in the register that the chapter says lists "everyone". (b) The chapter table (README.md:519-520) uses "West African (Akan)" for stories and "Yoruba" for building — the register collapses them. (c) The chapter says the register holds "name, job, tools and version" and to bump the version on change, yet the only entry is "not yet versioned" and neither agent file carries a version.
- **Suggested fix:** Add the Argus row; add `# version: 1.0` (a YAML comment, or a line in the body — unknown frontmatter keys are ignored) to both agent files and put 1.0 in the register; align the convention sentence with the chapter table.
- **Confidence:** high

### [INCONSISTENT] Dangling reference "doc 4, Part B"
- **Where:** module_05_agents_and_subagents/exercises/build_custom_subagent.md:182 — "Would this agent work with a local model (doc 4, Part B)?"
- **Problem:** There is no "doc 4" or "Part B" anywhere in the module; the intended target is `docs/agents-local-model.md` ("Running an agent with a local model").
- **Suggested fix:** "(see *Running an agent with a local model* in the Examples step)".
- **Confidence:** high

### [INCONSISTENT] Prerequisite points to install instructions that are not there
- **Where:** module_05_agents_and_subagents/exercises/build_custom_subagent.md:9 — "Claude Code installed (see *Themis in detail*, `../docs/themis-in-detail.md`)"
- **Problem:** `themis-in-detail.md` contains no installation or start-up instructions (it says "How to start it is at the top of this step", i.e. text that exists only in the generated dashboard, course/build_dashboard.py:51). Someone reading the repo on GitHub cannot find how to install Claude Code or Themis from Module 5; the only copy commands in the module are on slides.md:125-129 (macOS/Linux only; "Windows commands: the *Examples* step" — which has a path but no commands).
- **Suggested fix:** Add a short "Install and run" section to themis-in-detail.md (copy commands for macOS/Linux and PowerShell, `/agents` check, example invocation, `claude --agent themis`), and point the prerequisite to the module that covers Claude Code installation.
- **Confidence:** high

### [INCONSISTENT] Broken cross-references from the tracks to earlier modules
- **Where / Problem:**
  - track_a_multiomics_synthesis/README.md:32 — "the provided synthetic generator approach (Module 1 docs, section 3.1)": Module 1 has no `docs/` folder and no section 3.1; the synthetic-data snippet is in module_01…/README.md ≈ lines 1039-1048.
  - track_e_lab_ai_playbook/README.md:61 — "Treat every prompt like a small experiment (Module 2, section 6)": Module 2 has sections 1–5; prompt testing is section 3, "How do I test a prompt?" (module_02…/README.md:648).
  - track_c_pipeline_debugger/README.md:11-12 — "Modules used: … 4 (tools, sandboxing)": the word "sandbox" does not occur in module_04_mcp_and_data/README.md; sandboxed re-runs (Docker `--network none`, etc.) are required by the track (success criterion line 119) but taught nowhere in the course.
  - track_c_pipeline_debugger/README.md:133 — "(Module 1 helpers)": there is one inline function `scrub_paths` in module_01…/README.md:1089, not a helper module that can be imported.
- **Suggested fix:** Replace numeric references with section titles; for Track C either add a short sandboxing how-to (e.g. `docker run --network none -v $PWD:/work:ro …`) to the track README or soften the criterion to "isolated conda env/Docker, network disabled where possible".
- **Confidence:** high

### [INCONSISTENT] "Every track uses all five modules" vs the tracks' own "Modules used" lines
- **Where:** module_06_hackathon_and_projects/README.md:102 — "Every track uses all five modules; only the emphasis differs." (also :126, :325)
- **Problem:** Track A lists modules 2-5; Track B lists 1-3 (explicitly no tools/agents: "never give this pipeline tools with side effects"); Track C 2-5; Track D 2, 4, 5; Track E 1, 2, 3, 5. No track lists all five. In addition, Rule 8 (README.md:248, "Run Themis on your repo before code freeze") requires a cloud agent for Track B teams whose hard requirement is "no cloud API keys present in the environment" (track_b…/README.md:36-37) and whose repo may sit beside confidential PDFs.
- **Suggested fix:** "Each track draws on several modules" + for Rule 8 add "(Track B: run Themis on a clone that contains no documents, or use the local-model version)".
- **Confidence:** high

### [INCONSISTENT] Slide deck learning objectives / rules differ from the chapter
- **Where:** module_05…/slides.md:38-41 lists 4 objectives, self_check.md:9-16 lists 5 (research-mode checking missing from slides; slides also never mention research modes, building-block choice, cloud data flow or deny rules — about half the chapter). module_06…/slides.md:67-73 lists 7 rules; README.md:228-249 has 8 (the "AI use is encouraged, and disclosed" rule is dropped and numbering shifts).
- **Suggested fix:** Sync the lists; add one slide on "What an agent sends to the cloud" with the deny-rule snippet.
- **Confidence:** high

---

## UNSUPPORTED

### [UNSUPPORTED] "Suppressed SREBP2-dependent cholesterol synthesis" after LPS stated as the expected outcome
- **Where:** module_06_hackathon_and_projects/track_d_dendritic_cell_hypothesis/README.md:18-21 — "LPS (TLR4) → NF-κB/IRF programmes, … ceramide accumulation, suppressed SREBP2-dependent cholesterol synthesis, itaconate (`Acod1`) induction"
- **Problem:** Presented as a known prediction without citation, and it conflicts in tone with Track A (track_a…/README.md:16-17), which only says cholesterol biosynthesis "changes". The literature (mostly macrophages, not DCs) is signal- and time-dependent: the TRIF/type-I-interferon/25-hydroxycholesterol arm suppresses SREBP2 and sterol synthesis, whereas MyD88-dependent signalling increases cholesterol/fatty-acid synthesis; TLR4 engages both arms. According to PubMed, Hsieh et al. (Cell Metab 2020, [doi:10.1016/j.cmet.2020.05.003](https://doi.org/10.1016/j.cmet.2020.05.003)) show that "differential reprogramming of lipid composition is mediated by the opposing effects of MyD88- and TRIF-interferon-signaling pathways". Since this README is the seed for teams' "ground truth", a one-directional statement invites a wrong benchmark. (Ceramide accumulation after LPS and `Acod1`/itaconate induction are well supported.)
- **Suggested fix:** "…ceramide accumulation, interferon-dependent remodelling of cholesterol metabolism (the TRIF/IFN arm suppresses SREBP2-driven synthesis, the MyD88 arm promotes it; direction depends on time point — see Hsieh et al., Cell Metab 2020; most data are from macrophages), itaconate (`Acod1`) induction". Also add a caveat that GM-CSF BMDC cultures are a mix of DC-like and macrophage-like cells.
- **Confidence:** medium

---

## MINOR

### [MINOR] `Cer d18:1/16:0` is called "LIPID MAPS shorthand" but is the pre-2020 notation
- **Where:** track_a…/README.md:28, 48; track_d…/README.md:65; exercises list in module_05…/exercises/build_custom_subagent.md:35-36 ("lipid names follow LIPID MAPS shorthand")
- **Problem:** Current LIPID MAPS shorthand (Liebisch et al., J Lipid Res 2020) writes this species `Cer 18:1;O2/16:0`. The `d18:1` form is still what many tools export, so teams will meet both — which matters because Track A requires "normalise to LIPID MAPS shorthand before lookup".
- **Evidence:** https://www.lipidmaps.org/lipid_nomenclature/sphingolipids/ceramide ; https://pubmed.ncbi.nlm.nih.gov/33037133/
- **Suggested fix:** "`Cer 18:1;O2/16:0` (older style: `Cer(d18:1/16:0)`)" and name a parser (e.g. Goslin / `pygoslin`) in Pitfalls.
- **Confidence:** high

### [MINOR] Telemetry sentence slightly imprecise
- **Where:** module_05…/README.md:434-437 — "Claude Code also sends usage statistics and error reports by default; environment variables such as `DISABLE_TELEMETRY=1` or `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1` switch that off"
- **Problem:** Variable names are correct. But `DISABLE_TELEMETRY` only stops usage metrics; error reports need `DISABLE_ERROR_REPORTING=1` (and are on by default only for Pro/Max/Ultra sign-ins; off on Bedrock/Vertex/Foundry). `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1` covers both.
- **Evidence:** https://code.claude.com/docs/en/data-usage (Telemetry services; Default behaviors by API provider)
- **Suggested fix:** "…`CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1` switches both off (`DISABLE_TELEMETRY=1` stops only usage metrics, `DISABLE_ERROR_REPORTING=1` only error reports)."
- **Confidence:** high

### [MINOR] "It behaves the same way every time" overstates determinism
- **Where:** module_05…/README.md:175-176 — "Its instructions are fixed… so it behaves the same way every time, for every lab member"; :183 "the audit you run today is the same audit a colleague runs next month"
- **Problem:** Same instructions ≠ same behaviour: output varies run to run, and both agent files use `model: inherit`, so the model depends on each person's session. The module's own mini-experiment measures run-to-run disagreement (self_check.md:83-88). Also not mentioned: subagents do load the project/user `CLAUDE.md` by default, so "fresh context" is not literally empty and results differ between projects.
- **Evidence:** https://code.claude.com/docs/en/sub-agents (CLAUDE.md inherited by default; `omitClaudeMd`; model resolution order)
- **Suggested fix:** "…so everyone starts from the same instructions (results still vary a little between runs and models — the self-check measures how much)". Consider pinning `model:` in the agent files for comparability and saying so.
- **Confidence:** high

### [MINOR] Anatomy comments are narrower than the current spec; useful fields not mentioned
- **Where:** module_05…/README.md:213-216 — "`name: themis   # lowercase, hyphens`", "`model: inherit   # or a specific model`"
- **Problem:** Still valid and good practice, but the current docs list many more fields relevant to the chapter's own safety advice: `maxTurns` (a built-in circuit breaker — the chapter recommends step limits at :359 but never says how), `disallowedTools`, `permissionMode`, `omitClaudeMd`. Model values are `sonnet`/`opus`/`haiku`/full ID/`inherit`. Also worth one clause: omitted `tools` now inherits the parent's tools *including MCP tools*.
- **Evidence:** https://code.claude.com/docs/en/sub-agents (frontmatter table)
- **Suggested fix:** Add `maxTurns: 40   # stop after this many steps` to the anatomy block and to themis.md/argus.md; mention `claude --agent <name>` and `@agent-<name>`.
- **Confidence:** high

### [MINOR] Themis "stale project log" check and planted problem #10 are not reliably detectable
- **Where:** module_05…/agents/themis.md:112-116 — "Compare the most recent dated entry… (Glob returns results sorted by modification time)"; self_check.md:105 — "add a code file newer than the last `0_PROJECT.md` log entry"
- **Problem:** Glob gives an *ordering*, not dates, and Themis has no tool that returns a timestamp; after `git clone` or a folder copy (which the experiment requires, self_check.md:92) all mtimes are the copy time. The check can at best yield "❓ Unsure", so recall on problem 10 is structurally ~0 — fine as a teaching point, but the answer key should say so.
- **Suggested fix:** Note in self_check that this item tests a tool limitation; or relax the Themis rule to compare dated log entries with dates found *in* files (headers, changelogs).
- **Confidence:** medium

### [MINOR] Themis mentions 0_GETTINGSTARTED formats that the template does not ship
- **Where:** module_05…/agents/themis.md:120-121 — "Multiple format versions of `0_GETTINGSTARTED` (e.g. `.md`, `.html`, `.pdf`)"
- **Problem:** The ENCORE template ships `.docx`, `.html`, `.tex`, `.txt`. Also self_check.md:104 asks learners to "remove the environment file (`renv.lock`/`environment.yml`)", but the template root contains neither, so on a fresh template copy there is nothing to remove.
- **Evidence:** https://github.com/EDS-Bioinformatics-Laboratory/ENCORE (root listing)
- **Suggested fix:** "(e.g. `.docx`, `.html`, `.tex`, `.txt`)"; reword the planted problem as "make sure no environment file exists (remove it if your copy has one)".
- **Confidence:** medium-high

### [MINOR] Pydantic schema comment promises a constraint the type does not enforce
- **Where:** track_d…/README.md:60 — `evidence: list[str]   # citation keys / pathway IDs (required, ≥1)`
- **Problem:** `list[str]` accepts `[]`; teams copying the schema get no "≥1" check, undermining the "0 unresolvable citations" criterion (an empty list has none).
- **Suggested fix:** `evidence: list[str] = Field(min_length=1)`; likewise note "1–3" on `hypotheses`.
- **Confidence:** high

### [MINOR] Ollama default context described as "often 4,096" without the new VRAM tiers
- **Where:** track_b…/README.md:88-89 — "Ollama's default context is small (often 4,096 tokens)"
- **Problem:** Still right for typical laptops, but current Ollama picks 4k / 32k / 256k by available VRAM and it can be set globally with `OLLAMA_CONTEXT_LENGTH`. The advice (set `num_ctx`, check `ollama ps`) is correct.
- **Evidence:** https://docs.ollama.com/context-length
- **Suggested fix:** "4,096 tokens on machines with < 24 GB VRAM; more on bigger GPUs — check with `ollama ps`".
- **Confidence:** medium

### [MINOR] "ChatGPT custom instructions" for a lab-wide standing instruction
- **Where:** track_e…/README.md:42-44 — "a short text for ChatGPT custom instructions, a Claude Project or a Gemini Gem that the whole lab can copy"
- **Problem:** Fine as written (the heading "In the chat apps you already use" exists at module_03…/README.md:169). Only note: the track lists Modules 1, 2, 3, 5 but its recipe list includes "writing a ggplot script" and "(in English and Dutch)" — the Dutch requirement appears nowhere else in the course; keep only if the lab is Dutch-speaking.
- **Confidence:** low

---

## Unverified

- **Watermark sentence in Rule 5** (module_06…/README.md:240-241: "Text from Claude, Gemini and (in the EU) ChatGPT may carry an invisible watermark anyway (Module 1)"). Consistent with Module 1 (module_01…/README.md:1566-1596). A search confirmed Anthropic's worldwide text watermark tied to EU AI Act Art. 50 from 2 Aug 2026 (thenextweb.com/news/anthropic-watermarks-claude-output-eu-ai-act-article-50) but did **not** confirm that it is "based on SynthID-Text" nor the existence of OpenAI's "textGrain" (Oct 2026). The ChatGPT part of the sentence therefore rests on an unverified Module 1 claim — the Module 1 auditor should check it.
- **Exact Ollama commands for Claude Code** (`ollama launch claude`, minimum version, 64k recommendation): `docs.ollama.com` is outside this session's allowed network domains; facts come from search summaries of ollama.com/blog/claude and docs.ollama.com/integrations/claude-code. Re-check before printing commands in the course.
- **`ollama` Python API details in subagent.py** (passing Python functions as `tools`, `reply.message.tool_calls`, `{"role": "tool", "tool_name": …}`): matches the current official tool-calling docs per search summary; the script was not executed (no Ollama here).
- **Model tags** `qwen2.5:14b`, `qwen2.5-coder:14b`, `llama3.1:8b`, `nomic-embed-text`, `mxbai-embed-large`: all existed with tool-calling support (first three) as of my knowledge; ollama.com library not reachable to re-confirm. Note these are 2024 models — by Dec 2026 newer tool-capable models are likely better defaults for the agent tracks.
- **Hackathon etymology** (README.md:94-98: OpenBSD and Sun, 1999, "a few days later"): matches the Wikipedia article as I know it (OpenBSD 4 June 1999; Sun at JavaOne 15-19 June 1999 — about 11 days, so "a couple of weeks later" is more exact); not re-fetched.
- **AutoGPT / Russell & Norvig / ReAct (Yao et al. 2023)** history in module_05…/README.md:72-84 and slides.md:54: consistent with my knowledge (AutoGPT released 30 March 2023; AIMA 1st ed. 1995; ReAct arXiv Oct 2022, ICLR 2023); not re-fetched.
- **Mythology table** (Themis, Argus Panoptes, Mnemosyne, Thoth, Ma'at, Anansi incl. hornets/python/leopard/fairy and Nyame, Ogun, Huginn & Muninn): matches standard accounts from memory; not searched.
- **Feasibility of public lipidomics data for DCs** (README.md:70-71): the course only says "search …"; no accession is given anywhere in Module 6, so nothing to verify — but that is itself a risk: no track names a single concrete GEO/MetaboLights accession, and matched RNA-seq + lipidomics from the *same* DC perturbation (Track A's input) is rare in public repositories. Recommend the organisers pre-select and list 1-2 verified accessions (or ship a synthetic pair) rather than leaving it to "one person per team… the week before".

## Verified OK

- **Subagent file format**: Markdown + YAML frontmatter; `name` and `description` required; `tools` comma-separated allowlist; omitted `tools` inherits all tools; `model: inherit` valid. `agents/themis.md`, `agents/argus.md` and the exercise skeleton are valid subagent files. (code.claude.com/docs/en/sub-agents)
- **Locations and precedence**: `~/.claude/agents/` (user) and `<project>/.claude/agents/` (project); project wins on name collision; `/agents` exists. (same)
- **Fresh, isolated context; only the result returns to the main conversation**; description drives automatic delegation. (same)
- **"The Claude Agent SDK reads the same files"**: SDK loads `.claude/agents/` by default unless `settingSources` is overridden. (code.claude.com/docs/en/agent-sdk/claude-code-features)
- **Deny-rule syntax** `Read(./Data/**)`, `Edit(./Data/**)`, `Read(./.env)`, `Read(**/*secret*)`, `Bash(git push:*)`, `Bash(curl:*)` — all valid (`:*` is an accepted trailing-wildcard form); `.claude/settings.json` is the right, committable file. (code.claude.com/docs/en/permissions)
- **`DISABLE_TELEMETRY`, `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC`** exist with the described purpose. (code.claude.com/docs/en/data-usage)
- **ENCORE**: van Kampen et al., *Nat Commun* 15, 8117 (2024), doi:10.1038/s41467-024-52446-8; "ENhancing COmputational REproducibility"; template root has `Data`, `Manuscript`, `Processing`, `ProjectDocumentation`, `Sharing`, `.navigate`, `README.md`, `0_PROJECT.md`, `2_CITATION.md`, `3_LICENSE.md`. (github.com/EDS-Bioinformatics-Laboratory/ENCORE)
- **Cross-references that do resolve**: ReAct in Module 2 (module_02…/README.md:401, 539); plan mode in Module 4 (module_04…/README.md:313); "In the chat apps you already use" (module_03…/README.md:169); five-part prompt and chain-of-thought in Module 2; Module 1/2 exercise scripts exist.
- **DC biology** (M6 README §1, slides, Track A/B/D backgrounds): LPS→TLR4; NF-κB/IRF programmes; maturation markers CD40/CD80/CD86/IL-12 (`Il12b`); CCR7 up-regulation and CCL19/CCL21-guided migration via lymphatics to the draining node, T-cell-zone positioning, conduit network; `Ptgs2`→prostaglandins; `Sptlc2` (SPT) and `Cers6` (C16-ceramide synthase) ↔ ceramides, e.g. ↑`Cers6` with ↑Cer(d18:1/16:0) is a correct enzyme–product pairing; `Hmgcr`/SREBP2 ↔ sterols; `Acod1`→itaconate; R848→TLR7/8, poly(I:C)→TLR3, CpG→TLR9; myriocin inhibits SPT, statins inhibit HMGCR; "Ceramides [SP02]" is the correct LIPID MAPS class code. All standard.
- **Pipeline facts** (Track C): `.nextflow.log`, `work/<hash>/.command.{err,out,sh}`, exit 137 = killed/out-of-memory, `.snakemake/log/*.snakemake.log` — correct.
- **Track B settings**: Streamlit `[browser] gatherUsageStats = false` in `.streamlit/config.toml` is correct; Ollama binds to 127.0.0.1 by default; `ollama ps` shows the allocated context.
- **Statistics**: 18/20 → 95% CI "roughly 68–99%" (self_check.md:68) matches the exact Clopper–Pearson interval (68.3–98.8%). Judging weights sum to 100%. Exercise timing parts sum to the stated 75 min; the 7 planted problems match the list.
