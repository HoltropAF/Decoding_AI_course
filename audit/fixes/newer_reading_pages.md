# Fix log: Extra-reading pages and reproducibility guide (audit + fix)

Files: course/inside_the_model.md, course/ai_built_for_biology.md, course/ai_in_papers_and_grants.md,
course/local_models_further.md, docs/reproducibility.md. Checked 2026-12-27.

Method and its limit: PubMed tools for all biomedical citations (metadata for 12 papers; full text of
Kedzierska 2025 and Ahlmann-Eltze 2025 read against the deep-dive numbers). WebSearch for everything else.
WebFetch could not open ANY primary page in this session (docs.ollama.com, nwo.nl, elsevier.com, nature.com,
icmje.org, erc.europa.eu, python.org all blocked by the session network; GitHub API also blocked). So policy
and Ollama facts rest on search-result summaries of the primary pages plus secondary reporting, not on a
read of the pages. Where that matters it is said below and hedged/dated in the text.

## Findings (where · problem · evidence · change · confidence)

### course/ai_in_papers_and_grants.md
1. Opening (Nikkei story) · "One university withdrew a paper and called the practice unacceptable" is not
   what was reported: an author (a KAIST associate professor in the original Nikkei piece) called it
   inappropriate and withdrew the paper; also "several countries" was eight · https://techcrunch.com/2025/07/06/researchers-seek-to-influence-peer-review-with-hidden-ai-prompts ,
   https://www.theregister.com/2025/07/07/scholars_try_to_fool_llm_reviewers/ · reworded to "One author
   called it inappropriate and withdrew the paper", "eight countries", and the Waseda quote now matches the
   reported wording ("lazy reviewers") · high.
2. AI-researched box · dated 13 October 2026; several policies changed in 2026 · see items below · re-dated
   27 December 2026, says which bodies revised in 2026 and that some wording is second-hand · high.
3. Part 1, authorship and disclosure · STALE: ICMJE updated the Recommendations in January 2026 with a new
   Section V on AI; text still described the 2023/24 wording only · https://www.icmje.org/news-and-editorials/updated_recommendations_jan2026.html ,
   https://thepublicationplan.com/2026/03/20/icmje-recommendations-2026-update-whats-new/ · added "since
   January 2026 in a section of their own", "disclose at submission"; kept acknowledgements-vs-methods
   split (secondary sources say it is retained); Further reading updated · medium (Section V text itself
   not read).
4. Part 1, disclosure · STALE: Elsevier revised its journal policy on 18 Aug 2026; "short disclosure
   statement in a separate section before the references" replaced/extended by a declaration statement at
   submission (tool name/version), spelling/grammar checkers exempt · https://www.elsevier.com/connect/updated-generative-ai-policies-for-journals-supporting-responsible-use-while-protecting-trust ,
   https://www.researchinformation.info/news/elsevier-updates-generative-ai-policies-for-authors-and-editors/ ·
   rewritten, dated "August 2026" · medium.
5. Part 1, figures · STALE/too broad: "Elsevier and the Nature journals don't allow generative AI to create
   or alter images" — still true for Nature Portfolio; Elsevier's Aug 2026 revision (as reported) separates
   explanatory diagrams (allowed with a caption note) from primary research images (not allowed) and bars
   general image generators for graphical abstracts · same Elsevier sources; Nature: https://www.nature.com/nature-portfolio/editorial-policies/ai ·
   rewritten, Elsevier part marked "as reported" · medium (Elsevier), high (Nature).
6. Part 2, NWO · "Since 2026 … hidden prompts" imprecise; policy was updated March 2026, which also
   simplified the transparency rule to "report GAI only when used as a source, in the references" ·
   https://www.nwo.nl/en/news/nwo-policy-on-generative-ai-updated ,
   https://www.erasmusmagazine.nl/en/2026/03/20/nwo-verbiedt-geheime-ai-prompts-bij-subsidieaanvraag/ ·
   reworded with the month and the simplification · high.
7. Part 2, NWO detection · "its results aren't accepted as evidence; if misuse is suspected, the applicant
   is asked to explain" could not be confirmed; confirmed part is "not reliable, therefore not used" ·
   Erasmus Magazine article above · cut to the confirmed statement · medium.
8. Part 3, NWO referees · "including as a language aid or for translating their review" could not be
   confirmed · confirmed: "use of generative AI is completely prohibited when assessing an application" ·
   removed the unconfirmed specifics · medium. (If the author has the policy PDF open and the wording is
   there, it can go back in.)
9. Part 2, EC guidelines · "updated in May 2026" is right; it is the third version · https://www.eubuero.de/en/news-erc-2026-06-02-4569.html ,
   https://current.ndl.go.jp/car/278520 · now "third version (May 2026)" · high.
10. Part 2, NIH NOT-OD-25-132 · correct (17 July 2025; six per calendar year; from the 25 Sept 2025 receipt
    date; still in force 2026) · https://www.grants.nih.gov/news-events/nih-extramural-nexus-news/2025/07/apply-responsibly-policy-on-ai-use-in-nih-research-applications-and-limiting-submissions-per-pi ·
    added "since the September 2025 deadlines" and "calendar year" · high.
11. Part 3, ERC · correct; date is 24 March 2026; the "local model doesn't help because of non-delegation"
    paragraph is supported · https://erc.europa.eu/news-events/news/erc-clarifies-limits-ai-use-grant-evaluation ·
    added the day · high.
12. No change, verified: Nature editorial Jan 2023 (PMID 36694020, https://doi.org/10.1038/d41586-023-00191-1);
    Springer Nature copy-editing exemption, Methods-section documentation, reviewer rules; NIH reviewer ban
    NOT-OD-23-149 (2023).

### course/ai_built_for_biology.md
All 11 cited papers verified in PubMed (authors, year, journal, DOI). According to PubMed:
Lin 2023 https://doi.org/10.1126/science.ade2574 · Hayes 2025 https://doi.org/10.1126/science.ads0018 ·
Theodoris 2023 https://doi.org/10.1038/s41586-023-06139-9 · Cui 2024 https://doi.org/10.1038/s41592-024-02201-0 ·
Kedzierska 2025 https://doi.org/10.1186/s13059-025-03574-x · Ahlmann-Eltze 2025 https://doi.org/10.1038/s41592-025-02772-6 ·
Huber 2021 (Spec2Vec) https://doi.org/10.1371/journal.pcbi.1008724 · Huber 2021 (MS2DeepScore) https://doi.org/10.1186/s13321-021-00558-4 ·
Dührkop 2019 https://doi.org/10.1038/s41592-019-0344-8 · Li 2021 https://doi.org/10.1038/s41592-021-01331-z ·
Reynisson 2020 https://doi.org/10.1093/nar/gkaa379
13. Part 5, Kedzierska close read · ERROR (small): "scGPT beat scVI and Harmony only on the immune atlas and
    Tabula Sapiens". The paper says scVI and Harmony "each are outperformed by scGPT" on "Tabula Sapiens and
    Immune datasets, respectively", i.e. Harmony on Tabula Sapiens, scVI on Immune; and that the best batch
    scores on all datasets came from HVG · PMC12007350 full text · rewritten accordingly, HVG sentence added ·
    high.
14. Same paragraph · "Geneformer came last everywhere": paper says "across most datasets" for the score and
    "consistently ranks at the bottom across all metrics" · now "ranked last on every measure" · high.
15. Part 3 · "for twenty years": NetMHC dates from 2003 · now "more than twenty years" · high (minor).
16. Part 2 · no date on a fast-moving claim · 2026 benchmarks found by search still report simple linear
    baselines as hard to beat (e.g. https://arxiv.org/html/2604.27646) · added one dated sentence
    ("still the state of play … December 2026") · medium.
17. Further reading · added volume/pages from PubMed for Hayes, Cui, both Huber papers, Dührkop, Li,
    Reynisson · high.
18. No change, verified against full text: every number in the Ahlmann-Eltze close read (100 single/124
    double, 19,264 genes, five splits, 5,035 of 124,000 interactions at 5% FDR, K=10 PCA, code sent to
    authors, the scGPT linear baseline remark, four datasets/cancer lines) and the rest of the Kedzierska
    close read (6 vs 12 layers, 27.4M cells, 50 bins, 2,000 HVG, five datasets, 0.56 median correlation,
    0.8/10.3/33M scGPT variants, limitations).

### course/inside_the_model.md
19. Part 5, Chen et al. · "within 30 steps" not confirmed; "the models" should be Claude 3.7 Sonnet for the
    reward-hack experiment · https://arxiv.org/abs/2505.05410 (abstract: reward > 0.99, verbalised < 2% in 5
    of 6 environments) · removed "within 30 steps", named the model; same correction in part 3 (also added
    "in five of the six test settings") · high.
20. Part 5 · "The authors add that their score is probably an upper bound" — attribution not confirmed ·
    reworded as the page's own reading ("The score is, if anything, generous …") · medium.
21. Peng et al. · now published at ICML 2026 (PMLR 306); v1 had a different title and three authors ·
    https://proceedings.mlr.press/v306/peng26p.html · citation updated to 2026 / ICML in text and Further
    reading · high.
22. Part 5, "What is still open?" · no date · Anthropic interpretability team's 2026 priorities update ·
    https://transformer-circuits.pub/2026/priorities-update/ · added one hedged, dated sentence · medium
    (known from a search summary only; please open the page before release).
23. No change, checked from knowledge of the papers and consistent with search results: Lindsey 2025 examples
    (36+59, Dallas/Austin/Sacramento, rabbit/habit/green, shared multilingual features, default-refusal and
    known-entity features, "a few hours" per prompt); Templeton 2024 (Claude 3 Sonnet, 1M/4M/34M, <300
    active, ≥65% variance, 2/35/65% dead); Golden Gate Claude (May 2024, 10x, 24 hours, toll and "looks
    like the bridge" quotes); Bricken 2023; Elhage 2022; Turpin 2023 (13 BBH tasks, up to 36 points,
    NeurIPS); Lanham 2023 (8 tasks, 175B, four interventions, 7/8 inverse scaling); Chen 2025 (25%/39%,
    20%/29%, six hint types, −44%/−32% on GPQA, 28%/20% plateau); Korbak 2025; GDM March 2025 SAE post.

### course/local_models_further.md
24. Opening + "It's okay" box · INCONSISTENT with direction A ("as in the Module 1 exercise", "the Module 1
    exercise walks you through it") · rewritten; box now says nothing here is needed for the course · n/a.
25. Part 2 · STALE: "4,096 tokens by default in Ollama" — default now depends on VRAM (<24 GiB 4k, 24–48
    GiB 32k, ≥48 GiB 256k) · https://docs.ollama.com/context-length (via search summary) · rewritten and
    dated; In-short bullet adjusted · high.
26. Part 2 · "There is no error message" — Ollama does log a `truncating input prompt` warning in the server
    log; the client sees nothing · https://runaihome.com/blog/ollama-truncating-input-prompt-num-ctx-fix-2026/ ·
    now "The chat shows no error message (there is a line in Ollama's log file …)"; opening says "no warning
    appeared in the chat" · high.
27. Part 2, the fix · added the Ollama app's context slider and `ollama ps` as the check · Ollama
    context-length page (via search) · medium (not seen first-hand).
28. Part 1 · "llama.cpp, the engine inside Ollama and LM Studio" — Ollama now runs many models on its own
    engine/MLX · release notes via https://releasebot.io/updates/ollama · now "the open-source engine that
    Ollama and LM Studio were built on" · medium.
29. Missing · no mention that Ollama serves cloud models · https://ollama.com/blog/cloud-models ,
    https://docs.ollama.com/cloud · covered in the new optional section (below) · high on the fact, medium
    on the recognition cues.
30. Further reading · FAQ link kept, added context-length and cloud pages.
31. No change: KV-cache arithmetic recomputed (32 layers × 8 KV heads × 128 dims × 2 × 2 bytes = 128 KiB per
    token → 1 / 4 / 16 GB) ✔; `ollama show`, `ollama list` ID, `/set parameter num_ctx` ✔; gpt-oss and Qwen
    Apache 2.0, Llama community licence and OSI position ✔; quantisation tag explanation and rule of thumb
    (general, not re-measured).

### docs/reproducibility.md
32. Pinned versions exist: requests 2.34.2 and ollama 0.6.3 on PyPI (pip index, this session); Ollama
    0.40.16 fits the release sequence (0.40.15 on 3 Nov, 0.40.17 on 10 Nov 2026 per releasebot.io);
    `46e0c10c039e…` is the known ID of llama3.1:8b. Python 3.14.7, Edge 158 and Marp CLI 4.5.1 could not be
    checked (python.org and GitHub blocked) · left as the author's record · medium.
33. Local-model section · said "Module 1 smoke check", old script path, no context/cloud caveat · rewritten
    (see below).

## Other changes (direction A)
- course/local_models_further.md: new unnumbered section "Want to try it? An optional first run" before
  part 1, with: a dated AI-researched note; install + `ollama pull llama3.1:8b` / `ollama run` (smaller
  alternative `llama3.2:3b`); the two catches (default context window; cloud models, with a Watch-out box
  on checking a model is local, incl. the Wi-Fi-off test); a Pause-and-think; how to run both scripts at
  `course/local_models/test_ollama_local.py` and `course/local_models/extract_deg_pathways.py` with every
  flag described from the current source (`--list --model --prompt --stream --temperature --backend sdk
  --host`; `--dry-run --input --output --max-genes --no-schema --organism --comparison --num-ctx
  --temperature --model`), template at `course/local_models/structured_bio_prompt.json`; a Watch-out that
  the scripts cannot tell a cloud model from a local one; an In-short box. Numbered parts 1–3 keep their
  numbers. Script paths are written as code, not links, so the link test passes before the move; the lead
  can linkify afterwards.
- The page now links to docs/reproducibility.md from part 3 (recording what you used).
- docs/reproducibility.md: section renamed "Run the optional local model example"; states nothing in the
  course needs a local model and points to the Extra-reading page; new script paths; adds the second script
  (pydantic 2, `--dry-run` re-run here with pydantic 2.13.5 against the current script) and a paragraph on
  the two settings to record (context window, local vs cloud). Tested versions unchanged.
- Module references: sections that now live in the split-off Module 1b (*Where does my data go?*, *Which
  data may go where?*, *Can you tell what AI made?*, the local-model background) are cited as "Module 1b"
  in local_models_further.md and ai_in_papers_and_grants.md, matching how module_01 README already refers
  to it. References to *What's inside?*, *Why does it make things up?*, *What kinds of AI are there?* stay
  "Module 1". Module 2 section names used were checked to exist.
- `python -m unittest discover -s course/tests` passes (16 tests) after the edits. Dashboard not rebuilt.

## Needs change elsewhere (for the lead)
- Move/copy the scripts and template to course/local_models/ as planned. `extract_deg_pathways.py` finds its
  template with `Path(__file__).resolve().parent.parent / "templates" / "structured_bio_prompt.json"`; after
  the move that must become `Path(__file__).resolve().parent / "structured_bio_prompt.json"` (my text says
  "has to sit in the same folder"). Its docstring also says "Module 2 exercise" and
  "templates/structured_bio_prompt.json".
- `course/tests/test_ollama_adapters.py` imports `module_01_foundations_and_privacy.exercises.test_ollama_local`;
  `course/build_dashboard.py` lines ~96 and ~102 list both scripts as `exercise_files`; both need the new path.
- Real bug to consider in `test_ollama_local.py`: it prints "Inference ran on this machine; no prompt data
  left localhost" whenever the host is localhost. With an Ollama cloud model (tag containing `cloud`) that
  is false: the request goes to local Ollama and on to ollama.com. Suggest warning when "cloud" is in the
  model tag (or when /api/tags reports a remote host for it) and not printing the reassurance then. Same
  blind spot in extract_deg_pathways.py's host warning. The page warns about this in words.
- `call_ollama` comment and `--num-ctx` help in extract_deg_pathways.py say Ollama's default is "often
  4096"; fine, but could say "4096 on most laptops".
- course/build_dashboard.py line 174 description of the local page could mention the optional first run.
- course/about.md line 233 (review table: "Model names, sizes and Ollama commands | … the optional script in
  Module 2 | 8 October 2026"): update location to the Extra-reading page only and the date to 27 December
  2026. The table has no row for AI in papers/grants policies; worth adding one (checked 27 December 2026,
  review every 6 months), since five of the cited policies changed in 2026.
- course/slides_00_orientation.md line 230 and module_01/02 slides and self-checks still show the old script
  paths (other fixers' files).

## Still uncertain (hedged or left, please review)
- Primary policy pages were not opened (network). Most exposed: the exact Elsevier August 2026 wording on
  figures and on reviewers (text still says reviewers should not upload their own review report, from the
  pre-August policy); ICMJE Section V wording on acknowledgements vs methods; NWO's exact phrases "welcome
  … provided they do so responsibly" (confirmed via search snippet of the NWO page) and whether NWO's
  referee ban names translation.
- Springer Nature: one Springer Nature group page reportedly says AI-assisted copy editing "should be
  declared", contradicting the editorial-policy page ("does not need to be declared"). Text follows the
  editorial-policy page.
- Ollama: recognition cues for cloud models (`cloud` in the tag, example `gpt-oss:120b-cloud`, no size in
  `ollama list`, sign-in required) and the app's context slider are from memory plus search summaries,
  dated "as of December 2026" in the text. I did not name the off-switch for cloud features
  (`OLLAMA_NO_CLOUD=1` appears only in a secondary source); the page links to Ollama's cloud docs instead.
  Model tags `llama3.1:8b` (4.9 GB) and `llama3.2:3b` (~2 GB) assumed still in the library.
- inside_the_model.md, circuit-tracing paragraph: "about 30 million features", "235 active per token",
  "21.7%", "about half of test prompts", "ten times fewer nodes / a fifth" match my recollection of Ameisen
  et al. but transformer-circuits.pub could not be opened to confirm; left unchanged.
- ai_built_for_biology.md, ESM deep dive: Lin 2023 and Hayes 2025 are not in PMC; abstract-level numbers
  confirmed (15B parameters, >617M structures, >225M high confidence, 58% identity, 500M years). Left
  unchanged from recollection, unconfirmed today: 43M UniRef50 clusters / 138M UniRef90 / 65M sequences,
  perplexity 10.45→6.37, 20 training and 14,842 test proteins, TM 0.83/0.88 and 0.68/0.85, 14.2 s, 2,000
  GPUs / two weeks, 365M, 12.6%; ESM3 98B parameters, 2.78B proteins, 771B tokens, 4,096 structure tokens,
  88 first-round designs, B8 50x dimmer, 53% to nearest natural protein, six coral GFPs.
- "A handful of tokens per second on an office laptop" and "about half an hour / 16 GB to be comfortable"
  are rules of thumb, not measurements.
