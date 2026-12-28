# Track B – Local Privacy-Preserving Immunology RAG

**One-liner:** a fully offline question-answering system over a collection of
PDF papers on lymph node microenvironments and DC dynamics, with precise,
verifiable citations — and **zero bytes leaving the machine**.

**Modules used:** 1 (cloud versus local, privacy), 2 (grounding, prompt
injection), 3 (standards). No tools or agents: this pipeline must not
have any.
**Team size:** 2–4 · **Difficulty:** ★★☆☆ (MVP) to ★★★★ (stretch)

**Before the day:** this track runs models on your own laptop, and the
course itself never asked anyone to install one. So this is the track
with the most to prepare, and it has to be done the week before, not on
the first morning. At least one team member writes Python comfortably.
Python 3.11 or newer and git are installed. A local-model runner is
installed (this description uses Ollama; LM Studio or `llama.cpp` work
too), with one chat model and one embedding model downloaded *and tried
out*: ask the chat model a question, embed a sentence. The downloads are
several gigabytes, and the laptop needs enough memory for the model you
pick (16 GB of RAM is a sensible minimum for a small one). The Extra
reading page [Local models, one step further](../../course/local_models_further.md)
is the place to start if this is new to you. If nobody in the team wants
to do this, choose another track; [Track E](../track_e_lab_ai_playbook/README.md)
needs no installation at all and counts just the same.

---

## 1. Background

Literature on DC migration (CCR7/CCL19/CCL21, lymphatic entry, conduit
networks, T-cell zone positioning) and lipid signalling in immunity is vast.
A local retrieval-augmented generation (RAG) system lets the lab query its
own curated PDF collection — including **internal reports and unpublished
drafts** that must never go to a cloud model — and get answers with page
level citations.

RAG = **retrieve** relevant passages from your documents, then **generate**
an answer that may use only those passages.

> **So what is a vector database?** It's a database built to store
> embeddings (see Module 1, part 2) and to find, very quickly, the ones closest
> to a question. You turn every chunk of your PDFs into an embedding once
> and store them; when a question comes in, you turn it into an embedding
> too and ask the database for the nearest few chunks. ChromaDB and FAISS
> are two popular options that run entirely on your own computer, which is
> exactly what this track needs.

## 2. Hard requirement: fully local

- LLM, embedding model, vector store and UI all run on the team's machine.
- Ollama bound to `127.0.0.1`; no cloud API keys present in the
  environment.
- Local models only. "It runs in Ollama" is no longer proof of that:
  Ollama also offers models that run in its cloud. Check each model you
  use, and let the offline demo settle it.
- **Prove it:** demo with networking disabled (or show a network monitor
  with no outbound traffic during queries).
- No telemetry: disable Streamlit usage stats
  (`[browser] gatherUsageStats = false` in `.streamlit/config.toml`).
  ChromaDB's documentation says that from version 1.5.4 it collects no
  product telemetry (checked December 2026); on an older version, set
  `anonymized_telemetry=False`. Record the version you used either way,
  and let the offline demo be the proof.

## 3. Inputs

- 20–100 PDFs (open-access papers for the demo; e.g. from PubMed Central).
  Keep a `data/README.md` with the list of DOIs.
- Optional: an "internal" folder to demonstrate that confidential documents
  can be included safely (use a fake internal report for the demo).

## 4. Required features (MVP)

1. **Ingestion:** extract text per page (`pymupdf`/`pypdf`), keep metadata
   (file, title, DOI if found, page number).
2. **Chunking:** with overlap, never split across documents, page ranges
   stored per chunk, and a chunk size that fits your embedding model.
   That last point is easy to get wrong. `mxbai-embed-large` reads at
   most 512 tokens, so keep chunks to roughly 300–450 tokens for it.
   `nomic-embed-text` was built for up to 8,192 tokens, but the window it
   actually gets in Ollama may be smaller (check with
   `ollama show nomic-embed-text`), so stay at 500–1,000 tokens at most
   and verify. A chunk that is too long is cut off without an error, and
   the second half is never indexed.
3. **Embedding:** local model via Ollama (`nomic-embed-text`,
   `mxbai-embed-large`) or `sentence-transformers`. Ask for an error
   instead of silent cutting where the library lets you (Ollama's embed
   call has a `truncate` option; set it to false).
4. **Vector store:** ChromaDB (persistent, local) **or** FAISS with a
   metadata sidecar.
5. **Retrieval:** top-k similarity search (k≈5–8) with a minimum score
   threshold.
6. **Grounded generation:** prompt instructs the model to answer **only**
   from the provided passages, cite each claim as `[n]` mapped to
   file + page, and say "not found in the provided documents" when
   appropriate. Retrieved text is delimited and labelled untrusted.
7. **Streamlit UI:** question box, answer with clickable citations, an
   expandable panel showing the retrieved passages, and a model/settings
   sidebar.

## 5. Suggested architecture

```
 PDFs ──► extract (page-level) ──► chunk ──► embed (Ollama) ──► ChromaDB / FAISS
                                                                      │
 question ──► embed ──► top-k retrieve ──► (optional rerank) ─────────┘
                              │
                              ▼
        prompt: system rules + <passages>[1..k]</passages> + question
                              │
                              ▼
             local LLM via Ollama (record the tag)   ──►  answer + [n] citations
                              │
                              ▼
                     Streamlit UI (answer · sources · passages)
```

**Watch the context window.** Ollama's default context is small (4,096
tokens on machines with less than 24 GB of graphics memory, which is most
laptops; more on bigger cards) and longer prompts are truncated silently.
Eight passages of ~450 tokens plus instructions and the question are
already close to that limit, and longer passages won't fit: set `num_ctx`
(e.g. 16384) in every request and check with `ollama ps`, or retrieve
fewer, shorter passages. Why, and what it costs in memory:
[Local models, one step further](../../course/local_models_further.md).

## 6. Stack

Python 3.11 or newer, Ollama (or another local runner), `pymupdf` or `pypdf`, ChromaDB or `faiss-cpu`,
Streamlit, optionally LangChain/LlamaIndex (allowed, but a hand-rolled
pipeline is often clearer and easier to debug).

## 7. Milestones

| By | Milestone |
|----|-----------|
| Day 1, 12:30 | PDFs ingested and chunked with page metadata; embeddings stored |
| Day 1, 17:30 | CLI query returns an answer with citations |
| Day 2, 12:00 | Streamlit UI; evaluation set run; offline demo verified |
| Day 2, 14:30 | Evaluation results documented |

## 8. Evaluation

Build a small **gold set** of 15–20 questions with known answers and source
pages from your PDFs (mix: factual, multi-document, and 3–4 questions whose
answer is *not* in the collection). Measure:

| Metric | Definition |
|--------|------------|
| Retrieval hit rate@k | Gold source page among retrieved chunks |
| Answer correctness | Judged by a team member (correct / partial / wrong) |
| Citation precision | Cited passage actually supports the claim |
| Abstention | Correctly says "not found" for out-of-collection questions |
| Latency | Seconds per query on your hardware |

## 9. Success criteria

- [ ] Works with networking disabled; no cloud keys in the environment.
- [ ] Every answer sentence that states a fact has a citation to file +
      page.
- [ ] Citation precision ≥ 80% on the gold set.
- [ ] Correct abstention on ≥ 3 of the out-of-collection questions.
- [ ] Re-indexing a new PDF folder is one command.
- [ ] README documents models (with tags), chunking parameters and
      evaluation results.

## 10. Stretch goals

- Hybrid retrieval (BM25 + embeddings) and a local cross-encoder reranker.
- Table and figure-caption extraction (immune cell counts, migration speeds).
- Per-document access control (public vs internal collections).
- Compare two local models and two chunk sizes on the gold set.
- Highlight the cited sentence in a PDF viewer.

## 11. Pitfalls

- Two-column PDFs and headers/footers garble text: check extraction on a
  few pages before chunking everything.
- Small local models ignore citation instructions under long contexts: keep
  k small, passages short, and give one formatted example.
- Chunks longer than the embedding model can read are cut off silently
  (512 tokens for `mxbai-embed-large`). If retrieval misses answers that
  sit late in a passage, check this first.
- Rule 8 of the hackathon (the repo audit): do it by hand, or run Themis
  on a clone that holds the code but none of the documents. Themis runs
  on a cloud model, and this track's whole point is that the documents
  never leave the machine.
- Prompt injection inside PDFs is real: keep retrieved text delimited and
  never give this pipeline tools with side effects.
