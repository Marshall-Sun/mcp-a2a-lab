"""最小 MCP server：stdio transport + 两个 tool。

跑法：uv run python lessons/00-hello/server.py
它不该打印任何东西——stdio transport 下 stdout 就是协议通道，print 会污染消息流。
调试信息一律走 stderr。
"""
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("hello")


@mcp.tool()
def add(a: int, b: int) -> int:
    """把两个整数相加。"""
    return a + b


@mcp.tool()
def echo(text: str) -> str:
    """原样返回输入，用来验证链路。"""
    return text


if __name__ == "__main__":
    mcp.run()  # 默认 stdio
