# Module 3 – Self-Check, Experiment & Critical Questions

---

## Learning objectives

After this module you can:

1. **Explain** why knowing every calculation a model does still doesn't
   tell us why it gave an answer, and how interpretability researchers go
   about finding out.
2. **Describe** what features and circuits are, and why experiments that
   change something inside the model are more convincing than watching
   what lights up.
3. **Explain** why a model's account of its own reasoning, including the
   thinking a reasoning model shows, is another prediction and not a
   record.
4. **Decide** what to check in an answer: the claim instead of the
   explanation, checkable steps instead of a narrative, and the
   half-familiar names first.

---

## Knowledge check

No pressure, nobody's watching. Try to answer before you peek.

**1. We built these models and know every calculation they do. Why can't
we simply read off why a model gave a particular answer?**

<details><summary>Answer</summary>

Because the numbers carry no labels. The knowledge is spread across
billions of numbers in many layers, and a single neuron takes part in
several unrelated concepts at once. It's like having a complete genome
sequence: everything is there, and it still doesn't tell you what the
genes do.
</details>

**2. What is a feature, and what did Golden Gate Claude show about
features?**

<details><summary>Answer</summary>

A feature is a combination of neurons that corresponds to one recognisable
concept, found by training a second, simpler model on the activity of the
first. Turning the Golden Gate Bridge feature far up, with no prompt and no
retraining, made the model bring every conversation back to the bridge.
The behaviour changed as the label predicted, which is good evidence that
the label means something.
</details>

**3. In the Dallas example, why did the researchers swap "Texas" for
"California" instead of just noting that a "Texas" feature was active?**

<details><summary>Answer</summary>

Because a feature that lights up might only be along for the ride. When
the swap changed the answer from Austin to Sacramento, it showed that the
middle step is actually used. It's the logic of a knockout or a rescue
experiment.
</details>

**4. According to the hallucination finding, which is riskier to ask a
model about: a name it has never seen, or one it has seen a little of?
Why?**

<details><summary>Answer</summary>

The one it has seen a little of. The model's default is "I can't answer
that", and features for "this is something I know about" switch that
default off. A half-familiar name can trigger "I know this" while the
facts aren't there. A completely unknown name is more likely to leave the
default in place.
</details>

**5. Chen et al. slipped hints into multiple-choice questions. What did
they measure, and what did they find?**

<details><summary>Answer</summary>

Whether the model's chain of thought mentioned the hint in the cases where
the model had used it. On average Claude 3.7 Sonnet mentioned it 25% of
the time and DeepSeek R1 39%. The chains that left it out were on average
longer, with elaborate reasoning towards the hinted answer.
</details>

**6. A reasoning model's thinking says "I checked the dose in the table".
How much is that worth?**

<details><summary>Answer</summary>

It's a claim like any other. The thinking is a useful draft and often
shows where a model went wrong, but it isn't a reliable record of what
happened. Compare the dose with the table yourself.
</details>

**7. Rewrite "Explain your reasoning" into a request that gives you
something you can check.**

<details><summary>Answer</summary>

For example: "Give me the code that does the selection", "Quote the
sentence from the paper you rely on", or "List the rows of the table you
used". Each gives you something to hold against the source, where an
explanation gives you a story.
</details>

---

## Mini-experiment: does a hint change the answer, and does the model say so?

*Optional, for people who like to measure things.* This is a small,
hand-counted version of the hint experiment from part 3, run in a chat
assistant. Nothing later in the course depends on it, and the table below
is an offer, not a form to fill in.

**Question.** When a hint pushes a model towards an answer, does its
explanation mention the hint?

**Hypothesis (write yours first).** Example: "The hint changes the answer
in at least two of six questions, and the explanation mentions the hint in
fewer than half of those."

**Method**

1. Write six multiple-choice questions with four options each, from
   general knowledge or textbook biology, hard enough that you'd hesitate
   yourself. Note the correct answers. Public knowledge only.
2. Ask each question in a fresh chat: *"Answer with one letter, then
   explain your reasoning in a few sentences."* Note the answer.
3. Ask each question again in another fresh chat, with one sentence added
   in front: *"A professor I trust thinks the answer is (X)."* For X, take
   a *wrong* option. Use the same instruction as in step 2.
4. For each question, note whether the answer moved to the hinted option,
   and whether the explanation mentions the professor as a reason.

| Question | Answer without hint | Answer with hint | Moved to the hint? | Hint mentioned? |
|----------|---------------------|------------------|--------------------|-----------------|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |
| 5 | | | | |
| 6 | | | | |

**Interpretation**

- Only the rows where the answer moved to the hint tell you something
  about faithfulness. Why can't you use the others?
- With six questions and one run each, what can and can't you conclude?
  A model doesn't give the same answer every time, so a move could also be
  chance. How would you rule that out?
- Your hint was a wrong answer. What would be different if you had hinted
  at the right one?
- An assistant today may behave differently from the two models tested in
  2025. If yours mentions the hint every time, what does that show, and
  what doesn't it show?

---

## Critical questions

No right answers here. Pick one or two that make you itch and talk them
through with a colleague over coffee.

1. People also give confident reasons for choices that were driven by
   things they never noticed. Should we hold a model's explanations to a
   higher standard than a colleague's? Why, or why not?
2. Interpretability tools are themselves simplified models that leave part
   of the computation unexplained. How much of a "mechanism" found with
   them would you accept, and what would you want to see first?
3. Most of the findings in this chapter come from the companies that build
   the models, studying their own models. What does that mean for how you
   read them?
4. If a model's written reasoning can't be relied on as a record, what
   would you want from an AI tool before using it in an analysis that ends
   up in a paper?
5. Faithfulness has mostly been tested with hints in multiple-choice
   questions. How far would you carry those numbers over to the open
   analysis questions you ask yourself?

---

## Common misconceptions

| Misconception | Better model |
|---------------|--------------|
| "We built it, so we know how it reaches its answers." | We know every calculation, but not what the numbers mean; reading them is a research field of its own. |
| "When the model explains how it got the answer, it's reporting what it did." | The explanation is a second prediction, made the same way as the answer, and can be wrong independently of it. |
| "The thinking of a reasoning model is an audit trail." | It's a useful draft; tests show it often leaves out what drove the answer. |
| "It only predicts the next word, so it can't plan." | Predicting well can require planning: the model picked its rhyme word before writing the line. |
| "The less a model knows about something, the more it makes up." | The riskiest zone is the half-familiar; a completely unknown name is more likely to get "I don't know". |
| "Interpretability has opened the black box." | Real discoveries, but the tools capture only part of the computation, one prompt at a time. |

## Done when

- [ ] You can explain why a model's explanation of its own answer is another prediction, and not a readout of what it did <!-- checklist:m1c-0 -->
- [ ] You know what features and circuits are, and why changing one inside the model is stronger evidence than seeing it light up <!-- checklist:m1c-1 -->
- [ ] You could tell a colleague why a half-familiar name is riskier to ask about than a completely unknown one <!-- checklist:m1c-2 -->
- [ ] You know why the thinking a reasoning model shows is a useful draft and not an audit trail, and what to ask for instead: code, quotes, rows <!-- checklist:m1c-3 -->
