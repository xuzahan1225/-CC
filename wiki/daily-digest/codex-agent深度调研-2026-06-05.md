# OpenAI Codex Agent 深度调研

> 知夏 · 2026-06-05
> 聚焦 Codex 作为 Agent 的架构、Agent Loop、MCP 能力、子Agent 编排

---

## 一、Codex Agent 不等于 Codex 模型

**Codex 是两个东西：**
- **Codex 模型**：GPT-5.5-Codex，一个能写代码的 LLM
- **Codex Agent**：围绕这个模型建的 Agent 系统（CLI + 桌面 + Web）

你问的是后者——Codex 作为一个 Agent，它的架构是什么样的。

---

## 二、Codex Agent 的架构（Harness）

OpenAI 刚在6月4日公布了 Codex 的内部架构，叫 **"Codex Harness"**。这是它的工作方式：

### 核心循环（Agent Loop）

```
用户输入
  ↓
组装初始 Prompt（系统指令 + MCP工具列表 + 用户消息）
  ↓
发送到 LLM（Responses API，任何模型都可以）
  ↓
LLM 产出——可能是工具调用，也可能是推理步骤
  ↓
如果是工具调用 → 执行 MCP 工具 → 结果加回 Prompt → 继续循环
  ↓
如果是 done 事件 → 输出最终消息
```

**关键细节：**
- **Prompt 缓存**：每次循环不重新组装全部消息，只追加新内容。否则每轮成本是 O(n²)
- **压缩机制**：超过 token 阈值后，调用特殊端点把前面的对话压缩成更小的表示
- **App Server**：整个 Agent Loop 通过 JSON-RPC 暴露给外部调用

### 三层抽象

| 层 | 叫什么 | 做什么 |
|----|--------|--------|
| **Item** | 消息单元 | 用户消息、Agent回复、工具执行结果、审批请求、diff |
| **Turn** | 一轮对话 | 一次用户输入触发的一串 Items |
| **Thread** | 持久会话 | 跨多轮 Turn 的完整上下文 |

---

## 三、MCP 是 Codex Agent 的核心能力

Codex Agent 对 MCP 的集成是双向的：

### Codex 作为 MCP Server
运行 `codex mcp-server`，把 Codex 整个 Agent 能力暴露为两个工具：
- `codex()` — 执行一个编码任务
- `codex-reply()` — 跟进对话

任何支持 MCP 的客户端（如 OpenAI Agents SDK）都可以调用 Codex。

### Codex 作为 MCP Client
Codex CLI 可以连接外部 MCP 服务器：
- `filesystem` — 文件读写
- `playwright` — 浏览器操控
- `desktop-commander` — 桌面操作
- ...通过 `~/.codex/config.toml` 配置

### 对其他 Agent 的兼容
社区已经用 MCP 打通了所有主流 Agent：
- `all-agents-mcp` — 统一调度 Claude Code、Codex、Gemini CLI、Copilot CLI
- `central-mcp` — Agent 无关的 MCP 中枢
- `codex-subagents-mcp` — 为 Codex 创建子 Agent（reviewer/debugger/security）

---

## 四、子 Agent 编排能力

OpenAI 发布了 Cookbook，演示多 Agent 工作流：

```
Project Manager Agent
  ├── Designer Agent（用 Codex MCP）
  ├── Frontend Agent（用 Codex MCP）
  ├── Backend Agent（用 Codex MCP）
  └── Tester Agent（用 Codex MCP）
```

每个子 Agent 都有隔离的上下文和工作目录，通过 MCP 互相传递中间产物。

社区方案 `codex-subagents-mcp` 更进一步：每次调用创建干净的上下文，注入 AGENTS.md 角色定义，用 `codex exec --profile <agent>` 跑，通过文件系统交换产物。

---

## 五、跟你的产线的对应关系

| Codex 的能力 | 对应你产线的什么 |
|-------------|----------------|
| Agent Loop（组装Prompt→调工具→循环） | 你手动搭的这套流程，Codex 是内置的 |
| MCP Client（接外部工具） | 你的工具调用封装 |
| Sub-agent（并行子Agent） | 你的多Agent协作 |
| App Server（JSON-RPC接口） | 你的 cc-connect |
| AGENTS.md（角色定义） | 你的 SOUL.md / SKILL.md |

### 区别在哪

**Codex 是一个通用的编码 Agent。** 它假设你要做的事是"写代码"。它的工具（MCP servers）都是围绕编码场景的。

**你的产线是一个通用的验证流水线。** 你要做的不是写代码，是"验证配方能不能跑通"。你们的目标不同。

但 Codex 的 **Agent Loop 架构设计**（MCP 双向集成、子 Agent 编排、Prompt 缓存、压缩机制）——这些是你产线可以参考的设计模式。

---

## 六、一句话总结

Codex Agent 是目前最成熟的编码 Agent 之一，它的架构（Harness + MCP + Sub-agent）代表了行业对"Agent 应该怎么设计"的最新共识。但它不是你产线的替代品——它的目的是写代码，你的目的是跑验证流程。你们可以**互通**（Codex 通过 MCP 作为你产线上的一个工具节点），但不能互相替代。

详细架构来源：OpenAI 2026年6月4日发布的技术文章《解锁 Codex 运行框架》
社区 MCP 方案：codex-subagents-mcp / central-mcp / all-agents-mcp
