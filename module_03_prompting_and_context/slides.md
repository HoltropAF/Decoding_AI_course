---
marp: true
theme: default
paginate: true
size: 16:9
header: 'Decoding AI · Module 3'
footer: 'Prompting & Context'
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
## Prompting & Context

Prompt engineering: how the way you ask changes what you get

<!--
Recap Modules 1 and 2 in two minutes: next-token prediction, context window, data
classes. Then: today is about how the way you ask changes what you get.
-->

---

## Learning objectives

1. Write a five-part prompt for a biological request
2. Explain what the model receives each turn, and why long chats get worse
3. Choose a prompting technique and say how you'd test whether it helped
4. Give the right context: delimited, grounded, focused
5. Measure run-to-run consistency

---

## Why the way you ask matters

- The prompt is the model's **only** information about your task
- Same meaning, different **formatting**: up to 76 points difference in
  accuracy on some models (Sclar et al. 2023)
- Changing only the **order** of examples: near-best to near-random
  (Lu et al. 2022)
- So: **the prompt is part of the method.** Record it, test variants,
  report it

<!--
Open with the two-colleagues story from the chapter: same model, same gene
list, a chatty paragraph versus a validated table. Modern chat models are
less sensitive than the ones in these studies, but not immune.
-->

---

## What happens to your prompt

- The app sends the **system prompt + the whole conversation + your files**, every turn
- The model itself has **no memory**: long chats get slower, and worse
- **Temperature** decides how adventurous each next token is, so answers vary
- New topic? **New chat**, with a three-line summary

![The whole conversation is sent again every turn h:220](../figures/context_resend.svg)

<!--
From the chapter's part 1. "Memory" features are the app saving notes and
pasting them into new chats; the model's parameters don't change. Some of
the newest cloud models no longer accept a temperature of your choosing.
-->

---

## Prompt engineering is a workflow

1. **Specify** what a good output looks like
2. **Write** a first version with a known structure
3. **Test** on a small set of inputs with known answers
4. **Change one thing at a time**, and log the effect
5. **Version** what works, next to the code

<!--
Since GPT-3 (Brown et al. 2020) the prompt is how you "program" a model.
The Prompt Report (Schulhoff et al. 2024) lists 58 techniques; about eight
do most of the work. Compare with optimising a PCR: same discipline, faster
iterations, so the temptation to skip testing is bigger.
-->

---

## The five-part prompt

| Part | Question | Example |
|------|----------|---------|
| **Role** | Who answers? | Computational immunologist, BMDC RNA-seq |
| **Context** | What background? | LPS 6 h vs ctrl, DESeq2, padj < 0.05 |
| **Instruction** | What to do? | Group genes into DC maturation pathways |
| **Inputs** | On what data? | Gene list inside `<genes>` tags |
| **Constraints** | Which rules, which format? | Only input genes; JSON schema; "low" if unsure |

<!--
Writing out all five forces you to decide what you want. Most bad prompts
are missing Context and Constraints.
-->

---

## Bad vs good

**Bad:** `What pathways are these genes in? Ccr7 Il12b Cd40 Cd86 Fscn1 Socs3 Ldlr Hmgcr`

**Good:**
```text
ROLE: computational immunologist (DC biology)
CONTEXT: murine BMDCs, LPS 6 h vs control, DESeq2 padj<0.05,
         direction given per gene
INSTRUCTION: assign each gene to DC maturation / migration / lipid pathways
INPUTS: <genes>Ccr7 (up), Il12b (up), Cd40 (up), Cd86 (up), Fscn1 (up),
        Socs3 (up), Ldlr (down), Hmgcr (down)</genes>
CONSTRAINTS: only genes from <genes>; Reactome/KEGG names; "confidence":"low"
             if unsure; return JSON in the given shape, no prose
```

<!--
The gene list is synthetic. In our made-up data Ldlr and Hmgcr go DOWN and
the rest go UP. The bad prompt gives no direction at all, so the model has
to guess, and it usually guesses "induced". The good prompt states the
direction per gene. A blanket "all up" would have been a false statement
in the context, which is worse than none. The full good prompt, with the
output shape, is in the chapter.
-->

---

## Context: ground and delimit

- **Delimit** data with tags → data cannot be confused with instructions
- **Ground** with reference material ("use only these Reactome memberships")
- **State organism and identifier type** (`Ccr7` mouse vs `CCR7` human)
- **Less but better**: 10 relevant lines beat a 50-page dump

<!--
Grounding is the core idea of RAG (Lewis et al. 2020), built out fully in
Track B.
-->

---

## The prompt engineer's toolkit

| Technique | What it does | Reach for it when |
|-----------|-------------|-------------------|
| **Zero-shot** | Just ask, clearly | Always first: it's your baseline |
| **Few-shot** | 1–3 worked examples | Format keeps drifting |
| **Chain-of-thought** | Reason before answering | Multi-step logic goes wrong |
| **Self-consistency** | Ask several times, take the majority | You need to know how sure to be |
| **Debate** | Several AIs or roles compare answers | A judgment call needs a second opinion |
| **Prompt chaining** | Small steps, check in between | The task is too big |
| **Self-verification** | Draft, check, revise | It states things that aren't true |
| **ReAct** | Alternate reasoning with tool calls | It has to look things up (Module 7) |

<!--
Evidence: few-shot (Brown 2020), chain-of-thought (Wei 2022; Kojima 2022:
"let's think step by step", 17.7% to 78.7% on one benchmark), self-
consistency (Wang 2022), debate (Du 2023), least-to-most (Zhou 2022),
chain-of-verification (Dhuliawala 2023), ReAct (Yao 2022). Reasoning models
now do chain-of-thought internally. Personas ("you are an expert") don't
improve accuracy (Zheng 2024, on open models): they set tone, not
correctness.
-->

---

## Try it: two prompts, one gene list

If you feel like it: about 20 minutes, in any chat assistant you may use for work. Nothing to install.

1. Ask the **bad** prompt, then the **good** prompt, each in a new chat
2. Compare: invented genes? Ldlr and Hmgcr down? Uncertainty marked?
3. Ask the good prompt twice more: do the answers agree?
4. Check three pathway assignments in Reactome or KEGG
5. Change **one** thing and write one line about what happened

<!--
The gene list is synthetic, so any tool is fine. No assistant: do the paper
version (mark the bad prompt against the five parts). The JSON template is
reading material: the five-part prompt as a file. Nobody has to have done
this; in the session, ask what people noticed, not who did what.
-->

---

## Mini-experiment: does it say the same thing twice?

- 3 runs × 2–3 conditions: bad prompt · good prompt · good prompt without directions
- Count invented genes, correct directions, and **stable pathways** (in all three runs)
- Ask: if runs disagree, which one is right?

Instructions in `self_check.md`.

<!--
Expect the good prompt to be more stable and to stop inventing genes.
Discuss why matching pathway names by eye underestimates agreement, and
why three runs is a small sample.
-->

---

## Critical questions

- LLM annotation vs classical enrichment analysis: same thing?
- Does the context ("LPS-stimulated DCs") steer the model toward what you expect?
- If formatting alone moves accuracy, what should a paper report about an AI step?
- The written reasoning may not be how it got there. What is it still good for?

<!--
The context-bias question is a good group experiment: run the same gene list
with the context changed to "hepatocytes, fasting" and compare.
-->

---

<!-- _class: lead -->

# Done when

You can explain what the model receives each turn · the five parts of a prompt · which technique to try and how to tell whether it helped · why no prompt replaces a check against the database

**Next:** Module 4 – Making it reliable

<!--
Re-rate confidence in the dashboard.
-->
