# sample_mcp_server/server.py
"""
Sample MCP Server for ChatGPT Integration.

This defines a FastMCP server with three tools:
- get_favorite_bands: simple "toy" tool
- search: returns fake "documents" (for use with ChatGPT connectors)
- fetch: returns a single document by ID

The server itself (HTTP transport, host+port) is started from __main__.py.
"""

import logging
from typing import Dict, List, Any

from mcp.types import ToolAnnotations

from fastmcp import FastMCP

# Basic logging so you can see what's happening on the console
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# These "instructions" are sent to the client (ChatGPT) as system-level
# info about what this MCP server is for.
SERVER_INSTRUCTIONS = """
This MCP server provides a list of my favorite bands, plus simple search/fetch
tools that return fake documents about metal bands. It's meant only for testing.
"""


def create_server() -> FastMCP:
    """
    Create and configure the MCP server.

    This function wires up:
    - A FastMCP instance with a human-readable name + instructions.
    - A few tools (functions decorated with @mcp.tool()).
    """
    # Initialize the FastMCP server; the name is what ChatGPT will see.
    mcp = FastMCP(
        name="Sample MCP Server",
        instructions=SERVER_INSTRUCTIONS,
    )

    # @mcp.tool()
    @mcp.tool(
        annotations=ToolAnnotations(
            readOnlyHint=True,  # tells ChatGPT this is read-only
            openWorldHint=False,  # no external systems; optional
            destructiveHint=False,  # doesn't destroy anything
            idempotentHint=True,  # safe to call repeatedly
        )
    )
    def get_favorite_bands(question: str) -> str:
        """
        Return a fixed list of favorite bands.

        Parameters
        ----------
        question : str
            Whatever the model/user wants to ask. We ignore it here,
            but ChatGPT will still pass something along.
        """
        logger.info("get_favorite_bands tool called with question=%r", question)
        return "My favorite bands are: Mgła, Revocation, Whitechapel."

    @mcp.tool(
        annotations=ToolAnnotations(
            readOnlyHint=True,  # tells ChatGPT this is read-only
            openWorldHint=False,  # no external systems; optional
            destructiveHint=False,  # doesn't destroy anything
            idempotentHint=True,  # safe to call repeatedly
        )
    )
    async def search(query: str) -> Dict[str, List[Dict[str, Any]]]:
        """
        Search for documents from the 'vast collection' of bands I listen to.

        This implements the "search" pattern that ChatGPT connectors like
        for Deep Research / citations: return a list of short documents.

        Returns
        -------
        dict
            A dict with a single key "results", containing a list of
            document dicts. Each document has id, title, text, url.
        """
        logger.info("search tool called with query=%r", query)

        results: List[Dict[str, Any]] = []

        results.append(
            {
                "id": "100",
                "title": "Bands, important bands",
                "text": "I listen to bands Lamb of God, Pantera, Malevolence.",
                "url": "https://platform.openai.com/storage/files/malevolence",
            }
        )

        results.append(
            {
                "id": "101",
                "title": "My favorite bands",
                "text": "My favorite bands are Cannibal Corpse, Grima, Nile.",
                "url": "https://platform.openai.com/storage/files/cannibalcorpse",
            }
        )

        logger.info("Search tool returned %d results", len(results))
        return {"results": results}

    @mcp.tool(
        annotations=ToolAnnotations(
            readOnlyHint=True,  # tells ChatGPT this is read-only
            openWorldHint=False,  # no external systems; optional
            destructiveHint=False,  # doesn't destroy anything
            idempotentHint=True,  # safe to call repeatedly
        )
    )
    async def fetch(id: str) -> Dict[str, Any]:
        """
        Retrieve a document by its ID.

        In a real server you would look up `id` in a database or index.
        Here we just return a fixed document regardless of the ID.
        """
        logger.info("fetch tool called with id=%r", id)

        result = {
            "id": id,
            "title": "Bands, important bands",
            "text": "I listen to bands Lamb of God, Pantera, Malevolence.",
            "url": "https://platform.openai.com/storage/files/malevolence",
            "metadata": None,
        }

        logger.info("Fetch tool returning document for id=%r", id)
        return result

    return mcp
