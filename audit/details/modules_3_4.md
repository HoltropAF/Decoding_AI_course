# Audit: Module 3 (Skills & Standards) and Module 4 (MCP & Data)

Audited 2026-12-27, read-only. All 16 assigned files read in full.
Paths are relative to `/home/user/Decoding_AI_course`.

**How things were checked**

- Official docs fetched live: `code.claude.com/docs/en/{mcp,skills,memory,permissions,permission-modes}`, the `modelcontextprotocol/servers` READMEs (root, filesystem, fetch), the MCP blog (2026-07-28 release, 2025-12-09 AAIF post), the MCP Python SDK v2 migration guide, the ENCORE GitHub README, PubMed.
- Local tests in the scratchpad (nothing in the repo touched):
  - Claude Code 2.1.358 `claude mcp list` against a copy of `sample_mcp_config.json` as `.mcp.json`.
  - `pip install "mcp[cli]"` (installs 2.4.1) and `"mcp[cli]<2"` (1.30.0), then the course's import line.
  - `@modelcontextprotocol/server-filesystem@2.6.0` driven by a hand-written JSON-RPC client to test Roots, `--read-only` and `--confine-roots`.
- **Not reachable from this session** (network allow-list): `reactome.org`, `modelcontextprotocol.io`, `agentskills.io`, `code.visualstudio.com`, `pmc.ncbi.nlm.nih.gov`. Docker daemon not available. Claims depending on those are marked medium confidence or listed under Unverified.

Counts: ERROR 9 · STALE 6 · INCONSISTENT 7 · UNSUPPORTED 0 · MINOR 8

---

## ERROR

### [ERROR] The minimal MCP server no longer imports with the install command the course gives
- **Where:** module_04_mcp_and_data/README.md:214-216 (`# pathway_server.py – pip install "mcp[cli]" requests` / `from mcp.server.fastmcp import FastMCP`); same import in module_04_mcp_and_data/slides.md:86
- **Problem:** `pip install "mcp[cli]"` now installs the 2.x SDK (2.4.1 today), where `FastMCP` was renamed `MCPServer` and moved. The code as printed fails on the first line. This breaks the stretch exercise (README:463), the self-check mini-experiment (self_check.md:95) and Track A's starting point.
- **Evidence:** Tested locally: `ModuleNotFoundError: No module named 'mcp.server.fastmcp'. This is mcp 2.x, where FastMCP was renamed to MCPServer (from mcp.server.mcpserver import MCPServer) ... or pin 'mcp<2'`. With `"mcp[cli]<2"` (1.30.0) the import works. Migration guide: https://py.sdk.modelcontextprotocol.io/v2/migration/ (v1.x still gets security fixes). A v2 rewrite (`from mcp.server.mcpserver import MCPServer`; `mcp = MCPServer("pathway-lookup")`; `@mcp.tool()` and `mcp.run()` unchanged) started and answered `initialize` over stdio in my test.
- **Suggested fix:** Either pin: `pip install "mcp[cli]<2" requests` (quickest, keeps code as is), or update to v2: `from mcp.server.mcpserver import MCPServer` / `mcp = MCPServer("pathway-lookup")` and say "written for mcp 2.x". Update README, slides and Track A together. Whichever is chosen, state the version in the comment line.
- **Confidence:** high

### [ERROR] `claude mcp add` is described as user-scoped; its default scope is `local`
- **Where:** module_04_mcp_and_data/README.md:173-177 ("Project-scoped servers live in `.mcp.json` in the project root (shareable via git); user-scoped servers are added with the command line: `claude mcp add encore-docs -- npx …`")
- **Problem:** Without `--scope`, `claude mcp add` uses **local** scope: private to you, current project only, stored in `~/.claude.json`. User scope (all your projects) needs `--scope user`; `--scope project` writes `.mcp.json`. A learner following the text will expect the server in every project and not find it.
- **Evidence:** https://code.claude.com/docs/en/mcp (scope table: "Local (default) | Current project only | … | `~/.claude.json`"; Project → `.mcp.json`; User → all projects).
- **Suggested fix:** "Servers can be added from the command line. By default they are *local*: only for you, only in this project. Add `--scope project` to write them to `.mcp.json` (shared via git) or `--scope user` to have them in all your projects." Same applies to README:235 and slides.md:102.
- **Confidence:** high

### [ERROR] The README's own `claude mcp add` example is not read-only and (probably) not limited to the two folders
- **Where:** module_04_mcp_and_data/README.md:177 (`claude mcp add encore-docs -- npx -y @modelcontextprotocol/server-filesystem ./ProjectDocumentation ./Processing`)
- **Problem:** Two things, in a chapter whose message is "read-only, narrow folders":
  1. Run this way (no Docker mount, no flag) the server exposes all eight write tools (`write_file`, `edit_file`, `delete_file`, …) on those folders. The caveat only appears 15 lines later and only for the Docker config.
  2. The filesystem server honours MCP **Roots**: if the client supplies roots, they *replace* the command-line directories. Claude Code serves `roots/list` (its launch directory), so the server's allowed directory most likely becomes the whole project, including `Data/`.
- **Evidence:** Filesystem README: "Roots notified by Client to Server, completely replace any server-side Allowed directories when provided"; flags `--read-only` and `--confine-roots` exist (https://github.com/modelcontextprotocol/servers/tree/main/src/filesystem). Local test with server 2.6.0: started with `fs/allowed`, client root `fs` → `list_allowed_directories` returned `fs` ("from the client's Roots, which replaced the command-line directories"); with `--confine-roots` it stayed `fs/allowed`; with `--read-only` only the 10 read tools were listed. Claude Code docs: "`roots/list` is served outside the cloud" (https://code.claude.com/docs/en/mcp). Point 1 is certain; point 2 server side is tested, the exact roots Claude Code sends were not observed end-to-end.
- **Suggested fix:** `claude mcp add encore-docs -- npx -y @modelcontextprotocol/server-filesystem@<version> --read-only --confine-roots ./ProjectDocumentation ./Processing`, and one sentence explaining both flags. Add `--read-only` to the Docker variants too (belt and braces).
- **Confidence:** high (write tools) / medium (roots widening in Claude Code)

### [ERROR] "Most applications accept the same `mcpServers` JSON structure" is wrong for VS Code and only partly true for Claude Desktop
- **Where:** module_04_mcp_and_data/README.md:185-186 ("Most applications accept the same `mcpServers` JSON structure (`claude_desktop_config.json`, VS Code `mcp.json`, and so on)."); mcp_servers/sample_mcp_config.json:4 ("or merge the mcpServers block into claude_desktop_config.json / your client's MCP config")
- **Problem:**
  - VS Code's `.vscode/mcp.json` uses a top-level `servers` key (plus `inputs` and `${input:…}`/`${env:…}` for secrets), not `mcpServers`. A file with `mcpServers` is ignored.
  - Claude Desktop's `claude_desktop_config.json` takes local stdio servers; remote servers (`"type": "http"`, like `lab-metadata-api`) are added through Settings → Connectors, not the JSON file. The `${PWD}`/`${VAR}` expansion the sample relies on is a Claude Code feature, and the relative path `tools/mcp/pathway_server.py` has no project root to resolve against in Desktop.
- **Evidence:** VS Code MCP configuration reference (https://code.visualstudio.com/docs/copilot/reference/mcp-configuration, via search; page itself not fetchable from this session). Claude Code docs describe `${VAR}` expansion as a `.mcp.json` feature (https://code.claude.com/docs/en/mcp). Claude Desktop HTTP limitation from secondary sources only (IBM docs, forum posts) → medium.
- **Suggested fix:** "The sample is written for Claude Code's `.mcp.json`. Other apps use the same ideas but not the same file: VS Code uses a `servers` key and `${input:…}` for secrets; Claude Desktop accepts local (stdio) servers in `claude_desktop_config.json` with absolute paths and adds remote ones under Connectors." Adjust the `_comment` line likewise.
- **Confidence:** high (VS Code) / medium (Claude Desktop details)

### [ERROR] Exercise step 5 cannot work as written: the deny rules are never created
- **Where:** module_04_mcp_and_data/README.md:449-462 (step 1 "Copy `mcp_servers/sample_mcp_config.json` to `.mcp.json` …"; step 5 "Ask it to read something in `Data/raw/`. Confirm it is refused (… denied for the built-in tools)."); slides.md:150-153
- **Problem:** No step tells the learner to create `.claude/settings.json` with the deny rules from README:301-307. Without it Claude Code's built-in Read tool reads `Data/raw/` without even asking (reads inside the working directory need no approval), so the learner sees the opposite of what the exercise promises. Further gaps in the same exercise:
  - `.mcp.json` servers show as "Pending approval" until approved in an interactive session; not mentioned.
  - The `encore-docs-readonly` server needs Docker and the `mcp/filesystem` image, but the chapter header says Docker is optional (README:26). There is no non-Docker fallback for the exercise's core server.
  - `docker --mount type=bind` fails if a source path is missing, so `0_PROJECT.md`, `ProjectDocumentation/` and `Processing/` must all exist.
- **Evidence:** https://code.claude.com/docs/en/permissions ("Read-only | File reads, Grep | No [approval], within the working directory"). Local `claude mcp list` on the sample: all four servers "⏸ Pending approval (run `claude` here and approve when asked)".
- **Suggested fix:** Add step 1b: "Create `.claude/settings.json` with the allow/deny block from *Permissions in the application*." Add to step 2: "approve the project servers when asked". Offer a no-Docker variant (`npx -y @modelcontextprotocol/server-filesystem --read-only --confine-roots ./ProjectDocumentation ./Processing`) and say which steps need Docker.
- **Confidence:** high

### [ERROR] `Write(Data/**)` deny rule does nothing; "cannot be used for writes" overstates what the rules cover
- **Where:** module_04_mcp_and_data/README.md:298-306 ("add allow and deny rules in `.claude/settings.json` so even a misbehaving server cannot be used for writes without approval" / `"deny": ["Edit(Data/**)", "Write(Data/**)", "Read(.env)", "Read(Data/raw/**)"]`)
- **Problem:**
  - Path-scoped `Write(...)` rules are not matched; file permissions are checked against `Edit(path)` and `Read(path)` only. Harmless here because `Edit(Data/**)` is present, but it teaches a rule that silently does nothing (a learner who writes only `Write(...)` is unprotected).
  - These rules govern Claude Code's *built-in* tools. They do not constrain an MCP server's own write tools; that needs `mcp__<server>__<tool>` deny rules (or `--read-only`/`:ro`). The sentence says the opposite.
  - Read/Edit deny rules are not airtight for shell commands: the docs warn "In Bash, some commands can still read or change a denied file" and recommend the sandbox for OS-level enforcement. The chapter presents the deny rules as a wall "that doesn't depend on the model" (README:386-388, 415-417).
- **Evidence:** https://code.claude.com/docs/en/permissions ("`Write`, `NotebookEdit`, or legacy `MultiEdit`: use `Edit(docs/**)` in place of `Write(docs/**)`"; "`Edit` rules apply to all built-in tools that edit files"; Bash warning).
- **Suggested fix:** Deny list: `["Edit(Data/**)", "Read(.env)", "Read(Data/raw/**)", "mcp__encore-docs-readonly__write_file", …]` or simply rely on `--read-only`. Reword: "…so Claude Code's own file tools cannot touch `Data/`. For shell commands these rules are best-effort; turn on the sandbox if it must be watertight." Check Module 5 part 3 uses the same corrected rule set.
- **Confidence:** high

### [ERROR] Safety claims assume approval prompts and a read-only plan mode that are no longer the defaults
- **Where:** module_04_mcp_and_data/README.md:313-316 ("In Claude Code it's *plan mode* (press Shift+Tab until it says "plan mode"), where the AI can read and propose but not change anything"); README:384-386 ("Claude Code's own edit and delete actions need your approval … So the worst case is that the model *asks* to do something odd, and you say no.")
- **Problem:**
  - Since v2.1.283 interactive sessions start in **auto** mode on every plan: file edits in the working directory are auto-approved and other actions go to a classifier, not to the user. "Edits need your approval" is only true in `default` (manual) mode.
  - Plan mode is explicitly not read-only: "a shell command that runs during planning can change your files".
  - Plan mode is not always in the Shift+Tab cycle (skipped where `/plan` opens a sidebar, v2.1.346+).
- **Evidence:** https://code.claude.com/docs/en/permission-modes (quotes above; "Auto mode reduces permission prompts but does not guarantee safety"; "Deny rules block in every mode").
- **Suggested fix:** Plan-mode tip: "…where Claude explores and proposes a plan before editing files (use `/plan` or Shift+Tab). It is not a hard read-only guarantee: shell commands can still run." Fetch-server answer: "Deny rules for `Data/` hold in every mode. Whether other edits ask first depends on the permission mode; in the default *auto* mode ordinary edits in the project are not prompted, so for this exercise switch to manual (default) mode." Module 5 README:391 refers back to "plan mode (Module 4)" and should be aligned.
- **Confidence:** high

### [ERROR] "A read-only connection really can't change your files" is stated as a guarantee to non-programmers
- **Where:** module_04_mcp_and_data/README.md:203-205 ("a connection can only do what it's built to do, so a "read-only" connection really can't change your files.")
- **Problem:** The same chapter shows the opposite 12 lines earlier: the reference filesystem server has write tools and is read-only only because of the mount. For the no-code audience this box addresses, "read-only" is a label in a connector's UI that they cannot verify, and connector scopes change. The sentence also skips the chapter's own main caveat (read-only ≠ private).
- **Evidence:** README:190-192 and 289-294 (internal); filesystem server tool list (tested: 8 write tools without `--read-only`).
- **Suggested fix:** "The one thing to take from it: what a connection can do is decided by how it is built and configured, not by what the AI promises. Check what a connector is allowed to do (read only, or also change things) before you switch it on."
- **Confidence:** high

### [ERROR] The Reactome tool does a free-text search, not a "pathways that contain a gene" lookup (needs a live test)
- **Where:** module_04_mcp_and_data/README.md:222-229 (`"""Return Reactome pathways that contain a gene (read-only, public API)."""` … `f"{REACTOME}/search/query", params={"query": gene_symbol, "species": species, "types": "Pathway"}`); slides.md:93-95; relied on by self_check.md:86-99 and README:463-465
- **Problem:** `/search/query` is Reactome's full-text search. Restricted to `types=Pathway` it returns pathway records whose indexed text matches the string "Ccr7", not the pathways the gene product participates in. Expected consequences: (a) incomplete or irrelevant hits, so the "grounded" arm of the mini-experiment is not a ground-truth lookup; (b) as far as I recall the endpoint answers HTTP 404 when nothing matches, which `raise_for_status()` turns into a tool error; (c) the `name` field carries `<span class="highlighting">` markup. The tool description then tells the model something the code does not do, which is exactly the failure the chapter warns about. Membership needs an identifier mapping endpoint, e.g. `GET /data/mapping/UniProt/{accession}/pathways?species=10090` (after symbol → UniProt), or the search for the gene's entity followed by `/data/pathways/low/entity/{stId}`.
- **Evidence:** Endpoint semantics from Reactome's training material ("free-text search") and community wrappers (search results); behaviour (b) and (c) from memory. **`reactome.org` is blocked in this session, so I could not run the request.** Treat as must-test, not as proven.
- **Suggested fix:** Run the code for `Ccr7`, `Cd86`, `Sptlc2` and compare with the pathway list on the gene's Reactome page. If it under-delivers, switch to the mapping endpoint (and return `stId` + `displayName` + species), handle 404 as "no pathways found", strip HTML from names, and make the docstring say exactly what the function returns.
- **Confidence:** medium

---

## STALE

### [STALE] "MCP servers work the same way: their list of tools is always there"
- **Where:** module_03_skills_and_standards/README.md:128-130 ("MCP servers work the same way: their list of tools is always there, and what a tool returns arrives only when it's called."); figure alt/speak text README:117-121 ("lists of skills, MCP tools")
- **Problem:** Roughly right in spirit, but Claude Code now defers MCP tools by default (tool search): only tool *names* and server instructions load at session start; the schemas and descriptions load when Claude searches for them. Also relevant to Module 4's "the description is the only thing the model knows" (README:246-254): with tool search, the first part of the description is what gets matched.
- **Evidence:** https://code.claude.com/docs/en/mcp#scale-with-mcp-tool-search ("Tool search is enabled by default: MCP tools are deferred and discovered on demand"; "Only tool names and server instructions load at session start").
- **Suggested fix:** "MCP servers are similar: only the names of their tools sit in the window; the full description loads when the model looks for a tool, and results arrive only when it's called."
- **Confidence:** high

### [STALE] Reference filesystem server: "read-only comes from the mount, not from the server"
- **Where:** module_04_mcp_and_data/README.md:190-192 ("The reference filesystem server also offers write tools, so the read-only guarantee comes from the `:ro` mount, not from the server."); sample_mcp_config.json:7; slides.md:123; self_check.md:44-50 (Q3 answer)
- **Problem:** The server now has a `--read-only` flag that removes all write tools, plus `--read-only-dir` and `--confine-roots`. The mount is still a good second wall, but the statement that the server cannot do it is outdated, and it forces Docker on learners who do not need it. The servers repo also labels these servers "educational examples … not production-ready".
- **Evidence:** https://github.com/modelcontextprotocol/servers/tree/main/src/filesystem; tested with 2.6.0 (`--read-only` → 10 read tools only). Root README of the servers repo.
- **Suggested fix:** Teach `--read-only` as the first wall and the `:ro` mount / `--network none` as the second. Update self-check Q3's answer: "start it with `--read-only`, and/or mount read-only, and/or deny the write tools in the client."
- **Confidence:** high

### [STALE] Web-fetch server: allow-listing is now a flag, and the sample does not use it
- **Where:** module_04_mcp_and_data/mcp_servers/sample_mcp_config.json:51-56 (`"web-fetch": {"command": "uvx", "args": ["mcp-server-fetch"]}`); README:330-331 ("an allow-list of websites for those that do")
- **Problem:** The config puts an unrestricted fetch server next to a localhost lab service with a bearer token. `mcp-server-fetch` now has `--allowed-hosts` (and blocks private/loopback addresses unless `--allow-private-ips`), so the allow-list the README recommends can be shown concretely. Version is unpinned although the `_comment` and checklist say to pin.
- **Evidence:** https://github.com/modelcontextprotocol/servers/tree/main/src/fetch (options list; "This server can access local/internal IP addresses and may represent a security risk"). PyPI: `mcp-server-fetch` 2026.12.25, maintained.
- **Suggested fix:** `"args": ["mcp-server-fetch==<version>", "--allowed-hosts", "reactome.org", "rest.ensembl.org", "pubmed.ncbi.nlm.nih.gov"]` (check exact flag syntax in the README) and mention it where the allow-list is recommended.
- **Confidence:** high (flags exist) / medium (exact syntax)

### [STALE] MCP history stops at December 2025; the July 2026 spec revision changed the protocol substantially
- **Where:** module_04_mcp_and_data/README.md:81-87 (history paragraph); README:103 (Transport row); self_check.md:9-10 ("host/client, server, tools, resources, prompts and transports")
- **Problem:** Nothing stated is wrong, but a course dated late 2026 should know that spec version 2026-07-28 made MCP stateless (no `initialize` handshake or session id), formally deprecated the old HTTP+SSE transport, deprecated Roots/Sampling/Logging, and moved Tasks and MCP Apps into extensions. stdio and Streamable HTTP remain, so the vocabulary table is still correct. Old-vs-new client/server mismatches are a likely source of "it doesn't connect" in the exercise.
- **Evidence:** https://blog.modelcontextprotocol.io/posts/2026-07-28/
- **Suggested fix:** One sentence after the foundation hand-over: "In July 2026 the protocol got its biggest revision so far (simpler, stateless connections); servers and apps older than that may need an update to talk to each other."
- **Confidence:** high

### [STALE] `AGENTS.md`/`.cursorrules` row: Claude Code now reads `AGENTS.md` itself; `.cursorrules` is legacy
- **Where:** module_03_skills_and_standards/README.md:105 ("**`CLAUDE.md`** (or `AGENTS.md`, `.cursorrules`, `GEMINI.md`, …)"); README:199-201 ("`AGENTS.md` is a widely supported cross-tool convention … you can copy one file to the other names.")
- **Problem:** (a) Claude Code ≥ 2.1.277 reads `AGENTS.md` natively when no `CLAUDE.md`/`CLAUDE.local.md` is present, so copying is no longer needed (and if both exist, only `CLAUDE.md` is read by default; `@AGENTS.md` import keeps one source). (b) Cursor's `.cursorrules` is deprecated in favour of `.cursor/rules/*.mdc` and `AGENTS.md`; users report it being ignored in agent mode.
- **Evidence:** https://code.claude.com/docs/en/memory#agents-md; Cursor rules docs (https://docs.cursor.com/context/rules, via search).
- **Suggested fix:** Replace `.cursorrules` with `.cursor/rules`. Reword: "`AGENTS.md` is the cross-tool convention; Claude Code reads it too if there is no `CLAUDE.md`. If you keep both, put `@AGENTS.md` in `CLAUDE.md` rather than maintaining two copies."
- **Confidence:** high (Claude Code) / medium (Cursor)

### [STALE] Lipid shorthand `Cer d18:1/16:0` is the pre-2020 notation
- **Where:** module_03_skills_and_standards/templates/CLAUDE.md:70 ("use LIPID MAPS shorthand (`PC 34:1`, `Cer d18:1/16:0`)"); also course/glossary.md:132 (outside my files)
- **Problem:** The current LIPID MAPS shorthand (Liebisch et al. 2020) writes the number of oxygens explicitly: `Cer 18:1;O2/16:0`. The `d`/`t` prefixes are the older convention (still widely seen). A template that says "use LIPID MAPS shorthand" should show the current form or name both.
- **Evidence:** According to PubMed: Liebisch G et al., J Lipid Res 2020;61:1539-1555, [DOI](https://doi.org/10.1194/jlr.S120001025) (abstract: "major changes, i.e., annotation of ring double bond equivalents and number of oxygens"). The specific example is from my knowledge of the paper's tables; PMC full text was not reachable.
- **Suggested fix:** "`Cer 18:1;O2/16:0` (older: `Cer d18:1/16:0`)".
- **Confidence:** medium-high

---

## INCONSISTENT

### [INCONSISTENT] Lipid annotation levels are named differently in the skill and in the template
- **Where:** module_03_skills_and_standards/skills/omics-analysis/SKILL.md:71-72 ("sum composition `PC 34:1` versus species `PC 16:0_18:1`"); docs/skill-omics-analysis.md:35-36 ("sum-composition level (`PC 34:1`) or as a species (`PC 16:0_18:1`)") vs templates/CLAUDE.md:70 ("state whether species level or molecular species level")
- **Problem:** In the LIPID MAPS hierarchy `PC 34:1` is **species level** and `PC 16:0_18:1` is **molecular species level** (then sn-position level `PC 16:0/18:1`). The template uses the official terms; the skill calls the molecular-species example "species", which in the official scheme means the other one. An agent given both files gets contradictory definitions.
- **Evidence:** Liebisch et al. 2020, [DOI](https://doi.org/10.1194/jlr.S120001025) (hierarchy from memory of the paper; PMC blocked); internal conflict is certain.
- **Suggested fix:** Skill and doc: "the LIPID MAPS level (species level / sum composition `PC 34:1` versus molecular species level `PC 16:0_18:1`)".
- **Confidence:** high (internal conflict) / medium-high (which side is right)

### [INCONSISTENT] The `pathway-lookup` server is three different things in README, config and code
- **Where:** module_04_mcp_and_data/README.md:193-194 ("wraps public Reactome and Ensembl endpoints"); sample_mcp_config.json:33-42 (`"args": ["tools/mcp/pathway_server.py"]`, env `REACTOME_BASE_URL`, `ENSEMBL_BASE_URL`, `REQUEST_TIMEOUT_SECONDS`); README:214-235 (code hardcodes `REACTOME`, no Ensembl, no env use; "Register it: `claude mcp add pathway-lookup -- python pathway_server.py`")
- **Problem:** The code has no Ensembl call and reads none of the three env vars; the path differs (`tools/mcp/pathway_server.py` vs `pathway_server.py`); the file exists nowhere in the repo. A learner who keeps this entry in `.mcp.json` gets a failed server.
- **Evidence:** `grep -r pathway_server` finds only README/slides/self-check/config; no `.py` file.
- **Suggested fix:** Ship `mcp_servers/pathway_server.py` in the repo, point the config at it, and either drop the unused env vars and "Ensembl" or make the code read them (`os.environ.get("REACTOME_BASE_URL", …)`). Also `python` → `python3`/`uv run` note for macOS/Linux.
- **Confidence:** high

### [INCONSISTENT] Self-check tells learners to put the CLAUDE.md in "one of your projects"; the exercise forbids exactly that
- **Where:** module_03_skills_and_standards/self_check.md:148 ("A filled-in `CLAUDE.md` in one of your projects") vs README.md:452-457 ("Not into a real project (yet): a copy of a real project still contains its unpublished documentation, and a cloud agent sends every file it reads to the provider.")
- **Problem:** Direct contradiction on a privacy instruction.
- **Evidence:** the two lines above.
- **Suggested fix:** self_check.md: "A filled-in `CLAUDE.md` in a scratch copy of the ENCORE template (public or synthetic data only)".
- **Confidence:** high

### [INCONSISTENT] Skill frontmatter in the slides is not what the README shows, and "one-line description" undersells real descriptions
- **Where:** module_03_skills_and_standards/slides.md:124-127 (description wrapped onto an indented second line; body starts with "1." directly) vs README.md:217-228; README.md:123-124 ("only its name and one-line description sit in the window from the start, a few dozen tokens each")
- **Problem:** Minor but concrete: the four shipped skills have 40-60-word descriptions (≈60-90 tokens), and Claude Code lists up to 1,536 characters of description + `when_to_use` per skill. "One line, a few dozen tokens" is not what learners will write if they copy the course's own skills. The slide's wrapped plain scalar is valid YAML, so not an error.
- **Evidence:** https://code.claude.com/docs/en/skills ("truncated at 1,536 characters in the skill listing").
- **Suggested fix:** "only its name and short description (a sentence or two, up to about 1,500 characters) sit in the window".
- **Confidence:** high

### [INCONSISTENT] clean-commits skill refers to "the red flags" but has no such section
- **Where:** module_03_skills_and_standards/skills/clean-commits/SKILL.md:26 ("**Check the result** against the red flags before committing."); docs/skill-clean-commits.md:32-33 ("the red flags of a commit that should be split")
- **Problem:** The SKILL.md has "Never", not "Red flags". The model will probably map one to the other, but a skill used as a teaching example should be internally exact.
- **Evidence:** SKILL.md:77-83.
- **Suggested fix:** Rename the section "Red flags (never)" or change step 5 to "against the *Never* list".
- **Confidence:** high

### [INCONSISTENT] Skill explainer pages promise outputs the SKILL.md files do not ask for
- **Where:** docs/skill-omics-analysis.md:46-48 ("to separate what the data shows from what it suggests, to name an alternative explanation for every finding") vs skills/omics-analysis/SKILL.md:121-123 (alternative explanations listed once under Caveats; no "shows vs suggests" rule); docs/skill-research-review.md:38-40 ("Not a verdict … references to methods, benchmarks or groups working on something similar") vs skills/research-review/SKILL.md:39 ("A plan passes only when it has"), :63 ("What must be resolved before the work starts"), :61-62 (no "groups")
- **Problem:** The docs describe behaviour slightly beyond or against the file (the review skill does give a pass/fail-style verdict).
- **Evidence:** lines cited.
- **Suggested fix:** Align doc text to the files, or add the two missing rules to the omics skill ("Separate what the data shows from what it suggests").
- **Confidence:** high

### [INCONSISTENT] "Client" is used in the self-check and slides but never introduced in the chapter; slide note points at a bullet that is not there
- **Where:** module_04_mcp_and_data/self_check.md:9, 30-32 ("host/client", "The client/host application … the client runs it"); slides.md:62-67 ("Emphasise the second-to-last bullet: permissions belong on the client and server side" — the slide has two bullets, neither about permissions); README vocabulary table 98-103 (no host/client/server rows). Also learning objectives: self_check lists 5, slides list 4 (both modules); slides title "AI Skills & Operational Standards" vs README "Skills & Standards".
- **Problem:** Objective 1 asks learners to explain host/client, which the chapter never defines (it only says "host"). The speaker note is stale.
- **Evidence:** lines cited.
- **Suggested fix:** Add a "Host / client / server" row to the vocabulary table (host = the app, client = its connector to one server); fix the slide note; sync objectives and titles.
- **Confidence:** high

---

## MINOR

### [MINOR] Sample config: unset token variable is sent literally; `_comment` is tolerated
- **Where:** module_04_mcp_and_data/mcp_servers/sample_mcp_config.json:48 (`"Authorization": "Bearer ${LAB_METADATA_READONLY_TOKEN}"`); README:199-201
- **Problem:** Tested with Claude Code 2.1.358: the file loads, the top-level `_comment` key is accepted, and the only diagnostic is "Missing environment variables: LAB_METADATA_READONLY_TOKEN". Per docs the literal `${VAR}` text is then used. Worth telling learners (a) to delete the fictional `lab-metadata-api` entry, (b) that `${VAR:-default}` exists. Also `http://127.0.0.1` is plain HTTP: fine on loopback, worth one word.
- **Evidence:** local `claude mcp list` output; https://code.claude.com/docs/en/mcp (env expansion).
- **Suggested fix:** Mark `lab-metadata-api` as "example only, delete for the exercise" in `_comment`.
- **Confidence:** high

### [MINOR] "Tool poisoning" is defined to include tool results
- **Where:** module_04_mcp_and_data/README.md:356-360; self_check.md:53-60; slides.md:142
- **Problem:** In the security literature tool poisoning means malicious instructions in tool *descriptions/metadata*; instructions arriving in tool *results* are indirect prompt injection. The README's prose separates them correctly but files both under one name; the self-check answer merges them.
- **Evidence:** Invariant Labs' original "Tool Poisoning Attacks" write-up (April 2025) and OWASP MCP guidance (from memory; not re-fetched).
- **Suggested fix:** Self-check: "Malicious instructions hidden in a tool's description. The same trick via tool *results* is (indirect) prompt injection; the defences are the same."
- **Confidence:** medium

### [MINOR] CLAUDE.md layering list omits behaviours learners will hit
- **Where:** module_03_skills_and_standards/README.md:192-197
- **Problem:** All four listed locations are correct and current (`CLAUDE.local.md` is supported again). Missing, and relevant to the chapter's own advice: `./.claude/CLAUDE.md` as an alternative location; `.claude/rules/*.md` with `paths:` for rules that apply to part of a project (the documented answer to "keep it under 200 lines"); subfolder files load only once Claude touches a file there and are *not* re-injected after compaction until then (README:140-141 says "the files are simply read in again", true only for the root file); auto memory (`MEMORY.md`), which the figure's "memory notes" presumably refers to but the text never explains.
- **Evidence:** https://code.claude.com/docs/en/memory ("Project-root CLAUDE.md survives compaction … a subdirectory's CLAUDE.md … load again on demand"; "target under 200 lines").
- **Suggested fix:** One added bullet for `.claude/rules/`, and "the project's CLAUDE.md is read in again" at line 141.
- **Confidence:** high

### [MINOR] Skills section: locations and frontmatter are right but incomplete for a "standards" chapter
- **Where:** module_03_skills_and_standards/README.md:210-234; self_check.md:51-58
- **Problem:** Verified correct: `.claude/skills/<name>/SKILL.md`, `name` + `description` frontmatter, `/name` invocation, description-driven activation; the dashboard intro (course/build_dashboard.py:41) correctly adds `~/.claude/skills/`. All four shipped SKILL.md files are valid (name matches folder, lowercase-hyphen, only `name`/`description`, well under 500 lines), so they also load on claude.ai/API where extra keys are rejected. Not mentioned in the README: personal location `~/.claude/skills/`; `disable-model-invocation: true` (the documented way to make a skill manual-only, relevant to "invoke explicitly when it matters"); `allowed-tools`; that `.claude/commands/` has been merged into skills; that Claude apps (claude.ai) support skills too, so "in chat apps a Project or Gem does much the same" (README:207-208) undersells it.
- **Evidence:** https://code.claude.com/docs/en/skills
- **Suggested fix:** Add `~/.claude/skills/` to README:210 and a one-line pointer to the optional fields.
- **Confidence:** high

### [MINOR] Template contains a command that cannot run: `nextflow -profile test`
- **Where:** module_03_skills_and_standards/templates/CLAUDE.md:80 ("a dry run (`snakemake -n`, `nextflow -profile test`) must pass")
- **Problem:** `nextflow -profile test` is not a valid command (needs `run <pipeline>`); line 20 of the same file has the right form (`nextflow run main.nf -profile test`). Also a test profile is a small real run, not a dry run (`-preview`/`-stub-run` are the closer equivalents). An agent told "must pass" may try to run it literally.
- **Evidence:** templates/CLAUDE.md:20 vs :80; Nextflow CLI.
- **Suggested fix:** "(`snakemake -n`, `nextflow run main.nf -profile test -stub-run`)".
- **Confidence:** high

### [MINOR] GLP date and wording
- **Where:** module_03_skills_and_standards/README.md:70-71 ("The answer, in 1978, was a set of rules called Good Laboratory Practice")
- **Problem:** Accurate enough: FDA's final GLP rule was published 22 Dec 1978 (21 CFR 58) and took effect in June 1979; proposal 1976. "studies turned out to be badly run or even invented" matches the IBT record. No change required; optionally "published in 1978, in force from 1979".
- **Evidence:** FDA BIMO background page; eCFR 21 CFR 58 (43 FR 60013, Dec. 22, 1978); Wikipedia IBT article.
- **Suggested fix:** optional.
- **Confidence:** high

### [MINOR] Docker snippets differ between README, slides and config; pinning advice not followed in the examples
- **Where:** module_04_mcp_and_data/README.md:325-333 (`-v "$PWD/ProjectDocumentation:/data:ro" mcp/filesystem /data`); slides.md:126-128 and sample_mcp_config.json:23-30 (`--mount …,dst=/projects/…,readonly … /projects`); README:192 (":ro mount") 
- **Problem:** All variants work in principle, but the server's README says directories should be mounted under `/projects`, the image runs as UID 1000 (on Linux unreadable folders may need `--user`), and none of the examples pins a tag although the text two lines later says to pin. Three spellings (`:ro`, `readonly`, `/data` vs `/projects`) for one idea confuse beginners.
- **Evidence:** https://github.com/modelcontextprotocol/servers/tree/main/src/filesystem ("all directories must be mounted to `/projects` by default"; UID note).
- **Suggested fix:** Use one form everywhere (the `--mount …,dst=/projects/…,readonly` one) with `mcp/filesystem:<tag>`.
- **Confidence:** medium

### [MINOR] Rules-of-thumb stated as fact
- **Where:** module_03_skills_and_standards/README.md:258-259 ("models follow rules better when they understand them"); self_check.md:47-48 ("Long files … dilute attention, so important rules are followed less reliably"); self_check.md:58 ("or enforce activation with a hook")
- **Problem:** The first two match Anthropic's guidance ("Longer files consume more context and reduce adherence") but are vendor advice, not measured results; the course elsewhere is careful about this. "Enforce activation with a hook" is possible (a `UserPromptSubmit` hook can inject a reminder) but a hook cannot force the model to load a skill; `/skill-name` is the only deterministic route.
- **Evidence:** https://code.claude.com/docs/en/memory; https://code.claude.com/docs/en/skills.
- **Suggested fix:** Soften to "vendor guidance and experience suggest…"; self-check: "…or remind it with a hook".
- **Confidence:** medium

---

## Unverified

- **Reactome endpoint behaviour** (see ERROR above): `reactome.org` blocked. Needs a live run of the README code for 3-4 genes, including what a no-hit returns.
- **Whether Claude Code's `roots/list` returns exactly the launch directory** for a `claude mcp add` stdio server (docs say only that it "is served"; one secondary source says launch dir + `--add-dir`). Server-side replacement behaviour is tested.
- **Docker run of `mcp/filesystem`** with `--network none` and a single-file bind mount (`0_PROJECT.md`): no Docker daemon here. Image name and mount syntax match the server README; invalid host-path roots are skipped by the server (tested without Docker), so the containerised config should keep `/projects`.
- **Claude Desktop**: whether `claude_desktop_config.json` expands `${VAR}` and rejects `"type": "http"` in the current release (secondary sources conflict).
- **VS Code `mcp.json`** details beyond the `servers` key (`code.visualstudio.com` blocked; taken from search summaries).
- **Agent Skills open spec** (`agentskills.io` blocked): name ≤ 64 chars / description ≤ 1024 chars limits not re-checked; the course's files satisfy them as I remember them, and satisfy Claude Code's documented rules.
- **Liebisch 2020 table wording** for level names and ceramide notation (PMC blocked; from memory of the paper).
- **"Several of those connectors are built on MCP"** and "Microsoft Copilot answers from your work files" (README M4:28-33): plausible, not checked product by product.
- **"within a year OpenAI, Google and Microsoft had adopted it"** (README M4:82-83): matches my knowledge (OpenAI Mar 2025, Google Apr 2025, Microsoft May 2025) and the AAIF post's supporter list; individual announcements not re-fetched.
- **Figures** `context_layers.svg`, `mcp_architecture.svg`, `tool_use_loop.svg`: files exist; I did not check the drawings against the text (e.g. whether `mcp_architecture.svg` labels host/client, or shows MCP tools as always loaded).
- **Mini-experiment gene list** (self_check M4:88-89): genes are real and sensible; I did not confirm each has mouse Reactome annotations (mouse pathways in Reactome are orthology-inferred, which is worth one sentence in the method).

## Verified OK

- **CLAUDE.md locations** `~/.claude/CLAUDE.md`, `<project>/CLAUDE.md`, `<project>/CLAUDE.local.md` (git-ignored), subfolder files loaded when working there; "under 200 lines"; "context, not enforced configuration"; root file re-read after compaction — https://code.claude.com/docs/en/memory
- **Skills**: `.claude/skills/<name>/SKILL.md`, `~/.claude/skills/`, `name`/`description`, description-only loading until invoked, `/skill-name` — https://code.claude.com/docs/en/skills. All four course SKILL.md files parse and use only portable frontmatter keys.
- **`.mcp.json`** in project root, `mcpServers` key, `"type": "http"` + `url` + `headers`, `${VAR}` expansion in `command/args/env/url/headers`, `/mcp`, `claude mcp list`, `claude mcp add <name> -- <command>` syntax — https://code.claude.com/docs/en/mcp. Sample config parses in Claude Code 2.1.358.
- **Permission rule syntax** `mcp__pathway-lookup__reactome_pathways_for_gene`, `Edit(Data/**)`, `Read(.env)`, `Read(Data/raw/**)`; deny rules apply in every mode — https://code.claude.com/docs/en/permissions
- **Packages**: `@modelcontextprotocol/server-filesystem` (npm 2.6.0, 2026-12-25, not deprecated), `mcp-server-fetch` (PyPI 2026.12.25), Docker image name `mcp/filesystem`; Filesystem and Fetch are still current reference servers (Postgres, SQLite, GitHub etc. are archived; the course does not use them) — npm/PyPI registries, https://github.com/modelcontextprotocol/servers
- **Transports**: stdio and Streamable HTTP are the standard pair; HTTP+SSE is deprecated (Claude Code docs and the 2026-07-28 release post). The course never recommends SSE.
- **MCP history**: published by Anthropic Nov 2024; donated to the Agentic AI Foundation, a directed fund under the Linux Foundation, announced 9 Dec 2025; the blog URL in the README resolves and says this — https://blog.modelcontextprotocol.io/posts/2025-12-09-mcp-joins-agentic-ai-foundation/
- **JSON-RPC 2.0** basis; tools / resources / prompts vocabulary; "USB-C for AI" phrasing.
- **USB 1996; ChatGPT plugins March 2023; function calling June 2023** (dates consistent with OpenAI's posts; the linked OpenAI URL is the June 2023 function-calling post).
- **ENCORE citation and layout**: According to PubMed, van Kampen AHC et al., Nat Commun 2024;15:8117, [DOI](https://doi.org/10.1038/s41467-024-52446-8). Folder names `Data`, `Processing`, `Manuscript`, `ProjectDocumentation`, `Sharing`, `.navigate`, file `0_PROJECT.md` match the ENCORE template README (https://github.com/EDS-Bioinformatics-Laboratory/ENCORE).
- **Omics skill content** spot-checks: raw counts for DESeq2/edgeR/limma-voom; `filterByExpr`; ≥10 counts in smallest-group-size samples (DESeq2 vignette); `lfcShrink(type="apeglm")` for ranking not testing; pseudobulk for single-cell; QC-RSC/LOESS drift correction; pooled-QC RSD 20-30 %; MSI levels; ORA vs GSEA and background = measured features; `Sptlc2` → ceramide synthesis, `Ptgs2` → prostaglandins. No errors found.
- **SQLite read-only URI** `file:meta.db?mode=ro`; `np.random.default_rng(42)`; `here::here()`; conventional-commit types and 50/72 rule in clean-commits.
- **Cross-references that resolve**: Module 5 has Themis, Argus, the "git commit and pray" tip and deny rules in part 3; Module 1 defines sycophancy; Module 2 has the five-part briefing with Role; Track A exists and builds on a `pathways_for_gene` MCP tool; `slides.md` links and prev/next links are valid.
