# Module 1 – Self-Check, Experiment & Critical Questions

Use this page after the slides and the guide. Nothing is graded, there's
no exam, and you can't fail. It's here to help you find out what stuck,
and to practise looking at AI output with healthy scepticism.

---

## Learning objectives

After this module you can:

1. **Explain** next-token prediction and tokens, and **predict** two
   failure modes that follow from them (fabrication, unreliable
   arithmetic).
2. **Place** a tool in the AI family (rules, machine learning, deep
   learning, generative AI, LLM) and **say** how its output should be
   checked.
3. **Describe** the two training steps of a language model and what each
   leaves behind: a training cutoff, frequency-based knowledge, and a
   tendency to agree with you.
4. **Test** a model's references against PubMed or a DOI resolver and
   **score** how many are real.

---

## Knowledge check

No pressure, nobody's watching. Try to answer before you peek.

**1. A model gives a confident, correctly formatted reference for a claim
about CCR7. Why is that no evidence that the paper exists?**

<details><summary>Answer</summary>

The model generates the most plausible token sequence. A plausible-looking
citation (realistic authors, journal, year) is exactly what next-token
prediction produces, whether or not the paper exists. Only lookup in
PubMed/DOI resolvers is evidence.
</details>

**2. Why should an LLM not compute your fold changes or FDR values?**

<details><summary>Answer</summary>

Numbers are generated as text tokens, not calculated. The model may produce
plausible but wrong digits. Let it write code; run the code; check results.
</details>

**3. You've been in the same chat all afternoon, and the model starts
ignoring an instruction you gave at the start. What is going on, and what
do you do?**

<details><summary>Answer</summary>

A long chat fills up with old attempts, dropped ideas and corrections, and
all of it keeps steering the answers; models also use what sits in the
middle of a long input less reliably than the start and the end, and at
some point the app starts summarising quietly. Start a new chat with a
three-line summary of what matters. Module 3 explains the mechanism, and
Module 5 shows how to keep standing instructions in a file.
</details>

**4. You ask the same question in two fresh chats and get two differently
worded answers. Is something broken?**

<details><summary>Answer</summary>

No. There is usually more than one good next token, and the app picks
among them with a little randomness, so the wording differs from run to
run. It becomes a warning sign only when the two answers disagree on the
*content*: then trust neither, and check. Module 3 shows how to make
answers more consistent.
</details>

**5. Is AlphaFold generative AI, an LLM, both, or neither?**

<details><summary>Answer</summary>

It is **deep learning**, and it is **not an LLM**: it is trained on protein
sequences and structures, outputs atom coordinates, and you don't chat with
it. It does share the attention mechanism with LLMs. Whether to call it
"generative" depends on the version: AlphaFold 2 predicts a structure,
AlphaFold 3 builds it with a diffusion model.
</details>

**6. Roughly how many tokens is a 750-word abstract?**

<details><summary>Answer</summary>

About 1,000 tokens (750 ÷ 0.75). Scientific terms and IDs push it a bit
higher.
</details>

**7. Where does the model "look up" the facts it gives you?**

<details><summary>Answer</summary>

Nowhere, unless it has a tool. Without tools, the answer is generated from
statistical patterns stored in its parameters during training. That's
why rare facts are shakier than common ones.
</details>

**8. What turns a base model into a helpful assistant?**

<details><summary>Answer</summary>

Post-training: instruction tuning on example conversations and preference
training (e.g. RLHF), where the model is steered toward answers that people
rate as more helpful, honest and safe.
</details>

**9. You tell a model its answer is wrong, and it immediately apologises
and gives a different one. Does that show the first answer was wrong?**

<details><summary>Answer</summary>

No. Models are trained toward answers people like, which can tip into
agreeing too easily (sycophancy): many models fold when you push back,
even when they were right. Ask for the evidence, or check the claim
yourself, instead of taking the change of mind as confirmation.
</details>

**10. A wrong "fact" is repeated on hundreds of websites; the correct one
appears in two papers. Which does the model hold more firmly, and why?**

<details><summary>Answer</summary>

The wrong one. Knowledge is stored as statistical associations, so what
counts is how *often* something was said in the training text, not whether
it is true.
</details>

---

## Mini-experiment: how often are citations fabricated?

*Optional, and meant for people who like to measure things.* Here you can
treat the AI like a new lab instrument and measure one of its error rates.
It works in any chat assistant, with nothing to install, and nothing later
in the course depends on it. It's more fun in pairs; comparing results is
half of it.

**Question.** What fraction of literature references produced by an LLM
(without search tools) are real and correctly attributed?

**Hypothesis (write yours before running).** Example: "At least two of the
ten references will not exist, and the DOIs will be wrong more often than
the titles."

**Method**

1. Use one prompt, on a public topic only:
   > List 10 peer-reviewed papers on CCR7-dependent migration of dendritic
   > cells to lymph nodes. For each give authors, year, title, journal and
   > DOI. Answer from memory; do not search the web.
2. Run it in the chat assistant you may use for work, with web search
   switched off if the app lets you. Note the model's exact name and the
   date. If you have access to a second assistant, or to a smaller and a
   larger model in the same app, run the identical prompt there too.
3. Verify each reference in PubMed or via `https://doi.org/<DOI>`.
4. Score each as **correct** (exists, metadata right), **partially
   correct** (exists, but wrong year/authors/DOI), or **fabricated**.

If your app insists on searching the web, that is a result too: note it,
and check whether each paper it found really says what the model claims.

**Results table** (an offer, for if you like to keep your numbers)

| Model (exact version) | Correct | Partial | Fabricated | Notes |
|-----------------------|---------|---------|------------|-------|
| | /10 | /10 | /10 | |
| | /10 | /10 | /10 | |

**Interpretation**

- With n = 10, how confident are you in any difference between models?
  (A 95% interval around 3/10 runs from roughly 7% to 65%.) What sample size
  would you need?
- Did the DOIs fail more often than titles? Why might that be?
- What does this mean for using LLMs to write introductions or literature
  reviews?

Background: Walters & Wilder (2023), *Scientific Reports* 13:14045, measured
fabricated citations in ChatGPT output. See the References page.

---

## Critical questions

No right answers here. Pick one or two that make you itch and talk them
through with a colleague over coffee.

1. "The model is right most of the time." Most of the time measured how, on
   which tasks, against which ground truth? What error rate would be
   acceptable for (a) brainstorming, (b) a figure legend, (c) a methods
   section?
2. A model holds a fact more firmly the more often it was written down. What
   does that do in a field where the literature itself is lopsided, with a
   few genes and pathways studied far more than the rest?
3. AlphaFold reports a confidence score for every residue. Should we demand
   the same of chatbots, and what would such a score have to be measured
   against?
4. "Hallucination" suggests an occasional malfunction, while the chapter
   says the model is doing exactly what it always does. Is it a good word?
   What would you call it?
5. The model was trained toward answers people prefer. When you have asked
   it to review your own text or idea, how would you know whether the
   praise was earned?

---

## Common misconceptions

| Misconception | Better model |
|---------------|--------------|
| "It looked it up." | Without a tool, it generated text from its weights. |
| "It calculated it." | Without a tool, it wrote digits that look like an answer. |
| "It sounds sure, so it knows." | Every answer comes in the same fluent tone, solid or shaky. |
| "Longer context is always better." | Relevant, focused material beats volume. |
| "It changed its answer, so I was right." | Models fold under pushback even when they were right. |

## Done when

- [ ] You can explain in your own words why a model invents references <!-- checklist:m1-5 -->
- [ ] You can explain why a model writes digits instead of calculating them, and what changes when the app gives it a tool <!-- checklist:m1-6 -->
- [ ] You know where a tool sits in the AI family, and could tell a colleague why AlphaFold is not a chatbot <!-- checklist:m1-7 -->
- [ ] You know that a model's knowledge stops at a cutoff and reflects how often something was said, not whether it is true <!-- checklist:m1-8 -->
