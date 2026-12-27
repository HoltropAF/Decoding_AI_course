# Audit — Module 2 (Prompting & Context) + cross-course templates

Files audited (all read in full): `module_02_prompting_and_context/README.md`, `self_check.md`, `slides.md`,
`templates/structured_bio_prompt.json`, `course/templates/ai_use_log.md`,
`course/templates/ai_output_verification_checklist.md`. Exercise instructions compared against
`exercises/extract_deg_pathways.py` (read; `--dry-run` executed successfully; no model call made).

Method note: direct fetches of arxiv.org, docs.ollama.com and reactome.org are blocked in this session
(network allow-list). Verification used WebSearch results (which surface arXiv/ACL/vendor-doc snippets).
Where a claim rests on my own knowledge of a pre-2024 paper rather than a retrieved snippet, it says so.

Counts: ERROR 2 · STALE 2 · INCONSISTENT 6 · UNSUPPORTED 2 · MINOR 8

---

### [ERROR] The "good" prompt asserts "all genes UP" for a list containing Ldlr and Hmgcr, which the course's own data and slide notes say are DOWN
- **Where:** `module_02_prompting_and_context/README.md:336-337` ("CONTEXT: Bulk RNA-seq, murine BMDCs, LPS 6 h vs control. DESeq2, padj < 0.05. All genes below are UP-regulated.") with gene list at :345 (`Ccr7, Il12b, Cd40, Cd86, Fscn1, Socs3, Ldlr, Hmgcr`); same on `slides.md:100-109` ("…DESeq2 padj<0.05, all UP" / `<genes>Ccr7, Il12b, Cd40, Cd86, Ldlr, Hmgcr</genes>`); reused in the no-code exercise `README.md:1014-1019`.
- **Problem:** The model-answer prompt, presented as the example of *correct context*, contains a false statement by the course's own account. (a) `slides.md:112-115` speaker note: "Ldlr and Hmgcr are usually DOWN after LPS" — and it attributes the problem to the *bad* prompt only, although the good prompt on the same slide explicitly says "all UP". (b) The exercise demo data has `Ldlr −1.35`, `Hmgcr −1.10` (`extract_deg_pathways.py:51`), and the template example has `Ldlr −1.35` (`structured_bio_prompt.json:62`). (c) The think-box at `README.md:369-376` explains that a wrong direction statement yields "pathway interpretations with the wrong sign" — which is exactly what the good prompt would cause. Learners doing the no-code exercise are told to paste this prompt.
- **Evidence:** conflicting lines above. Literature on the biology is itself mixed (macrophage data: early repression of cholesterol-biosynthesis genes after TLR4 activation, later increase; no direct DC data found), so the slide note's "usually DOWN" is also stated too confidently — see MINOR below.
- **Suggested fix:** Either (1) remove Ldlr/Hmgcr from the "all UP" list and use only induced genes (Ccr7, Il12b, Cd40, Cd86, Fscn1, Socs3, Il6, Cxcl10), or better (2) keep them and change the good prompt to give direction per gene (`Ccr7 (up), … Ldlr (down), Hmgcr (down)` or a small gene/log2FC table), which also matches what the script does. Then fix the slide note so it no longer contradicts the slide.
- **Confidence:** high (that it is an internal contradiction); low on what the "true" biology is.

### [ERROR] Few-shot example labels Cxcl9/Cxcl10 as members of Reactome "Interferon gamma signaling" — they do not appear to be in that Reactome pathway
- **Where:** `templates/structured_bio_prompt.json:108-125` (`"name": "Interferon gamma signaling", "database": "Reactome", "genes": ["Cxcl9", "Cxcl10", "Stat1"], "confidence": "high"`); same example in `README.md:423-425`.
- **Problem:** The template's own rule is "Use official pathway names from the named database; do not invent pathway names" and the course tells learners to check memberships in Reactome. The one worked example the model is shown assigns two chemokines to a Reactome pathway (R-HSA-877300) whose curated participant list (IFNG, IFNGR1/2, JAK1/2, STAT1, IRFs, GBPs, HLA genes, SOCS1/3, TRIMs, OAS…) does not include CXCL9 or CXCL10; they are IFN-γ *target* genes (MSigDB Hallmark "Interferon gamma response"), not Reactome pathway members. The example therefore models, with "confidence: high", exactly the plausible-but-unverified database attribution the module warns about, and a learner who spot-checks it will find a mismatch.
- **Evidence:** ComPath mirror of Reactome R-HSA-877300 (93 genes; CXCL9/CXCL10 absent) https://compath.scai.fraunhofer.de/pathway/reactome/R-HSA-877300 ; MSigDB card https://www.gsea-msigdb.org/gsea/msigdb/mouse/geneset/REACTOME_INTERFERON_GAMMA_SIGNALING.html . reactome.org itself could not be reached from this session, so the full current member list was not downloaded.
- **Suggested fix:** Confirm in Reactome (search CXCL10 → pathways). Then either change the example to genes that are in the pathway (e.g. `Stat1, Irf1, Socs1` → "Interferon gamma signaling", Reactome) or relabel the database (`"database": "Other"`, name "Interferon gamma response (MSigDB Hallmark)"). Bump `template_version`.
- **Confidence:** medium (membership list from a mirror + my recollection of the gene set; not confirmed on reactome.org).

### [STALE] "Through an API … you can [set the temperature]" / "temperature 0–0.2 for extraction" no longer holds for several current frontier models
- **Where:** `README.md:137-140` ("In a chat app you usually can't set the temperature at all … through an API or in Ollama you can."); checklist `README.md:776`; `slides.md` hallucination checklist; `ai_output_verification_checklist.md` §5 ("Temperature and other parameters recorded"); `structured_bio_prompt.json:8`.
- **Problem:** Since Claude Opus 4.7 (April 2026) the Anthropic API rejects non-default `temperature`/`top_p`/`top_k` (HTTP 400) on that model line; OpenAI's reasoning models likewise accept only the default temperature. A learner who moves the Module 2 pattern from Ollama to a cloud API will hit an error or a silently ignored setting. The advice remains valid for Ollama/local models and many older/smaller API models.
- **Evidence:** multiple migration write-ups citing Anthropic's Opus 4.7 migration guide, e.g. https://github.com/Comfy-Org/ComfyUI/issues/13923 , https://openrouter.ai/docs/guides/evaluate-and-optimize/model-migrations/claude-4-7 (primary Anthropic page not fetched — confirm at platform.claude.com before editing).
- **Suggested fix:** Add one sentence: "Some of the newest cloud models (e.g. recent Claude Opus and OpenAI reasoning models) no longer let you set temperature at all; there, consistency comes from the prompt, structured output and measuring agreement between runs. Locally in Ollama you can always set it." Reword checklist item to "`temperature` at 0–0.2 for extraction tasks *where the model lets you set it*".
- **Confidence:** medium-high.

### [STALE] Claude API structured-output description is out of date; forced tool use is not constrained decoding
- **Where:** `README.md:699-702` ("in the Claude API you define a tool with an `input_schema` and force it with `tool_choice`, or use structured outputs where available; OpenAI and Gemini call it `response_format` and `response_schema`.")
- **Problem:** (1) Structured outputs are now generally available on the Claude API via `output_config.format` with `type: "json_schema"` (the Nov-2025 beta field `output_format` was renamed); "where available" undersells it and the primary route is now this, not the tool workaround. (2) The sentence sits under "layer 2 … makes the server *constrain* generation", but plain forced tool use (`tool_choice` without `strict: true`) does not guarantee schema-valid arguments — only strict tool use / `output_config.format` use grammar-constrained decoding. As written it over-promises for the tool route.
- **Evidence:** https://platform.claude.com/docs/en/build-with-claude/structured-outputs (GA; `output_config.format`; old beta header `structured-outputs-2025-11-13`).
- **Suggested fix:** "in the Claude API you pass the schema in `output_config.format` (structured outputs) or mark a tool `strict: true`; OpenAI calls it `response_format`, Gemini `response_schema`/`response_json_schema`." Consider adding "check the current docs — these names change".
- **Confidence:** high for (1), medium-high for (2).

### [INCONSISTENT] "About eight" vs "about six" techniques; slides and self-check list fewer than the chapter
- **Where:** `README.md:238` ("You don't need 58 techniques. About eight do most of the work") and the 8-row table at :392-401; `slides.md:74-75` speaker note ("lists 58 techniques; about six do most of the work") and a 6-row toolkit table (no Debate, no ReAct); `self_check.md:11-12` lists four.
- **Problem:** Same statement with two different numbers; the slide deck silently drops two techniques (debate, ReAct) that the chapter teaches and the "Which tool when?" table uses.
- **Evidence:** lines above.
- **Suggested fix:** Pick one. Either add Debate and ReAct rows to the slide table and say "eight", or say in the README "about six, plus two you will meet again later".
- **Confidence:** high.

### [INCONSISTENT] Three layers or four layers of enforcement
- **Where:** `README.md:690-692` ("three layers of enforcement … and a fourth that is never optional"), :731 figure caption "Four layers", :945 ("four layers of enforcement"), :1029 ("explain each enforcement layer"); `self_check.md:14` and :233-234 ("name the three enforcement layers"); `slides.md:39`, :155 ("Three layers of JSON enforcement") followed by a slide showing the *four*-layer figure; script docstring "three enforcement layers".
- **Problem:** A learner asked in the self-check to "name the three layers" after a chapter summary that says "four layers" will be unsure whether "you" counts. Not wrong, but the count flips within one module.
- **Evidence:** lines above.
- **Suggested fix:** Standardise on "three automated layers plus you" everywhere (summary at :945 → "three layers of enforcement plus a human check"; figure alt text likewise).
- **Confidence:** high.

### [INCONSISTENT] Exercise task 5 ("add a field to the schema and prompt") cannot work by editing the template alone — the enforced schema lives in the Python script
- **Where:** `README.md:1007-1008` ("Add a field `"lipid_metabolism_link": bool` to the schema and prompt. What changes?"); also task 4 at :1003-1005 ("add … a `"reasoning"` field before the answer"); `slides.md` Exercise slide ("add a field to the schema").
- **Problem:** The README says the script "Fills `templates/structured_bio_prompt.json`" and the only schema a learner has seen is `output_schema` in that file. But the schema sent to Ollama in `format` and used for validation is `PathwayReport.model_json_schema()` from the Pydantic classes in the script (`extract_deg_pathways.py:60-74, 233`), both with `extra="forbid"`. The template's `output_schema` is only printed into the prompt text. Consequences if the learner edits only the JSON template: with schema on, constrained decoding prevents the new field from ever appearing ("nothing changes", confusingly); with `--no-schema`, the model emits the field and Pydantic rejects it on every attempt → the run aborts after 3 attempts. The task never says to edit the `.py` file, and the "non-coder friendly" framing suggests it is a template edit.
- **Evidence:** script lines cited; comment at script:58 "Schema (must match output_schema in the JSON template)" confirms there are two copies that must be kept in sync by hand.
- **Suggested fix:** Reword task 5: "Add `lipid_metabolism_link: bool` in **two** places: the `Pathway` class in `extract_deg_pathways.py` and `output_schema` in the template (they must match). First change only the template and run it — what happens, and why?" Same hint for the `reasoning` field in task 4. (Longer term: generate the template schema from the Pydantic model so there is one source of truth.)
- **Confidence:** high.

### [INCONSISTENT] Exercise task 6 (public DEG list from GEO) silently runs under the built-in "mouse BMDC + LPS" context, and a GEO2R table will not load as-is
- **Where:** `README.md:1009-1010` ("Swap in a public DEG list (for example from GEO) and record the model, version and prompt template version"); `README.md:981` ("`--input my_degs.csv   # CSV with gene, log2FoldChange, padj`").
- **Problem:** (1) `build_prompt` fills *all* context placeholders from the template's `example_values` (Mus musculus, BMDCs, LPS 100 ng/mL 6 h, DESeq2, MGI symbols…). Only `--organism` and `--comparison` can be overridden from the CLI (script:275-276, 285-286); `experimental_system`, `analysis_method`, `identifier_type`, `additional_background` cannot. A learner who follows the README (which mentions neither flag) will annotate, say, a human tumour list while the prompt tells the model the data are LPS-stimulated mouse BMDCs — the exact context-bias failure the chapter warns about (`README.md:602-604`, self-check critical question 3), with nothing on screen to alert them. (2) GEO does not ship DEG lists; the usual route is GEO2R, whose table headers are `ID, adj.P.Val, P.Value, t, B, logFC, Gene.symbol, Gene.title`. The script recognises `adj.P.Val` and `logFC` but not `Gene.symbol` (GENE_COLS = gene, symbol, gene_name, gene_symbol) → "Missing column" error.
- **Evidence:** script:80-82, 124-131, 275-286; GEO2R column names https://www.ncbi.nlm.nih.gov/geo/info/geo2r.html (column names seen in a third-party GEO2R export; verify on a real download).
- **Suggested fix:** In task 6 add: "Edit the `context.example_values` in a copy of the template (organism, system, comparison, method, identifier type) — or at least pass `--organism` and `--comparison` — and check with `--dry-run` that the context describes *your* data. If your table comes from GEO2R, rename `Gene.symbol` to `gene`." Document `--organism`, `--comparison`, `--max-genes`, `--temperature`, `--num-ctx`, `--model` in the README command block. (Code owner: consider adding `gene.symbol` to GENE_COLS and a `--template` flag.)
- **Confidence:** high for (1); medium for the exact GEO2R header.

### [INCONSISTENT] "The course scripts raise that limit for you" — only the Module 2 script does
- **Where:** `README.md:180-183` ("Ollama, by default, gives a model only a small working memory (often 4,096 tokens on a normal laptop) and quietly drops whatever doesn't fit, without an error; the course scripts raise that limit for you.")
- **Problem:** `num_ctx` is set only in `module_02…/extract_deg_pathways.py`. The Module 1 script `test_ollama_local.py` does not set it, and Track B's README tells learners to set it themselves (`track_b_local_immunology_rag/README.md:89-90`). The plural promise is false, and it matters because it tells learners they need not think about it.
- **Evidence:** `grep -rl num_ctx` → only the Module 2 script and the Track B README.
- **Suggested fix:** "…this module's exercise script raises it to 8,192 (`--num-ctx`); in your own scripts you must set `num_ctx` yourself."
- **Confidence:** high.

### [INCONSISTENT] README's list of what the script checks is incomplete; "Module 1 test script" numbers are not in Module 1
- **Where:** `README.md:990-992` ("runs semantic checks: no invented genes, directions consistent with the fold changes, no gene both assigned and unassigned"); `README.md:106-109` ("You'll see this in the Module 1 test script: 72 prompt tokens were read almost instantly, the 155 output tokens came out at about 6.5 tokens per second, and 25 seconds went into loading the 4.9 GB model").
- **Problem:** (1) The script also fails a run if any input gene appears in neither a pathway nor `unassigned_genes` (script:220-226) — in practice probably the most frequent retry cause, and learners will see that error without having been told about it. (2) The token/speed figures are one author-machine run; they appear nowhere in Module 1's README or script, yet are phrased as what "you'll see". Learners will see different numbers (and ~0 s load time on a warm model).
- **Evidence:** script lines; `grep` for "6.5"/"72 prompt" in module_01 returns nothing.
- **Suggested fix:** (1) add "and every input gene is accounted for (assigned or listed as unassigned)". (2) "On our test laptop the Module 1 script reported, for example, 72 prompt tokens … — your numbers will differ."
- **Confidence:** high.

### [UNSUPPORTED] "Claude, ChatGPT and Copilot summarise long chats too, but quietly"
- **Where:** `README.md:193-194`.
- **Problem:** Stated as fact for three products. Claude's apps do have automatic context management that summarises earlier messages (plan/model dependent). For ChatGPT and Microsoft Copilot I found no official documentation that long chats are *summarised*; third-party descriptions say the oldest turns are truncated/dropped (ChatGPT) or the conversation is simply capped (Copilot). The chapter itself says "dropped or summarised" at :174, which is the safer wording.
- **Evidence:** search turned up only secondary sources; no OpenAI or Microsoft help-centre statement located.
- **Suggested fix:** "Chat apps handle overlong chats quietly too — by summarising earlier turns (Claude) or dropping the oldest ones — which is one reason details from the start slowly get lost."
- **Confidence:** medium.

### [UNSUPPORTED] Persona study is cited as "Zheng et al. 2023", but the 2023 version of that arXiv paper reported the opposite headline
- **Where:** `README.md:309-312` ("a study of 162 different personas across four model families and over 2,400 factual questions found that adding a persona … did not improve accuracy … ([Zheng et al. 2023](https://arxiv.org/abs/2311.10054))"); `self_check.md:89`; `slides.md` toolkit note ("Zheng 2023").
- **Problem:** The numbers (162 roles, 4 LLM families, 2,410 questions) and the "no improvement" conclusion belong to the revised paper, published in Findings of EMNLP 2024 under a new title ("When 'A Helpful Assistant' Is Not Really Helpful: Personas in System Prompts Do Not Improve Performances of Large Language Models"). The original November-2023 arXiv v1 ("Is 'A Helpful Assistant' the Best Role…?", 3 models, 2,457 questions) concluded that some roles *improve* performance. The arXiv link resolves to the latest version so the link works, but the year is wrong for the claim, and a reader finding v1 will see a contradiction. Also worth one clause: the study used open-source models only.
- **Evidence:** https://aclanthology.org/2024.findings-emnlp.888/ ; https://arxiv.org/abs/2311.10054v2 (and v1 abstract surfaced in search).
- **Suggested fix:** Cite as "Zheng et al. 2024 (Findings of EMNLP)" with the ACL Anthology link, in all three files; add "(on open-source models)".
- **Confidence:** high.

### [MINOR] CO-STAR is credited to Sheila Teo; it was created by GovTech Singapore's Data Science & AI team
- **Where:** `README.md:295-299` ("**CO-STAR** … from the data scientist Sheila Teo, who won Singapore's first GPT-4 prompt engineering competition with it in 2023").
- **Problem:** Teo popularised CO-STAR in her write-up but states there that it is the work of GovTech Singapore's Data Science & AI team (it is in GovTech's Prompt Engineering Playbook, Aug 2023). Competition (Prompt Royale) date 8 Nov 2023 and her win are correct.
- **Evidence:** https://www.tech.gov.sg/technews/mastering-the-art-of-prompt-engineering-with-empower/ ; GovTech playbook https://www.developer.tech.gov.sg/products/collections/data-science-and-artificial-intelligence/playbooks/prompt-engineering-playbook-beta-v3.pdf
- **Suggested fix:** "…**CO-STAR** …, developed by GovTech Singapore's data science team and made famous by Sheila Teo, who won … with it in 2023".
- **Confidence:** high.

### [MINOR] Same paper cited as "Liu et al. 2024" (DOI) and "Liu et al. 2023" (arXiv) within one chapter
- **Where:** `README.md:178` (TACL DOI, 2024) vs `README.md:600` (arXiv 2307.03172, 2023).
- **Problem:** Looks like two different sources. Both identifiers are correct.
- **Evidence:** https://aclanthology.org/2024.tacl-1.9/
- **Suggested fix:** Use the TACL 2024 citation both times.
- **Confidence:** high.

### [MINOR] Slide note "Ldlr and Hmgcr are usually DOWN after LPS" is stated with more certainty than the literature supports
- **Where:** `slides.md:112-115`.
- **Problem:** Published macrophage data are time- and context-dependent (early repression of sterol-biosynthesis genes via type I IFN/25-HC; increases in cholesterol/fatty-acid synthesis 12–18 h after TLR activation; LPS reported to induce HMGCR protein at 8 h). I found no direct BMDC 6 h evidence. The course's demo data are explicitly synthetic, so this only needs softer wording.
- **Evidence:** e.g. https://pmc.ncbi.nlm.nih.gov/articles/PMC5553565 , https://pmc.ncbi.nlm.nih.gov/articles/PMC9746817 (mixed findings, macrophages).
- **Suggested fix:** "…in our synthetic demo data Ldlr and Hmgcr go DOWN; without context the model cannot know direction." (and fix the slide itself, see first ERROR).
- **Confidence:** medium.

### [MINOR] Exercise task 4 options: template already has a few-shot example; "remove the role" has no safe way to be done
- **Where:** `README.md:1003-1005` ("add a few-shot example, or a `"reasoning"` field before the answer, or remove the role").
- **Problem:** The template already ships one few-shot example (so "add" really means "add a second / remove it"); deleting the `role` block from the JSON crashes the script (`template["role"]["defaults"]`, script:127, 133) — the learner has to blank the `persona` string instead; the `reasoning` field needs the Pydantic edit (see task-5 finding).
- **Evidence:** script lines; template :108-126.
- **Suggested fix:** "remove the few-shot example or add a second one; or set `role.persona` to an empty string; or …".
- **Confidence:** high.

### [MINOR] No-code exercise tells learners to paste a prompt that contains a placeholder schema
- **Where:** `README.md:354-355` (`SCHEMA: { ...JSON schema... }`) used by `README.md:1017-1019`.
- **Problem:** The "good" prompt says "Output a single JSON object matching the schema below" but the schema is a literal placeholder; no copy-pasteable schema is given for chat users.
- **Suggested fix:** Give a 6-line example object in place of the placeholder, or for the no-code version say "ask for a table with columns pathway / database / genes / confidence / rationale".
- **Confidence:** high.

### [MINOR] Self-check mini-experiment: results table asks for "Mean retries" that the snippet does not compute; snippet crashes with <2 result files
- **Where:** `self_check.md:160-183`.
- **Problem:** `statistics.mean(jacc)` raises `StatisticsError` if a condition produced 0–1 files (likely for `--no-schema`, where failed runs write no file, as the text itself notes at :184). "Mean retries" must be derived by hand from `attempts − 1`.
- **Suggested fix:** Print `statistics.mean(attempts) - 1` and guard `mean(jacc) if jacc else float('nan')`.
- **Confidence:** high (read, not executed against a model).

### [MINOR] Prompt-injection history: Goodside's demo was the public trigger, not the first discovery
- **Where:** `README.md:787-794`.
- **Problem:** Accurate as far as it goes (Goodside tweet 11–12 Sep 2022; Willison coined the term 12 Sep 2022; URL correct). The company Preamble reports having disclosed the vulnerability privately to OpenAI in May 2022. Optional nuance only. The section heading "it's not a bug, it's a feature" could be read literally by non-native readers.
- **Suggested fix:** optional: "…was shown publicly in September 2022…".
- **Confidence:** medium (Preamble claim from memory).

### [MINOR] `ai_use_log.md` example rows pre-date the note beneath them; small template polish
- **Where:** `course/templates/ai_use_log.md:21-22` (rows dated 2026-01-15/20) and :35-39 ("since August 2026, text from Claude, Gemini and (in the EU) ChatGPT may carry an invisible watermark").
- **Problem:** Content is correct and matches Module 1 (see Verified). Only nit: for Claude the watermark applies to models launched from 2 Aug 2026 with older models phased in; the EU legacy grace period ended 2 Dec 2026, so the sentence will keep drifting — point to Module 1 rather than restating product facts in a template people copy into projects.
- **Suggested fix:** Shorten to "AI-generated text may carry an invisible watermark (Module 1, part 4). A watermark is not a disclosure…".
- **Confidence:** medium.

---

## Unverified

- `README.md:520-523` — Wang et al. 2024 (arXiv 2410.21591): paper, 293 tasks (128 Python/165 R, 39 studies, TCGA-type genomics + clinical data) confirmed. The "about 35% to 57%" figure matches a search snippet "56.6% versus 35.3%" attributed to chain-of-thought prompting with a step-by-step plan in v2, but the snippet was truncated and I could not open the paper. Note the work is now published in *Nature Biomedical Engineering* ("Making large language models reliable data science programming copilots for biomedical research") with partly different numbers (overall <40%; plan-refining agent 74%) — consider citing the journal version.
- `README.md:236` — "a team of more than thirty researchers": arXiv v3 lists 31 authors; later versions list more. Probably fine; exact count not confirmed.
- `README.md:74-76` — "Modern chat models are much less sensitive [to formatting] than the models in those studies": plausible, no source given, none found.
- `README.md:751-753` — "it took three attempts to get a run that passed [the semantic checks]": author's own run; not reproducible here (no Ollama).
- `README.md:138-139` — "the company picks a middle value [of temperature] for you" in chat apps: vendors do not publish this.
- `README.md:148-156` — watermark mechanics (weak in code/facts, strong in prose): consistent with Module 1 and with SynthID-Text literature as I know it; Module 1's auditor should own the detailed check.
- `README.md:318-319` — "custom instructions or a Project in Claude, ChatGPT or Copilot": Projects exist in Claude and ChatGPT; did not verify Copilot's current equivalent.
- Reactome membership of CXCL9/CXCL10 (see ERROR 2) — reactome.org unreachable; verified only via a mirror.
- Preamble's May-2022 prior disclosure of prompt injection — from memory.
- Biology of the synthetic demo (Cd36, Ppara, Asah1 down; Cers6, Sptlc2 up after LPS) — labelled synthetic in the script; not checked gene by gene.

## Verified OK

- Sclar et al. 2023 (arXiv 2310.11324): formatting-only changes, spread of up to 76 accuracy points (LLaMA-2-13B), recommendation to report a range — correct (own knowledge of the paper; arXiv fetch blocked).
- Lu et al. 2022 (arXiv 2104.08786, "Fantastically Ordered Prompts", ACL 2022): example order → near-SOTA vs near-random — correct (own knowledge).
- Brown et al. 2020 (GPT-3, arXiv 2005.14165), "in-context learning" — correct.
- Schulhoff et al. 2024, The Prompt Report: 58 text prompting techniques, 33 vocabulary terms — confirmed (arXiv abstract via search).
- Zheng et al.: 162 personas, 4 LLM families, 2,410 questions, no improvement — confirmed for the EMNLP-2024 version (see citation-year finding).
- Wei et al. 2022 (CoT, 2201.11903); Kojima et al. 2022 (2205.11916) 17.7% → 78.7% on MultiArith with text-davinci-002; Wang et al. 2022 self-consistency (2203.11171) +17.9 points on GSM8K; Du et al. 2023 debate (2305.14325); Zhou et al. 2022 least-to-most (2205.10625); Dhuliawala et al. 2023 CoVe (2309.11495); Yao et al. 2022 ReAct (2210.03629); Zhou et al. 2022 APE (2211.01910); Khattab et al. 2023 DSPy (2310.03714); Greshake et al. 2023 (2302.12173); Lewis et al. 2020 RAG (slides) — IDs, authors, years and described findings all match (own knowledge; pre-2024 literature).
- Liu et al., "Lost in the Middle", TACL 12:157-173 (2024), DOI 10.1162/tacl_a_00638 — confirmed (ACL Anthology / Crossref).
- Sheila Teo won GovTech's Prompt Royale (Singapore's first GPT-4 prompt engineering competition), Nov 2023; TDS URL live — confirmed.
- Goodside (Sept 2022) / Willison naming "prompt injection" on 12 Sep 2022; link correct — confirmed (own knowledge).
- Ollama default context 4,096 tokens on machines with <24 GiB VRAM (32k at 24–48 GiB, 256k ≥48 GiB); silent truncation; `num_ctx` / `OLLAMA_CONTEXT_LENGTH` — README wording "often 4,096 tokens on a normal laptop" is accurate (docs.ollama.com/context-length via search).
- Ollama `format` field accepts a JSON schema in `/api/chat` (structured outputs, Ollama ≥ 0.5) — correct. OpenAI `response_format`, Gemini `response_schema` — correct names.
- Claude Code `/context` and `/compact` — exist and do what is described.
- Pydantic v2 snippet (`Field(min_length=1)` on a list, `model_json_schema()`, `model_validate_json()`) — valid API; identical in spirit to the script.
- Watermark statement in `ai_use_log.md` and checklist: Anthropic announced a SynthID-Text-based watermark for Claude text in Aug 2026 (models launched from 2 Aug 2026, worldwide), EU AI Act Art. 50 obligations applied from 2 Aug 2026 — confirmed (https://www.anthropic.com/news/claude-text-watermark , https://support.claude.com/en/articles/16266773). Consistent with Module 1 §4 ("Can you tell what AI made?"); the cross-reference "Module 1, part 4" is correct.
- Exercise ↔ script: `--dry-run`, `--input`, `--output`, `--no-schema` exist and behave as described; default output `pathways.json`; default model `llama3.1:8b`; `num_ctx` 8192; temperature 0.1 and max 2 retries come from the template (matches slides "max 2" and self-check "T=0.1"); `attempts` is recorded under `provenance`; failed runs write no file; `pip install requests pydantic` is sufficient; CSV aliases work for DESeq2/limma/edgeR-style headers; `--dry-run` ran cleanly here and shows all five parts (role as SYSTEM, then CONTEXT / INSTRUCTION / INPUTS / CONSTRAINTS). Both invocation styles (`python exercises/…` from the module folder; `cd exercises` in the self-check) work because the template path is resolved relative to the script.
- Cross-references: figures `context_resend.svg`, `enforcement_layers.svg` exist; Module 1 covers RAG (:660) and reasoning models (:600); Track B is the local RAG track; Module 3 = skills/CLAUDE.md, Module 4 = MCP/tools, Module 5 = agents/subagents; `course/about.md` points to `course/templates/ai_use_log.md`; `course/references.md` has the journal-policy section the log refers to; `ProjectDocumentation/` folder naming matches Module 4.
- DESeq2 details in template (Wald test, Benjamini–Hochberg, `padj`, `log2FoldChange`), `Ccr7`/`CCR7` mouse/human symbol convention, llama3.1:8b ≈ 4.9 GB — correct.
- `ai_output_verification_checklist.md`: no factual problems found.
