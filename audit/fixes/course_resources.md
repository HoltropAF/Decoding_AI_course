# Fix log: course/ resource pages

Files edited: orientation.md, slides_00_orientation.md, about.md, glossary.md, glossary_details.md, timeline.md,
references.md, facilitator_guide.md, README.md (course/), chapter_recipe.md. Nothing else touched; build not run;
nothing committed. Glossary format checked with the build's own regex: 145 terms, 145 detail blocks, every
"See also" name matches a term. All relative links in my files resolve.

## Audit findings (audit/details/course_resources.md)

ERROR
- Timeline "2 August 2026" watermark entry — fixed. Retitled "August–December 2026 · AI output gets marked"; body now
  gives 2 Aug 2026 / 2 Dec 2026, Gemini since 2024, Anthropic 14 Aug 2026 (future models), OpenAI October 2026 (EU);
  sources added (AI Act Explorer Art. 50, Goodwin, Anthropic, OpenAI).
- Timeline MYCIN as cause of the first AI winter — fixed. Split into "Mid-1970s · The first AI winter" (machine
  translation, 1969 perceptron book, Lighthill 1973) and "1970s · MYCIN" (pointing forward to the second winter).
- Root README unclosed code block — skipped (lead's file).
- Glossary MCP "client/host executes tool calls" — fixed (server runs the tools; host and client separated).
- Glossary temperature "same answer every time" — fixed.

STALE
- Art. 50 grace period missing — fixed in references.md (policy entry + a note above the "Regulation" sources, plus
  Goodwin and Cuatrecasas links and the consolidated EUR-Lex link), glossary.md, glossary_details.md (EU AI Act and
  Watermark entries), timeline.md.
- Watermark glossary example overstated — fixed (recent Claude model, "usually", detector not public).
- Node.js 18+ — fixed by removal: the orientation slide and facilitator guide no longer list Node at all (direction A/B).
  Root README: lead.
- AGENTS.md predates Claude Code support — fixed in glossary.md and glossary_details.md (re-verified by search:
  Claude Code 2.1.277, 18 Sep 2026, reads AGENTS.md when there is no CLAUDE.md; `@AGENTS.md` import).
- LIPID MAPS `Cer d18:1/16:0` — fixed in glossary.md, glossary_details.md (LIPID MAPS and Token entries); Liebisch
  et al. 2020 added to references.md (PubMed PMID 33037133, J Lipid Res 61(12):1539–1555).

INCONSISTENT
- Prerequisites differ — fixed: orientation.md, slides, about.md, facilitator guide and course/README.md now all say
  browser + dashboard + a chat assistant, nothing to install, no programming. GitHub-account line removed from the slide.
- Time estimates — fixed, see "Times" below.
- Slide points to README "Getting started" — fixed by removal (the slide no longer sends people to setup instructions).
- references.md cites "AI basics" — fixed (Module 1, *How did it learn?*, and the Dictionary entry).
- Review described three ways — fixed in orientation.md (now uses about.md's wording). Root README: lead.
- Module step list differs — fixed: about.md table, slide, course/README.md table and chapter_recipe.md now give
  Chapter, Extra reading (called Examples in Modules 3 and 5), Exercise, Self-check, Wrap-up, with slides as an
  optional recap; about.md "progress" → "wrap-up". Root README: lead.
- Data-class wording — fixed on the slide and in glossary_details.md to match the module table (Internal: protocols,
  code without data, grant drafts, approved account with no training use; Confidential: manuscript drafts, reviewer
  comments).
- Glossary Module column — partly fixed: Context engineering "2, 3" → "2"; Ensembl "1, 4" → "2, 4"; pip, Terminal,
  venv → "Going further"; localhost → "4, Going further". DPO left at 1. See "Needs change elsewhere".
- Facilitator guide vs Module 6 on plan.md — fixed on my side: "approve a team's plan only once its evaluation plan is
  filled in".

UNSUPPORTED
- Tool comparisons rest on weak secondary sources — partly fixed: a paragraph now says plainly what these links are
  and that privacy/GDPR questions go to the vendor's own pages and the institution's agreement. Not replaced with
  primary vendor links: I could not confirm current URLs for the vendor privacy pages by search, and the rule is not
  to swap one unverified specific for another.
- Kaplan annotation — fixed.

MINOR
- "Watermark under Fire" without authors; incomplete entries — fixed (Liang J et al. 2025, Findings of EMNLP; Hou & Ji
  21(8):1462–1465; ENCORE 15:8117; GeneGPT 40(2):btae075; Kirchenbauer reliability ICLR 2024 + annotation; Sharma,
  Khattab ICLR 2024; Dhuliawala Findings of ACL 2024; Russell & Norvig year).
- "How these were checked" claim — fixed (says what was and wasn't checked, and when); double rule removed; section
  retitled "Module 1 · Which tool should I use?"; Decoder/Nature link annotated as 2023 coverage.
- Attention "every other token" — fixed in glossary.md and both glossary_details.md passages.
- Perceptron "single neuron"; AlphaFold "solving" — fixed (entry retitled "AlphaFold 2 predicts protein structures").
- Timeline entries without source — fixed (Anthropic Claude 4 post, 22 May 2025, fetched: "Claude Code is now
  generally available"; 2026 entry sources above).
- LPS two ways — fixed (both: outer membrane of Gram-negative bacteria).
- Ollama default context VRAM-dependent — fixed (re-verified on docs.ollama.com via search: 4k under 24 GiB).
- "Roughly a third" at 4 bits — fixed.
- Fallback models llama3.2:3b / qwen2.5:3b — no longer applicable: removed with the install instructions.
- Hook "before every commit" — fixed ("just before the agent runs a command (a `git commit`, for instance)").
- Typos / paste-errors advice — fixed ("on the spot"; error messages are fine to paste once names and paths are out).
- about.md "last checked" table — partly fixed: new row for the EU AI Act dates (27 December 2026); References row
  notes the papers were rechecked; the Ollama row now points to the Extra reading page. The other dates are unchanged
  because I did not re-verify those module passages (their fixers did): see "Lead must do".

## New references (the ~135 lines added since the audit)

Checked against PubMed (all found, DOIs match): Lin 2023 (PMID 36927031), Hayes 2025 (39818825, Science 387:850–858),
Theodoris 2023 (37258680), Cui 2024 (38409223, Nat Methods 21(8):1470–1480), Kedzierska 2025 (40251685), Ahlmann-Eltze
2025 (40759747; "five foundation models and two other deep learning models" = seven ✓), Spec2Vec (33591968),
MS2DeepScore (34715914), SIRIUS 4 (30886413), Li 2021 (34857935), Reynisson 2020 (32406916). Volume/pages added where
missing. Kedzierska annotation softened ("in some cases", as the abstract says, instead of "often lose").
By web search: Davis & Mahmoud 2026, PMLR 318:464–475 exists (39th Canadian AI conference); Peng et al.
arXiv:2506.23845 exists, published at ICML 2026, original title added; NIH NOT-OD-25-132 (July 2025, six
applications, no "substantially AI-developed" applications) ✓ annotation sharpened; ERC "clarifies limits" (March
2026) ✓ annotation added; EC living guidelines: third version, May 2026 ✓; NWO (applicants allowed, referees
forbidden, hidden prompts banned) ✓ from news coverage; Elsevier policy ✓ (updated Aug 2026); Wispr Flow pricing page
exists. From bibliographic knowledge, not re-fetched (arXiv is not reachable here): Lindsey 2025, Templeton 2024,
Elhage 2022, Bricken 2023, Ameisen 2025, Turpin 2023, Lanham 2023, Chen 2025 (25–39% ✓), Korbak 2025, White 2023, Yin
2024, Dobariya & Kumar 2025, Hong et al. 2025 (18 models ✓). No fabricated or mis-attributed entry found.

## Other changes (directions A and B)

- orientation.md: "getting ready" rewritten (no Ollama, no Python, no download; one pointer to *Local models, one step
  further*); module description now says the exercise is 10–20 minutes in a chat assistant or on paper, with an
  optional "Going further"; times added.
- slides_00_orientation.md: "What you need" slide rewritten; route table "You leave with" no longer promises a running
  local model, JSON, CLAUDE.md, tool connection or subagent; closing slide asks people to read the chapter and check
  privacy settings instead of installing Ollama and running a script; speaker notes adjusted.
- about.md: no-install statement; module table; "Going further" explained; group session re-timed; "Still to be
  arranged" rewritten (software only matters for the optional parts).
- facilitator_guide.md: rewritten from the title down to "Handling common questions". Session plan: check-in 10, slides
  25, worked example 15, practice in pairs 25, results 10, critical questions 30, close 5 (about.md gives the same
  numbers). Checklist no longer sends install instructions. Per-module notes give a worked example, a discussion
  question and a pitfall, with no "Pre-install"/"Needs" lines. The Wi-Fi/local-model demo is kept as an optional
  facilitator demo only. Marp command pinned to 4.5.1 like course/README.md and docs/reproducibility.md.
- course/README.md: no-install sentence; file table completed (about, recipe, glossary_details, timeline, the four
  Extra reading pages); "What you need" bullet; module time table; phase name "Wrap up" → "Reflect" (as in the
  dashboard).
- chapter_recipe.md: new section "The exercise" (10–20 min, no install, chat assistant or paper, prediction first,
  *On paper* variant, one optional **Going further** paragraph, same rule for Done-when items and mini-experiments);
  "what you need" is never an installation; honest timing rule; verify fast-changing facts against the vendor's page.
- glossary.md / glossary_details.md: examples that said "the model you run in Module 1" or "the Module 2 script" now
  say optional; Ollama entry notes cloud models and that nobody needs to install it; Terminal entry says it is only
  for "Going further"; Pre-publication data no longer says "local tools only".

## Times now used everywhere in my files

Chapter 30–70 min; exercise 10–20 min; self-check 10–30 min; exercise + self-check together about half an hour; a
module 1–2 h on your own; group session 2 h after reading at home; whole course "roughly ten hours" before the
hackathon. Basis: the Time lines in the module READMEs as they stood when I finished (60, 50, 70, 30, 40, 35+20, 25
min reading; ~30 min exercise + self-check) = about 9 h including the orientation. I deliberately wrote no
per-module numbers (no "Module 1 takes 95 min"), so nothing needs renumbering for the times.

## Lead must do: every place that lists modules, module numbers or totals

- orientation.md: route paragraph (Module 1 / Module 2 / Modules 3 to 5 / Module 6), "Module 1 explains the details"
  (privacy: now the second Module 1 half), "start with Module 1", "roughly ten hours".
- slides_00_orientation.md: "The route" table (6 rows) and the line under it ("Modules 1–5", "Module 6"); speaker
  notes ("Modules 1 and 2 are the heart; Modules 3 to 5", "hackathon after module 5", "Module 1's *Where does my
  data go?*", "before Module 1"); slide "New to all of this?" ("Module 1 opens with"); closing slide "Next: Module 1
  / Foundations".
- about.md: the five goals (module references in brackets); "The route" paragraph; "In short" of part 2; the "last
  checked" table (Where column); "Still to be arranged" (Modules 3 to 5); the Extra reading row ("In Modules 3 and
  5 this step is called Examples").
- facilitator_guide.md: the per-module headings. "Module 1 – Foundations" already has two labelled sub-blocks
  ("First session: how it works", "Second session: using it safely") that can become two module headings as they are;
  the Orientation note; "Handling common questions" (Module 2).
- course/README.md: route diagram (M1…M6), "Modules 1–5", "Module 6", "roughly ten hours", the Extra reading row
  ("Modules 3 and 5"), "Module 1 opens with the plain-language foundations (parts 1 and 2 of its chapter)", the Marp
  example path `module_01_foundations_and_privacy/slides.md`.
- chapter_recipe.md: "Module 1's chapter opens with…"; "called Examples in Modules 3 and 5".
- glossary.md: intro ("first half of the Module 1 chapter") and the Module column of every row;
  glossary_details.md: "Module 2 script" (several examples), "Module 2" in Jaccard/self-consistency examples.
- timeline.md: every "*In the course:* Module N, *heading*" line. Headings that are now in
  module_01b_using_ai_safely: *Can you tell what AI made?* (4 uses across my files), *Where does my data go?* (2),
  *Which tool should I use?* (1). Still in module_01: *What do we mean by "AI"?*, *How we got here*, *How did it
  learn?*, *How does it write?*, *What's inside?*, *Does it predict or create?*, *What is it good and bad at?*
- references.md: section headings "Module 1 · …" (four of them; "Watermarks and detecting AI output" and "Which tool
  should I use?" belong to the second half), "Module 2 ·", "Modules 3 and 5 ·", "Modules 4 and 5 ·"; in the text
  "Module 1, part 2", "Module 1, part 1", "Module 1 experiment", "Module 2 experiment", "Module 4 experiment",
  "Module 1, *Can you tell what AI made?*".

## Needs change elsewhere

- course/build_dashboard.py: each module config has `"time": "~2 h"` / `"~2.5 h"`; these no longer match the
  1–2 h now stated everywhere. Also the m2/m3/m5 `exercise_files` still attach a Python script and CLAUDE.md
  template to the Exercise step.
- Root README.md: unclosed code block, Node 18+, "thoroughly reviewed", step list, prerequisites (audit findings
  left to the lead).
- Module 2: the term "context engineering" appears nowhere in Modules 2 or 3 although the Dictionary has it;
  introduce it in the context part, or drop the entry.
- "DPO"/"data protection officer": the abbreviation is in the Dictionary (tagged Module 1) but I found the phrase in
  no module README; about.md and references.md use it.
- about.md "last checked" table: the rows for the tools, account types, Claude Code and MCP still say 8/10 October
  2026. Whoever re-verified those module passages in this round should move the dates to December 2026.
- Module 6 README line 28 still asks for "the Module 1 and 2 scripts running", and line 192 defines plan.md without
  the evaluation plan; the facilitator guide now says the evaluation plan must be filled in at the plan review.
- Module 3 README "Time" line still said "about 75 minutes for the exercise and self-check" when I finished.
- Honest reading times by word count (chapter without exercise, 150–200 words a minute): Module 2 is 13,000 words
  = 65–87 min; module_01b 11,000 words = 55–74 min (its Time line says 50); Module 5 7,200 = 36–48 min.

## Still uncertain

- The AI Omnibus: 2 December 2026 date confirmed by several law-firm summaries; its Official Journal number
  (reported as Regulation (EU) 2026/1744 by one source) is deliberately not stated in the course text. EUR-Lex was
  not opened.
- OpenAI's EU text-provenance scheme: written as "announces … in October 2026"; no go-live date given.
- "Microsoft 365 Copilot" rename: written as "the app was called … until 2026" (app rename only, per the audit).
- Davis & Mahmoud 2026: existence and pages confirmed; the one-line summary was not checked against the abstract
  (proceedings.mlr.press is not reachable from this session).
- TechCrunch link dated 11 Aug 2026 versus Anthropic's post dated 14 Aug: noted next to the link, not resolved.
- The secondary comparison links (TeamDay, Fello AI, PromptZone, Waimakers, FreeAcademy …) were not opened.
- Wikipedia "Lighthill report" link added from knowledge of the page, not fetched.
