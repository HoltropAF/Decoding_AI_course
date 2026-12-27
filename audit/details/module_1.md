# Module 1 audit — Foundations & Privacy

Files audited (read completely): `module_01_foundations_and_privacy/README.md` (1,859 lines), `self_check.md`, `slides.md`.
Audit date: 2026-12-27. The chapter's "current information" boxes say "checked 8 October 2026".
Network limits during the audit: `ollama.com`, `digital-strategy.ec.europa.eu`, `www.csoonline.com` and the tiktoken vocabulary host were not reachable from this session, so those items rely on search-result summaries or are listed under Unverified.

Counts: ERROR 2 · STALE 5 · INCONSISTENT 7 · UNSUPPORTED 1 · MINOR 7

---

## ERROR

### [ERROR] Wrong URL for Anthropic's file checker
- **Where:** module_01_foundations_and_privacy/README.md:1571-1572 ("…get a signed C2PA Content Credential in their metadata, which you can check at claude.com/check-files.")
- **Problem:** Anthropic's own help article (the one the References page cites) names the tool "Claude Content Checker" at `claude.com/check-content`, not `claude.com/check-files`. The Anthropic news post gives no URL at all. Either the URL was wrong from the start or it has been renamed since October.
- **Evidence:** https://support.claude.com/en/articles/16266773-how-claude-marks-ai-generated-content (fetched 2026-12-27: "Claude Content Checker at claude.com/check-content"); https://www.anthropic.com/news/claude-text-watermark (no URL given).
- **Suggested fix:** Replace with "…which you can check with the Claude Content Checker (claude.com/check-content)". Open the URL once in a browser before publishing.
- **Confidence:** high (that the official page says check-content); medium (that check-files never worked).

### [ERROR] Exercise step 4 fails as written: second command uses a model that was never pulled
- **Where:** module_01_foundations_and_privacy/README.md:1836 (`python exercises/test_ollama_local.py --model qwen2.5:7b --prompt "Explain CCR7 …"`)
- **Problem:** Step 2 pulls only `llama3.1:8b`. The script's `ensure_model()` exits with "[error] Model 'qwen2.5:7b' is not available locally" for anything not pulled, so a learner who runs the three commands in order hits an error on the second (and a further ~4.7 GB download to fix it, on the "conference Wi-Fi" the chapter warns about). Also, the commands use the relative path `exercises/…`, but the chapter never says to `cd module_01_foundations_and_privacy` first; the repo root README (line 40) runs it from the repo root with the full path.
- **Evidence:** module_01_foundations_and_privacy/exercises/test_ollama_local.py:81-92 (ensure_model → sys.exit); README.md:1825-1828 (only llama3.1:8b pulled); root README.md:40.
- **Suggested fix:** Either add "(optional — first run `ollama pull qwen2.5:7b`, another 4.7 GB)" above that line, or change the example to `--model llama3.2:3b` and mention pulling it; add "Run these from the `module_01_foundations_and_privacy` folder" to step 4. Also align the "Done when" wording (line 1854-1855 says the script prints a "no data left this machine" confirmation; the actual line is "Inference ran on this machine; no prompt data left localhost.").
- **Confidence:** high

---

## STALE

### [STALE] "Ollama = local = private" no longer holds unconditionally: Ollama now has cloud models
- **Where:** module_01_foundations_and_privacy/README.md:925-930 ("Ollama is not a model but a program that runs open-weight models on your own computer"), :879 (table row "Local (Ollama) … All classes"), :959-963 (caveats), :1208 ("Complete privacy: runs on your own computer, offline"), and the decision-tree text :1353 ("goes to Ollama, or nowhere").
- **Problem:** Since late 2025 Ollama also offers *cloud* models (tags ending in `-cloud` / `:cloud`, e.g. `gpt-oss:120b-cloud`) that run on Ollama's servers once you are signed in (`ollama signin`, or the Settings page of the desktop app). The chapter's two caveats cover `0.0.0.0` and third-party plugins, but not Ollama's own cloud path. This matters because the chapter makes Ollama the destination for confidential and restricted data, and the no-code exercise tells learners to use the Ollama desktop app, which is where cloud models and sign-in are offered.
- **Evidence:** https://docs.ollama.com/cloud ; https://ollama.com/blog/cloud-models ; https://docs.ollama.com/cloud/faq (cloud can be disabled with `OLLAMA_NO_CLOUD=1` or `"disable_ollama_cloud": true` in `~/.ollama/server.json`) — via search results; ollama.com itself was not reachable from this session.
- **Suggested fix:** Add a third caveat after line 963: "Ollama itself also offers cloud-hosted models. Any model whose name ends in `-cloud` (or `:cloud`) runs on Ollama's servers, not on your laptop, and needs you to be signed in. For confidential data, stay signed out, use only models you pulled yourself, and consider switching cloud off (`OLLAMA_NO_CLOUD=1`). The Wi-Fi-off test in the exercise is the proof." Soften line 1208 to "Complete privacy when you use local models".
- **Confidence:** high (feature exists); medium (exact flag names — verify against docs.ollama.com).

### [STALE] Anthropic models in Copilot and the EU Data Boundary — Microsoft announced a change for December 2026
- **Where:** module_01_foundations_and_privacy/README.md:1261-1262 ("Microsoft notes that Anthropic models used inside Copilot are currently excluded from the EU Data Boundary.")
- **Problem:** True on 8 October 2026. On 5 November 2026 Microsoft announced Claude processing in Copilot would move inside the EU Data Boundary for EU/EFTA customers by the end of 2026 (Message Center MC1546438 names 9 December 2026, with Claude enabled by default for eligible tenants). I could not confirm that the move has completed, and Microsoft Learn pages still carried the "excluded" wording in search results.
- **Evidence:** https://news.microsoft.com/source/emea/2026/11/microsoft-ermoeglicht-mit-copilot-die-nutzung-von-anthropic-claude-innerhalb-der-eu-data-boundary/ ; https://mc.merill.net/message/MC1546438 ; https://learn.microsoft.com/en-us/microsoft-365/copilot/connect-to-ai-subprocessor
- **Suggested fix:** Re-check the Microsoft Learn page and rewrite, e.g. "Anthropic models inside Copilot were outside the EU Data Boundary until late 2026; Microsoft has announced they are moving inside it for EU/EFTA tenants — ask IT what applies to ours." Update the "checked" date.
- **Confidence:** medium

### [STALE] Article 50 timeline is incomplete: the Digital Omnibus grace period (2 December 2026) and the Commission guidelines are missing
- **Where:** module_01_foundations_and_privacy/README.md:1550-1552 ("Article 50 of the EU AI Act, whose transparency obligations apply from **2 August 2026**, requires providers of generative AI to mark output…"); also :1497-1499, :1785, slides.md:277.
- **Problem:** The Digital Omnibus on AI (published in the Official Journal in July 2026) gave generative systems placed on the market *before* 2 August 2026 until **2 December 2026** to comply with the Article 50(2) marking duty. That grace period is why Anthropic and OpenAI rolled out in stages — the chapter mentions Anthropic's "transition period" (line 1568) without explaining it, and as of today the period has ended, so "older models being added" is out of date (Anthropic's help page now lists Opus 4.5–4.8, Sonnet 4.5/4.6, Haiku 4.5 and even Opus 3 as watermarked). The Commission also published Article 50 guidelines on 20 July 2026, not mentioned.
- **Evidence:** https://cms.law/en/gbr/publication/the-eu-s-digital-omnibus-streamlined-ai-act-compliance-rules-are-now-in-force ; https://www.cuatrecasas.com/en/global/intellectual-property/art/digital-omnibus-ai-has-been-published ; https://www.dlapiper.com/en-gb/insights/publications/2026/08/the-eus-new-guidelines-on-ai-transparency ; https://support.claude.com/en/articles/16266773-how-claude-marks-ai-generated-content
- **Suggested fix:** Add one sentence: "Systems already on the market before that date had until 2 December 2026 to add the marking, which is why companies rolled it out in stages." Update the Anthropic paragraph to say current and most recent older models now carry the watermark (with the caveat that on some older models non-default temperature/top_p/top_k can make it unreliable).
- **Confidence:** high on the date (several law-firm sources agree); I did not read the Official Journal text itself.

### [STALE] Mistral's assistant: the old name is given but not the new one
- **Where:** module_01_foundations_and_privacy/README.md:1278-1279 ("Mistral, a French company, offers its own assistant (previously called Le Chat) and open models…")
- **Problem:** Le Chat was renamed **Vibe** on 28 May 2026. The sentence tells learners what it is no longer called but not what to look for.
- **Evidence:** https://help.mistral.ai/en/articles/682992-le-chat-is-now-vibe ; https://the-decoder.com/mistral-rebrands-lechat-as-vibe-betting-its-chatbots-future-is-as-a-full-blown-work-agent/
- **Suggested fix:** "…offers its own assistant, Vibe (called Le Chat until May 2026), and open models…"
- **Confidence:** high

### [STALE] Signatory count of the EU Code of Practice
- **Where:** module_01_foundations_and_privacy/README.md:1557-1558 ("By the end of July 2026 about 190 organisations had signed it")
- **Problem:** Correct as a dated statement (Anthropic's own post also says ~190), but the Commission's list is open-ended and now shows 266 unique signatories (103 providers, 219 deployers).
- **Evidence:** https://digital-strategy.ec.europa.eu/en/policies/code-practice-ai-generated-content (via search summary; host not reachable from this session); https://www.anthropic.com/news/claude-text-watermark
- **Suggested fix:** "About 190 organisations signed in the first round (July 2026), and the list has kept growing since (over 260 by the end of 2026)."
- **Confidence:** medium

---

## INCONSISTENT

### [INCONSISTENT] Self-check and slides test context windows, context rot, temperature and CLAUDE.md — none of which Module 1 teaches
- **Where:** self_check.md:13-15 (objective 1 "Explain next-token prediction, tokens and context windows"), :51-60 (Q3: 150k-token conversation, "context rot", "lost in the middle", `CLAUDE.md`), :81-88 (Q6: `temperature=0`), :240 ("Longer context is always better"); slides.md:37, :76-85 ("Six words": context window, temperature), :147-175 (two full slides on context windows and "Bigger context ≠ better answers").
- **Problem:** The chapter explicitly defers these to Module 2 (README.md:472 "its context window, which Module 2 looks at more closely"; :536-538 "Module 2 follows the loop more closely: how exactly the next token is picked, how you can make answers more consistent"; :1808-1810). "Context rot", "lost in the middle", temperature and CLAUDE.md do not appear anywhere in the Module 1 chapter. The self-check and slides look like they predate a reorganisation that moved this material to Module 2 (it is there: module_02 README.md:111-132).
- **Evidence:** README.md:472, 536-538, 1808-1810 vs the lines above.
- **Suggested fix:** Move Q3, Q6, the misconception row and the two slides to Module 2 (or keep one teaser slide that says "more in Module 2"), and drop "context windows" from objective 1 in both files.
- **Confidence:** high

### [INCONSISTENT] Slides describe the AI-family figure as nested dolls; the figure is now a sibling tree
- **Where:** slides.md:52-54 (alt text "AI contains machine learning, deep learning, generative AI and LLMs" and "This course is about the innermost doll.")
- **Problem:** `figures/ai_family.svg` and the chapter (README.md:193-204) present a family tree with siblings at each level ("Read it as a family tree drawn as boxes… siblings that sit next to each other"; "This course is about the dark box"). There is no nesting-doll picture any more, and the alt text is wrong for screen readers.
- **Evidence:** figures/ai_family.svg text content; README.md:193-204.
- **Suggested fix:** Alt text: "The AI family: rule-based AI and machine learning; classic ML and deep learning; predictive and generative models; LLMs". Caption: "This course is about the dark box: LLMs."
- **Confidence:** high

### [INCONSISTENT] Slides and self-check disagree on the learning objectives
- **Where:** slides.md:35-41 (four objectives) vs self_check.md:11-22 (five; the fifth is about watermarks)
- **Problem:** The slides contain two watermark slides (lines 269-298) but no watermark objective; the participants "rate themselves on each objective" (slides.md:44), so the lists should match.
- **Suggested fix:** Add objective 5 to the slides.
- **Confidence:** high

### [INCONSISTENT] Watermark summary on the slide is more absolute than the chapter
- **Where:** slides.md:277 ("Since 2 Aug 2026 (EU AI Act): Claude watermarks text worldwide, Gemini since 2024, ChatGPT in the EU.")
- **Problem:** The chapter says OpenAI only *announced* textGrain in October 2026 with a staged EU rollout (README.md:1592-1594), and that Claude's watermark applied first to models launched from 2 August onwards (README.md:1567-1569). The slide reads as if all three have marked everything since 2 August. The same over-compression is in README.md:1239-1240 ("Since August 2026, Claude's text carries an invisible watermark") and :1785.
- **Evidence:** README.md:1567-1569, 1592-1594; https://the-decoder.com/openai-will-watermark-chatgpt-text-in-the-eu-but-makes-it-optional-for-api-users-worldwide/
- **Suggested fix:** "Gemini since 2024 · Claude from Aug 2026 (worldwide) · ChatGPT from Oct 2026 (EU; opt-in elsewhere)".
- **Confidence:** high

### [INCONSISTENT] Which modules cover Claude Code
- **Where:** slides.md:100 ("Claude Code (Modules 4–5)") vs README.md:1235 and :1290 ("Claude Code (Modules 3–5)")
- **Problem:** Different module ranges for the same thing; root README.md:28 also says Modules 3–5.
- **Suggested fix:** Use "Modules 3–5" on the slide.
- **Confidence:** high

### [INCONSISTENT] "Strip identifiers before sharing" can be read as overriding "restricted data never goes to the cloud"
- **Where:** README.md:1064-1069 ("Before you share anything that does contain real material, strip what could identify people or projects: sample, donor, patient, animal and biobank IDs; dates of birth…") vs :988 ("Restricted … Patient/donor-derived data … **Never** to a cloud LLM")
- **Problem:** The classification table says patient/donor-derived data never goes to a cloud tool. The "Sharing the minimum" section then describes removing patient IDs and dates of birth "before you share", followed by a `pseudonymise()` helper. A learner can reasonably conclude that de-identified patient data becomes shareable. Under GDPR, pseudonymised data is still personal data (Art. 4(5), Recital 26), and omics data from donors can be re-identifying in itself. The chapter never says that removing identifiers does not lower the data class. (self_check.md:220-221 raises the question but does not answer it.)
- **Evidence:** GDPR Art. 4(5) and Recital 26: https://eur-lex.europa.eu/eli/reg/2016/679/oj
- **Suggested fix:** Add after line 1077 or 1096: "Removing or replacing identifiers lowers the risk; it does not change the class. Pseudonymised patient or donor data is still personal data under the GDPR and stays restricted: local only." Consider softening the helper's docstring from "non-reversible" to "hard to reverse while the salt stays secret".
- **Confidence:** high

### [INCONSISTENT] Small number mismatches between files
- **Where / Problem:**
  - slides.md:150 "`ENSG00000111640` → ~6–8 tokens" vs figures/tokens.svg and README.md:400-404 ("a gene ID becomes 6 tokens", same ID).
  - slides.md:140 "ask a model for the mean of 15 numbers" vs README.md:1844-1845 "the mean of 20 numbers".
  - README.md:47-49 "If your laptop has less than 16 GB of memory, use a smaller model" vs :949-950 "a quantised 7–8B model needs about 6–8 GB of RAM" (a 12 GB machine falls on different sides of the two rules).
  - slides.md:29-31 session plan "2 h" vs README.md:43 "95 minutes of reading, plus about 75 minutes for the exercise and self-check".
- **Suggested fix:** Pick one value each: "6 tokens"; "20 numbers"; and reword line 47-49 to "less than about 8 GB of free memory (in practice: a laptop with less than 16 GB)".
- **Confidence:** high

---

## UNSUPPORTED

### [UNSUPPORTED] Kirchenbauer et al. "On the reliability…" is cited for the opposite of its main conclusion
- **Where:** README.md:1617-1621 ("Paraphrasing breaks them: studies show that rewriting watermarked text with another AI model can push detection rates down sharply, especially when it's done repeatedly ([Sadasivan et al. 2023]…; [Kirchenbauer et al. 2023, "On the reliability…"]…")
- **Problem:** Sadasivan et al. supports the sentence (recursive paraphrasing). Kirchenbauer et al. (arXiv 2306.04634) found that paraphrasing weakens the signal but that watermarks remain detectable after machine and human paraphrasing once enough tokens are observed (on the order of several hundred), and argued that watermarking is more reliable than other detection approaches. Citing it under "paraphrasing breaks them" misrepresents it.
- **Evidence:** https://arxiv.org/abs/2306.04634 (abstract: watermark "remains detectable" after paraphrasing "after observing 800 tokens on average"); https://arxiv.org/abs/2303.11156
- **Suggested fix:** "Paraphrasing weakens them: repeated rewriting with another model can push detection down sharply (Sadasivan et al. 2023), although with enough text a watermark often survives a single paraphrase (Kirchenbauer et al. 2023)."
- **Confidence:** medium-high (from my knowledge of the paper; arXiv abstract not re-fetched in this session)

---

## MINOR

### [MINOR] Three "how it works" statements are stated with more certainty than the research supports
- **Where:** README.md:510-511 ("The answer you get is not looked up, and it isn't planned in advance either"); :626-628 ("the model cannot tell the difference from the inside") and :648-649 ("with no internal flag saying 'this one is shaky'"); :364-366 ("there's no ground truth for 'the right sentence', so there's nothing to calibrate a confidence score against").
- **Problem:** (a) Interpretability work shows models do some forward planning inside a single generation (e.g. choosing a rhyme word before writing the line). (b) Models carry measurable internal uncertainty signals: token probabilities are fairly well calibrated on many question types, and "known/unknown entity" features have been found; the practical problem is that the *text* doesn't reliably express that uncertainty. The teaching conclusion (check it yourself) is right; the mechanism is over-stated.
- **Evidence:** Anthropic, "Tracing the thoughts of a large language model" (2025) https://www.anthropic.com/research/tracing-thoughts-language-model ; Kadavath et al. 2022 "Language Models (Mostly) Know What They Know" https://arxiv.org/abs/2207.05221
- **Suggested fix:** "…it isn't written out in advance either" / "…and it doesn't reliably tell you which is which" / "A chatbot's wording doesn't reliably reflect how sure the model is" — or add a half-sentence "(researchers do find traces of planning and of uncertainty inside models, but nothing you can rely on as a user)".
- **Confidence:** medium

### [MINOR] Quantisation arithmetic does not quite add up for a careful reader
- **Where:** README.md:906-918 ("typically 4 bits instead of 16 … the gain is a model about a third of the size … exactly the 4.9 GB you downloaded")
- **Problem:** 4 bits instead of 16 is a quarter (4 GB for 8B parameters), not a third. The 4.9 GB comes from the Q4_K_M scheme averaging closer to 5 bits per weight (some layers kept at higher precision).
- **Suggested fix:** "typically about 4–5 bits instead of 16 … about a third of the size".
- **Confidence:** high

### [MINOR] Text-watermark explanation describes the Kirchenbauer scheme, then says Claude/Gemini use SynthID
- **Where:** README.md:1524-1530 ("count how often the 'preferred' words were chosen. In human writing that happens by chance about half the time")
- **Problem:** "Half the time" is the green-list/red-list scheme of Kirchenbauer et al. SynthID-Text (which the chapter says Claude and Gemini use) works by tournament sampling with a different scoring. Fine as intuition, but worth one qualifier.
- **Suggested fix:** Add "(this is the simplest version; production systems such as SynthID use a refined variant of the same idea)".
- **Confidence:** high

### [MINOR] Duplicate sentences in self_check.md
- **Where:** self_check.md:28-30 ("Try to answer before you peek." / "Try to answer before opening the answer.") and :164-168 ("You treat the AI like a new lab instrument…" / "Treat the model as an instrument and measure one of its error rates.")
- **Suggested fix:** Delete lines 30 and 168.
- **Confidence:** high

### [MINOR] Stale speaker note
- **Where:** slides.md:264 ("Show the pseudonymise/scrub_paths helpers from the docs file.")
- **Problem:** There is no "docs file"; the helpers are in the chapter (README.md:1082-1093).
- **Suggested fix:** "…from the chapter (*Sharing the minimum*)."
- **Confidence:** high

### [MINOR] `scrub_paths` misses common path shapes
- **Where:** README.md:1089-1092
- **Problem:** The Unix pattern only matches paths starting with `/home`, `/Users`, `/data` or `/mnt`; it misses `~/…`, `/Volumes/…`, `/scratch/…`, `/tmp/…`, UNC paths (`\\server\share`) and Windows paths containing spaces (it stops at the first space, leaving the rest of the path — possibly a name — in the text).
- **Suggested fix:** Add a sentence: "It catches the common cases, not all of them; read the result before you paste it."
- **Confidence:** high

### [MINOR] "Google DeepMind" in 2020; Mistral EU-hosting source is a third-party blog
- **Where:** README.md:319 ("In 2020, a deep-learning system from Google DeepMind called AlphaFold") — the company was "DeepMind" until the 2023 merger; harmless. README.md:1279 ("processes data in the EU by default") is backed on the References page only by a commercial blog (references.md:183), not Mistral's own documentation.
- **Suggested fix:** Cite Mistral's privacy/help-centre page for the EU-hosting statement.
- **Confidence:** medium

---

## Unverified

- **GPT-4 tokeniser claims** (README.md:394-404, 441, 448-449, 461-464; figures/tokens.svg): "dendritic" → 3 tokens; the sentence → 10 tokens; "Cer d18:1/16:0" → 10; ENSG00000111640 → 6; "strawberry" → "str","aw","berry"; 2047 → "204","7"; the Dutch sentence → 16 tokens with "lymfeklier" → 5. All plausible for `cl100k_base`, but the vocabulary download was blocked in this session. To check: `pip install tiktoken` and encode each string with `tiktoken.get_encoding("cl100k_base")`. Note "GPT-4's tokeniser" is itself dated (GPT-4o and later use `o200k_base`, which splits differently).
- **Ollama library sizes/tags** (`llama3.1:8b` = 4.9 GB, `llama3.2:3b`, `qwen2.5:7b`, `llama3.1:8b-instruct-q4_K_M`): third-party tables agree on 4.9 GB / 2.0 GB / 4.7 GB; ollama.com was not reachable to confirm.
- **OpenAI textGrain details** (README.md:1592-1602): announcement, EU rollout to ChatGPT and Codex, API opt-in outside the EU and restricted detector access are confirmed by several news outlets. Not confirmed from a primary source: "performs at least as well as SynthID-Text in its tests" and "plans to open-source the method".
- **Named provider signatories of the EU code** (README.md:1558-1559: Anthropic, Google, Meta, Microsoft, Mistral, OpenAI) and "Meta signed in late July 2026" (:1609): Anthropic confirmed from its own post; the others not confirmed (Commission site unreachable).
- **Samsung CSO Online link** (README.md:834): the article exists at that URL and matches the description per search results; the page itself could not be fetched.
- **Microsoft "enterprise data protection" wording and Bing-query terms** (README.md:1252-1261): consistent with what I know of Microsoft's documentation, not re-read this session.
- **"Microsoft recently renamed 'Microsoft 365 Copilot' to 'Microsoft Copilot'"** (README.md:1262-1264): confirmed only by secondary reporting (Aug–Sept 2026); Microsoft's branding is still in flux, so re-check.
- **Anthropic consumer-data settings** (README.md:884-885 "in Claude it's *Settings → Privacy*"): correct as of the 2025 terms change; not re-verified for December 2026.
- **Reading-time estimate** "about 95 minutes" for ~20,000 words implies ~210 words/minute for technical text with tables; probably optimistic, not checkable.

## Verified OK

- Dartmouth proposal 1955 by McCarthy + three colleagues; Tesler's quote; Legg & Hutter 2007 (arXiv 0706.3639, ~70 definitions); OECD definition updated 2023; EU AI Act Art. 3 definition and the Commission guidance on rule-based systems.
- MYCIN (~600 rules, never used clinically); perceptron 1958 and the NYT report; two AI winters; Rumelhart, Hinton & Williams 1986 (*Nature* 323:533, DOI correct); AlexNet 2012 on two GPUs; Hinton's 2024 Physics Nobel.
- AlphaFold 2 at CASP14 (2020), Jumper et al. 2021 DOI, >200 million structures, 2024 Chemistry Nobel; AlphaFold 3 diffusion (Abramson et al. 2024 DOI); CellTypist = logistic regression.
- Llama 3 vocabulary ≈128,000 tokens; Llama 3.1 8B has 32 layers; byte-pair encoding from 1994 compression, adopted for NLP ~2016; Shannon 1948 word-chain experiment.
- Ouyang et al. 2022 (2203.02155), Bai et al. 2022 (2212.08073), Sharma et al. 2023 (2310.13548), Vaswani et al. 2017 (eight authors, translation tasks), Hochreiter & Schmidhuber 1997, Kaplan et al. 2020, BERT 2018, Ji et al. 2023 — all exist with the stated IDs and are used appropriately.
- GPT-3 (2020), ChatGPT launch 30 Nov 2022, ~100 million users in about two months; ELIZA 1966 and the secretary anecdote.
- Walters & Wilder 2023, *Sci Rep* 13:14045, DOI correct (55% of GPT-3.5 and 18% of GPT-4 citations fabricated — "a large share" is fair).
- Samsung incident (April 2023 leak, May 2023 ban on company devices) — matches Bloomberg/CSO coverage.
- 16-bit → 4-bit quantisation description, 65,536 vs 16 values, ≈4.9 GB download; Ollama default bind `127.0.0.1:11434` and the `0.0.0.0` warning; gpt-oss available in Ollama.
- Anthropic watermark facts (README.md:1566-1579): based on SynthID-Text, models launched from 2 Aug 2026, worldwide because no reliable regional scoping, C2PA on generated files, detection in private preview for the listed groups, stated limits, signed the code July 2026 — all match https://www.anthropic.com/news/claude-text-watermark (except the checker URL, see ERROR).
- EU Code of Practice published 10 June 2026; Article 50 applies from 2 Aug 2026; Nemecek, Chaudhary & Ayday 2026 (arXiv 2609.09604) exists with that title; Dathathri et al. *Nature* 2024 DOI; Kirchenbauer 2301.10226; Sadasivan 2303.11156; Aaronson 2022; Liang et al. *Patterns* 2023 (mean 61% false-positive rate on TOEFL essays).
- Google: SynthID-Text in Gemini since 2024; SynthID Detector portal and Gemini app verify images/video/audio, not pasted text; Pixel 10 Content Credentials. OpenAI: C2PA on images and steering-committee membership since 2024; WSJ 2024 report. Meta Video Seal / AudioSeal.
- Le Chat was indeed renamed (to Vibe, May 2026); Microsoft 365 Copilot → Microsoft Copilot rename (Aug–Sept 2026, secondary sources); Anthropic-in-Copilot EU Data Boundary exclusion was accurate on 8 Oct 2026.
- *Nature* does not accept generative-AI images; NYT v. OpenAI/Microsoft filed December 2023; ICMJE position on AI authorship.
- self_check.md:198 — 95% interval for 3/10 "roughly 7% to 65%" is the exact (Clopper–Pearson) interval, 6.7%–65.2%.
- Cross-references resolve: Module 2 covers temperature, context and RAG; Module 5 covers research modes; Track B exists in Module 6; the AI log is on `course/about.md`; `course/references.md` has the Module 1 source lists; the exercise script accepts `--model`, `--prompt`, `--backend sdk`, `--stream` and prints tokens/s.
