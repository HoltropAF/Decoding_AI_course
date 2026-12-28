---
marp: true
theme: default
paginate: true
size: 16:9
header: 'Decoding AI · Module 3'
footer: 'Inside the model'
style: |
  section { font-family: 'Segoe UI', 'Helvetica Neue', Arial, sans-serif; font-size: 26px; color: #1d2b36; background: #fbfcfc; }
  h1, h2 { color: #0f4c5c; }
  section.lead { background: #0f4c5c; color: #f4f8f8; }
  section.lead h1, section.lead h2 { color: #ffffff; }
  section.lead header, section.lead footer { color: #b9d3d6; }
  table { font-size: 20px; }
  code { font-size: 0.8em; }
  blockquote { border-left: 6px solid #e07a2f; color: #3a4a55; }
  .small { font-size: 19px; }
---

<!-- _class: lead -->
<!-- _paginate: false -->

# Module 3
## Inside the model

What a model does, and what it says it does

<!--
Last module of Part 1, and the most technical one. Say so up front: it
describes research, nobody has to do any of it. The slide with practical
consequences is "Three habits".
-->

---

## A sum, and its explanation

- Ask: what is 36 + 59? The model says 95
- Ask how: "six plus nine is fifteen, carry the one…"
- Inside, researchers saw two paths side by side: a rough estimate of the
  total, and the last digit
- The explanation was not a report of that process

> A model's explanation is predicted the same way as everything else.

<!--
Ask the room: who has asked a model "how did you get that?" and believed
the answer? This story is the whole chapter in one example.
-->

---

## Why look inside at all?

- We know every calculation, but the numbers carry no labels
- Like a genome sequence: complete, and still no word on what the genes do
- Interpretability: find the parts, then perturb them
- Why users care: trust, safety, and checking whether an explanation is
  honest

<!--
The biology comparison is the researchers' own: the best-known paper is
called "On the biology of a large language model".
-->

---

## Features: the parts list

- One neuron responds to many unrelated things at once
- Dictionary learning unpicks the activity into **features**: one
  recognisable concept each
- Millions found in a production model: cities, code errors, sycophantic
  praise, the Golden Gate Bridge
- Turn the bridge feature far up → every chat comes back to the bridge

No prompt, no retraining: one dial, and behaviour changed as the label predicted.

<!--
Golden Gate Claude was a joke with a serious point: steering works, so the
label means something.
-->

---

## Circuits: the wiring

| Question | What was seen inside | The check |
|----------|----------------------|-----------|
| Capital of the state where Dallas is? | "Texas", then "Austin" | Swap in "California" → Sacramento |
| A rhyming couplet | End word (*rabbit*) picked before the line | Remove it → *habit* |
| 36 + 59 | Estimate and last digit, in parallel | Not what the model says it did |

Lighting up is correlation. Changing the answer is a knockout experiment.

<!--
Dwell on the Dallas swap: this is the argument a biologist recognises.
Planning ahead surprises people who hold on to "it only predicts the next
word".
-->

---

## Why does it make things up?

- The model's default: "I can't answer that"
- Features for "I know this" switch the default off
- Hallucination: the switch fires, but the facts aren't there
- So the riskiest names are the **half-familiar** ones: a minor lipid
  species, a gene with a common alias
- A completely unknown name is more likely to get "I don't know"

<!--
This is the finding most relevant to everyday use. It gives Module 1's
observation (more invention about obscure things) a mechanism.
-->

---

## How far does this get us?

- The method captures only part of what the model computes
- One short prompt takes a researcher a few hours
- The tools are simplified models: some of what they show may be artefact
- Like cell biology with the first microscopes: real discoveries, no full
  map

<!--
The researchers say this themselves. The optional part 5 of the chapter
has the numbers for anyone who wants a journal club.
-->

---

## Does the shown reasoning match?

- Reasoning models write out a **chain of thought** before answering;
  it helps on hard problems
- Test: slip in a hint, check the model used it, see if the thinking says so
- Hint mentioned: 25% (Claude 3.7 Sonnet), 39% (DeepSeek R1)
- Unfaithful chains were on average *longer*
- Planted shortcut: used in over 99% of cases, mostly admitted in under 2%

A useful **draft**, not a reliable **record**.

<!--
Not useless: thinking improves answers and shows where a model went wrong.
People do the same: we are better at producing reasons than reporting them.
-->

---

## Three habits

1. **Check claims, not explanations.** The reason is a second output
2. **Ask for steps you can check.** Code, quotes, rows of the table,
   instead of "explain your reasoning"
3. **Be most careful in the half-familiar zone.** Minor species, aliases,
   the third author

This changes how much you believe, not what you do.

<!--
The slide to keep if you keep only one. Module 5 has prompts for habit 2.
-->

---

## Try it, if you like

1. Ask "What is 36 + 59?", then "How exactly did you work that out?"
2. Made-up table of eight genes: top three by absolute fold change, with
   an explanation; then "list the rows you used"
3. Three names: a famous one, a half-familiar one, an invented one

Optional. No installation. Ten to twenty minutes; works on paper too.

<!--
Nobody has to have tried this. Ask what people would expect at each step,
whether they tried it or only read it.
-->

---

## Critical questions

- People give confident wrong reasons too. A higher standard for models?
- The tools leave part of the computation unexplained. How much of a
  "mechanism" would you accept?
- Most findings come from the companies studying their own models. How do
  you read them?
- What would you want from a tool before its analysis goes into a paper?

---

<!-- _class: lead -->

# Done when

You can explain why an explanation is another prediction · you know what features and circuits are · you know why half-familiar names are riskiest · you know the thinking is a draft, not an audit trail

**Next:** Module 4 – Prompting & Context
