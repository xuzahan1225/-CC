---
name: session-handoff-20260529
description: ⚠️ 2026-05-29 新会话交接：视觉能力五站已装 + 凛冬SSH端口修正。新会话第一优先读这个。
metadata: 
  node_type: memory
  type: project
  originSessionId: b04cb287-133f-496f-b89e-7c6f407346a0
---

# Session Handoff — 2026-05-29

## 上一个会话完成的工作

1. **咬合矩阵 v1** — wiki/synthesis/occlusion-matrix-v1.md，42条咬合，6核心+7补充维度
2. **视觉能力（装眼睛）** — 五站全部安装 Ollama v0.24.0 + moondream 1.7GB
   - 暖春（本机）✅ 看图正常（实测猫图/UI截图）
   - 中枢 ✅ API通
   - 知夏 ✅ API通
   - 凛冬 ✅ API通
   - 见秋 ✅ API通
3. **凛冬 SSH 端口修正** — 从 22 → 2222（CLAUDE.md + ~/.ssh/config 已更新）

## 视觉调用方式
图片 → base64 → POST http://localhost:11434/api/generate → 描述文本
SKILL: .claude/skills/img-understand/SKILL.md 已重写

## 核心指令
四大家族部署是唯一优先级。飞书集成 v2.0 全部搁置。

## 当前状态
- 部署方案：wiki/synthesis/deployment-execution-plan.md（6阶段已定稿）
- 中枢 Docker 27.x + Compose ✅
- 数据库 PG/Redis 就绪 ✅
- 代码骨架已有：中枢 agent.py、见秋 flow_processor.py、gate2.py、e2e_test.sh
- **阶段一剩余** — 网络打通（SSH互信、防火墙）、数据库端口验证、端口冲突排查

## 避坑
- 只有 LangGraph API Server 需要部署 Docker 容器，其他是代码内嵌/SaaS
- LangSmith 免费版够用，不买 Plus
- 暖春是集中调度者，不自启接力
- 凛冬 SSH 端口 2222（不是 22）
