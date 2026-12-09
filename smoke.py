import asyncio
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main():
    params = StdioServerParameters(command=sys.executable, args=[str(Path(__file__).with_name("server.py").resolve())])
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            assert "check_qa_page" in [tool.name for tool in (await session.list_tools()).tools]
            for fixture, status in [("clear", "ready"), ("checkpoint", "needs_human")]:
                result = await session.call_tool("check_qa_page", {"fixture": fixture})
                assert not result.isError and result.structuredContent["status"] == status
                if fixture == "checkpoint":
                    assert result.structuredContent["next_action"] == "stop_and_notify"
            assert (await session.call_tool("check_qa_page", {"fixture": "unknown"})).isError
    print("MCP discovery, status, stop action and input validation passed")


asyncio.run(main())
