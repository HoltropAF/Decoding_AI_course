---
marp: true
theme: default
paginate: true
size: 16:9
header: 'Decoding AI · Module 10'
footer: 'AI built for biology'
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

# Module 10
## AI built for biology

Models that read sequences, cells and spectra, and how to read the papers about them

<!--
The AI in our methods sections is rarely a chatbot. Recap from Module 1:
a language model learns by predicting a hidden piece from its context.
That one idea is all the audience needs.
-->

---

## Learning objectives

1. Explain how the language-model idea carries over to proteins
2. Describe what independent benchmarks found for single-cell models
3. Name where AI helps with spectra and antigens, and where simple wins
4. Apply five questions to a new "AI for biology" paper

---

## Proteins as a language

- Twenty letters, written by evolution; sequences that survive are "grammatical"
- **ESM-2**: hide residues, predict them from the rest (as BERT does with words)
- Nobody showed it a structure, yet it learned which residues touch
- **ESMFold**: structure from a single sequence, fast enough for 600+ million metagenomic proteins
- **ESM3** helped design esmGFP: 58% identical to the closest known fluorescent protein

<!--
Why did it learn structure? Residues in contact mutate together, so
knowing the contacts helps to guess a hidden residue. Ask the room before
you give the answer.
-->

---

## What biologists actually use: embeddings

- An **embedding**: a long list of numbers per residue or per protein
- Feed it into a small, ordinary classifier
- Where a protein sits in the cell · is a variant damaging · which residues bind a ligand
- Often with far less labelled data

> A **foundation model**: one large model trained on everything, then adapted for many smaller tasks.

---

## Cells as sentences

- A cell as a "sentence" of genes: **Geneformer**, **scGPT**
- Pretrained on tens of millions of cells
- The promise: annotate cell types, remove batch effects, predict a knock-out
- For us: how would our dendritic cells respond to a perturbation we haven't done?

<!--
Present the promise fairly before the next slide. The original papers did
show improvements after fine-tuning.
-->

---

## What independent tests found

| Test | Result |
|------|--------|
| Zero-shot clustering and batch correction (Kedzierska et al. 2025) | Often outperformed by simpler approaches, including the most variable genes |
| Predicting perturbation effects (Ahlmann-Eltze et al. 2025) | No deep-learning model beat deliberately simple baselines |

- Not the end of the idea: fine-tuned models help on some tasks
- Fast-moving: checked December 2026, look for a newer benchmark

> Compare with the simplest thing that could possibly work.

<!--
The good results in the original papers had mostly come after fine-tuning.
"One PCA still rules them all" was the subtitle of another benchmark.
-->

---

## Closer to home: spectra and antigens

- **Spec2Vec**, **MS2DeepScore**: learned similarity between MS/MS spectra
- **SIRIUS** with CSI:FingerID: fingerprint from the spectrum, then a structure search
- Spectral entropy, no machine learning, beat the standard dot product
- **NetMHCpan**: peptide–MHC prediction, neural networks for 20+ years
- AlphaFold 3 predicts antibody–antigen complexes, less accurately than single proteins

<!--
Two messages: specialised AI is established in our own fields, and better
maths sometimes beats a bigger model.
-->

---

## Five questions for the next paper

1. **Baseline:** the strongest simple method, or a convenient weak one?
2. **Zero-shot or fine-tuned**, and on how much data?
3. **Leakage:** are close relatives of the test data in the training data?
4. **Independent evaluation:** has anyone outside the group tested it?
5. **Cost:** a cluster of graphics cards, or PCA on a laptop?

<!--
The In practice box: run the new model next to the simplest reasonable
method on one dataset where you know the answer.
-->

---

## Optional: four papers up close

| Paper | One line |
|-------|----------|
| ESM-2 / ESMFold | TM-score 0.83 vs 0.88 on CAMEO, 0.68 vs 0.85 on CASP14; much faster |
| ESM3 / esmGFP | Two rounds of lab testing; "500 million years" is an extrapolation |
| Kedzierska et al. | The most variable genes beat both models; overlap with pretraining data |
| Ahlmann-Eltze et al. | Additive and linear baselines won; perturbation pretraining helped |

<!--
Part 5 of the chapter, for a journal-club style session. Skip this slide
if the group only read parts 1 to 4.
-->

---

## Try it, if you like

1. Read the made-up "Lipoglot" abstract; note your first impression
2. Put it to the five questions: what does it say, what does it leave out?
3. Predict: will a chat assistant be more or less critical than you?
4. Ask it plainly, then as a sceptical reviewer; compare with your notes
5. Which one experiment would you ask the authors for?

Optional. No installation. Ten to twenty minutes, or on paper.

<!--
Nobody has to have tried this. Ask what people noticed, whether they tried
it or only read it: which of the five questions do we skip most easily?
-->

---

## Critical questions

- Who should pay for and publish independent benchmarks?
- When is a faster, somewhat worse method the better choice?
- Where does a vivid headline become an overclaim?
- For which of our own questions would you try one of these models, and against which baseline?

---

<!-- _class: lead -->

# Done when

You can explain how a protein language model learned structure · you know single-cell models often lost to simple baselines · you know where AI helps with spectra and antigens · you can put five questions to a new paper

**Next:** Module 11 – Hackathon (optional)
