import asyncio
import os
from agents.mcp import MCPServerStdio

from aws_credentials import normalize_aws_token

async def main():
    try:
        normalize_aws_token(os.environ)
    except ValueError as error:
        raise SystemExit(str(error)) from error
    async with MCPServerStdio(
        params={
            "command": "stackql",
            "args": [
                "mcp",
                "--mcp.server.type=stdio",
                '--mcp.config={"server":{"mode":"read_only"}}',
            ],
        }
    ) as server:
        result = await server.call_tool("server_info", {})
        info = result.structured_content or {}
        if result.is_error or info.get("mode") != "read_only":
            raise SystemExit("Expected stackql MCP to start in read_only mode.")
        tools = {tool.name for tool in await server.list_tools()}
        if not {"describe_method", "validate_select_query", "run_select_query"} <= tools:
            raise SystemExit("stackql MCP is missing the workshop read tools.")
        print(f"stackql {info['version']} MCP is ready (stdio, read_only).")

asyncio.run(main())
