"""Entry point for notebooklm-mcp that adds the missing completions capability.

The upstream notebooklm-mcp-server does not register a completion handler, so
MCP clients that require completions support (Claude Desktop, etc.) crash on
startup with:

    Error: Server does not support completions (required for completion/complete)

This wrapper registers a completion handler before starting the server, which
causes get_capabilities() to include completions: {} in the InitializeResult.

Closes: #5, #6, #9, #12
"""

from notebooklm_mcp.server import mcp


@mcp._mcp_server.completion()
async def handle_completion(ref, argument, context):
    """Return empty completions for prompt/resource argument auto-complete."""
    return None


if __name__ == "__main__":
    from notebooklm_mcp.server import main
    raise SystemExit(main())
