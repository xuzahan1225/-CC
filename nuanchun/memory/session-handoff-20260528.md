---
name: session-handoff-20260528
description: ⚠️ 2026-05-28 新会话交接：聚焦四大家族部署，飞书集成搁置。新会话第一优先读这个。
metadata: 
  node_type: memory
  type: project
  originSessionId: 3462f65f-9c9e-4164-9c10-22028a4ae452
---

# Session Handoff — 2026-05-28

## 核心指令
四大家族部署是唯一优先级。飞书集成 v2.0 全部搁置。

## 当前状态
- 部署方案：`wiki/synthesis/deployment-execution-plan.md`（6阶段已定稿）
- 中枢 Docker 27.x + Compose ✅
- 数据库 PG/Redis 就绪 ✅
- 代码骨架已有：中枢 agent.py、见秋 flow_processor.py、gate2.py、e2e_test.sh
- **TODO：阶段一剩余** — 网络打通（SSH互信、防火墙）、数据库端口验证、端口冲突排查

## 飞书集成（搁置，不碰）
- cc-connect + webhook 五站全线就绪已验证
- 暖春集中编排方案已定
- 知夏 Bitable（Phase 2）等知夏人
- 见秋压测（Phase 4）等见秋人

## 关键文件
- `wiki/hot.md` — 入口，聚焦部署进度
- `wiki/synthesis/deployment-execution-plan.md` — 完整部署方案
- `wiki/synthesis/deploy/` — 已有代码骨架

## 避坑
- 只有 LangGraph API Server 需要部署 Docker 容器，其他是代码内嵌/SaaS
- LangSmith 免费版够用，不买 Plus
- 暖春是集中调度者，不自启接力
