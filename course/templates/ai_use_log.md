# AI Use Log

Copy this file into `ProjectDocumentation/ai_use_log.md` of any project in
which AI tools contribute to code, analysis, figures or text. One row per
meaningful use; trivial autocomplete does not need a row.

Why: it makes AI-assisted work reproducible and reviewable, lets you write
an accurate methods/disclosure statement later, and documents that data
classification rules were followed.

## Project

- Project: <name>
- Data classification: <public | internal | confidential | restricted>
- Approved AI tools/accounts for this project: <e.g. a local model only; the institution's Claude Team account>

## Log

| Date | Task | Tool & exact model version | Where it ran | Data sent (class) | Prompt / skill / agent (git ref) | Verification done | Outcome used in |
|------|------|----------------------------|--------------|-------------------|----------------------------------|-------------------|-----------------|
| 2026-01-15 | Draft TIC-normalisation function | Claude Code, <model id> | Cloud (Team, training off) | Column names + synthetic rows (public) | `CLAUDE.md` v1.0.0 | Unit tests pass; compared to manual calc on 3 samples | `Processing/lipids_norm/normalise.py` |
| 2026-01-20 | Pathway annotation of DEG list | Ollama `llama3.1:8b` (digest `<sha>`) | Local (on my laptop) | Gene symbols + log2FC (confidential) | `structured_bio_prompt.json` v1.0.1 | 10/10 spot-checked in Reactome; 2 corrected | Supplementary Table S4 (annotation column) |
| | | | | | | | |

Column notes:

- **Exact model version**: the model ID as the tool reports it, or for a
  local model the tag *and digest* (in Ollama: `ollama list`).
- **Where it ran**: cloud or local, and under which account or contract.
  The name of the program doesn't settle it: Ollama, for example, now also
  offers models that run in its cloud.
- **Data sent**: describe what left your machine, not the whole dataset.
- **Verification done**: tests, recomputation, database checks, manual
  review. "Looked fine" is not verification.

## Disclosure statement (draft for the manuscript)

Note: AI-generated text may carry an invisible watermark that survives
copy-paste and light editing; which tools mark their text, and since when,
is in Module 2, part 2. A watermark is not a disclosure: state your AI use
yourself, whichever tool you used.

Adapt to the journal's policy (see the References page, policy section):

> Large language model tools were used to assist with code development
> (<tool, model version>) and with the initial functional annotation of
> differentially expressed genes (<tool, model version, run locally>). All
> AI-generated code was reviewed and tested by the authors, and all
> annotations were verified against Reactome (release <n>). Prompts and
> templates are available in the code repository (<DOI/URL>). The authors
> take full responsibility for the content of this publication.
