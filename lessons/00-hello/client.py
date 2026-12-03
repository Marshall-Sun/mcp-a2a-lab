"""最小 MCP client：拉起 server、握手、列工具、调一次 add。

跑法：uv run python lessons/00-hello/client.py
"""
import asyncio
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

SERVER = ["uv", "run", "python", "lessons/00-hello/server.py"]


async def main() -> None:
    params = StdioServerParameters(command=SERVER[0], args=SERVER[1:])
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            init = await session.initialize()
            print("握手成功：", init.serverInfo.name, init.protocolVersion)
            tools = await session.list_tools()
            print("工具：", [t.name for t in tools.tools])
            result = await session.call_tool("add", {"a": 2, "b": 3})
            print("add(2,3) =", result.content[0].text)


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
