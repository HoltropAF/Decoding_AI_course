---
marp: true
theme: default
paginate: true
size: 16:9
header: 'Decoding AI · Module 1'
footer: 'Foundations'
style: |
  section { font-family: 'Segoe UI', 'Helvetica Neue', Arial, sans-serif; font-size: 26px; color: #1d2b36; background: #fbfcfc; }
  h1, h2 { color: #0f4c5c; }
  section.lead { background: #0f4c5c; color: #f4f8f8; }
  section.lead h1, section.lead h2 { color: #ffffff; }
  section.lead header, section.lead footer { color: #b9d3d6; }
  table { font-size: 20px; }
  code { font-size: 0.85em; }
  blockquote { border-left: 6px solid #e07a2f; color: #3a4a55; }
  .small { font-size: 19px; }
---

<!-- _class: lead -->
<!-- _paginate: false -->

# Module 1
## Foundations

What AI is, how a language model writes, and why it makes things up

<!--
Session plan (about 90 min): 10 min recap/orientation, 30 min slides,
20 min to try it together ("catch a model guessing", in any chat assistant
or on paper; watching along is fine), 15 min mini-experiment for those who
like to measure, 15 min discussion of what people noticed.
-->

---

## Learning objectives

1. Explain next-token prediction and tokens, and predict two failure modes
   that follow from them
2. Place a tool in the AI family and say how its output should be checked
3. Describe the two training steps and what each leaves behind
4. Test a model's references and score how many are real

<!--
Ask participants to rate themselves 1-5 on each objective in the dashboard
now. They rate again at the end.
-->

---

## First: what are we even talking about?

![The AI family: rule-based AI and machine learning; classic machine learning and deep learning; predictive and generative models; LLMs h:330](../figures/ai_family.svg)

This course is about the dark box: LLMs.

<!--
Keep it light. Ask: who has used machine learning without calling it AI?
(Random forests, clustering, cell-type classifiers all count.) The full
plain-language explanation is part 1 of this module's chapter.
-->

---

## Predicting vs generating

| Predictive AI | Generative AI |
|---|---|
| Puts a label or number on things | Makes new things |
| "Is this a dendritic cell?" | "Write me a function that normalises this lipid table" |
| Classifiers, random forests | ChatGPT, Claude, Gemini, open models |

Also AI, but not a chatbot: AlphaFold, cell-type annotation tools, MS peak pickers.

---

## Six words you'll hear all day

| Word | In plain language |
|------|-------------------|
| **Model** | The trained "brain": a huge file of numbers |
| **Token** | A chunk of text, ≈ ¾ of a word. You pay per token |
| **Prompt** | Everything you send it |
| **Training cutoff** | The date its knowledge stops |
| **Hallucination** | Fluent, confident, wrong |
| **Tool** | What lets it look things up or calculate, if the app provides one |

<!--
Don't drill these. People will pick them up. Point to the Dictionary in the
sidebar of the dashboard. Context window and temperature come in Module 4.
-->

---

## An LLM predicts the next token

![Generation loop: tokens in, probabilities out, pick, append, repeat h:300](../figures/next_token_loop.svg)

- Knowledge = patterns in weights, frozen at a training cutoff
- No lookup unless you give it a **tool** (Module 8) or the **text** (Module 4)

<!--
The figure shows the whole loop: predict, pick, append, repeat.
The single most important idea of the course. Everything else, hallucination,
arithmetic errors, sensitivity to phrasing, follows from it. Original
architecture: Vaswani et al. 2017 (References page).
-->

---

## How it learned: two rounds

| | Pretraining | Post-training |
|---|---|---|
| Task | Predict the next token, on trillions of tokens | Follow instructions; prefer answers people rate higher |
| Result | A base model: knowledge up to a cutoff | A helpful assistant |
| Side effect | Knows what was said *often*, not what is *true* | Agrees too easily (sycophancy) |

<!--
"The first round gives it its knowledge, the second its manners."
Chapter: How did it learn? Ouyang et al. 2022; Sharma et al. 2023.
-->

---

## Consequences for scientists

| Strength | Weakness |
|----------|----------|
| Code, structured text, formats | Exact arithmetic and statistics |
| Sequence patterns (FASTA, SMILES, `PC 34:1`) | Facts it saw rarely in training |
| Summarising, reformatting, extracting | Citations: plausible ≠ real |
| Explaining concepts | Knowing what it does not know |

> Fluent is not the same as correct.

<!--
Example to show live if time allows: ask a model for the mean of 20 numbers
and compare with Python. Ask for three references on a niche topic and check
one in PubMed.
-->

---

## Tokens

- Text → sub-word tokens (≈ 0.75 words per token)
- `ENSG00000111640` → 6 tokens (GPT-4's tokeniser); lipid names split oddly too
- The model sees chunks, not letters or numbers: weak at counting letters
  and at sums
- Cost, speed and the maximum input are all counted in tokens (the context
  window: Module 4)

<!--
Tokens determine cost and what fits. Paste a 300 x 24 lipid table and you
are at tens of thousands of tokens before the question.
-->

---

## More input is not better input

- Models use the **start and end** of a long input best and miss more in
  the middle (Liu et al. 2024; Chroma 2025)
- A long chat fills up with old attempts that keep steering the answers
- Practical rules:
  - new topic → new chat, with a three-line summary
  - one paper at a time, not thirty
  - standing instructions belong in a file (Module 7)

<!--
Myths 6 and 7 in the chapter. The mechanism (context window, why the model
has no memory) is Module 4; keep this to the two habits.
-->

---

## Practice: catch a model guessing

In any chat assistant (or on paper), about 15 minutes:

1. Count the letter r in a phrase, without spelling it out
2. 2047 × 381 "from memory", then check with a calculator
3. The same factual question in two fresh chats
4. Three references on a niche public topic: open each DOI

Write your prediction **before** each step.

<!--
No installation. If the app quietly runs code for step 2, point that out:
the model was given a tool, it didn't get better at sums.
-->

---

## Mini-experiment: are the citations real?

- Ask for 10 papers on CCR7-dependent DC migration (public topic)
- Verify each in PubMed / doi.org
- Score: correct · partial · fabricated
- Web search off; note the model's exact name and the date

Write your hypothesis **before** you run it. Details: `self_check.md`.

<!--
With n = 10, intervals are wide. That is part of the lesson: small
samples, big uncertainty. Background: Walters & Wilder 2023, Sci Rep.
-->

---

## Critical questions

- "Right most of the time": measured how, against what?
- What does frequency-based knowledge do in a field with a lopsided literature?
- AlphaFold reports its confidence. Should a chatbot?
- Is "hallucination" a good word for it?

<!--
Pick two for group discussion (10 min). The others are in self_check.md.
-->

---

<!-- _class: lead -->

# Done when

You can explain why it invents references · why it writes digits instead of calculating · where a tool sits in the AI family · why its knowledge follows frequency, not truth

**Next:** Module 2 – Using AI safely

<!--
Ask for the confidence re-rating in the dashboard. The Try it section and
the mini-experiment are there for whoever is curious; next time, ask what
people noticed, not who did what.
-->
