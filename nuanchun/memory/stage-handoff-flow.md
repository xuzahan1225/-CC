---
name: stage-handoff-flow
description: 阶段交付流程：完工→自查→老徐过目→素问验收
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 23fc48ea-55c3-48f9-a83c-7e07d6afdb51
---

每完成一个阶段：
1. **自查** — 对照方案原文逐条核对，SSH 亲验而非依赖 handoff 记录
2. **给老徐看** — 自查结果先报老徐过目
3. **素问验收** — 老徐确认后再转素问

自查标准：
- 方案说放哪就放哪，不自己发散
- 闸口位置按方案拓扑：Gate1 知夏、Gate2 中枢、Gate3 凛冬
- 依赖验证用 `uv sync --frozen` + 实际 import，不靠 pip
- 标注已知偏差和理由

**Why:** 前次阶段三交付脱节——handoff 写验收通过但素问 SSH 亲验发现偏差，老徐中间传话多轮才对齐。
**How to apply:** 每个阶段完工后、报素问之前，先走一轮自查+老徐过目。自查用 SSH 亲验，不依赖 CC 自己的 handoff 记录。
