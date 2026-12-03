# mcp-a2a-lab

跟着《MCP & A2A 前沿实战》把协议跑一遍，再落成自己的工具层。
目标不是跑通示例，是能在面试里说清每一次选型的代价。

## 目录

```
lessons/00-hello/   stdio transport + tool 注册 + client 调用
```

## 跑起来

```bash
uv sync
uv run python lessons/00-hello/client.py
```

## 已跑通

| demo | 内容 |
|---|---|
| 00-hello | stdio transport、initialize 握手、list_tools、call_tool |

## 踩到的坑

- **SDK 2.x 把 `FastMCP` 改名 `MCPServer`**，课程代码全部基于 v1，所以这里锁 `mcp<2`（实测 1.30.0）。迁移说明：<https://py.sdk.modelcontextprotocol.io/v2/migration/>
- **stdio 下 stdout 是协议通道**，任何 `print` 都会污染消息流，调试信息必须走 stderr。
- 握手阶段交换协议版本与能力列表（本机返回 `2025-11-25`），后续请求按交集裁剪。
