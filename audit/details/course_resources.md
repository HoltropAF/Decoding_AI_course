# Audit: course/ reference pages, timeline, glossary, orientation, facilitator guide, top-level README

Auditor scope: `course/references.md`, `course/timeline.md`, `course/glossary.md`, `course/glossary_details.md`,
`course/about.md`, `course/orientation.md`, `course/slides_00_orientation.md`, `course/facilitator_guide.md`, `README.md`.
All files read in full. Audit date 2026-12-27. Read-only; nothing in the repo was changed.

Method notes
- Biomedical references were checked against PubMed (PMIDs given below). CS/ML references were checked from
  well-established bibliographic knowledge plus web search for anything from 2025–2026.
- Crossref, arXiv, openai.com, techcrunch.com and most law-firm sites are **not reachable** from this session
  (network allowlist), so I could not re-run the "every DOI against Crossref / every arXiv ID against the arXiv API"
  check the references page claims. Post-2025 items were verified through web search results and the one page
  I could fetch directly (anthropic.com). Anything I could not confirm is under "Unverified".
- Overall verdict on `references.md`: **no fabricated or mis-attributed paper found.** All 55+ scholarly entries
  exist with the stated authors/year/venue/identifier as far as I could check. The problems are in the
  time-sensitive EU/watermark statements, a few dangling cross-references, and internal inconsistencies between
  the orientation files.

Counts: ERROR 5 · STALE 5 · INCONSISTENT 9 · UNSUPPORTED 2 · MINOR 12

---

## ERROR

### [ERROR] Timeline: "2 August 2026" entry gets the watermark roll-out wrong (and contradicts the glossary)
- **Where:** course/timeline.md:289-293 ("…providers of generative AI must mark their output in a machine-readable way, and Claude, Gemini and (in the EU) ChatGPT text starts carrying invisible watermarks.")
- **Problem:** Three separate inaccuracies in one dated event:
  1. **Gemini** text has carried SynthID since 2024, not since 2 Aug 2026 — the course itself says so in `glossary_details.md:493` ("Text from the Gemini app has carried a SynthID watermark since 2024").
  2. **Claude**: Anthropic's announcement is dated 14 Aug 2026 (updated 1 Sep 2026) and says "*Future* Claude models will generate text that contains a watermark"; older models are being added during the legal transition period. Nothing started on 2 Aug.
  3. **ChatGPT**: OpenAI's "Our approach to EU text provenance rules" (textGrain) was announced 5 Oct 2026 with an EU roll-out "over the coming weeks" (one report: 2 Dec 2026).
  Also, the legal statement is incomplete: the AI Omnibus (adopted June 2026) gave providers of generative systems already on the market before 2 Aug 2026 a grace period for Art. 50(2) marking until **2 December 2026**. Only systems placed on the market from 2 Aug 2026 had to comply immediately.
- **Evidence:** https://www.anthropic.com/news/claude-text-watermark (fetched: dated Aug 14 2026; "Future Claude models…"; "transition period for models launched before August 2, 2026"); https://openai.com/index/eu-text-provenance/ (via search: 5 Oct 2026, EU only, ChatGPT + Codex); https://www.mofo.com/resources/insights/260911-full-transparency-organizations-sign-eu-code (already cited by the course; states the 2 Dec 2026 grandfathering date); https://www.goodwinlaw.com/en/insights/publications/2026/08/alerts-technology-dpc-eu-ai-act-transparency-obligations-now-in-force; https://www.cuatrecasas.com/en/global/intellectual-property/art/digital-omnibus-ai-has-been-published; course/glossary_details.md:493.
- **Suggested fix:** Retitle to "August–December 2026 · AI output gets marked" and replace the body with: "The transparency rules of the EU AI Act (Article 50) apply from 2 August 2026: generative AI systems placed on the EU market from that date must mark their output in a machine-readable way; systems already on the market got until 2 December 2026. Gemini text had carried SynthID since 2024; Anthropic announced a SynthID-based watermark for new Claude models on 14 August 2026 (worldwide); OpenAI announced its textGrain watermark for ChatGPT and Codex in the EU on 5 October 2026." Check the same wording in Module 1 (`module_01…/README.md:1497, 1551, 1568, 1785` — line 1568 already mentions a transition, the others do not).
- **Confidence:** high (dates of Anthropic/OpenAI announcements, Gemini 2024, 2 Dec 2026 grace period); medium on the exact OpenAI go-live date.

### [ERROR] Timeline: MYCIN is presented as the cause of the first AI winter
- **Where:** course/timeline.md:63-68 ("1970s · MYCIN and the first AI winter … is never used in hospitals. Promises outrun results, and funding dries up: the first *AI winter*.")
- **Problem:** Chronology/causality is misleading. The first AI winter (c. 1974–1980) is attributed to the ALPAC report on machine translation (1966), the perceptron critique (1969), the Lighthill report (1973) and DARPA cuts — not to expert systems. MYCIN (developed c. 1972–1979, evaluated 1979) belongs to the expert-system line that drove the *boom* of the early 1980s; the collapse of expert systems is the **second** winter, which the timeline already lists correctly at lines 97-100. The Module 1 text (README.md:226-245) is more careful than this entry.
- **Evidence:** https://en.wikipedia.org/wiki/AI_winter ; https://en.wikipedia.org/wiki/Mycin (both are the timeline's own sources).
- **Suggested fix:** Split into two entries: "1970s · MYCIN" (rules, ~600, as good as specialists, never deployed) and "Mid-1970s · The first AI winter" (machine translation and perceptrons disappoint, the 1973 Lighthill report, funding cuts). Keep expert-system maintenance costs with the second winter.
- **Confidence:** high

### [ERROR] README.md ends inside an unclosed code block
- **Where:** README.md:33-40 (```` ```bash ```` opened at line 33; file ends at line 40 with `python module_01_foundations_and_privacy/exercises/test_ollama_local.py` and no closing fence)
- **Problem:** The fenced block is never closed and the README simply stops — no closing fence, no licence/contact/"what next" text. On GitHub the tail renders as code; any text appended later will also render as code. It also looks truncated (the orientation slide points to a "Getting started" section that does not exist, see below).
- **Evidence:** `tail README.md`; `wc -l README.md` = 40.
- **Suggested fix:** Add the closing ```` ``` ```` and a short closing section (expected output of the test script, link to `course/dashboard.html`, licence, contact).
- **Confidence:** high

### [ERROR] Glossary: MCP "client/host … executes tool calls"
- **Where:** course/glossary.md:77 ("Server: exposes tools/resources. Client/host: the AI application that connects to servers and executes tool calls.")
- **Problem:** Two errors. (a) Host and client are distinct MCP roles (host = the application; client = the connector inside the host, one per server). (b) The **server** executes the tool; the client only sends the request. The long entry (`glossary_details.md:364`) gets both right, so the two files disagree. This matters for the security message ("servers are software running with your permissions").
- **Evidence:** https://modelcontextprotocol.io (architecture: host / client / server); course/glossary_details.md:364.
- **Suggested fix:** "Server: a program that offers tools/resources and runs them. Host: the AI application you work in. Client: the part of the host that talks to one server and forwards the model's tool requests."
- **Confidence:** high

### [ERROR] Glossary: temperature example promises "same answer every time"
- **Where:** course/glossary_details.md:447 ("Temperature 0.1 for extracting pathways (same answer every time); 0.9 for brainstorming…")
- **Problem:** False, and contradicts the sentence two lines above (`:445` "Even at 0, outputs aren't guaranteed to be identical") and the whole point of the Module 2 consistency experiment. At 0.1 sampling is still stochastic.
- **Evidence:** course/glossary_details.md:445; module_02 self_check mini-experiment.
- **Suggested fix:** "Temperature 0.1 for extracting pathways (much more consistent, though still not guaranteed identical); 0.9 for brainstorming…"
- **Confidence:** high

---

## STALE

### [STALE] EU AI Act Article 50: grace period from the AI Omnibus is missing everywhere
- **Where:** course/references.md:322-324 ("Article 50 (transparency and marking of AI output) applies from 2 August 2026"); course/glossary.md:102; course/glossary_details.md:508-509 ("Since 2 August 2026, AI companies must mark AI-generated text and images…"); course/glossary_details.md:485 ("Since August 2026, under the EU AI Act, major providers mark AI output.")
- **Problem:** Correct for the original Regulation 2024/1689 but incomplete after the AI Omnibus (Parliament 16 June 2026, Council 29 June 2026, published July 2026): Art. 50(2) marking applied from 2 Aug 2026 only to systems placed on the market from that date; pre-existing generative systems had until 2 Dec 2026. Arts. 50(1), (3), (4) were not delayed. The EUR-Lex link given (`/eli/reg/2024/1689/oj`) is the original 2024 OJ text and does not show the amendment. The course claims these parts were "checked 8 October 2026", i.e. after the Omnibus.
- **Evidence:** Mofo article already cited at references.md:143; https://www.goodwinlaw.com/en/insights/publications/2026/08/alerts-technology-dpc-eu-ai-act-transparency-obligations-now-in-force; https://lewissilkin.com/insights/2026/07/09/council-of-the-eu-gives-ai-omnibus-final-green-light-102nbb1; https://www.cuatrecasas.com/en/global/intellectual-property/art/digital-omnibus-ai-has-been-published. (One CMS page quotes 2 Feb 2027 — that was the Commission's original Nov 2025 proposal, superseded.)
- **Suggested fix:** Add one sentence in each place: "…apply from 2 August 2026 (systems already on the market had until 2 December 2026, under the 2026 AI Omnibus amendment)." Add the consolidated-text link (`https://eur-lex.europa.eu/eli/reg/2024/1689` without `/oj`, or the Omnibus regulation itself) next to the OJ link. Have someone confirm the Omnibus OJ number/Article 111 wording on EUR-Lex (not reachable from here).
- **Confidence:** high on the 2 Dec 2026 date (4 independent law-firm sources); medium on article numbering.

### [STALE] Watermark glossary example overstates what is deployed
- **Where:** course/glossary_details.md:487 ("A 500-word paragraph drafted by Claude and pasted into a manuscript still carries Anthropic's statistical watermark.")
- **Problem:** Only true for Claude models that have watermarking switched on. Anthropic: new models launched from Aug 2026 are watermarked, older ones are being added; the support page notes it may not be reliable with non-default temperature/top_p/top_k on some models; and detection is only a private-preview API for regulators/media/researchers, so nobody in the lab can check it. Stated as a certainty it will mislead.
- **Evidence:** https://www.anthropic.com/news/claude-text-watermark ; https://support.claude.com/en/articles/16266773-how-claude-marks-ai-generated-content
- **Suggested fix:** "A 500-word paragraph drafted with a recent Claude model and pasted into a manuscript will usually still carry Anthropic's statistical watermark — though you can't check that yourself: the detector is not public."
- **Confidence:** high

### [STALE] "Node.js 18+" — Node 18 and 20 are both end-of-life
- **Where:** README.md:28 ("**Node.js 18+** (required for Model Context Protocol servers in Module 4)"); course/slides_00_orientation.md:160; course/facilitator_guide.md:75
- **Problem:** Node 18 reached EOL 30 Apr 2025 and Node 20 on 30 Apr 2026; neither receives security fixes. Supported lines in Dec 2026 are 22 (maintenance, EOL Apr 2027) and 24 (active LTS). Telling people to install an unpatched runtime to run third-party MCP servers is at odds with the course's own security advice.
- **Evidence:** https://nodejs.org/en/about/previous-releases ; https://nodejs.org/en/blog/announcements/node-18-eol-support
- **Suggested fix:** "Node.js 22 or newer (current LTS)". Whoever audits Module 4 should confirm the `engines` field of `@modelcontextprotocol/server-filesystem`.
- **Confidence:** high

### [STALE] AGENTS.md entry predates Claude Code's native AGENTS.md support
- **Where:** course/glossary.md:53 and course/glossary_details.md:229-230 ("A project with both Claude Code and another coding tool keeps one rule file and copies it as `AGENTS.md` and `CLAUDE.md`.")
- **Problem:** Since Claude Code 2.1.277 (18 Sep 2026) Claude Code reads `AGENTS.md` itself when the project has no `CLAUDE.md`; if a `CLAUDE.md` exists, `AGENTS.md` is ignored. Anthropic's documented pattern for using both is a one-line `CLAUDE.md` that imports `@AGENTS.md`, not two copies that drift apart. (about.md:132 says Claude Code features were "last checked 8 October 2026", after this change.)
- **Evidence:** https://claude.com/changelog/claude-code-reads-agents-md ; https://code.claude.com/docs/en/memory ; https://infoworld.com/article/4224410/claude-code-now-also-accepts-instructions-in-openais-agents-md-format.html
- **Suggested fix:** Example: "A project used with several coding tools keeps its rules in `AGENTS.md`; Claude Code reads it directly when there is no `CLAUDE.md`, or a one-line `CLAUDE.md` containing `@AGENTS.md` imports it." Module 3 auditor should check the same point.
- **Confidence:** medium-high (changelog entry found via search, not fetched)

### [STALE] LIPID MAPS shorthand `Cer d18:1/16:0` is the superseded notation
- **Where:** course/glossary.md:132 ("the source of shorthand names like `PC 34:1` or `Cer d18:1/16:0`"); course/glossary_details.md:645-646; also :453
- **Problem:** The `d18:1` (d = dihydroxy) prefix is the 2013 shorthand. The current LIPID MAPS / Liebisch et al. 2020 shorthand writes this species `Cer 18:1;O2/16:0`. The old form is still widely seen, but the entry says LIPID MAPS is "the source" of it and tells learners to check names against LIPID MAPS — where they will find the new form. For a lipidomics audience this is worth getting right.
- **Evidence:** Liebisch G et al. (2020) Update on LIPID MAPS classification, nomenclature, and shorthand notation for MS-derived lipid structures. *J Lipid Res* 61:1539–1555, doi:10.1194/jlr.S120001025; https://www.lipidmaps.org
- **Suggested fix:** "…shorthand names like `PC 34:1` or `Cer 18:1;O2/16:0` (older papers write `Cer d18:1/16:0`)." Consider adding Liebisch 2020 to references.md.
- **Confidence:** high

---

## INCONSISTENT

### [INCONSISTENT] Prerequisites differ between orientation page, orientation slides, about page and README
- **Where:** course/orientation.md:45-52 ("you need very little: a browser, this dashboard, and access to a chat assistant… If you'd like to run the course scripts too, you'll need Python"); course/about.md:35-36 ("You don't need to be able to program"); course/slides_00_orientation.md:155-161 ("## What you need – Laptop with Python ≥ 3.10 and Git – Ollama… – ≥ 16 GB RAM recommended – Optional: Claude Code, Node.js – A GitHub account with access to the course repository"); README.md:27-28
- **Problem:** The slide presents Python, Git, Ollama and a GitHub account as required and only Claude Code/Node as optional; the orientation page and about page say Python/Ollama are optional extras. A newcomer shown the slide will conclude the course needs programming. "A GitHub account with access to the course repository" also conflicts with README.md:14, which gives an anonymous `git clone`/ZIP download of a public URL, and with about.md:184-185 ("meant for training within our lab and among friends") — is the repo public or not? Python 3.10 itself reached end-of-life in Oct 2026 (minor).
- **Evidence:** files as cited.
- **Suggested fix:** On the slide, split into "Everyone: browser + a chat assistant" / "For the hands-on exercises: Ollama + `llama3.1:8b`, 16 GB RAM" / "For the scripts: Python ≥ 3.11, Git" / "Modules 3–5 technical parts: Claude Code, Node.js 22+". Drop or clarify the GitHub-account line.
- **Confidence:** high

### [INCONSISTENT] Time estimates: "~30–45 min chapter" and "~2 h each" vs. the modules' own figures
- **Where:** course/slides_00_orientation.md:97 ("**Chapter**: read it like a textbook chapter, ~30–45 min") and :85 ("Modules 1–5: self-paced or in group sessions (~2 h each)"); course/about.md:97 ("group sessions of about two hours")
- **Problem:** Module READMEs state: M1 95 min reading + 75 min exercise/self-check (= 170 min); M2 40 + 75; M3 30 + 75; M4 35 + 75; M5 35 + 20 ("Examples" step) + 90 (= 145 min); M6 25 min reading. Module 1's chapter is more than double the slide's upper bound, and M1/M5 do not fit "~2 h" self-paced. The 2-hour group plan only works because reading is done beforehand (facilitator_guide.md:20-23) — the slide doesn't say that.
- **Evidence:** module_01…/README.md:43; module_02…:28; module_03…:26; module_04…:25; module_05…:28; module_06…:27.
- **Suggested fix:** Slide: "Chapter: 30–45 min (Module 1: ~95 min)"; route footer: "Group sessions ~2 h each, after reading the chapter at home; self-paced: 2–3 h per module." Consider splitting Module 1 over two sessions in the facilitator guide.
- **Confidence:** high

### [INCONSISTENT] Orientation slide points to a README section that does not exist
- **Where:** course/slides_00_orientation.md:163 ("Setup instructions: root `README.md` → *Getting started*.")
- **Problem:** README.md has "Quickstart" and "Technical Setup" (→ "Prerequisites", "Environment & Verification"); there is no "Getting started".
- **Evidence:** README.md:12, 25-30.
- **Suggested fix:** "root `README.md` → *Technical Setup*".
- **Confidence:** high

### [INCONSISTENT] references.md cites a section/page that no longer exists ("AI basics")
- **Where:** course/references.md:47-49 ("…the method that still trains every neural network today (see "So what is a neural network?" in AI basics).")
- **Problem:** No file or heading called "AI basics" or "So what is a neural network?" exists in the repo (only `course/course_review.md:32` mentions an old "AI basics" page). The content now lives in Module 1 (*How we got here* / *How did it learn?*) and the Dictionary entry "Neural network".
- **Evidence:** `grep -ri "So what is a neural network"` → only references.md.
- **Suggested fix:** "(see Module 1, *How did it learn?*, and "Neural network" in the Dictionary)".
- **Confidence:** high

### [INCONSISTENT] How thoroughly the course was reviewed is described three different ways
- **Where:** README.md:10 ("While thoroughly reviewed, subtle errors may exist"); course/about.md:73-78 ("reviewed by the course organisers. Facts and references were checked against sources, but the text has not yet been checked by a domain expert"); course/orientation.md:56-57 ("written with a lot of help from AI and mostly checked by people")
- **Problem:** "Thoroughly reviewed" vs "not yet checked by a domain expert" vs "mostly checked". For a course that teaches honest AI-use disclosure, the three statements should match; about.md's is the honest one. README also says "two years of personal domain experience", which appears nowhere else.
- **Suggested fix:** Use the about.md wording in all three places.
- **Confidence:** high

### [INCONSISTENT] The list of steps in a module differs between files
- **Where:** course/about.md:105-112 (Chapter, Extra reading, Exercise, Self-check, Wrap-up) vs :188 ("…self-check, progress"); course/slides_00_orientation.md:97-102 (six steps incl. Slides); README.md:23 ("a main chapter, supplementary readings, a practical exercise, and a self-check"); module_05…/README.md:28 (an extra "*Examples* step")
- **Problem:** "Wrap-up" vs "progress"; 4 vs 5 vs 6 steps; "Extra reading" is "Templates and reference files" in about.md:109 but "deep dives, if you want more" on the slide; Module 5's "Examples" step is not in any list.
- **Suggested fix:** Pick one canonical list (the dashboard's) and reuse it verbatim; change about.md:188 "progress" → "wrap-up".
- **Confidence:** high

### [INCONSISTENT] Data-class wording: where do "drafts" go, and what is the condition for Internal?
- **Where:** course/slides_00_orientation.md:142-143 ("Internal | Analysis code, protocols | With training opt-out"; "Confidential | Unpublished DEGs, lipid matrices, drafts"); course/glossary_details.md:291 ("internal (protocols, code without data), confidential (unpublished results, drafts)"); module_01…/README.md:985-986 ("**Internal** | Lab protocols, analysis code without embedded data, grant drafts | With approved account settings (no training use)")
- **Problem:** Module 1 puts *grant drafts* in Internal; slide and glossary put *drafts* in Confidential without qualification. The slide's "With training opt-out" is weaker than Module 1's "approved account settings (no training use)" (a personal opt-out toggle is not an institution-approved account). The slide also drops "without embedded data" from "analysis code".
- **Suggested fix:** Slide/glossary: "Internal: protocols, code without data, grant drafts — approved account, no training use"; "Confidential: unpublished results, manuscript drafts, reviewer comments".
- **Confidence:** high

### [INCONSISTENT] Glossary "Module" column points to modules where the term never appears
- **Where:** course/glossary.md:61 ("Context engineering | … | 2, 3"); also :125 (DPO → 1), :126 (Ensembl → 1, 4), :168-169 (Terminal, venv → 1)
- **Problem:** "Context engineering" occurs nowhere in the Module 2 or Module 3 chapter, self-check or slides (0 hits), although Module 2 is titled "Prompting & Context". "DPO" is never used as an abbreviation in Module 1 (only "data protection officer"); Ensembl appears in Module 1 only in the slides; "terminal"/"venv" are not in the Module 1 chapter (they are in the root README). The about page says chapter links for a term are "found automatically", so these tags are hand-maintained and have drifted.
- **Evidence:** `grep -ci "context engineering" module_02*/*.md module_03*/*.md` → 0.
- **Suggested fix:** Either introduce the term "context engineering" in Module 2 (*How do I give it the right context?*) or drop the module tag; regenerate the Module column from the text.
- **Confidence:** high

### [INCONSISTENT] Facilitator guide vs Module 6 on what `plan.md` must contain
- **Where:** course/facilitator_guide.md:96-98 ("Mentors approve `plan.md` only if it contains an evaluation plan (outcome, ground truth, baseline, threshold).")
- **Problem:** Module 6 README:192 defines `plan.md` as "scope, architecture, roles, minimum viable product" and treats the evaluation plan as a separate step filled in the week before (README:185). (Also outside my files but relevant: `module_06…/slides.md:52` still says "Four tracks"; README says five, with Track E no-code — which the orientation page relies on.)
- **Suggested fix:** Align: either state in Module 6 that `plan.md` includes the evaluation plan, or change the facilitator note to "approve the plan only if the evaluation plan is filled in".
- **Confidence:** medium

---

## UNSUPPORTED

### [UNSUPPORTED] Tool comparisons rest on low-quality secondary sources
- **Where:** course/references.md:175-184 ("Comparisons and coverage (secondary; they don't always agree)": TeamDay, Fello AI, Kingy AI, TechTarget, PromptZone, Maginative, Waimakers, FreeAcademy)
- **Problem:** Apart from TechTarget, these are SEO/affiliate-style blogs or individual posts (PromptZone is a user post; Waimakers is a consultancy page on Mistral+GDPR; FreeAcademy a lesson page). They are being used to back statements about model capabilities and — more seriously — GDPR/privacy properties of vendors. The page is honest that they are secondary, but for a course that teaches "open the source", privacy and capability claims should cite vendor documentation, trust centres/DPAs, or independent benchmarks (e.g. Artificial Analysis, LMArena). I could confirm the Kingy article exists; I could not open the others.
- **Suggested fix:** Replace with primary sources per vendor (OpenAI/Anthropic/Google/Mistral privacy & data-usage pages, model cards, Ollama library pages) and one independent benchmark; keep at most one or two journalistic overviews.
- **Confidence:** medium

### [UNSUPPORTED] Kaplan et al. annotation claims more than the paper shows
- **Where:** course/references.md:74-77 ("Why bigger models and more data help, and why small local models lag on complex reasoning.")
- **Problem:** Kaplan et al. 2020 shows power-law scaling of *test loss* with parameters, data and compute. It does not study reasoning or local/quantised models; the second half is the course's own extrapolation.
- **Suggested fix:** "Shows that a language model's loss falls predictably as parameters, data and compute grow — the empirical basis for 'bigger is usually better' (and, by extension, why small local models are weaker)."
- **Confidence:** high

---

## MINOR

### [MINOR] "Watermark under Fire" is listed without authors; several entries lack venue/pages
- **Where:** course/references.md:133-135 ("**Watermark under Fire (2024).** A robustness evaluation of LLM watermarking.")
- **Problem:** The title is used as the author. Authors: Liang J, Wang Z, Hong S, Ji S, Wang T; first posted Nov 2024 as "WaterPark…", published in *Findings of EMNLP 2025*. Other incomplete entries: Hou & Ji is *Nat Methods* 21(8):1462–1465 (references.md:305-306 gives only "21"); ENCORE is *Nat Commun* 15:8117; GeneGPT is 40(2):btae075; Kirchenbauer "On the reliability…" (line 120) has no annotation and appeared at ICLR 2024; Sharma et al. → ICLR 2024; Khattab et al. → ICLR 2024; Dhuliawala et al. → Findings of ACL 2024; Russell & Norvig has no year in the author slot.
- **Evidence:** https://arxiv.org/abs/2411.13425 ; ACL Anthology 2025.findings-emnlp.1148; PubMed PMIDs 38528186, 39284801, 38341654.
- **Suggested fix:** "**Liang J, et al. (2025).** Watermark under fire: a robustness evaluation of LLM watermarking. *Findings of EMNLP.* arXiv:2411.13425"; add the missing pages/article numbers.
- **Confidence:** high

### [MINOR] references.md: "How these were checked" claim cannot cover everything on the page
- **Where:** course/references.md:9-13 ("Every DOI below was verified against Crossref and every arXiv ID against the arXiv API (8 October 2026)")
- **Problem:** True as far as I can tell for DOIs/arXiv IDs, but ~35 entries on the page are plain web links (news, vendor pages, blogs) with no such check, and the note doesn't say whether the *annotations* were checked against the papers. Also: stray double horizontal rule at lines 19-21; the "Module 1 · The AI tools you'll meet" section title matches no Module 1 heading (the section is *Which tool should I use?*); the Decoder article on Nature's image ban (line 173) is from 2023 while Nature's current policy has documented exceptions.
- **Suggested fix:** Reword: "DOIs and arXiv IDs were verified…; web links were opened on the date shown in each section."
- **Confidence:** medium

### [MINOR] Attention described as "every token … every other token"
- **Where:** course/glossary.md:54 ("lets each token weigh every other token in the context"); course/glossary_details.md:158, 234
- **Problem:** In the decoder-only LLMs the course is about (GPT, Claude, Llama, Gemini), attention is causal: each token attends only to the tokens *before* it. "Every other token … at once" describes the encoder of the 2017 paper/BERT. The figure caption at :235 ("looks back at every other word") is right.
- **Suggested fix:** "lets each token weigh all the tokens before it in the context".
- **Confidence:** high

### [MINOR] Timeline: perceptron as "a single artificial neuron"; AlphaFold 2 "solving" protein folding
- **Where:** course/timeline.md:34-35 ("builds a single artificial neuron that can learn simple patterns"); :194-197 ("solving a fifty-year-old problem in biology")
- **Problem:** Rosenblatt's Mark I Perceptron was a single *layer* of trainable units (hundreds of association units), not one neuron. AlphaFold 2 solved single-chain structure *prediction* to near-experimental accuracy for many proteins at CASP14; "solved protein folding" is the press phrasing and is contested (folding pathways, dynamics, disordered regions, complexes) — the pLDDT glossary entry itself teaches the limits.
- **Suggested fix:** "builds a machine with a single layer of artificial neurons…"; "…largely solving the fifty-year-old problem of predicting a protein's structure from its sequence."
- **Confidence:** high

### [MINOR] Timeline entries without a source / with a thin source
- **Where:** course/timeline.md:281-287 ("2025 · Coding agents become everyday tools") has no *Source* line although the intro (lines 5-6) promises one per event; :289-297 cites only the 2024 regulation text for claims about what Claude/Gemini/ChatGPT do.
- **Suggested fix:** Add e.g. Anthropic's Claude Code GA announcement (May 2025) for the 2025 entry; add the Anthropic and OpenAI primary sources already in references.md:147-149 to the 2026 entry.
- **Confidence:** high

### [MINOR] LPS described two ways
- **Where:** course/glossary.md:134 ("a component of bacterial cell walls") vs course/glossary_details.md:656 ("a component of the outer membrane of certain bacteria")
- **Problem:** LPS is in the outer membrane of Gram-negative bacteria; "cell walls" of bacteria in general is loose (Gram-positives have none).
- **Suggested fix:** Both: "a component of the outer membrane of Gram-negative bacteria".
- **Confidence:** high

### [MINOR] Ollama default context window is now VRAM-dependent
- **Where:** course/glossary_details.md:285, 287 ("Ollama's default on a laptop is only 4,096 tokens"); :376
- **Problem:** Still right for laptops, but current Ollama docs set the default by VRAM: 4k below 24 GiB, 32k at 24–48 GiB, 256k above. Worth one clause so workstation users aren't confused.
- **Evidence:** https://docs.ollama.com/context-length
- **Suggested fix:** "…Ollama's default depends on your graphics memory and is only 4,096 tokens on a typical laptop."
- **Confidence:** medium-high

### [MINOR] Parameters/quantisation rule of thumb: "roughly a third" at 4 bits
- **Where:** course/glossary_details.md:65 ("about 2 GB of memory per billion parameters at full 16-bit precision, and roughly a third of that when quantised to 4 bits")
- **Problem:** 4 bits is a quarter of 16, not a third. The "third" is real (Ollama's default Q4_K_M uses ≈4.9 bits per weight; 4.9 GB vs 16 GB) but a careful reader will trip over the arithmetic; also "full 16-bit precision" — models are usually trained in 16/32-bit; 16-bit is the usual release format, not "full".
- **Suggested fix:** "…and roughly a third of that in the usual '4-bit' formats (which actually average about 5 bits per weight)."
- **Confidence:** high

### [MINOR] Facilitator/slide fallback models and hardware
- **Where:** course/slides_00_orientation.md:166-167 (speaker note: "people with 8 GB RAM can use smaller models (llama3.2:3b, qwen2.5:3b)"); course/facilitator_guide.md:46-47
- **Problem:** Tags exist, but both are 2024 models; the course elsewhere is dated Oct 2026. Not wrong, just worth a recheck against the current Ollama library when Module 1's model choice is revisited. The Module 2 script and experiments are tuned to `llama3.1:8b`; nobody states whether the 3b fallbacks pass the Module 2 exercise.
- **Confidence:** low

### [MINOR] Hook example "before every commit" is not a Claude Code hook event
- **Where:** course/glossary_details.md:330 ("runs automatically when something happens, such as after every file edit or before every commit")
- **Problem:** Claude Code hook events are tool-/session-based (PreToolUse, PostToolUse, Stop, SessionStart …). "Before every commit" is a Git hook unless implemented as a PreToolUse matcher on `git commit`. Fine as a generic statement about "AI coding tools", but learners will look for a commit event. Leave to the Module 3 auditor.
- **Confidence:** medium

### [MINOR] Typos / wording
- **Where:** course/orientation.md:22 ("discuss any uncertainties ont he spot"); course/orientation.md:53-54 ("ask your AI to explain to you what is going on and how you can work around your problems" — advice to paste install errors into a chatbot sits oddly next to "think before you paste"; add "error messages are fine to paste, remove user names/paths").
- **Confidence:** high

### [MINOR] about.md "last checked" table vs reality
- **Where:** course/about.md:126-135 (all rows "8/10 October 2026"; "Claude Code features, settings and commands | Modules 3–5 | 8 October 2026")
- **Problem:** At least two items changed *before* those dates and are not reflected (AGENTS.md support, 18 Sep 2026; AI Omnibus grace period, July 2026), and Node 20 EOL (Apr 2026). The table gives readers more assurance than the content supports. The 6-month recheck would fall due in April 2027; the watermark/EU row needs a recheck now (the 2 Dec 2026 deadline has passed; OpenAI's roll-out and Anthropic's detector status have moved).
- **Suggested fix:** After fixing the items above, update the dates; add a row "EU AI Act dates (Omnibus)".
- **Confidence:** medium

---

## Unverified

- **Crossref/arXiv API re-check** of every DOI/arXiv ID (hosts blocked). All IDs match my bibliographic knowledge and PubMed where applicable, but I did not resolve each DOI live.
- **arXiv:2609.09604** (Nemecek, Chaudhary, Ayday 2026): existence, title, authors and date (9 Sep 2026) confirmed via search index; annotation ("why nobody can check them yet") is consistent with the indexed introduction but I did not read the full text.
- **TechCrunch link** `…/2026/08/11/anthropic-says-it-will-watermark…` (references.md:155): the URL date (11 Aug) precedes the date shown on Anthropic's own post (14 Aug 2026, updated 1 Sep). Could be an earlier press briefing or a re-dated post; could not open TechCrunch to check.
- **OpenAI textGrain** technical-report PDF URL and help-centre article (references.md:149); **Microsoft Learn / GitHub Docs / Adobe / Google blog / BusinessWire / BleepingComputer / Maginative / The Decoder** links — not opened (hosts blocked); search confirmed the OpenAI announcement, BleepingComputer and The Decoder pages exist.
- **Exact go-live date of ChatGPT text watermarking in the EU** (one source: 2 Dec 2026) and which Claude models currently watermark (search returned two conflicting model lists from the Anthropic support page).
- **Official Journal number and article wording of the AI Omnibus** (Art. 111 amendment) — relied on four law-firm summaries.
- **Code of Practice signatories**: Commission page reports ~190 signatories by end of July 2026 (266 later); whether Anthropic/OpenAI/Google are on the list was not confirmed.
- **ENCORE top-level folder names** in glossary_details.md:304 (`Data`, `Processing`, `Manuscript`, `ProjectDocumentation`, `Sharing`) — consistent with my memory of the ENCORE template, not re-checked against the GitHub template.
- **MYCIN "about 600 rules"**, **Tesler "around 1970"** — standard figures (Wikipedia: ~600 rules; Tesler's own site: c. 1970) but sources vary (450–600).
- **Institutional links** in about.md:58-60 (vumc.nl EDS page, amc.nl CFM page) and personal profile links — not opened.
- **Biology details**: "Ccr7 among the most strongly up-regulated genes after LPS in BMDCs", "100 ng/mL LPS for 6 h" — plausible and conventional, not checked against a specific dataset.
- **Microsoft Copilot "(formerly Microsoft 365 Copilot)"** (glossary.md:153): search confirms the *app* was renamed to "Microsoft Copilot" in Aug 2026; whether the paid licence/product in Word/Excel/Teams was also renamed is unclear, so "formerly" may only be true of the app.
- Whether `course/dashboard.html` is in sync with these Markdown sources (not rebuilt, read-only audit).

## Verified OK

References (PubMed-confirmed; DOIs as cited in the course)
- van Kampen et al. 2024, ENCORE, *Nat Commun* 15:8117 — PMID 39284801, [doi:10.1038/s41467-024-52446-8](https://doi.org/10.1038/s41467-024-52446-8)
- Sandve et al. 2013 — PMID 24204232, [doi:10.1371/journal.pcbi.1003285](https://doi.org/10.1371/journal.pcbi.1003285); Wilson et al. 2017 — PMID 28640806, [doi:10.1371/journal.pcbi.1005510](https://doi.org/10.1371/journal.pcbi.1005510); Wilkinson et al. 2016 FAIR — PMID 26978244, [doi:10.1038/sdata.2016.18](https://doi.org/10.1038/sdata.2016.18)
- Jumper et al. 2021 — PMID 34265844, [doi:10.1038/s41586-021-03819-2](https://doi.org/10.1038/s41586-021-03819-2); Abramson et al. 2024 — PMID 38718835, [doi:10.1038/s41586-024-07487-w](https://doi.org/10.1038/s41586-024-07487-w)
- Walters & Wilder 2023 — PMID 37679503, [doi:10.1038/s41598-023-41032-5](https://doi.org/10.1038/s41598-023-41032-5); Singhal et al. 2023 — PMID 37438534, [doi:10.1038/s41586-023-06291-2](https://doi.org/10.1038/s41586-023-06291-2)
- Jin et al. 2024 GeneGPT — PMID 38341654, [doi:10.1093/bioinformatics/btae075](https://doi.org/10.1093/bioinformatics/btae075); Hou & Ji 2024 — PMID 38528186, [doi:10.1038/s41592-024-02235-4](https://doi.org/10.1038/s41592-024-02235-4)
- Liang et al. 2023 (GPT detectors biased) — PMID 37521038, [doi:10.1016/j.patter.2023.100779](https://doi.org/10.1016/j.patter.2023.100779); glossary's ">half of non-native essays flagged" matches the paper (61% average false-positive rate).
- Dathathri et al. 2024 SynthID-Text, *Nature* 634:818–823 — PMID 39443777, [doi:10.1038/s41586-024-08025-4](https://doi.org/10.1038/s41586-024-08025-4); Hochreiter & Schmidhuber 1997 — PMID 9377276, [doi:10.1162/neco.1997.9.8.1735](https://doi.org/10.1162/neco.1997.9.8.1735)

References (bibliographic details correct to my knowledge; annotations fair)
- McCarthy et al. 1955; Legg & Hutter 2007 (arXiv:0706.3639, pp. 17–24, ~70 definitions, summary definition quoted correctly); Russell & Norvig 4th ed. 2020; OECD 2024 memorandum (definition updated Nov 2023); Rumelhart, Hinton & Williams 1986 *Nature* 323:533–536; Vaswani 2017 (eight authors); Devlin 2019 NAACL; Brown 2020 NeurIPS; Kaplan 2020 (arXiv:2001.08361); Liu 2024 TACL 12:157–173; Ji 2023 ACM CSUR 55(12); Bender et al. 2021 FAccT (four authors as listed); Ouyang 2022; Bai 2022; Sharma 2023; Kirchenbauer 2023 ×2; Sadasivan 2023; Schulhoff 2024 (58 text techniques ✓); Sclar 2023/ICLR 2024 ("up to 76 accuracy points" ✓); Lu 2022 ACL; Zheng 2024 Findings of EMNLP (162 roles, 2,410 questions ✓); Wei 2022; Kojima 2022; Wang 2023; Zhou D 2023; Dhuliawala 2023; Zhou Y 2023; Khattab 2023; Greshake 2023 AISec; Lewis 2020; Yao 2023; Schick 2023; Jimenez 2024 — all arXiv IDs match the titles.
- "SynthID-Text … the method Claude's watermark is based on" — confirmed on anthropic.com ("a version of the SynthID-Text approach published by Google DeepMind in a Nature paper in 2024").
- Morrison Foerster article (11 Sep 2026) and the Commission's Code-of-Practice pages exist and say what they are cited for; Nemecek et al. arXiv:2609.09604 exists; arXiv:2411.13425 exists.
- CSO Online Samsung article URL (timeline.md:241) resolves to the cited story (May 2023).

Timeline (dates/events correct)
- Shannon 1948 word-level approximations; 1955 Dartmouth proposal (McCarthy + Minsky, Rochester, Shannon), workshop 1956; Rosenblatt 1958 and the NYT/US Navy quote; ELIZA 1966 and the secretary anecdote; Tesler c. 1970 and the correct wording of his theorem; FDA GLP regulations 1978 after the IBT scandal; backpropagation 1986; second AI winter late 1980s; BPE 1994 (Gage) reused for NMT ~2016 (Sennrich et al.); AIMA 1st ed. 1995; USB 1.0 1996; Deep Blue 1997; "hackathon" coined 1999 (OpenBSD, Sun); Legg & Hutter 2007; AlexNet 2012 on two GTX 580s; transformer 2017; GPT-3 2020; AlphaFold 2 at CASP14 2020; Goodside/Willison prompt injection Sep 2022; ChatGPT 30 Nov 2022, ~100 M users in two months; AutoGPT spring 2023; Samsung leak/ban spring 2023; ChatGPT plugins March 2023 and function calling June 2023; Nobel Prizes 2024 (Hopfield & Hinton; Baker / Hassabis & Jumper); EU AI Act adopted 2024; MCP Nov 2024, adopted by OpenAI/Google/Microsoft within a year, donated to the Agentic AI Foundation (Linux Foundation) Dec 2025.
- Every "In the course:" cross-reference in timeline.md points to a section heading that exists (all headings checked); for 18 of the entries I also confirmed by grep that the cited module mentions the event (Shannon, ELIZA, Tesler, MYCIN, GLP, BPE, USB, Deep Blue, hackathon 1999, AlexNet, Goodside, AutoGPT, Samsung, function calling, Nobel, MCP foundation, Legg & Hutter, Russell & Norvig).

Glossary
- `glossary.md` and `glossary_details.md` contain the same 145 terms in the same order; every entry has More/Example/See also; every "See also" target and every figure path exists.
- Technically sound: token ≈ 0.75 words; Llama 3 vocabulary ≈128k; `llama3.1:8b` = 4.9 GB Q4_K_M on Ollama; 8B × 16 bit ≈ 16 GB; 16-bit ≈ 65k values / 4-bit = 16; top-p; statelessness; RLHF description; constrained decoding via Ollama's `format` field; Jaccard (6/11 = 0.55; 2/4 = 0.5) and precision/recall arithmetic; FDR example (20,000 × 0.05 = 1,000); log2FC examples; pLDDT thresholds (>90, <50); AlphaFold 3 uses diffusion; ReAct introduced 2022; C2PA description and that screenshots strip it; ChatGPT images carry C2PA; SynthID Detector covers images, audio and video (the Oct 2026 public release indeed excludes text); gpt-oss is an OpenAI open-weight model; GDPR Art. 9; ENSG00000111640 = human GAPDH; ENSMUSG00000037944 = mouse Ccr7; R-MMU-166016 = TLR4 cascade; TLR3/poly(I:C), TLR4/LPS, TLR7/8/R848; BMDC/GM-CSF; CCR7–CCL19/CCL21; DESeq2 `results(dds, contrast = c("condition","LPS","ctrl"))`; KEGG "Toll-like receptor signaling pathway".

Orientation / facilitator / README
- Session arithmetic is consistent between about.md (10+30+15+40+20 min) and facilitator_guide.md (table sums to 2:00; Orientation 30 min + 2 h = 2.5 h).
- Facilitator details match the modules: Module 2 `--dry-run` flag exists; "15 runs" = 3 conditions × 5 in the Module 2 self-check; "< 200 line rule" matches Module 3; "10 planted problems" matches the Module 5 self-check; Track C "failure zoo" exists; `course/templates/ai_use_log.md` and `ai_output_verification_checklist.md` exist; `test_ollama_local.py` exists at the cited path; README's "Part 3 of Module 1" (*How do I use it safely?*) and "Part 3 of Module 5" (*How do I keep agents safe?*) are the right parts; "two-day hackathon", "teams of 2–4" and "a track that needs no programming" agree with Module 6.
- Commands: `npx @marp-team/marp-cli@latest … --pptx/--pdf`, `pip install "mcp[cli]"`, `ollama pull llama3.1:8b`, `python -m venv .venv`, VS Code preview shortcuts (Ctrl+K V, Ctrl+Shift+V) and "Marp: Export Slide Deck" are correct; `pip install requests ollama pydantic` matches what the two course scripts import.
