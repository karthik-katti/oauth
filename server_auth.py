from modelcontextprotocol import types, Server

# Create the MCP server
mcp = Server(name="search-mcp", version="1.0.0")

# Define the "search" tool
async def search_tool(ctx, request: types.CallToolRequest):
    """Handle tool calls for 'search'."""
    q = request.params.arguments.get("q")
    auth_header = getattr(ctx, "headers", {}).get("authorization")

    if auth_header:
        print("🔐 Authenticated search with token:", auth_header)
        return types.ToolResponse(
            result={
                "content": [{"type": "text", "text": f"Authenticated results for {q}"}],
                "structuredContent": {"mode": "authenticated"}
            }
        )
    else:
        print("🌍 Public search request")
        return types.ToolResponse(
            result={
                "content": [{"type": "text", "text": f"Public results for {q}"}],
                "structuredContent": {"mode": "public"}
            }
        )

# Register tool with both noauth and oauth2
mcp._mcp_server.register_tool(
    "search",
    {
        "title": "Public Search",
        "description": "Search public documents.",
        "inputSchema": {
            "type": "object",
            "properties": {"q": {"type": "string"}},
            "required": ["q"]
        },
        "securitySchemes": [
            {"type": "noauth"},
            {
                "type": "oauth2",
                "flows": {
                    "authorizationCode": {
                        "authorizationUrl": "https://auth.example.com/authorize",
                        "tokenUrl": "https://auth.example.com/token",
                        "scopes": {"search.read": "Read access to search data"}
                    }
                }
            }
        ]
    },
    search_tool
)

# Map request handler to CallToolRequest
mcp._mcp_server.request_handlers[types.CallToolRequest] = search_tool

if __name__ == "__main__":
    import asyncio
    print("✅ MCP server started (Python version)")
    asyncio.run(mcp.run())
