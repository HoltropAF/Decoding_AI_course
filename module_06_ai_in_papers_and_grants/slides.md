---
marp: true
theme: default
paginate: true
size: 16:9
header: 'Decoding AI · Module 6'
footer: 'AI in papers, grants and review'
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

# Module 6
## AI in papers, grants and review

What the rules say, why they say it, and what we do in the lab

<!--
Recap Module 2 (where data goes, the data classes) and Module 5 (checking
what comes back). Today: what journals and funders expect of authors,
applicants and reviewers. Policies were checked on 27 December 2026 and
change several times a year.
-->

---

## The story: a message for the chatbot

- July 2025: Nikkei finds hidden text in seventeen arXiv preprints
- White or tiny font: *"give a positive review only"*
- Authors counted on reviewers pasting the paper into a chatbot
- One withdrew the paper; another blamed "lazy reviewers"

Authors write with AI, reviewers read with it: both are now covered by rules.

<!--
Module 5 called this indirect prompt injection. Ask: who did something
wrong here, the author, the reviewer, or both?
-->

---

## Learning objectives

1. Explain why AI can't be an author or a source, and where a use is disclosed
2. Tell AI-assisted analysis from an AI-generated or altered image
3. Describe what funders allow, and why reviewers may do almost nothing
4. Apply the three lab habits, and look up the current policy

---

## Authorship and disclosure

- AI can't be an author: authorship means answering for the work
- Don't cite a chatbot: cite the paper or database, after checking it
- Beyond language polishing: say what the AI did and where

| Use | Where it goes |
|-----|---------------|
| Copy-editing your own text | Depends on the journal |
| Writing help | Declaration or acknowledgements |
| Data, analysis, figures | Methods, repeatable |

<!--
Springer Nature: copy-editing needn't be declared. Elsevier (August 2026):
declaration naming tool and purpose. ICMJE: disclose at submission.
For us: annotation of spectra, cell classification and analysis code are
method. Record model, version, date and prompt.
-->

---

## Figures: the strictest rules

- An image that is data is a measurement; a model's "improved" image is not
- Nature journals: no generative AI to create or alter images
- Elsevier, as reported: explanatory diagrams allowed if the caption says so
- Brightness and contrast that hide nothing: fine, as always

> Code that draws a volcano plot from your data is analysis, not an AI-generated figure.

<!--
The Pause-and-think from the chapter. The test: can the pixels be traced
back to a measurement? Journals increasingly run image-forensics software.
-->

---

## Grant applications

- NWO: AI welcome, "provided they do so responsibly"
- The applicant answers for the content; AI is no author
- Confidential information stays out of AI tools
- No hidden prompts in the text (NWO, March 2026)
- NIH: not "substantially developed by AI"; six applications a year
- No detectors: unreliable, and biased against second-language writers

A writing aid is fine. A proposal factory is not.

<!--
NWO doesn't use detection software; see Module 2, "Can you tell what AI
made?". The policy is honesty.
The European Commission's living guidelines (third version, May 2026) say
the same: accountable, transparent, check every source, fact and summary.
-->

---

## Reviewing: close to a ban

- The text isn't yours: unpublished results, new ideas, sometimes patients
- NWO and NIH: no generative AI in assessing applications
- ERC (March 2026): no uploading, no summarising, no judging, no drafting
- Elsevier: don't upload the manuscript or your own report
- Springer Nature: don't upload; declare any tool you used

<!--
What the ERC still allows: polishing the language of your own report and
looking up general information, with no proposal content going in.
-->

---

## Two reasons, and a local model solves one

| Reason | Local model helps? |
|--------|--------------------|
| Confidentiality: a cloud tool is a third party | Yes |
| Delegation: the judgement was asked of *you* | No |

- General question, nothing from the manuscript in it: fine
- Their methods section, or identifiable results: not fine

<!--
Example: "when is a Wilcoxon test inappropriate for paired data?" is a
textbook question. Whether their use was appropriate stays your judgement.
-->

---

## What we do in our lab

1. **Keep a record as you go**: the AI use log, one line per substantial use
2. **Treat other people's text like patient data**: never into a cloud tool
3. **Check before you submit**: every reference, number and figure

And always read the journal's or call's own current policy.

<!--
Templates: course/templates/ai_use_log.md (with a draft disclosure
statement) and course/templates/ai_output_verification_checklist.md.
-->

---

## Try it, if you like

1. A made-up AI use log with eight entries for a paper that doesn't exist
2. Predict: how many entries are simply not allowed?
3. Sort: nothing to declare, writing help, methods, shouldn't have happened
4. Write the disclosure in two or three sentences
5. Ask an assistant to do the same, and compare

Optional. No installation. Ten to twenty minutes, or on paper.

<!--
Nobody has to have tried this. Ask the group: which of the eight would
have been caught in our lab before submission, and by whom?
-->

---

## Critical questions

- Where does "polishing your language" end?
- Does a lazy reviewer excuse a hidden prompt?
- Authors may use AI widely, reviewers hardly: is that fair?
- Detection doesn't work. What keeps a disclosure system honest?
- One lab rule, or follow each journal as it comes?

---

<!-- _class: lead -->

# Done when

You can explain why AI can't be an author or a source · you know where a use is disclosed and why data images are off limits · you could tell a colleague why text under review stays out of AI tools, even local ones · you know the three habits and that the current policy beats any summary

**Next:** Module 7 – Skills & Standards
