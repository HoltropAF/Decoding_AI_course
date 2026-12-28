# Fix log — Module 1 (split into Module 1 + Module 1b)

Files: module_01_foundations_and_privacy/{README,self_check,slides}.md (edited),
module_01b_using_ai_safely/{README,self_check,slides}.md (new). Not committed, dashboard not rebuilt.
exercises/test_ollama_local.py untouched and no longer referenced from either chapter.

## Audit findings (audit/details/module_1.md)

ERROR
- Wrong URL claude.com/check-files — FIXED (1b, "What the major companies do"): now "Claude Content Checker (claude.com/check-content)", plus "checks files, not pasted text". Verified against Anthropic's help article 27 Dec 2026.
- Exercise step 4 fails (qwen2.5:7b never pulled) — NOT APPLICABLE: the Ollama exercise is gone (direction A).

STALE
- Ollama = local no longer unconditional — FIXED (1b): third caveat on Ollama's cloud-hosted models; account table row and cloud/local table say "Local model", tool table and speak text qualified, "goes to Ollama, or nowhere" reworded. Exact flag names deliberately left out (how-to belongs on the Extra reading page).
- Copilot / Anthropic / EU Data Boundary — FIXED, hedged and dated (announcement 5 Nov 2026, default-on from 9 Dec 2026, "when we checked on 27 Dec 2026 parts of Microsoft's documentation still described the old situation; ask IT").
- Art. 50 timeline — FIXED: 2 Dec 2026 transition period added; Anthropic paragraph updated (announced 14 Aug 2026; current + most recent older models now marked; caveat on non-default sampling settings). Commission guidelines of 20 July 2026 NOT added (could not verify myself; not needed for the story).
- Mistral assistant name — FIXED: "Vibe (called Le Chat until May 2026)".
- Signatory count — FIXED, hedged: "about 190 by end of July 2026, and the list has kept growing since" (the 266 figure could not be confirmed, so not used).

INCONSISTENT
- Self-check/slides test context windows, context rot, temperature, CLAUDE.md — FIXED: objective 1 drops "context windows"; old Q3 rewritten to match myth 7 now in the chapter (no "150k tokens / context rot / CLAUDE.md"); old Q6 (temperature=0) removed and replaced by a "two fresh chats, two wordings" question; the two context slides merged into one that matches myths 6–7 and points to Module 2; "Six words" slide no longer lists context window/temperature. (Note: the current chapter now does teach myths 6 and 7, so a short version legitimately stays in Module 1.)
- Slides: nested dolls — FIXED (alt text + caption).
- Slides vs self-check objectives — FIXED: both decks carry the same objectives as their self_check.
- Watermark slide too absolute — FIXED (slide, Claude subsection, chapter summary, section intro).
- Claude Code modules — FIXED: "Modules 3–5" on the slide.
- "Strip identifiers" vs "restricted never to cloud" — FIXED (1b, Sharing the minimum): new paragraph, pseudonymised data keeps its class (GDPR Art. 4(5), Recital 26); docstring softened; also in In short, key points, self-check Q3, misconceptions, slides, exercise item 7.
- Number mismatches — FIXED: slide says "6 tokens"; "20 numbers"; the 16 GB vs 6–8 GB contradiction is gone with the install tips; session plans and time estimates rewritten per module.

UNSUPPORTED
- Kirchenbauer "On the reliability" cited for the opposite — FIXED: "Paraphrasing weakens them… with enough text a watermark often still shows after a single round of paraphrasing (Kirchenbauer…)".

MINOR
- Over-certain "how it works" statements — FIXED: "isn't written out in advance", "doesn't reliably tell you which is which", "nothing in the text it writes tells you", and the AlphaFold pause-and-think answer.
- Quantisation arithmetic — FIXED: "about 4 to 5 bits"; "the 4.9 GB you downloaded" reworded.
- Watermark explanation vs SynthID — FIXED: one qualifying sentence.
- Duplicate sentences in self_check — FIXED.
- Stale speaker note ("docs file") — FIXED.
- scrub_paths misses path shapes — FIXED: sentence added.
- "Google DeepMind" in 2020 — FIXED: "DeepMind (now Google DeepMind)". Mistral EU-hosting source — NOT FIXED in references (not my file); chapter now says "says it hosts data in the EU by default".

Unverified items from the audit
- GPT-4 tokeniser counts: still unverified (tiktoken vocabulary host blocked). Figure caption now says "GPT-4's tokeniser (2023)… exact counts vary".
- OpenAI textGrain "at least as well as SynthID" / "plans to open-source": now attributed to press coverage.

## Other changes (directions A and B, and the split)
- Module 1 = old parts 1–2 + new "3. Summary and what's next" + new exercise "catch a model guessing" (15 min, any chat assistant, paper version, optional pointer to the local-models page). New opening (two steps, third lunchtime story handed to Module 1b), new "In this chapter" box, install tips removed.
- Module 1b = old parts 3–4 renumbered 1–2, new opening story, "In this chapter" box, "3. Summary and what's next", exercise "classify before you paste" (ten items on paper + settings check, 20 min). One optional pointer to course/local_models_further.md (end of "Local models: Ollama and LM Studio").
- Local models kept as an idea; "the default for anything confidential in our lab" softened to "the safe place if you have one set up", with the approved-tool / structure-not-data routes named for everyone else. Several "use a local model" endings now offer those routes first.
- Cross-references from 1b to Module 1 made explicit (part 2, How did it learn?, How does it write?, Why does it make things up?, the lipid-transporter colleague, the 200-sample run). Module 1 forward references point to Module 1b.
- Lipid shorthand: description example in 1b now `Cer 18:1;O2/16:0`; Module 1 keeps the figure's `Cer d18:1/16:0` with a sentence saying it is the older notation.
- Time: Module 1 "about 50 min reading + 30 min"; Module 1b "about 60 min reading + 30 min" (10.2k and 12.4k words including tables and speak comments).
- Self-checks: each has 4 objectives, 10 knowledge questions, its own mini-experiment (citations / structure-versus-data), critical questions, misconceptions, Done when. Slides: 14 and 15 slides, each with front matter and title slide; the Ollama live-demo slide is dropped.

Done-when mapping (old → new)
- m1-0 "`test_ollama_local.py` runs…" → DROPPED (Ollama).
- m1-1 "Mini-experiment table filled…" → Module 1, id m1-1 kept.
- m1-2 "You can explain the four data classes…" → Module 1b, new id m1b-0.
- m1-3 "Your account privacy settings are checked…" → Module 1b, new id m1b-1.
- New in Module 1: m1-4 (exercise), m1-5 (explain why it invents references). New in 1b: m1b-2 (exercise), m1b-3 (mini-experiment). Ids m1-0, m1-2, m1-3 are not reused.

## Needs change elsewhere
- course/build_dashboard.py: register the new module (dir module_01b_using_ai_safely; I assumed id "m1b" for the checklist ids — change the `m1b-*` markers if the id differs); split title/time/summary of m1 (now "~1.5 h" each); remove `exercise_files: ["exercises/test_ollama_local.py"]` from m1; orientation done item m0-3 "Optional: Ollama installed…".
- course/legacy_checklist_ticks.json: the six README checkbox items ("Training on your data is off…") moved from module_01_foundations_and_privacy/README.md to module_01b_using_ai_safely/README.md; saved ticks for m1-2/m1-3 should map to m1b-0/m1b-1.
- course/local_models_further.md lines 4, 10, 19: "as in the Module 1 exercise", "the Module 1 exercise walks you through it" — that exercise no longer exists; the install how-to (and the relocated script) must live on this page; the section names it cites are now in Module 1b. Should also carry the Ollama cloud switch-off detail (OLLAMA_NO_CLOUD=1 / "disable_ollama_cloud": true in ~/.ollama/server.json per Ollama's FAQ).
- References by section name that now live in Module 1b: root README.md:32 ("Part 3 of Module 1"); module_05 README:469; course/slides_00_orientation.md:150; course/about.md:214–217 (also "Module 1 exercise" row and the re-check dates); course/timeline.md:239, 267, 295; course/ai_in_papers_and_grants.md:127, 148, 209; course/templates/ai_use_log.md:37 ("Module 1, part 4"); course/references.md:149, 198 headings and :442 ("Module 1, part 4"); course/README.md:54; course/orientation.md:12; course/chapter_recipe.md ("Module 1's chapter opens with…" still true).
- module_06 README:28 and :179 ("the Module 1 and 2 scripts running") — no Module 1 script any more.
- course/references.md: add GDPR (Reg. 2016/679) for the pseudonymisation paragraph; replace the third-party blog for Mistral's EU hosting with Mistral's own page; add the Vibe rename and Microsoft's Nov 2026 EU Data Boundary announcement if the page tracks sources per claim.
- figures/tokens.svg uses the pre-2020 shorthand `Cer d18:1/16:0`; if redrawn with `Cer 18:1;O2/16:0`, the token count and the alt text/speak comment in Module 1 must be redone with a real tokeniser.
- figures/which_ai_decision_tree.svg names Ollama as the local route; fine, but consider "a local model".
- Module 2's self-check could take over the removed temperature=0 question if it doesn't already have one.

## Still uncertain
- Whether Claude-in-Copilot processing is actually inside the EU Data Boundary today (announced; Microsoft Learn pages still showed the old wording in search results on 27 Dec 2026). Written as dated and hedged.
- Current number of signatories of the EU Code of Practice (wrote "kept growing").
- Named provider signatories other than Anthropic (kept as in the original; Commission site not checked).
- GPT-4 tokeniser counts (see above).
- Ollama cloud: "since late 2025" and "models marked as cloud … once signed in" follow Ollama's docs as returned by search; ollama.com itself not opened.
- The claude.com/check-content page was confirmed from Anthropic's help article, not opened in a browser.
- "Microsoft Copilot" rename: secondary sources only; wording kept loose.
