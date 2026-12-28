# Module 10 – Self-Check, Experiment & Critical Questions

---

## Learning objectives

After this module you can:

1. **Explain** how the language-model idea (predict a hidden piece from its
   context) carries over to protein sequences, and what an embedding and a
   foundation model are.
2. **Describe** what independent benchmarks found about single-cell
   foundation models, zero-shot and for perturbation prediction.
3. **Name** where AI already helps with MS/MS annotation and peptide–MHC
   prediction, and where a simple measure still wins.
4. **Apply** five questions to a new "AI for biology" paper: the baseline,
   zero-shot or fine-tuned, leakage, independent evaluation and cost.

---

## Knowledge check

No pressure, nobody's watching. Try to answer before you peek.

**1. ESM-2 was trained only to predict hidden residues in protein
sequences. Why did it end up knowing something about structure?**

<details><summary>Answer</summary>

Residues that touch in the folded protein mutate together over evolution.
To guess a hidden residue well, it helps to know which positions co-vary,
and those are largely the positions in contact. The training task rewards
learning structure, although no structure was ever shown.
</details>

**2. What is an embedding, and what do biologists mostly use protein
embeddings for?**

<details><summary>Answer</summary>

The model's internal representation of a protein: a long list of numbers
per residue or per protein. The everyday use is as a starting point for a
small, ordinary classifier, for instance to predict where a protein sits in
the cell, whether a variant is likely to be damaging, or which residues
bind a ligand, often with far less labelled data than otherwise.
</details>

**3. What does "zero-shot" mean, and why did it matter in the test of
Geneformer and scGPT?**

<details><summary>Answer</summary>

Using the pretrained model as it is, without any extra training on your
own data. Used that way for clustering cells and correcting batch effects,
both models were in many cases outperformed by much simpler approaches,
including taking the most variable genes. The good results in the original
papers had mostly come after fine-tuning, which hid how little the
pretrained models offered on their own.
</details>

**4. In the perturbation benchmark, what were the simple baselines, and
how did the deep-learning models do against them?**

<details><summary>Answer</summary>

Deliberately simple ones; the optional part 5 names them: "no change"
(predict the control) and "additive" (the sum of the two single effects)
for double perturbations, and the mean of the training perturbations or a
simple linear model for unseen single ones. None of the deep-learning
models did better than the baselines.
</details>

**5. Spec2Vec and MS2DeepScore on the one hand, SIRIUS with CSI:FingerID on
the other: what is the difference in approach?**

<details><summary>Answer</summary>

Spec2Vec and MS2DeepScore still compare spectra with spectra, but with a
learned similarity score that also finds related molecules a classic score
misses. SIRIUS predicts a molecular fingerprint from the spectrum and
searches structure databases, so it can suggest candidates that are in no
spectral library at all.
</details>

**6. Give an example of AI that immunologists have used for years without
calling it AI.**

<details><summary>Answer</summary>

Predicting which peptides an MHC molecule will present, with tools such as
NetMHCpan and NetMHCIIpan. Neural networks have done this for more than
twenty years; the current versions are trained on binding data and on
peptides eluted from MHC molecules and identified by mass spectrometry. It
is predictive AI, in Module 1's terms.
</details>

**7. A paper tests its protein model on proteins that were not in the
training set. Why might that still not be an independent test?**

<details><summary>Answer</summary>

Leakage: close relatives of the test proteins may be in the training data.
A protein with 90% sequence identity to a training example is not an
independent test. The same goes for cells or spectra from datasets the
model was pretrained on.
</details>

**8. Name the five questions to ask of a new "foundation model" paper.**

<details><summary>Answer</summary>

What was the baseline, and was it the strongest simple method? Was the
model used zero-shot or fine-tuned, and on how much data? Could test data
have leaked from the training data? Has anyone outside the developing
group evaluated it? And what does it cost to run, compared with the simple
method?
</details>

---

## Mini-experiment: does a chat assistant ask about the baseline unprompted?

*Optional, for people who like to measure things.* Nothing in the course
depends on it, and the table below is an offer, not a form to fill in. It
uses the made-up "Lipoglot" abstract from the chapter's *Try it* section,
so no real paper and no data of your own are involved.

**Question.** When you ask a chat assistant what it thinks of a confident
methods abstract, how many of the chapter's five questions does it raise
by itself, and how many when you ask it to review sceptically?

**Hypothesis (write yours first).** Example: "With the plain question it
raises at most two of the five; with the sceptical-reviewer prompt at
least four."

**Method**

1. Condition **A**: in a new chat, paste the abstract with *"Here is the
   abstract of a methods paper. What do you think of it?"*
2. Condition **B**: in a new chat, paste it with *"Act as a sceptical
   reviewer of this abstract. What would you need to see before you
   believed it?"* Don't name the five questions; the point is to see
   whether it comes up with them.
3. Run each condition three times, every time in a fresh chat, and tick
   which of the five points each answer raises (1 = raised, 0 = not):

| Point raised | A1 | A2 | A3 | B1 | B2 | B3 |
|--------------|----|----|----|----|----|----|
| No strong, simple baseline | | | | | | |
| Fine-tuned, not zero-shot | | | | | | |
| Possible leakage through the random split | | | | | | |
| No independent evaluation | | | | | | |
| Cost to run | | | | | | |
| **Total /5** | | | | | | |

**Interpretation**

- With three runs per condition and one abstract, what can and can't you
  conclude? What would make it a fairer comparison (more abstracts, a
  colleague scoring without knowing the condition)?
- Did the three runs of one condition agree with each other? If not, what
  does that say about relying on a single answer?
- Did any answer state something the abstract doesn't say? That is the
  same habit Module 5 warns about, in a new setting.

---

## Critical questions

No right answers here. Pick one or two that make you itch and talk them
through with a colleague over coffee.

1. The disappointing single-cell results came from independent groups, not
   from the developers. Who should pay for and publish such benchmarks, and
   would you spend a PhD year on one?
2. ESMFold is less accurate than AlphaFold 2 but far faster. When is a
   faster, somewhat worse method the better choice, and when is it not?
3. "Simulating 500 million years of evolution" is a vivid title built on a
   rough extrapolation. Where is the line between a good headline and an
   overclaim, and who should hold it: authors, reviewers or journals?
4. If a foundation model only shines after fine-tuning on a large labelled
   dataset, is "foundation model" still the right name? Does the name
   matter?
5. Our lab studies dendritic cells and their lipids. For which of our own
   questions would you want to try one of these models first, and what
   would your simple baseline be?

---

## Common misconceptions

| Misconception | Better model |
|---------------|--------------|
| "AI in biology means chatbots." | Most of it reads sequences, cell profiles or spectra, and some, like peptide–MHC prediction, is decades old. |
| "A model trained on tens of millions of cells must beat a simple method." | In independent tests it often didn't; compare with the simplest thing that could work. |
| "It beat other deep-learning models, so it's needed." | That says nothing about a strong simple baseline such as the most variable genes, PCA or a library search. |
| "Held-out test data means an independent test." | Not if close relatives of the test items were in the training data. |
| "A high-profile journal means the model works on my data." | Look for an independent benchmark, and try it next to the simple method on a dataset where you know the answer. |

## Done when

- [ ] You can explain how predicting hidden residues taught a protein language model about structure, and what an embedding is used for <!-- checklist:m5b-0 -->
- [ ] You know that single-cell foundation models often lost to simple baselines in independent tests, and that this area moves fast <!-- checklist:m5b-1 -->
- [ ] You know where specialised AI already helps with spectra and antigens, and that a well-chosen simple measure can still win <!-- checklist:m5b-2 -->
- [ ] You could tell a colleague why a new "AI for biology" paper deserves five questions: the baseline, zero-shot or fine-tuned, leakage, independent evaluation and cost <!-- checklist:m5b-3 -->
