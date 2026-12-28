# Module 4 – Self-Check, Experiment & Critical Questions

---

## Learning objectives

After this module you can:

1. **Write** a five-part prompt (Role, Context, Instruction, Inputs,
   Constraints) for a biological analysis request.
2. **Explain** what the model actually receives each turn (the system
   prompt, the whole conversation, your files) and why that makes long
   chats worse and answers vary from run to run.
3. **Choose** a prompting technique (for example few-shot,
   chain-of-thought, self-consistency or prompt chaining) for a given
   problem, and say how you would find out whether it helped.
4. **Give** the model the right context: delimited, grounded in material
   you supply, focused, with the organism and the kind of identifier
   stated.
5. **Measure** how consistent an AI answer is from run to run.

---

## Knowledge check


No pressure, nobody's watching. Try to answer before you peek.

**1. Why wrap your gene list in `<genes>…</genes>` tags?**

<details><summary>Answer</summary>

Delimiting separates data from instructions, so the model does not confuse
the two, and it is a first defence against instructions hidden in inputs
(prompt injection).
</details>

**2. What is the difference between few-shot prompting and
chain-of-thought?**

<details><summary>Answer</summary>

Few-shot gives worked input→output examples to copy format and level of
detail. Chain-of-thought asks for step-by-step reasoning before the answer,
which helps on multi-step logic. They can be combined.
</details>

**3. Which value of `temperature` do you use for extracting pathways, and
why?**

<details><summary>Answer</summary>

Low (0–0.2): you want the most probable, consistent output, not creative
variation. That's for a script that can set it; a chat app chooses for
you, and some of the newest cloud models no longer accept a temperature
at all. There you rely on the prompt and on comparing repeated runs.
</details>

**4. A colleague adds "You are a Nobel-prize-winning immunologist" to every
prompt. Does that make the answers more accurate?**

<details><summary>Answer</summary>

Probably not. A large study on open models (Zheng et al. 2024, 162
personas, 2,410 questions) found personas don't improve factual accuracy. A role sets tone and
vocabulary; correctness comes from context, constraints and checking.
</details>

**5. Why can the *format* of a prompt matter when the meaning stays the same?**

<details><summary>Answer</summary>

The model predicts continuations from everything it sees, including
punctuation, labels and the order of examples. Sclar et al. (2023) found
accuracy differences of up to 76 points from formatting alone in some
models. Modern models are less sensitive, but not immune.
</details>

**6. Why are output tokens slower (and pricier) than input tokens?**

<details><summary>Answer</summary>

The input is processed in parallel in one pass. The output has to be
generated one token at a time, each step depending on the previous one.
</details>

**7. You correct the model in a chat and it says "you're right!". Has the
model learned something for next time?**

<details><summary>Answer</summary>

No. The model's parameters don't change during use. The correction only
exists in this conversation's context; a new chat starts without it
(unless the app's memory feature saves a note).
</details>

**8. Why end a prompt for a bigger task with "Before you start, ask me any
questions you need. Don't assume."?**

<details><summary>Answer</summary>

Because a prompt never holds everything that's in your head, and a model
fills every gap with a plausible guess instead of asking. Inviting its
questions shows you the decisions you hadn't realised you were making,
before they are buried in the answer.
</details>

**9. Three AI tools give the same answer to your question, each with a
different role. How much more should you trust it?**

<details><summary>Answer</summary>

Somewhat more, but agreement is not proof. The models learned from much
the same internet and can share the same mistake, and a role changes the
angle, not the knowledge. Agreement tells you the answer is stable;
whether it is right still needs a source you can check.
</details>

**10. You paste a 40-page PDF and the answer to a simple question about it
is wrong. What do you change first?**

<details><summary>Answer</summary>

Give it less, not more. Information in the middle of a long context is
used less reliably than what stands at the start or the end. Find the
relevant section, or ask the model first to locate and quote it, and then
ask your question about that passage only. The quote also gives you
something to check against the PDF.
</details>

---

## Mini-experiment: does it say the same thing twice?

*Optional, and meant for people who like to measure things.* Here you can
treat the AI like a new lab instrument and find out how repeatable it is.
It takes about fifteen minutes in any chat assistant you may use for work,
and nothing needs installing; the gene list is the made-up one from the
chapter's Try it section. It's more fun in pairs: one of you takes the bad
prompt, the other the good one.

**Question.** If you ask the same pathway question several times, how
similar are the answers, and does a better briefing make them more
consistent?

**Hypotheses (write yours first).** Example: "The good prompt gives more
similar pathway lists between runs than the bad prompt, and never adds a
gene."

**Method.** Run the **bad** prompt from *Bad versus good* three times, each
time in a new chat (if you tried the Try it section, those runs count). Do the same with the
**good** prompt. If you have time, add a third condition: the good prompt
without the "(up)" and "(down)" labels. For every run, write down the names
of the pathways it gave, whether it mentioned a gene that isn't in the
list, and whether Ldlr and Hmgcr came out as going down.

Then measure agreement per condition. Call a pathway *stable* if it turns
up in all three runs, and divide the number of stable pathways by the
number of different pathways you saw in that condition. Three runs that
name exactly the same pathways score 1; three runs with nothing in common
score 0.

**Results table** (an offer, for if you like to keep your numbers)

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

1. Is LLM pathway annotation better than classical enrichment analysis, or
   a different thing? When would you use each?
2. Your prompt says the cells are "BMDCs stimulated with LPS". How much
   does that context steer the output toward what you expect to see? How
   would you test for that bias (hint: shuffle or mislabel the context)?
3. If formatting alone can move a model's accuracy, what should a paper
   report about an AI step before you'd believe its numbers? What would
   you put in your own methods section?
4. The model's written reasoning may not be how it reached the answer. Is
   a step-by-step explanation still worth asking for, and what do you use
   it for?

---

## Common misconceptions

| Misconception | Better model |
|---------------|--------------|
| "More instructions = better output." | Clear, specific, delimited instructions beat long ones. |
| "Same prompt = same answer." | Measure consistency; do not assume it. |
| "A role makes the model smarter." | A role sets tone and vocabulary; context and constraints carry correctness. |
| "It remembers our conversation." | The app resends the whole chat every turn; the model itself remembers nothing. |

## Done when

- [ ] You can explain what the model receives each turn, and why that makes long chats worse and answers vary from run to run <!-- checklist:m2-5 -->
- [ ] You know the five parts of a good prompt, and what the model has to guess when one is missing <!-- checklist:m2-6 -->
- [ ] You know a few techniques (few-shot, chain-of-thought, self-consistency) and how you would find out whether one helped <!-- checklist:m2-7 -->
- [ ] You could tell a colleague why no prompt, however good, replaces checking a pathway assignment against the database <!-- checklist:m2-8 -->
