# Track A – Multi-Omics Synthesis Agent

**One-liner:** an agent that takes an RNA-seq DEG list and a lipid change
matrix from the same experiment, looks up pathway context through MCP tools,
and produces an interactive HTML report linking gene expression changes to
lipid remodelling.

**Modules used:** 2 (structured output), 3 (CLAUDE.md), 4 (MCP), 5 (agents)
**Team size:** 2–4 · **Difficulty:** ★★★☆

**Before the day:** this is a build track, and the course itself asked
nobody to install anything, so check these the week before, on the laptop
you'll bring. At least one team member writes Python comfortably. Python
3.11 or newer and git are installed, and the packages under *Stack*
install without errors in a fresh environment. You have a model you can
call from code: either an API key from the organisers (ask them; don't
use a personal one) or a local model that supports tool calling, already
downloaded and tested. And the dataset the organisers selected for this
track, or their synthetic pair, loads on your machine. If none of your
team wants to code, [Track E](../track_e_lab_ai_playbook/README.md) is the
track for you, and it counts just the same.

---

## 1. Background

When DCs are activated (e.g. by LPS via TLR4), their transcriptome and lipid
composition shift together: sphingolipid/ceramide synthesis enzymes,
cholesterol biosynthesis (SREBP2 targets), and eicosanoid pathways
(`Ptgs2` → prostaglandins) change alongside maturation markers (`Cd40`,
`Cd86`, `Ccr7`). "Change" is chosen with care: in macrophages the two
signalling arms behind TLR4 push lipid composition in opposite directions
([Hsieh et al. 2020](https://doi.org/10.1016/j.cmet.2020.05.003)), so for
cholesterol synthesis in particular, don't build an expected direction
into your tool. Analysts usually inspect the two layers separately and link
them by hand. This track automates the first draft of that synthesis —
**grounded in database lookups, not model memory**.

## 2. Inputs

| Input | Format | Example columns |
|-------|--------|-----------------|
| DEG table | CSV/TSV | `gene`, `log2FoldChange`, `padj` (DESeq2-style) |
| Lipid change matrix | CSV/TSV | `lipid` (LIPID MAPS shorthand, e.g. `Cer 18:1;O2/16:0`; older exports write `Cer(d18:1/16:0)`), `class`, `log2FC`, `padj` (optionally per time point) |
| Metadata | YAML | organism, cell type, stimulus, time point, thresholds |

This track needs a *matched* pair: a DEG table and a lipid table from the
same perturbation. That is rare in public repositories, and a hackathon
morning is the wrong moment to discover it. So the organisers settle the
data before the event: either they pre-select a public pair (RNA-seq from
GEO, lipidomics from MetaboLights or Metabolomics Workbench), open it,
check that it loads and post the accession numbers with this description,
or they provide a small synthetic pair with a handful of known gene–lipid
links built in, clearly labelled as synthetic. No accession numbers are
printed here on purpose: they have to be checked by whoever runs the
event, close to the date. A synthetic pair has one advantage worth
knowing about, which is that the planted links are a ground truth you can
score against. If you make extra test data yourself, follow the
synthetic-stand-in example in Module 2 (where it discusses which data may
go where). Add a `data/README.md` describing the source.

## 3. Required features (MVP)

1. **Ingest & validate** both tables (column checks, identifier types,
   thresholds from metadata).
2. **MCP tool server** (Python, with the official `mcp` SDK; its server
   class is `MCPServer` in version 2 and was called `FastMCP` in version 1,
   so pin the version you use) exposing at least:
   - `pathways_for_gene(symbol, species)` → Reactome (and/or KEGG) pathways
   - `lipid_class_info(lipid_name)` → LIPID MAPS classification
     (category/main class/subclass)
   - `enzymes_for_lipid_class(class)` → genes encoding key synthesis/
     degradation enzymes (Reactome/Rhea, or a curated local table)
   All tools read-only, with caching (e.g. `requests-cache`/SQLite) to stay
   polite to public APIs.
3. **Linking step**: match DEGs encoding lipid-metabolism enzymes to
   changed lipid classes (e.g. ↑`Cers6` + ↑`Cer 18:1;O2/16:0`), producing
   explicit gene–lipid links with direction concordance.
4. **Structured interpretation**: LLM produces a JSON report validated by a
   Pydantic schema (pathway themes, gene–lipid links, confidence, caveats).
   Every gene and lipid in the output must exist in the inputs (semantic
   check as in Module 4).
5. **HTML report** (Jinja2) with: summary, sortable tables of DEGs and lipid
   classes, a gene–lipid link table with database links, at least one
   interactive plot (Plotly: volcano or class-level bar chart), and a
   provenance section (model, version, tool calls, timestamps, input hashes).

## 4. Suggested architecture

```
 degs.csv ─┐                         ┌──────────── MCP server (read-only) ─────────┐
 lipids.csv┼─► loader/validator ──►  │ pathways_for_gene · lipid_class_info ·      │
 meta.yaml ┘          │              │ enzymes_for_lipid_class  (+ local cache)    │
                      ▼              └──────────────────────▲──────────────────────┘
              deterministic linker ──────── tool calls ─────┤
                      │                                     │
                      ▼                                     │
            LLM synthesis (Claude API or Ollama) ───────────┘
                      │  JSON (Pydantic-validated)
                      ▼
            Jinja2 + Plotly HTML report  ──►  report.html + report.json
```

Design principle: **do deterministic work in code** (filtering, matching
enzymes to classes, statistics) and use the LLM for **interpretation and
narrative**, grounded in tool results.

## 5. Stack

Python 3.11 or newer, pandas, pydantic, the `mcp` SDK, requests +
requests-cache, Jinja2, Plotly; and a model to call: the Claude API
(Claude Agent SDK or Messages API with MCP) or a local model with tool
calling, run through a local-model runner such as Ollama. Which local
model is a moving target; choose a current one that lists tool support
and fits your memory, test it before the day, and record its exact tag.

## 6. Milestones

| By | Milestone |
|----|-----------|
| Day 1, 12:30 | Both tables load and validate; one MCP tool returns real Reactome data |
| Day 1, 17:30 | End-to-end: inputs → tool calls → validated JSON → basic HTML |
| Day 2, 12:00 | Gene–lipid linking, interactive plots, provenance, tests |
| Day 2, 14:30 | Evaluation vs success criteria documented |

## 7. Success criteria

- [ ] Runs end-to-end from a fresh clone with one command
      (`python -m synth --degs ... --lipids ... --meta ...`).
- [ ] Correctly links at least one sphingolipid/ceramide shift and one
      sterol or eicosanoid shift to concordant enzyme-gene changes in the
      demo data (verified by a team member against Reactome/LIPID MAPS).
- [ ] Links DC activation markers (e.g. `Cd40`, `Cd86`, `Ccr7`, `Il12b`) to
      the maturation theme in the report.
- [ ] 0 invented genes/lipids in the output (semantic check passes);
      every pathway in the report traceable to a tool call.
- [ ] MCP server is read-only and has no access to anything except public
      APIs and the input folder.
- [ ] Unit tests for loader, linker and schema validation.

## 8. Stretch goals

- Time-course support (multiple time points; trend classes).
- Switch between cloud and local model via a flag and compare report quality.
- Network view (gene–enzyme–lipid graph with `pyvis` or Cytoscape.js).
- Add metabolomics (HMDB lookup tool) as a third layer.
- Export a "methods paragraph" draft describing exactly what was done.

## 9. Pitfalls

- Lipid name parsing is messy. You will meet at least two notations for
  the same ceramide: the current LIPID MAPS shorthand `Cer 18:1;O2/16:0`
  ([Liebisch et al. 2020](https://doi.org/10.1194/jlr.S120001025)) and
  the older `Cer(d18:1/16:0)` that many tools still export. Normalise to
  one before lookup, with a parser such as Goslin (`pygoslin`) instead of
  your own regular expressions, and log unparsable names instead of
  dropping them silently.
- Public APIs rate-limit: cache everything; never call in a tight loop.
- Mouse vs human symbols: set species explicitly in every tool call.
- Do not let the LLM compute statistics — pass computed values in.
