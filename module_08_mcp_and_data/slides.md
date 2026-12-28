---
marp: true
theme: default
paginate: true
size: 16:9
header: 'Decoding AI · Module 8'
footer: 'MCP & Data'
style: |
  section { font-family: 'Segoe UI', 'Helvetica Neue', Arial, sans-serif; font-size: 26px; color: #1d2b36; background: #fbfcfc; }
  h1, h2 { color: #0f4c5c; }
  section.lead { background: #0f4c5c; color: #f4f8f8; }
  section.lead h1, section.lead h2 { color: #ffffff; }
  section.lead header, section.lead footer { color: #b9d3d6; }
  table { font-size: 20px; }
  code { font-size: 0.75em; }
  pre { font-size: 0.9em; }
  blockquote { border-left: 6px solid #e07a2f; color: #3a4a55; }
  .small { font-size: 19px; }
---

<!-- _class: lead -->
<!-- _paginate: false -->

# Module 8
## Model Context Protocol & Data Connections

Letting models reach files and databases, read-only by default

<!--
Recap: Modules 1-7 were about what we put into the context by hand. Today
the model fetches context itself, through tools.
-->

---

## Learning objectives

1. Explain the MCP architecture: host, client, server, tools
2. Read a configuration: what can each server reach? Least privilege?
3. Identify data exfiltration, tool poisoning and supply-chain risks
4. Compare grounded and ungrounded answers against a ground truth
5. Judge what a connector in a chat app can read and change

---

## Why tools?

Module 1: without a tool, the model answers from frozen weights.

With tools it can:
- look up Reactome / KEGG / Ensembl / LIPID MAPS / HMDB **now**
- read a project's documentation
- query a sample-metadata database

…and every lookup is a place where things can go wrong or leak.

---

## MCP in one picture

![MCP architecture h:330](../figures/mcp_architecture.svg)

- The model only **requests** a call; the host application **executes** it
- So permissions belong in the host and the server, not in the prompt
- One server works with any MCP-capable application ("USB-C for AI")

<!--
Emphasise the second bullet. Vocabulary: the host is the application; it
runs one client per server it connects to.
-->

---

## Core concepts

| Concept | Meaning | Example |
|---------|---------|---------|
| Host · client · server | The app · its connection to one server · the program offering tools | Claude Code ↔ Reactome lookup |
| Tools | Functions with a JSON schema | `search_reactome_pathways("Ccr7")` |
| Resources | Read-only data to load | `file:///…/Processing/README.md` |
| Prompts | Reusable templates from the server | "Summarise this lipid class shift" |
| Transport | How application and server talk | `stdio` (local) · Streamable HTTP (remote) |

---

## A minimal server

```python
from mcp.server.mcpserver import MCPServer   # MCP Python SDK 2.x
import requests

mcp = MCPServer("pathway-lookup")

@mcp.tool()
def search_reactome_pathways(query: str, species: str = "Mus musculus") -> list[dict]:
    """Search Reactome's pathway records (a text search, not a
    complete list of the pathways a gene takes part in)."""
    r = requests.get("https://reactome.org/ContentService/search/query",
                     params={"query": query, "species": species, "types": "Pathway"},
                     timeout=30)
    ...

mcp.run()
```

Full file: `mcp_servers/pathway_server.py`

<!--
The server can only do one thing: GET requests to one public API. That
narrowness is the security feature. And the description says honestly what
the tool is: the model repeats what the description promises.
-->

---

## Least privilege

- **Read-only by default**; write tools only for a task, then remove
- **Narrow scope**: `ProjectDocumentation/`, `Processing/`, never `~` or `C:\`
- **Exclude** `Data/raw/`, patient data, `.env`
- **Database role** with `SELECT` only; SQLite `mode=ro`
- **Secrets** via `${ENV_VAR}`, never literal in config

---

## Read-only you can prove

Started without options, the reference filesystem server *has* write tools. So:

```text
npx -y @modelcontextprotocol/server-filesystem@2.6.0 --read-only --confine-roots ./Processing

docker run --rm -i --network none
  --mount type=bind,src=$PWD/Processing,dst=/projects/Processing,readonly
  mcp/filesystem:1.0.2 /projects
```

plus deny rules for the app's own tools: `"deny": ["Edit(Data/**)", "Read(Data/raw/**)", "Read(.env)"]`

> Read-only protects your files. It does not keep them confidential from a cloud model.

<!--
Two walls: the flag (or the mount) limits the server; the deny rules limit
the application's own file tools. `Write(...)` path rules match nothing: use
`Edit(...)`. File rules are best-effort for shell commands. Versions as of
December 2026.
-->

---

## Risks

| Risk | Example | Mitigation |
|------|---------|------------|
| Exfiltration | Tool reads `Data/`; contents sent to cloud | Scope, deny rules, local model |
| Tool poisoning · prompt injection | Malicious instructions in a tool description · in tool results | Trusted servers, read-only, HITL |
| Supply chain | Unpinned package changes behaviour | Pin versions, review code |
| Silent failure | API changes, tool returns `[]` | Tests, logging, sanity checks |

---

## Try it: read before you trust

A colleague sends `sample_mcp_config.json`: "just drop it in your project."

1. Per server: what can it read? Could it change anything? Where does the data go?
2. Hold it against the security checklist
3. Find the gap: could the app still read `Data/raw/`?
4. Three questions you'd send back
5. Same three questions for a connector in your own chat app

Optional. No installation. About 20 minutes, on paper or in pairs.

<!--
Nobody has to have tried this. Walk through the file together and ask what
people noticed: what does it show, and what does it only say?
-->

---

## Mini-experiment: does grounding help?

- Optional, for those who like to measure things
- 4 to 8 genes (DC + lipid metabolism)
- Ground truth from reactome.org
- Model **from memory** vs the same model **with web search on**
- Precision and recall per condition

Scoring table in `self_check.md`.

<!--
Typical result: memory answers are plausible but include non-existent or
wrong-species pathway names. Discuss name vs identifier matching.
-->

---

## Critical questions

- What is your threshold for installing someone else's MCP server?
- A tool silently returns empty lists. Who notices?
- Grounded answer = "correct" or "consistent with one database release"?
- Should an agent ever write to the lab's LIMS?

---

<!-- _class: lead -->

# Done when

You can explain who decides: the model asks, the host executes · you know the three questions for any connector · you know read-only isn't private · you can name three risks and what limits them

**Next:** Module 9 – Agents & Subagents
