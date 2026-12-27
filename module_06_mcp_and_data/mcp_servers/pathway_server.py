# pathway_server.py - a minimal read-only MCP server (Module 6).
# Written for the MCP Python SDK 2.x:  pip install "mcp[cli]>=2,<3" requests
# (In SDK 1.x the class was called FastMCP and lived in mcp.server.fastmcp.)
import os
import re

import requests
from mcp.server.mcpserver import MCPServer

REACTOME = os.environ.get("REACTOME_BASE_URL", "https://reactome.org/ContentService")
TIMEOUT = float(os.environ.get("REQUEST_TIMEOUT_SECONDS", "30"))

mcp = MCPServer("pathway-lookup")


@mcp.tool()
def search_reactome_pathways(query: str, species: str = "Mus musculus") -> list[dict]:
    """Search Reactome's pathway records for a gene symbol or keyword.

    This is a text search (read-only, public API): it returns up to 20
    pathways whose record matches the query, not a complete list of the
    pathways a gene takes part in. An empty list means no match was found.
    """
    r = requests.get(
        f"{REACTOME}/search/query",
        params={"query": query, "species": species, "types": "Pathway"},
        timeout=TIMEOUT,
    )
    if r.status_code == 404:  # Reactome answers "nothing found" with a 404
        return []
    r.raise_for_status()
    hits = [e for group in r.json().get("results", []) for e in group.get("entries", [])]
    return [
        {"id": h.get("stId"), "name": re.sub(r"<[^>]+>", "", h.get("name", ""))}
        for h in hits[:20]
    ]


if __name__ == "__main__":
    mcp.run()  # stdio transport: the AI application starts this as a local subprocess
