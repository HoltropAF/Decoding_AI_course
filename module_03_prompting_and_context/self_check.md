# Module 3 – Self-Check, Experiment & Critical Questions

---

## Learning objectives

After this module you can:

1. **Write** a five-part prompt (Role, Context, Instruction, Inputs,
   Constraints) for a biological analysis request.
2. **Choose** a prompting technique (for example few-shot,
   chain-of-thought, self-consistency or prompt chaining) for a given
   problem and **test** whether it helped, using a small test set.
3. **Explain** the three automated layers of JSON enforcement, plus the
   human check, and what each does *not* guarantee.
4. **Name** checks that a schema cannot express (e.g. no invented genes)
   and say who or what has to do them.
5. **Measure** how consistent an AI answer is from run to run, and **ask**
   in a way that doesn't invite the model to agree with you.

---

## Knowledge check

No pressure, nobody's watching. Try to answer before you peek.

**1. Why wrap your gene list in `<genes>…</genes>` tags?**

<details><summary>Answer</summary>

Delimiting separates data from instructions, so the model does not confuse
the two, and it is a first defence against instructions hidden in inputs
(prompt injection).
</details>

**2. The API's structured-output mode guarantees valid JSON. Why still
validate in code?**

<details><summary>Answer</summary>

Constrained decoding guarantees *syntax and schema*, not *truth*. The JSON
can be valid and still contain invented genes, wrong directions, or
pathways that do not contain the listed genes. Semantic checks and spot
checks against databases catch those.
</details>

**3. What is the difference between few-shot prompting and
chain-of-thought?**

<details><summary>Answer</summary>

Few-shot gives worked input→output examples to copy format and level of
detail. Chain-of-thought asks for step-by-step reasoning before the answer,
which helps on multi-step logic. They can be combined.
</details>

**4. Your schema has `"confidence": "high" | "medium" | "low"`. Is the model's
confidence calibrated?**

<details><summary>Answer</summary>

Not necessarily. Self-reported confidence is another generated token and is
often poorly calibrated. Treat it as a weak signal and measure calibration
(does "high" correspond to higher accuracy?) before relying on it.
</details>

**5. Which value of `temperature` do you use for extracting pathways, and
why?**

<details><summary>Answer</summary>

Low (0–0.2): you want the most probable, consistent output, not creative
variation. That's for a script that can set it; a chat app chooses for
you, and some of the newest cloud models no longer accept a temperature
at all. There you rely on the prompt and on comparing repeated runs.
</details>

**6. You put "never invent genes" in the prompt. Why is that not enough?**

<details><summary>Answer</summary>

Instructions reduce but do not eliminate violations. In a pipeline you
enforce it in code (a semantic check that compares every gene in the
output with the input list, and a retry on failure). In a chat you are
that check: compare the genes in the answer with your list.
</details>

**7. A colleague adds "You are a Nobel-prize-winning immunologist" to every
prompt. Does that make the answers more accurate?**

<details><summary>Answer</summary>

Probably not. A large study on open models (Zheng et al. 2024, 162
personas, 2,410 questions) found personas don't improve factual accuracy. A role sets tone and
vocabulary; correctness comes from context, constraints and checking.
</details>

**8. Your pathway prompt works on today's gene list. What do you need before
you can say it "works" in general?**

<details><summary>Answer</summary>

A small test set of inputs with known answers (including awkward cases), a
written definition of "better", and results from more than one run. Then
change one thing at a time and log the effect.
</details>

**9. Why can the *format* of a prompt matter when the meaning stays the same?**

<details><summary>Answer</summary>

The model predicts continuations from everything it sees, including
punctuation, labels and the order of examples. Sclar et al. (2023) found
accuracy differences of up to 76 points from formatting alone in some
models. Modern models are less sensitive, but not immune.
</details>

**10. Why are output tokens slower (and pricier) than input tokens?**

<details><summary>Answer</summary>

The input is processed in parallel in one pass. The output has to be
generated one token at a time, each step depending on the previous one.
</details>

**11. You correct the model in a chat and it says "you're right!". Has the
model learned something for next time?**

<details><summary>Answer</summary>

No. The model's parameters don't change during use. The correction only
exists in this conversation's context; a new chat starts without it
(unless the app's memory feature saves a note).
</details>

**12. You ask "I think this analysis plan is solid, right?" and the model
agrees. What have you learned about the plan?**

<details><summary>Answer</summary>

Very little. The question told the model which answer you hoped for, and
assistants tend to go along (sycophancy). Ask neutrally ("evaluate this
plan"), ask for the three most serious problems first, and for a decision
that matters do the flip test: present the same plan in a fresh chat as if
you doubted it, and see whether the verdict turns with your tone.
</details>

**13. Why end a prompt for a bigger task with "Before you start, ask me any
questions you need. Don't assume."?**

<details><summary>Answer</summary>

Because a prompt never holds everything that's in your head, and a model
fills every gap with a plausible guess instead of asking. Inviting its
questions shows you the decisions you hadn't realised you were making,
before they are buried in the answer.
</details>

---

## Mini-experiment: does it say the same thing twice?

*Optional, but this is where it gets fun.* You treat the AI like a new
lab instrument and find out how repeatable it is. It takes about fifteen
minutes in any chat assistant you may use for work, and nothing needs
installing; the gene list is the made-up one from the exercise. Do it in
pairs if you can: one of you takes the bad prompt, the other the good one.

**Question.** If you ask the same pathway question several times, how
similar are the answers, and does a better briefing make them more
consistent?

**Hypotheses (write yours first).** Example: "The good prompt gives more
similar pathway lists between runs than the bad prompt, and never adds a
gene."

**Method.** Run the **bad** prompt from *Bad versus good* three times, each
time in a new chat (the runs from the exercise count). Do the same with the
**good** prompt. If you have time, add a third condition: the good prompt
without the "(up)" and "(down)" labels. For every run, write down the names
of the pathways it gave, whether it mentioned a gene that isn't in the
list, and whether Ldlr and Hmgcr came out as going down.

Then measure agreement per condition. Call a pathway *stable* if it turns
up in all three runs, and divide the number of stable pathways by the
number of different pathways you saw in that condition. Three runs that
name exactly the same pathways score 1; three runs with nothing in common
score 0.

**Results table**

| Condition | Runs with an invented gene | Runs with Ldlr and Hmgcr down | Stable pathways / all pathways seen |
|-----------|---------------------------|-------------------------------|-------------------------------------|
| Bad prompt | /3 | /3 | |
| Good prompt | /3 | /3 | |
| Good prompt, no directions | /3 | /3 | |

**Interpretation**

- Matching pathway names by eye underestimates agreement ("Toll-like
  receptor signaling pathway" versus "TLR signaling"). How would you match
  on database identifiers instead?
- If two runs disagree, which one is right? What is your ground truth?
- Three runs is a very small sample. What would you need before you'd
  report a consistency figure in a methods section?
- What level of consistency would you require before an AI step goes into
  an analysis whose output appears in a paper?

---

## Critical questions

No right answers here. Pick one or two that make you itch and talk them
through with a colleague over coffee.

1. A schema-valid, consistent answer can still be biologically wrong. What
   is the cheapest independent check you could add (e.g. overrepresentation
   analysis with `clusterProfiler`/`gseapy`) and how would you compare the
   two?
2. Is LLM pathway annotation better than classical enrichment analysis, or
   a different thing? When would you use each?
3. Your prompt says the cells are "BMDCs stimulated with LPS". How much
   does that context steer the output toward what you expect to see? How
   would you test for that bias (hint: shuffle or mislabel the context)?
4. Who owns a prompt template that produced a published result, and where
   should it be archived?
5. If a reviewer asks "how do you know the model didn't just tell you what
   you wanted to hear?", what evidence would you show?

---

## Common misconceptions

| Misconception | Better model |
|---------------|--------------|
| "Valid JSON = correct answer." | Valid structure, unverified content. |
| "More instructions = better output." | Clear, specific, delimited instructions beat long ones. |
| "Confidence field = probability." | Uncalibrated until measured. |
| "Same prompt = same answer." | Measure consistency; do not assume it. |

## Done when

- [ ] Bad and good prompt run on the demo gene list, and the differences written down in three lines <!-- checklist:m2-0 -->
- [ ] Mini-experiment table filled for at least two conditions <!-- checklist:m2-1 -->
- [ ] Three pathway assignments checked by hand in Reactome or KEGG <!-- checklist:m2-2 -->
- [ ] You can name the three automated enforcement layers and the human check, and what each does *not* guarantee <!-- checklist:m2-3 -->
