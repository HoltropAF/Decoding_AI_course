# Fix log: Module 3 (Skills & Standards) and Module 4 (MCP & Data)

Fixer run 2026-12-27. Audit file: audit/details/modules_3_4.md (30 findings: 9 ERROR, 6 STALE, 7 INCONSISTENT, 8 MINOR).
Result: 29 fixed, 1 partly fixed (figure text, see MINOR 3). Nothing committed, dashboard not rebuilt.

## How things were re-verified today

- Fetched live: code.claude.com/docs/en/{mcp,permissions,permission-modes,memory,skills}; the filesystem and fetch
  server READMEs and the root README of modelcontextprotocol/servers; blog.modelcontextprotocol.io/posts/2026-07-28/.
- Registries: PyPI `mcp` 2.4.1, `mcp-server-fetch` 2026.12.25; npm `@modelcontextprotocol/server-filesystem` 2.6.0;
  Docker Hub `mcp/filesystem` (tags `latest` pushed 2025-06, `1.0.2` pushed 2025-09: the image lags the npm package).
- Local tests in <scratch>/m34/ (throwaway venv, Python 3.13, mcp 2.4.1, requests 2.34.2):
  - `pathway_server.py` imports; started over stdio by the SDK's own client; `initialize` answered
    (server name `pathway-lookup`); `tools/list` returns one tool `search_reactome_pathways` with the expected schema.
  - Against a local stand-in for Reactome (my own fake HTTP server, reached via `REACTOME_BASE_URL`): a hit returns
    `[{"id": "R-MMU-380108", "name": "Chemokine receptors bind chemokines"}]` with the highlight markup stripped;
    a 404 returns `[]`. So the env vars, the 404 branch and the HTML stripping work.
  - Claude Code 2.1.358 `claude mcp list` on the new sample config copied to `.mcp.json`: parses, `_comment` accepted,
    servers "Pending approval", one warning (missing `LAB_METADATA_READONLY_TOKEN`, intended).
  - `npx -y @modelcontextprotocol/server-filesystem@2.6.0 --read-only --confine-roots <dir>`: starts, lists exactly the
    10 read tools.
  - `uvx mcp-server-fetch==2026.12.25 --help`: pin syntax works; `--allowed-hosts HOST [HOST ...]` confirmed.
- NOT run (say so honestly):
  - **No live request to Reactome**: reactome.org is blocked from this session (proxy 403). The real response shape
    of `/search/query` (`results[].entries[].stId/name`, highlight `<span>` in names, 404 on no hit) is from memory and
    from the audit, and my fake server was built to that same assumption. The tool is therefore described as what the
    endpoint is, a text search, and the chapter's "Going further" tells learners that the live call was not tested.
  - No Docker daemon: the `docker run … mcp/filesystem:1.0.2` line was not executed (tag existence checked on Docker Hub).
  - The server was not run inside an interactive Claude Code session (only `claude mcp list`).
  - Which roots Claude Code really sends to a stdio server was not observed; the text says "may".

## Audit findings, one line each

### ERROR
1. Minimal MCP server no longer imports — **fixed**. Rewritten for SDK 2.x (`from mcp.server.mcpserver import MCPServer`)
   in README, slides and the new real file `module_04_mcp_and_data/mcp_servers/pathway_server.py`; version stated.
2. `claude mcp add` described as user-scoped — **fixed**. README part 2 now explains local (default), `--scope project`
   (`.mcp.json`, approval prompt for colleagues) and `--scope user`.
3. README's own `claude mcp add` example not read-only / not confined — **fixed**. Now
   `…server-filesystem@2.6.0 --read-only --confine-roots …` with a paragraph on what each of the three details does.
4. "Same `mcpServers` structure everywhere" — **fixed**. README and the config `_comment` now say the sample is for Claude
   Code's `.mcp.json`; VS Code uses a `servers` key; Claude Desktop takes local servers in its file and remote ones via
   Connectors ("copy the pattern, not the file").
5. Exercise step 5 cannot work (deny rules never created; Docker needed; pending approval) — **fixed by replacement**.
   The exercise is now a reading practice (direction B); the missing `.claude/settings.json` is the gap learners are
   asked to find. The optional "Going further" mentions the deny rules, the approval and what needs Node/Docker.
6. `Write(Data/**)` does nothing; "cannot be used for writes" overstated — **fixed**. Rule removed from the example,
   new paragraph explains: `Write(...)` matches nothing, file rules don't bind a server's tools (`mcp__server__tool`
   rules do), best-effort for shell, sandbox for OS-level enforcement, deny rules hold in every mode. Slides aligned.
7. Safety claims assuming approval prompts and read-only plan mode — **fixed**. Plan-mode tip reworded ("a habit, not a
   lock"); the fetch-server Pause-and-think now distinguishes manual and auto mode (auto = starting mode, Dec 2026) and
   notes the example only denies `Data/`; chapter summary no longer says "none of them depends on the model".
8. "A read-only connection really can't change your files" — **fixed** (It's okay box reworded as the audit suggested).
9. Reactome tool is a search, not a membership lookup — **fixed as far as possible without the live API**. Tool renamed
   `search_reactome_pathways`, docstring says "text search … not a complete list", 404 handled as empty list, HTML
   stripped. Not switched to the mapping endpoint because that could not be tested either (see Still uncertain).
   The Pause-and-think now uses the honest docstring as the teaching point.

### STALE
1. "MCP servers work the same way: their list of tools is always there" — **fixed** (M3 README: names only, description
   loaded on search; M4 Pause-and-think not burdened with it).
2. "Read-only comes from the mount, not from the server" — **fixed**. `--read-only` taught as the server-side wall, mount
   as the second; self-check Q3 rewritten (three ways); slides show both. Docker sample keeps the mount as its
   guarantee because the published image (2025) may predate the flag; the text says so.
3. Web-fetch allow-listing — **fixed**. Sample config pins `mcp-server-fetch==2026.12.25` and uses `--allowed-hosts`
   with three hosts; README part 3 points to it.
4. MCP history stops at Dec 2025 — **fixed** (one passage on the July 2026 revision, with link).
5. `AGENTS.md` / `.cursorrules` — **fixed** (table says `.cursor/rules`; text says Claude Code reads `AGENTS.md` when
   there is no `CLAUDE.md`, and recommends an `@AGENTS.md` import instead of two copies).
6. Lipid shorthand `Cer d18:1/16:0` — **fixed** in templates/CLAUDE.md (`Cer 18:1;O2/16:0`, older form named);
   template version bumped to 1.0.1. course/glossary.md is outside my files (see below).

### INCONSISTENT
1. Lipid annotation level names — **fixed** (skill, explainer page and template now all say species level `PC 34:1` /
   molecular species level `PC 16:0_18:1`).
2. `pathway-lookup` three different things — **fixed**. File exists at `mcp_servers/pathway_server.py`; config points to
   `mcp_servers/pathway_server.py`; code reads the two env vars the config sets (`REACTOME_BASE_URL`,
   `REQUEST_TIMEOUT_SECONDS`); `ENSEMBL_BASE_URL` and "Ensembl" dropped; register command in Going further uses the
   same path and name.
3. Self-check "in one of your projects" vs exercise — **fixed** (m3-0 reworded: own standing instructions, or a
   `CLAUDE.md` in a scratch project with public or synthetic data only).
4. Skill frontmatter in slides / "one-line description" — **fixed** (slide matches README; README says "short
   description (a sentence or two)").
5. clean-commits "red flags" — **fixed** (step 5 and the explainer page now refer to the *Never* list).
6. Skill explainer pages promise more than the SKILL.md — **fixed** by aligning the two docs pages to the files
   (omics: caveats/alternative explanations/"never present a hypothesis as a result"; research review: ends with
   "what must be resolved", suggestions marked to check, no "groups").
7. "Client" never introduced; stale slide note; objectives/titles out of sync — **fixed**. Host/client/server row in the
   vocabulary table (+ speak text); self-check Q1 and misconception row use "host"; slide note rewritten and a
   permissions bullet added; both modules' slides now list 5 objectives; M3 slide title is "Skills & Standards".

### MINOR
1. Sample config: unset token sent literally, `_comment` tolerated — **fixed** (`_comment` says so and marks
   `lab-metadata-api` as invented, "delete it").
2. "Tool poisoning" includes tool results — **fixed** (README separates tool poisoning from prompt injection via
   results; self-check Q4 and the slides' risk row likewise).
3. CLAUDE.md layering list — **partly fixed**. Added `.claude/rules/*.md`; subfolder wording ("once the agent works on a
   file in that subfolder"); prose now says "the project's `CLAUDE.md` is read in again". NOT changed: the figure's alt
   and speak text still say "the CLAUDE.md files are read in again" and mention "memory notes" without explanation
   (the SVG lives in figures/, outside my files; changing only the alt text would make it disagree with the drawing).
   Auto memory is not explained; adding it would be new content rather than a fix.
4. Skills section incomplete — **fixed** (personal `~/.claude/skills/`, pointer to optional header settings incl.
   manual-only, "the Claude apps can load skills as well").
5. `nextflow -profile test` — **fixed** (`nextflow run main.nf -profile test -stub-run`).
6. GLP date — **fixed** ("published in 1978").
7. Docker snippets differ / unpinned — **fixed** (one `--mount …,dst=/projects/…,readonly` form in README, slides and
   config; `mcp/filesystem:1.0.2` everywhere). `--user` hint for Linux not added (would need a Docker test).
8. Rules of thumb stated as fact — **fixed** (README and Pause-and-think now say experience and vendor guidance;
   self-check Q3 softened; Q4 "let a hook remind the model … can't force a skill to load").

### New since the audit (checked as asked)
- `skills/wrap-up/SKILL.md` + `docs/skill-wrap-up.md`: frontmatter valid (name = folder, name/description only),
  doc and file agree. One change: the example decision in step 4 was course-internal ("we teach plan mode in
  Module 2 because…"); replaced by a lab example so the skill makes sense when copied into another project.
- "In practice: give every new chat a running start" box (M3 README): consistent with the skill and with the
  `@file` import syntax in the Claude Code memory docs; no change needed.

## Other changes (directions A and B)

- **M4 exercise** replaced: "Exercise: read a configuration before you trust it" (about 20 min, no installation):
  per server what can it read / could it change anything / where does the data go; hold against the security
  checklist; find the gap (no deny rules, the app's own tools can still read `Data/raw/`); three questions back to the
  colleague; same three questions for a connector in the learner's own chat app. Hidden "what we found" answer.
  Real installation is a short optional "Going further" paragraph. The old separate "No-code version" is gone because
  the whole exercise is now no-code. The security checklist in part 3 (7 items, legacy tick keys) is untouched.
- **M4 self-check**: objective 2 "Configure" → "Read an MCP configuration…"; Done-when m4-0 and m4-1 reworded (same
  count, order and IDs; old texts were "A working read-only MCP configuration in a scratch project" and "A documented
  failed write attempt"); mini-experiment now needs only a chat assistant and a browser (memory vs web search on,
  4 genes minimum, note that mouse pathways are mostly inferred); one misconception row added.
- **M4 chapter**: "In this chapter" box (time 40 + 20 + 10–30 min; nothing to install); Good-to-know box; part 2 framed
  as "so you can read one"; AI-researched box dated December 2026 for the commands and versions; one optional pointer
  to *Local models, one step further* in the read-only-is-not-private box (the only local-model pointer in M4).
- **M3 exercise** replaced: "Exercise: review a rule file, then write your own" (about 20 min): thirty-second test on
  three template rules, find the request that should be a guarantee, write 5–10 standing instructions in the chat
  assistant, test in a new chat. Hidden answer added. The Claude Code route (scratch ENCORE copy, skill, ROADMAP +
  wrap-up) is now the optional "Going further" paragraph. The `**Done when**` line is unchanged.
- **M3 self-check**: Done-when m3-0 reworded (same ID); mini-experiment runs in a chat assistant (with/without
  standing instructions; coding-agent variant mentioned as an alternative); heading now "do standing instructions
  change behaviour?"; `**Question.**` line reworded.
- **M3 chapter**: time and "You need" updated (nothing to install). No Ollama content existed in either module.
- Slides of both modules follow the new exercises, objectives, code and done-when lines.
- sample_mcp_config.json rewritten (still valid JSON, still four servers with the same names).

## Needs change elsewhere

- `course/build_dashboard.py`: (a) register the new file, e.g. add `("The pathway server (Python)",
  "mcp_servers/pathway_server.py")` to m4 `materials`, and consider putting `mcp_servers/sample_mcp_config.json` in m4
  `exercise_files` so the Exercise step shows the file the exercise is about (M3 does this with the template);
  (b) `M4_INTRO` still fits, but "the small Reactome lookup server" could read "the small Reactome search server";
  (c) m3/m4 `"time": "~2 h"` is now too high (about 1–1.5 h each); (d) `M3_INTRO` is fine.
  Then rebuild the dashboard (not done here, as instructed).
- `module_05_agents_and_subagents/README.md` ~line 455: deny list still contains `"Write(./Data/**)"`, which matches
  nothing (keep `Edit(./Data/**)`); ~line 427 "start in plan mode (Module 2)" and Module 2 ~line 529–530 "plan mode …
  the AI can read your files but not change them" present plan mode as read-only: not a hard guarantee (shell commands
  can change files; plan mode is not always in the Shift+Tab cycle). Module 5 line ~205 "(Module 4's …)" guarantee
  wording should match Module 4's new, more careful text.
- `module_06_hackathon_and_projects/track_a_multiomics_synthesis/README.md` lines 39 and 81 say "FastMCP"; in SDK 2.x
  the class is `MCPServer` (`from mcp.server.mcpserver import MCPServer`), or pin `mcp<2`. Line ~48 uses
  `Cer d18:1/16:0` (old shorthand). Its starting point is now `mcp_servers/pathway_server.py`, whose tool is called
  `search_reactome_pathways` and is a text search; Track A's `pathways_for_gene` needs a real membership endpoint.
- `course/glossary_details.md` line 459 uses the old tool name `reactome_pathways_for_gene` in an example (harmless,
  but no longer the name in Module 4). `course/glossary.md` ~line 132: old lipid shorthand (from the audit).
- `course/facilitator_guide.md` lines 73–77 (Module 4): still lists `pip install "mcp[cli]"` and a demo of "`/mcp`
  listing tools, then a failed write attempt"; should follow the new reading exercise (demo optional).
- `figures/context_layers.svg` and its alt/speak text in M3 README: "MCP tools" list and "CLAUDE.md files are read in
  again" are slightly ahead of the facts (tool names only; root file only). Left as is, see MINOR 3.
- Repository tests currently fail for reasons outside my files (a link to the removed
  `module_01_foundations_and_privacy/exercises/test_ollama_local.py`, and `build_dashboard.py` m1 `exercise_files`
  pointing at it). `build_module()` for m3 and m4 runs cleanly and all relative links in my two modules resolve.

## Still uncertain (hedged in the text)

- Reactome `/search/query` live behaviour (response shape, 404 on no hit, markup in names): not testable here.
  Someone with access should run `search_reactome_pathways("Ccr7")`, `("Cd86")`, `("Sptlc2")` once and compare with
  the gene pages; if a true membership lookup is wanted, add a second tool on the mapping endpoint after testing it.
- Whether the Docker Hub image `mcp/filesystem:1.0.2` knows `--read-only` (text says it "may not"; the sample relies
  on the mount instead) and whether an image from 2025 still talks to a current client after the July 2026 spec
  revision (the chapter warns in general terms that old and new may need an update).
- Roots: that Claude Code hands its working folder to a stdio server as a root (text says "may").
- Claude Desktop details (local servers in the file, remote via Connectors): from Anthropic support pages via search
  and secondary sources, not tested. VS Code: one search result says workspace `.vscode/mcp.json` is being superseded
  by a portable `.mcp.json`; the text only claims the `servers` key and "its own way of asking for secrets".
- "Most mouse pathways in Reactome are inferred from the human ones" (self-check M4): from general knowledge of
  Reactome's orthology inference, not re-fetched (reactome.org blocked).
- Lipid shorthand `Cer 18:1;O2/16:0` and the level names: taken from the brief's shared facts (Liebisch et al. 2020),
  not re-read in the paper.
- Unchanged and still unverified from the audit's list: "Several of those connectors are built on MCP", "within a year
  OpenAI, Google and Microsoft had adopted it".
