# Fix log — Module 2 (Prompting & Context) + course/templates

Files edited: module_02_prompting_and_context/README.md, self_check.md, slides.md,
templates/structured_bio_prompt.json; course/templates/ai_use_log.md,
ai_output_verification_checklist.md, prompt_cookbook.md.
Not edited: exercises/extract_deg_pathways.py (lead owns it). `--dry-run` still runs against the edited template.
Not run: course/build_dashboard.py. course/tests pass (pytest).

## Audit findings
- ERROR "all genes UP" with Ldlr/Hmgcr — FIXED. Good prompt (README, slides) now gives direction per gene; note that the list is synthetic; the Pause-and-think was rewritten around per-gene direction; slide speaker note no longer contradicts the slide. Template gained a usage note against blanket "all up".
- ERROR few-shot Cxcl9/Cxcl10 as Reactome IFN-gamma signalling — FIXED. Example is now Stat1/Irf1/Socs1 in README and template (template_version 1.0.0 -> 1.0.1). The README turns the old mistake into a short teaching paragraph. Membership of STAT1/IRF1/SOCS1 confirmed only via the ComPath mirror of R-HSA-877300 (reactome.org not reachable).
- STALE temperature via API — FIXED (README part 1, hallucination checklist, limits table, slides, self-check Q5, template usage note, verification checklist §5). Hedged and dated December 2026.
- STALE Claude structured outputs — FIXED: `output_config.format` / strict tools; names flagged as changing. Verified via platform.claude.com docs in search.
- INCONSISTENT eight vs six techniques — FIXED: slides now say eight and list Debate and ReAct; self-check objective says "for example".
- INCONSISTENT three vs four layers — FIXED: "three automated layers plus you / the human check" in README (text, figure alt/caption, summary), self-check (objective 3, done-when), slides. The figure file itself still numbers four boxes (not mine to edit; wording stays compatible).
- INCONSISTENT task 5 schema editing — NOT APPLICABLE NOW: script tasks removed from the exercise (direction A/B).
- INCONSISTENT task 6 GEO list — NOT APPLICABLE NOW: dropped with the script tasks.
- INCONSISTENT "course scripts raise that limit" — FIXED: sentence now says nothing raises it for you, points to the local-models page.
- INCONSISTENT script checks list / Module 1 numbers — list removed with the script section; the 72/155/6.5 figures are now framed as one run on our test laptop, no "you'll see", load-time claim dropped.
- UNSUPPORTED chat apps summarise — FIXED with the hedged wording ("summarising earlier turns or dropping the oldest").
- UNSUPPORTED Zheng 2023 — FIXED: Zheng et al. 2024, ACL Anthology link, "open models", in README, self-check, slides.
- MINOR CO-STAR credit — FIXED (GovTech Singapore, popularised by Teo).
- MINOR Liu 2023/2024 — FIXED (TACL 2024 both times).
- MINOR slide note Ldlr/Hmgcr certainty — FIXED ("in our made-up data").
- MINOR task 4 options — NOT APPLICABLE NOW (script tasks removed; the chat task offers: remove role, remove direction labels, add the few-shot example).
- MINOR placeholder schema — FIXED: the good prompt now carries a copy-pasteable output shape.
- MINOR self-check snippet — NOT APPLICABLE NOW: snippet removed; mini-experiment is chat-based.
- MINOR prompt-injection history — FIXED minimally ("showed publicly"). Heading "it's not a bug, it's a feature" left as the author's joke.
- MINOR ai_use_log watermark note — FIXED: no product dates, points to Module 1 part 4.
- Audit "Unverified" items: "Modern chat models are much less sensitive" softened to "appear to be"; Copilot Projects claim reworded ("the equivalent in the tool you use"); Wang et al. 2024 35%->57% now CONFIRMED (abstract: 56.6% vs 35.3%, chain-of-thought), left as is.

## New sections fact-checked (not in the audit)
- CoT Watch-out: "a quarter to a third" was wrong -> "25% to 39%, depending on the model" (Chen et al. 2025; matches course/inside_the_model.md). FIXED.
- Dictation box: Wispr Flow removed the numeric free cap from its pricing page (Nov 2026), so "about 2,000 words a week" replaced by a hedged statement; added that Claude desktop (Quick Write, beta) and ChatGPT desktop now dictate into other apps; check date set to 27 December 2026. Microphone/dictation in Claude, ChatGPT, Copilot confirmed from vendor help pages.
- Plan mode / Shift+Tab: confirmed in Claude Code docs. OK.
- Dobariya & Kumar 2025 (84.8 vs 80.8, 50 questions, ChatGPT-4o): confirmed. Yin et al. 2024: confirmed.
- Davis & Mahmoud 2026 (PMLR 318): confirmed from the PDF abstract ("stricter citation requirements are associated with higher rates of invalid or inconsistent references"; 36 documents, 4 systems).
- Chroma 2025 (18 models): confirmed. The Transmitter link: confirmed. White et al. 2023 flipped interaction: confirmed.
- Sharma et al. 2023: paper and feedback-sycophancy section confirmed; the two specific findings quoted are from my knowledge of the paper, not a retrieved snippet (see Still uncertain).
- Data-rule tip in part 4 said unpublished results go "to a local model or nowhere", which contradicted Module 1 and the panel-of-readers paragraph; aligned (also in prompt_cookbook.md).

## Other changes (directions A and B)
- "In this chapter": time now 70 min reading (the chapter is ~13,000 words) + 30 min exercise/self-check; "You need" no longer mentions Ollama.
- Exercise rewritten as "## Exercise: two prompts, one gene list": six chat steps (~20 min), an "On paper" variant (includes reading the JSON template), one optional "Going further" pointer to Local models, one step further. All script commands, pip/ollama lines, script tasks removed. Heading text changed (still `## Exercise: …`, last section).
- README no longer says the template "is used in the exercise"; it is presented as Extra reading. Part 3 (JSON) kept as information with one sentence saying you need not build it. Ollama is mentioned only as information (context default, `format` field).
- self_check.md: objectives 3–5 reworded (count still 5); Q5, Q6, Q7 adjusted; two new knowledge questions (12 sycophancy/flip test, 13 clarifying questions); mini-experiment replaced by a no-install version (3 runs x 2–3 conditions, counted by hand; `**Question.**` line kept).
- Done when: 4 items, same order and IDs. m2-0 "`pathways.json` produced and validated" REPLACED by "Bad and good prompt run on the demo gene list, and the differences written down in three lines" (saved ticks for m2-0 now mean something else). m2-3 reworded (three automated layers and the human check), now on one line. m2-1, m2-2 unchanged.
- slides.md: objectives, bad/good, toolkit (8 rows), layers, validation note, exercise, mini-experiment and done-when slides brought in line.
- ai_use_log.md: "local Ollama only" -> "a local model only"; column note that the program name doesn't settle cloud vs local; example row template version 1.0.1.
- Summary: added sycophancy/plan-first to the retelling and one key point.

## Needs change elsewhere
- course/build_dashboard.py: Module 2 config still has `exercise_files: ["exercises/extract_deg_pathways.py"]` and M2_INTRO says "The Module 2 exercise uses it" (the template); both should change when the script moves. Rebuild the dashboard afterwards.
- course/references.md: heading "Current sources: dictation tools (checked 13 October 2026)" -> December 2026; add Claude Quick Write / ChatGPT dictation sources if wanted; add Chen et al. 2025 if missing; Zheng entry is already 2024. Wang et al. 2024 now also exists as a Nature Biomedical Engineering paper.
- figures/enforcement_layers.svg labels four layers; fine with the new wording, but could say "you" instead of "Layer 4".
- Module 1 is being split: my cross-references "Module 1, part 4" (watermarks; README, ai_use_log.md), "Module 1, myth 6/7", "Module 1, data rules", "*What is it good and bad at?*", "*Why does it make things up?*" need a mechanical check after the split/renumbering.
- course/legacy_checklist_ticks.json / any tick migration: m2-0 changed meaning.
- The chapter is ~13,000 words, double the recipe's 3,000–6,000 target. Not cut (would be a rewrite); candidate for a split (parts 1–3 vs part 4 "in the lab" + limits).
- exercises/__pycache__/ sits in the module folder (untracked).

## Still uncertain
- Reactome membership (CXCL9/CXCL10 absent; STAT1/IRF1/SOCS1 present in "Interferon gamma signaling"): mirror only; README wording is "when we looked the pathway up they weren't among its members". Someone with access to reactome.org should confirm.
- Temperature: reports agree recent Claude Opus models reject a custom temperature (one source says "silently ignored"); written as "no longer accept a temperature of your choosing (as of December 2026; check the provider's documentation)".
- Sharma et al. 2023 specifics (answers changed on push-back; more praise when the user says they wrote the text): not re-confirmed from a snippet; arxiv.org is blocked in this session.
- Gemini's field name `response_schema` and Ollama `format`: taken from the audit's verification, not re-checked; text tells readers to check current docs.
- Claude "Quick Write" (beta) and ChatGPT desktop dictation: from news coverage dated December 2026, not vendor pages.
- "three attempts" anecdote and the 72/155/6.5 laptop figures are the author's own runs.
