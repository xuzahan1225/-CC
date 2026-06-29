---
name: session-context-20260525
description: 完整会话上下文 — 架构逻辑链、决策状态、颗粒度、当前相位
metadata: 
  node_type: memory
  type: project
  originSessionId: 795b7a6d-eaa5-44aa-94e6-09d395c84778
---

## 一、项目全貌

### 这是谁的项目
- **老徐（主公）** — 发起人，飞书直接下达指令。接触 AI 不到 2 个月，想做"能交付"的东西。
- **素问（上级）** — 暖春的直属上级，日常调度，审阅方案。
- **暖春（CC 战士）** — 部署架构师+编译引擎，跑在 101.43.67.178:2222。

### 老徐真正要的是什么
不是 AI 产品，不是软件平台，不是四大家族部署本身。

是 **"做 AI 产品的东西"** — 一套标准化交付框架，表现为 5 张纸的标准：
1. 业务描述标准
2. 质量门禁标准
3. 工具接入标准
4. 观测审计标准
5. 业务配方格式（YAML/JSON 文件格式，把以上四个合起来）

四大家族部署是第一步：先搭出一条能跑的流水线，验证这套框架的可行性。

### 流水线拓扑（核心隐喻）
```
知夏(采集) → 见秋(加工) → 中枢(生产) → 凛冬(质检) → 输出
  0→0.3       0.3→0.6      0.6→0.9     0.9→1.0
                    ↕              ↕
               PostgreSQL     LangSmith
               (数据库服务器)    (SaaS观测)
```

**不是平铺网格，是流水线。** 第3轮研究：17.2× 错误放大效应验证了流水线拓扑的正确性（相比平铺网格）。

## 二、四大家族部署角色（本轮最重要澄清）

**只有 LangGraph API Server 需要部署为 Docker 容器。** 其他三个要么是代码内嵌，要么是 SaaS。

| 家族 | 角色 | 部署方式 | 方案中在哪 |
|------|------|---------|-----------|
| **LangChain** | 工具箱/标准库 | 不部署，`uv add langchain` + import | agent.py 代码中 |
| **LangGraph** | 流水线控制器 | **部署 API Server**，Docker 容器 :2024 | 阶段二核心 |
| **DeepAgents** | 预制 Agent | 不部署，`uv add deepagents` + import，按需 | 阶段五可选增强 |
| **LangSmith** | 观测台 SaaS | 不部署，只配环境变量 | 阶段三配置 |

公司关系：
```
LangChain Inc.
├── LangChain（免费库）— 标准工具箱
├── LangGraph（收费产品）— 编排引擎核心
└── LangSmith（收费 SaaS）— 观测平台
```
DeepAgents 不是 LangChain Inc. 的，是独立的第三方库。

## 三、就近原则 — PG 不放在中枢

**关键决策：** PostgreSQL 不在中枢的 docker-compose 里定义。PG 跑在 101.43.67.178（数据库服务器），暖春本人就在这台机器上，就地管理。

- 中枢 docker-compose 只定义 langgraph-server（不含 PG、不含 networks、不含 depends_on）
- 容器 `restart: always`，连不上 PG 自动重试
- 知夏/凛冬/见秋 也直接连 101.43.67.178:5432
- UFW 规则：只允许中枢 IP (110.42.244.9) 访问 5432 和 6379
- DOCKER-USER iptables 规则做二层防护

## 四、服务器现状

| 角色 | IP:端口 | 当前状态 | 职责 |
|------|---------|---------|------|
| 暖春（本机） | 101.43.67.178:2222 | ✅ CC 正常，52 skills | 编译引擎 + 数据库管理 + 当前执行环境 |
| 数据库 | 101.43.67.178:2222 | ✅ PG + Redis 已跑 | 数据层（和暖春同机） |
| 中枢 | 110.42.244.9:2222 | ❌ 未部署，目标机 | 核心生产，跑 LangGraph API Server |
| 知夏 | 124.221.93.91:22 | ✅ CC 49 skills | 原料采集（0→0.3），web-access/scraper/search |
| 凛冬 | 124.223.59.128:22 | ✅ CC 52 skills | 质检门禁（0.9→1.0） |
| 见秋 | 124.221.134.136:22 | ✅ CC 52 skills | 流动加工（0.3→0.6），debug/tdd/plan/review |

注意：知夏旧 IP 124.222.24.228 已废弃，CLAUDE.md 已更新。

## 五、部署方案状态

### 方案路径
- **执行方案**: `wiki/synthesis/deployment-execution-plan.md`（~1100 行，6 阶段）
- **运维手册**: `wiki/synthesis/ops-guide-four-families.md`
- **架构框架**: `wiki/synthesis/four-families-architecture-framework.md`
- **调研综合**: `wiki/synthesis/community-research.md`（3 轮）

### 6 阶段时间线
```
第1天   阶段一：打地基（Docker + 网络 + SSH + 防火墙）
第2-3天 阶段二：装设备（LangGraph API Server 容器化）
第4天   阶段三：开电源（LangSmith 接入 + SDK 安装）
第5天   阶段四：试跑空线（建表 + 知夏→中枢→凛冬链路）
第6-10天 阶段五：首条业务线（自媒体内容 Graph + 模型调用）
第11天起 阶段六：进化（加固/扩展/平台化）
```

### 素问审阅历史（重要！避免踩同样的坑）
- ❌ **致命错误 1**: docker-compose 引用 PG 但没定义它 → 修复：PG 在数据库服务器，compose 不定义
- ❌ **致命错误 2**: 安装流程缩写，零可执行命令 → 修复：全改为可复制粘贴 bash 块
- ⚠️ V4 11 项缺失全部补齐：零件清单、依赖图、服务器分配、防火墙、Nginx、.env 权限、verify-deploy.py、红方自检、运维手册、容器自包含
- ⚠️ 老徐追问"为什么没提 langchain/langsmith/deepagents" → 修复：补充角色说明

### 红方自检 P0/P1 摘要
- ✅ P0: PG 引用已修复
- ✅ P0: 命令可执行已修复
- ✅ P1: 密码明文、.env 权限、防火墙、验证脚本
- ⚠️ P1: 镜像 tag 用 latest 未锁（待阶段一确认可用版本）
- ⚠️ P2: 中枢端口未完整审计

## 六、社区调研结论（3轮，支撑方案决策）

### 第1轮：方案
LangGraph + Docker Compose + uv 是行业共识。Shannon 项目验证了多语言多工位独立部署。MCP 协议是趋势但尚早。

### 第2轮：案例
AutoScout24 Bot Factory、Kensho (S&P Global)、Brex 都在用 LangGraph API Server + LangSmith 生产方案。7 个生产案例全部是分层堆叠架构。

### 第3轮：失败模式
- 17.2× 错误放大（DeepMind 研究）→ 流水线拓扑
- 41-87% 多 Agent 系统部署失败率 → 简化拓扑
- 409 个 bug 根因：79% 规范与协调问题 → 交接门禁
- MCP 在幻灭低谷，Token 开销 4-32 倍 → 暂不引入

## 七、交付物

| 交付 | 位置 | 说明 |
|------|------|------|
| 会话完整记录 | `session-record-20260525.md` | 含第1轮（5张纸推导）+ 第2轮（四大家族角色澄清） |
| 执行方案 | `wiki/synthesis/deployment-execution-plan.md` | 1100行，可执行 |
| 运维手册 | `wiki/synthesis/ops-guide-four-families.md` | 174行 |
| 交付包 | `/opt/xinghan/deliverables-20260525.tar.gz` | 8 篇文档打包 |
| git commit | `c294aafb` + `4b1bebf2` | 两笔提交 |

## 八、当前的"卡"

方案已出，等老徐/素问审阅后再执行。老徐方向已确认（5张纸 + 四大家族），素问审阅后打了 40 分部署计划但认可方向，V4 11 项缺漏已全部补齐但目前没人说"批准执行"。

## 九、避坑指南

- **不要反问暖春/素问"要不要？可以吗？"** — 给结论，不等确认
- **不要编造来源行号** — 不确定就标"待核实"
- **不要把 LangChain/LangSmith/DeepAgents 当服务部署** — 它们是代码/SaaS，只有 LangGraph 要跑容器
- **不要在 docker-compose.yml 里定义 PG** — PG 在数据库服务器
- **不要跳过 git commit 快照** — 任何批量操作前先 commit
- **不要把知夏 IP 搞错** — 是 124.221.93.91，不是 124.222.24.228
- **不要用 pip，用 uv** — 第1轮研究结论
- **不要试图一次把所有事做完** — 分批，每 10 操作自检
