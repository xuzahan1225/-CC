# OpenAI Codex 深度调研报告

> 知夏 · 2026-06-04

---

## 一、Codex 两代演化

### 第一代（2021-2023）—— 代码补全模型
- GPT-3 微调版，12B 参数
- 给 GitHub Copilot 提供能力
- 2023年3月被 GPT-4 替代，已弃用

### 第二代（2025-2026）—— 自主编程 Agent
- 2025年4月：Codex CLI 开源（Apache 2.0）
- 2025年6月：从 JS 重写为 Rust（96% Rust，零依赖沙箱）
- 2026年3月：GPT-5.4-Codex 发布，支持 100万 token 上下文
- 2026年6月：ChatGPT + Codex 合并，6大企业插件发布
- 周活用户：500万（2026年6月）

### 2026年6月2日重大发布
OpenAI 宣布将 Codex 嵌入全平台 ChatGPT，推出：
- **六大企业角色插件**：数据分析/创意/销售/产品设计/股权投资/投行，接入62个应用110项技能
- **Sites 功能**：一句话生成交互式网页应用
- **Annotations**：在生成内容上圈选直接修改

---

## 二、核心能力

### 基准测试成绩
| 测试 | Codex | Claude Code |
|------|-------|-------------|
| SWE-bench Verified | 88.7% | 87.6% |
| SWE-bench Pro | 58.6% | **64.3%** |
| Terminal-Bench 2.0 | **82.7%** | 69.4% |
| 上下文窗口 | **1M tokens** | 200K/1M beta |
| Token 效率 | **~1.5M/任务（3x更少）** | ~6.2M/任务 |
| 生成速度 | **240+ tok/s** | 较慢 |

### 架构特点
- **8 并行子 Agent**：同时执行多个任务
- **Prompt 缓存**：成本从 O(n²) 降至 O(n)
- **Codex Security**：应用安全 Agent，发现14个 CVE
- **开源 CLI**：Apache 2.0，Rust 原生

---

## 三、竞品对比

| 工具 | SWE-bench | 价格 | 优势 |
|------|-----------|------|------|
| Codex | 88.7% | $20/月起 + API | 速度最快，开源 |
| Claude Code | 87.6% | $20/月起 | 复杂推理最强 |
| GitHub Copilot | ~50% | $10-39/月 | IDE 覆盖最广 |
| Cursor | ~55% | $20-40/月 | 多文件重构 |

---

## 四、跟老徐的关系

### Codex 能给你什么
| 场景 | Codex 优势 |
|------|-----------|
| 批量并行验证 | 8 子 Agent，同时跑多个节点 |
| 速度敏感任务 | 240+ tok/s，3x token 效率 |
| 开源可定制 | Apache 2.0 |
| 安全审计 | Codex Security Agent |

### 你现有的（目前够用）
Claude Code + DeepSeek 在复杂推理上不弱于 Codex。

### 关键差异
- **Codex 快**：240+ tok/s，3x token 效率
- **Claude Code 深**：SWE-bench Pro 领先 5.7 分
- **DeepSeek 便宜**：V4 Flash 成本极低

### 建议
不用选边。可以先用 DeepSeek 做日常（便宜够用），复杂任务上 Claude Code，批量并行任务引入 Codex。三者通过 MCP 协议可互操作，不是非此即彼。
