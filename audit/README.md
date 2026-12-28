# Audit of Decoding AI v1.0 (27 December 2026)

> **Status after the fix round (same day).** The findings below were made
> on version 1.0 (`main`). They were then re-checked against the newer
> `development` branch and fixed there, together with a first check of the
> four newer reading pages. What was done per finding, and what was hedged
> because it could not be confirmed, is in [`fixes/`](fixes/). The module
> numbers in `details/` and in this summary are the old ones (version 1.0).
> The course has since been restructured into eleven modules: old Module 1
> is now Modules 1 and 2, old Module 2 is Modules 4 and 5, old Modules 3 to
> 6 are Modules 7, 8, 9 and 11, and three reading pages became Modules 3, 6
> and 10. The file names in `fixes/` date from before that.
>
> | Audit file | Findings | Fixed | No longer applies | Left, with reason |
> |---|---|---|---|---|
> | Module 1 (now Modules 1 and 2) | 22 | 20 | 1 | 1 |
> | Module 2 (now Modules 3 and 4) | 20 | 16 | 4 | 0 |
> | Modules 3–4 (now 5–6) | 30 | 29 | 0 | 1 |
> | Modules 5–6 (now 7–8) | 27 | 27 | 0 | 0 |
> | Course resources | 33 | 30 | 1 | 2 (blog links for tool comparisons; two unused Dictionary terms) |
> | Newer reading pages (not in the first audit) | 33 | 33 | 0 | 0 |
>
> **Still open**
> - Nothing that needs a live model or service has been run for real: the
>   two scripts in `course/local_models/`, `local_agent.py`, and the
>   Module 5 look-up server (reactome.org was unreachable) were tested
>   against stand-ins. Run each once on a real machine.
> - Several facts could only be confirmed through search summaries, because
>   the original pages could not be opened from the audit environment.
>   They are hedged and dated in the text and listed under "Still
>   uncertain" in each file in `fixes/`. The journal and funder policies
>   and the EU AI Act dates deserve a look at the original pages.
> - External links were not tested for dead links.
> - Three figures still show older wording that the text now explains:
>   `figures/tokens.svg` (pre-2020 lipid shorthand),
>   `figures/context_layers.svg` and `figures/enforcement_layers.svg`.
> - The Dictionary has two terms no chapter uses ("context engineering",
>   "DPO").
> - The *Limits & workarounds* page's "view file" link points at a file
>   that doesn't exist (the page is generated from Module 3).
> - Modules 1, 2 and 4 are still above the recipe's length target (about 9,000, 9,000 and 8,000 words).
> - The institution-level decisions in `docs/course_review.md` (approved
>   tools, data rules confirmed by a data steward) are unchanged.

A full pass over the course: does the code run, does the dashboard work, do
the facts match current sources, and do the files agree with each other.
This page is the summary. Every finding, with the exact line, the evidence
and a suggested fix, is in [`details/`](details/).

## How it was done

| Check | Method | Result |
|-------|--------|--------|
| Exercise scripts | Ran both against a stand-in Ollama server: normal, streaming, SDK, missing model, no server, invalid and fenced output, retries; seven shapes of input table | Module 1 script: no faults. Module 2 script: five faults, fixed |
| Dashboard | Rebuilt from sources and compared; opened all 64 pages in a headless browser | In sync with sources. No script errors, broken links, broken images or outside requests |
| Slides | Rendered all seven decks with Marp | 102 slides, none overflow |
| Links inside the repo | Every relative link, anchor and figure reference | All resolve |
| Skill, agent and MCP files | Parsed; checked against current Claude Code documentation | All valid |
| Content | Five independent read-throughs (Module 1, Module 2, Modules 3–4, Modules 5–6, course resources), each claim checked against current sources and PubMed | 132 findings, below |

**Limits of this audit.** There was no real Ollama, Docker or Claude Code
session available, so nothing that needs a live model was run end to end.
Several sites could not be opened from the audit environment (arxiv.org,
Crossref, ollama.com, reactome.org, modelcontextprotocol.io, the EU
sites), so some checks rest on search results rather than the original
page. Each detail file ends with an **Unverified** list. The 156 external
links were not tested for dead links.

## Findings by severity

| | Module 1 | Module 2 | Modules 3–4 | Modules 5–6 | Course resources | Total |
|---|---|---|---|---|---|---|
| Error (wrong or broken) | 2 | 2 | 9 | 5 | 5 | **23** |
| Stale (was true) | 5 | 2 | 6 | 3 | 5 | **21** |
| Inconsistent (files disagree) | 7 | 6 | 7 | 9 | 9 | **38** |
| Unsupported (source does not back the claim) | 1 | 2 | 0 | 1 | 2 | **6** |
| Minor | 7 | 8 | 8 | 9 | 12 | **44** |

Some findings appear in more than one file because the same sentence is
repeated across the course.

**What held up.** No invented or mis-attributed reference was found: the
14 biomedical papers are confirmed in PubMed, and the machine-learning
papers match on title, authors, year and identifier. The explanations of
how language models work are sound. Module 3 matches current
documentation. The immunology is accurate apart from one over-confident
claim. Module 4 is where most of the serious problems are.

## Already fixed in this branch

- **Module 2 script** (`extract_deg_pathways.py`)
  - crashed when `OLLAMA_HOST` was set the way Ollama itself writes it (`127.0.0.1:11434`)
  - crashed with a Python traceback when the model was not downloaded
  - rejected the table that R's `write.csv()` produces from DESeq2 results (gene names in an unnamed first column)
  - rejected Excel's "CSV UTF-8" files
  - kept rows with a missing adjusted p-value, which also scrambled the "most significant first" ordering
  - gave no warning when pointed at a server that is not this machine, although Module 1's script does
- **Main `README.md`** ended inside an unclosed code block.
- **Agent register** did not list Argus.
- **Dashboard build** gave a different file on Windows and on Linux or macOS (line endings inside the embedded figures).

## To fix first

### Things that fail when a learner follows them

1. **The Module 4 MCP server no longer starts.** `pip install "mcp[cli]"`
   now installs version 2, where `FastMCP` was renamed `MCPServer`
   (confirmed by installing it). This breaks the stretch exercise, the
   mini-experiment and the starting point of Track A.
2. **Module 4 exercise step 5 cannot work.** No step creates the settings
   file with the deny rules, so the assistant reads `Data/raw/` without
   asking. The exercise also needs Docker although it is called optional.
3. **Module 1 exercise step 4** runs a model (`qwen2.5:7b`) that was never
   downloaded, from a folder the text never tells the learner to enter.
4. **Module 5 local-agent script** sets no context size, so on a laptop
   its own instructions are silently cut off. It also loads a prompt that
   names tools the script does not provide, and it only audits the course
   folder itself.
5. **Module 5 "make Themis refuse to edit" exercise** talks to the main
   session, which is allowed to edit, so it does not test the guarantee.
6. **Module 2 exercise tasks 5 and 6.** Adding a field by editing the
   template does nothing, because the enforced schema lives in the script.
   A public gene list from GEO is analysed under the built-in "mouse
   dendritic cells + LPS" description, and a GEO2R table does not load.
7. **Track B** recommends text chunks of 500–1000 tokens with an embedding
   model whose limit is 512, so the end of each chunk is never indexed.

### Safety advice that is no longer right

8. **`Write(Data/**)` deny rules do nothing in Claude Code** (Modules 4
   and 5). Only `Read(...)` and `Edit(...)` are matched for files, and
   neither limits a connected server's own write tools.
9. **The `claude mcp add` example in Module 4 is not read-only** and is
   probably not limited to the two folders it names. The server now has
   `--read-only` and `--confine-roots` options.
10. **Module 4 assumes approval prompts and a read-only plan mode.** Claude
    Code now starts in a mode that does not ask before editing project
    files, and plan mode can still run shell commands.
11. **"Ollama means local" needs a caveat** (Module 1). Ollama now offers
    cloud models that run on its servers when signed in. The chapter sends
    confidential data to Ollama without mentioning this.
12. **"Strip identifiers before you share"** (Module 1) can be read as
    making patient data shareable. Pseudonymised data is still personal
    data under the GDPR.

### Facts that are wrong or out of date

13. **Watermarking and Article 50 of the EU AI Act**: the "2 August 2026"
    account is wrong in the timeline and incomplete in Module 1, the
    glossary and the references. Gemini has marked text since 2024,
    Anthropic's announcement is dated 14 August and covers future models,
    OpenAI's came in October for the EU only, and existing systems had
    until 2 December 2026.
14. **The "good" prompt in Module 2 says all genes are up-regulated** for
    a list that includes Ldlr and Hmgcr, which the course's own data and
    slide notes show as down.
15. **The few-shot example** places Cxcl9 and Cxcl10 in Reactome's
    "Interferon gamma signaling" with high confidence. They are targets of
    that signal, not members of the pathway (medium confidence; Reactome
    could not be opened).
16. **Timeline:** MYCIN is given as the cause of the first AI winter.
17. **Glossary:** the MCP entry says the client executes tool calls (the
    server does); the temperature example promises "the same answer every
    time".
18. **Anthropic's file checker** is at `claude.com/check-content`, not
    `check-files`.
19. **Kirchenbauer et al., "On the reliability of watermarks"** is cited
    for the opposite of its main conclusion; **Zheng et al.** is cited as
    2023 for a result that is in the 2024 revision.
20. **Track D** states suppressed cholesterol synthesis after LPS as the
    expected result. The literature shows it depends on the signalling arm
    and the time point, and teams will use this text as their ground
    truth.

### Files that disagree

21. Hackathon slides say four tracks; there are five, and the no-code
    Track E is never offered on the day.
22. The evaluation plan is due "the week before" in one place and "Day 1
    before 10:00" in two others.
23. Prerequisites: "a browser and a chat app are enough" (orientation,
    about) against Python, Git, Ollama and a GitHub account (orientation
    slides).
24. Reading time: "30–45 min per chapter" against Module 1's own 95
    minutes.
25. Module 1's self-check and slides test context windows, temperature and
    `CLAUDE.md`, which the chapter defers to Module 2.
26. Enforcement has three layers in some places and four in others;
    prompting has "about eight" techniques or "about six".
27. A dozen cross-references point to sections that do not exist ("section
    6", "doc 4, Part B", "Module 1 docs, section 3.1", a README "Getting
    started" section).

## Suggested reorganisation

None of this has been done; each item changes file locations or course
structure and is the author's call.

1. **Ship the code the chapters describe as real files.** The Module 4
   pathway server and the Module 5 local-agent script exist only as code
   blocks inside Markdown, which is why nobody noticed they stopped
   working. As files they can be tested.
2. **Add an automatic check.** One script that rebuilds the dashboard,
   checks links and runs both exercise scripts against a stand-in server,
   run on every push. Everything needed was written for this audit.
3. **Put fast-ageing facts in one place.** The watermark and Article 50
   account is repeated in at least eight places and has drifted apart. One
   "state of things, checked on date" page that the chapters point to
   would make the update round before each group a single edit.
4. **Split Module 1.** At 95 minutes it is three times the length of the
   others and its own introduction tells readers to take it in two
   sittings: "What is AI and how does it work" and "Using it safely, and
   the bigger picture".
5. **Separate maintainer files from course content.** `course/` mixes what
   learners read with the build script, template, mock-ups, chapter recipe
   and review notes. Moving the latter to their own folder makes the
   repository easier to navigate.
6. **Remove `reference/`.** The course's own review already recommends it:
   unverified planning notes that nothing depends on.
7. **Pin versions.** A `requirements.txt` with tested versions would have
   prevented the Module 4 breakage.
8. **Decide on the single-vendor lean.** Modules 3–5 depend on Claude
   Code, and several findings come from its settings changing. Either
   accept a re-check before each run, or teach the concept first and keep
   the tool-specific steps in one replaceable section per module.
