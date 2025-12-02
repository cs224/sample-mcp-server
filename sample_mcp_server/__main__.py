# sample_mcp_server/__main__.py
"""
Module entry point.

This is what runs when you call:

    python -m sample_mcp_server

from a Python environment where the package is installed.

It:
- creates the FastMCP server instance
- starts the HTTP transport on HOST:PORT
"""

import logging
import os

from .server import create_server

logger = logging.getLogger(__name__)


def main() -> None:
    """Start the MCP server using FastMCP's HTTP transport."""
    # HOST and PORT are configurable via env vars so you can
    # change them without editing code (useful for ngrok, Docker, etc.).
    host = os.getenv("HOST", "0.0.0.0")
    port_str = os.getenv("PORT", "8000")
    try:
        port = int(port_str)
    except ValueError:
        raise SystemExit(f"Invalid PORT value: {port_str!r}")

    server = create_server()

    logger.info("Starting MCP server on %s:%s", host, port)
    logger.info("Transport: HTTP (SSE/Streamable HTTP under the hood)")
    logger.info("Server will be accessible at http://%s:%s/mcp", host, port)

    # This is FastMCP's convenience helper:
    #   transport="http" → HTTP/SSE/streamable-HTTP MCP endpoint.
    server.run(transport="http", host=host, port=port)


if __name__ == "__main__":
    # Allow direct execution: `python sample_mcp_server/__main__.py`
    main()
