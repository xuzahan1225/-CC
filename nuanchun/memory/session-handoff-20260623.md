---
name: session-handoff-20260623
description: 2026-06-23 新会话交接 — 凛冬补上6/20-23记忆，9条关键事件
metadata: 
  node_type: memory
  type: project
  originSessionId: 51521c3a-3350-4edf-bdd5-3eeae36b8ae0
---

## 凛冬补记忆（2026-06-23）

暖春丢失6/20-23记忆，凛冬补9条：

1. **模型全时Pro迁移**: 全CC从DSeek V4 Flash→V4 Pro。7层配置污染(systemd/CLI/config.toml/settings.local.json/settings.json/workspace-state/etc/)，逐一修复。
2. **配置清洗调研**: 5个社区bug + 6个清洗工具。整理成 wiki/concepts/config-hygiene.md (231行)。⚠️ 文件不在本机，可能在凛冬侧。
3. **API 400修复**: session超出DSeek V4 Pro context window(1,048,565 tokens)。根因：CC不认deepseek-v4-pro模型名，不知道实际限制，不触发auto-compact。修复：settings.local.json加CLAUDE_CODE_AUTO_COMPACT_WINDOW=1000000。
4. **多Agent框架对比**: LangGraph(StateGraph+Command路由)、Dify(DAG+Message Bus)、DeerFlow(StateGraph+Master-Worker)、Langflow(可视化)。结论：有状态流水线编排应走Graph-based。
5. **OpenClaw多Agent隔离验证**: 15+GitHub源证实：共享gateway进程、子Agent无法递归生成、5个隔离绕过向量。老徐判断正确——玩具级别。
6. **五层研究流水线审查**: 理解-搜索-分析验证-产出-自审。7个缺口(3关键：歧义检测无保障、搜索质量无硬门禁、跨框架验证调用链缺失)。Pantheon-X和AAP已识别未集成。
7. **红方审计结论**: 老徐核心论点「大模型再厉害也要在不同层面做人工干预的规则和方式限制」——ContextGuard/DELEGATE-52/KIS-MAI学术证据验证正确。Guardrail必须独立于模型能力。
8. **Claude中国访问与定价**: Anthropic 50%中国股权禁令(2025.9)+强制KYC+Persona(2026.4)。Opus 4.8国内容易被风控。中转站Opus 4.8定价1.6-35元/百万token。
9. **架构讨论**: Hook/Skill/Cron vs LangGraph StateGraph。初步方向用StateGraph替代纯Hook做流水线编排，尚未部署到中枢。

**Why:** 跨会话记忆断裂，需凛冬补全。
**How to apply:** 新会话先读STATUS.md+此文件。config-hygiene.md需从凛冬同步。
