# mcp-a2a-lab

把 MCP / A2A 协议从「读过」变成「跑过、改过、说得清取舍」的实验仓库。

每个 demo 都回答同一个问题：**这个协议细节解决什么问题，代价是什么。**

## 为什么有这个仓库

MCP 让模型能接外部能力，A2A 让 Agent 之间能协作。但协议文档只告诉你「怎么做」，
不告诉你「什么时候不该这么做」。所以这里每个实现都记录三样东西：

1. 跑通的代码
2. 卡住的地方
3. 如果重做，会换掉什么

## 当前进度

| 能力 | 内容 | 状态 |
|---|---|---|
| transport | stdio：进程内通信，无网络、无鉴权 | ✅ |
| 握手 | `initialize` 交换协议版本与能力列表 | ✅ |
| 工具注册 | `@mcp.tool()` 声明 + JSON Schema 自动生成 | ✅ |
| client 调用 | `list_tools` → `call_tool` 全链路 | ✅ |
| resource / prompt | 上下文与可复用模板 | 计划中 |
| 错误回传 | 工具异常如何回给模型让它自愈 | 计划中 |
| streamable HTTP | 远程部署 + 多客户端共享 | 计划中 |
| 多 Agent 协作 | A2A 的 task 生命周期与流式事件 | 计划中 |

## 快速开始

```bash
uv sync
uv run python lessons/00-hello/client.py
```

输出：

```
握手成功： hello 2025-11-25
工具： ['add', 'echo']
add(2,3) = 5
```

## 结构

```
lessons/
  00-hello/          server.py（stdio + 2 个 tool）+ client.py（握手到调用）
```

一个 server、一个 client，加起来不到 60 行——尽量让协议本身成为主角，而不是框架。

## 设计取舍

**为什么锁 `mcp<2`。**
SDK 2.x 把 `FastMCP` 重命名为 `MCPServer`，API 与 v1 有实质差异。这里锁 1.30.0
是为了跟参考实现保持一致，便于逐行对照协议行为；迁移差异见
[官方迁移说明](https://py.sdk.modelcontextprotocol.io/v2/migration/)。

**为什么 client 也要自己写。**
只跑 server 会漏掉一半协议：能力协商是双方的事，`initialize` 的返回决定了后续能用哪些方法。
自己写 client 才能看到「server 声明了什么、client 依据什么裁剪」。

**为什么先用 stdio 而不是 HTTP。**
stdio 没有网络层干扰，能直接把「协议消息」和「传输实现」分开看。等协议跑顺了再换 HTTP，
可以清楚看到哪些代码属于协议、哪些属于部署——这也是 transport 选型的判断依据。

## 踩到的坑

- **stdio transport 下 stdout 就是协议通道**，任何 `print` 都会污染消息流，调试信息必须写 stderr。
- **握手会返回协议版本**（本机 `2025-11-25`），版本不一致时按能力交集裁剪，不是硬失败。
- **工具描述即 prompt**：`@mcp.tool()` 的 docstring 会进模型上下文，写「什么时候用」比写「是什么」更影响调用准确率。

## 接下来

- [ ] resource：给模型提供只读上下文
- [ ] 错误分支：工具抛异常时的回传格式与模型自愈路径
- [ ] sampling：需要人机确认的操作
- [ ] streamable HTTP：同一套工具换 transport 不改实现
- [ ] A2A：两个 Agent 的任务委派与状态同步

## 环境

Python 3.12、[uv](https://docs.astral.sh/uv/)、`mcp==1.30.0`。
