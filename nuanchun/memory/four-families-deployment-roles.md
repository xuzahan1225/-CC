---
name: four-families-deployment-roles
description: 四大家族部署角色澄清 — 只有 LangGraph API Server 需要部署为 Docker 容器
metadata: 
  node_type: memory
  type: reference
  originSessionId: 795b7a6d-eaa5-44aa-94e6-09d395c84778
---

## 四大家族各是什么、怎么部署

| 家族 | 角色 | 部署方式 |
|------|------|---------|
| **LangChain** | 工具箱/标准库 — 模型调用、Prompt 模板、工具接口、文档加载器 | 不部署，代码内嵌。`uv add langchain` 装到项目，agent.py 里 import |
| **LangGraph** | 流水线控制器 — 编排业务 Graph，管理状态、检查点、Human-in-loop | **需要部署 API Server**。Docker 容器跑在中枢 :2024，绑定 127.0.0.1 |
| **DeepAgents** | 预制 Agent — 开箱即用的 Agent（带记忆、文件系统、子Agent），嵌入 LangGraph 节点 | 不部署，代码内嵌。`uv add deepagents`，按需引入 |
| **LangSmith** | 观测台 — 追踪 trace、评估效果、监控成本、告警 | SaaS，不部署。只配环境变量 `LANGSMITH_API_KEY` |

## 公司产品结构
LangChain Inc. 有三个东西：LangChain（免费库）、LangGraph（收费产品）、LangSmith（收费 SaaS）。DeepAgents 是独立的第三方库。

## 关键传达
- 老徐问为什么方案没提 langchain/langsmith/deepagents → 因为都不是"部署"的东西，方案聚焦在"部署"上
- DeepAgents = 写代码时 import 的库，不是部署时跑的服务
- 总纲技术选型表、Stage 3 LangSmith、Phase 5 DeepAgents 都已补齐

**Why:** 老徐审阅方案时发现四大家族只提了 LangGraph，问其他三个为什么没有。结论是只有 LangGraph 需要部署。

**How to apply:** 解释四大家族时先说"只有 LangGraph 要部署容器，其他都是代码/SaaS"——避免对方以为我们要部署四个服务。
