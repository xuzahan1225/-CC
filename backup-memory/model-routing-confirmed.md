---
name: model-routing-confirmed
description: "Model routing configuration — DeepSeek-only, no native Claude models, 暖春自判"
metadata: 
  node_type: memory
  type: reference
  originSessionId: 2f4480e5-716f-4b2a-82df-a81d9a19e92c
---

Model routing confirmed working as of 2026-05-25. Key facts:
- **No native Claude models** — only DeepSeek V4 Flash/Pro via Anthropic-compatible API
- **opus alias** → deepseek-v4-pro[1m] (thinking/deep reasoning, accessed via Agent({model:"opus"}))
- **sonnet/haiku alias** → deepseek-v4-flash (general/light tasks)
- **subagent** → deepseek-v4-flash
- **effort** → max
- **settings.local.json**: main model locked to deepseek-v4-flash[1m], model distribution via ANTHROPIC_DEFAULT_* env vars
- **Switching**: 暖春自判 — not hook-based. Agent({model:"opus"}) for heavy tasks (deployment plans, full wiki compilation, 18-part verification, red team attacks, cross-dimensional decisions)

Why: 老徐 is in China and cannot directly use Claude API. This is an unresolved issue. DeepSeek V4 Flash (no thinking) is the daily driver; Pro (with thinking) is reserved for heavy work via explicit Agent tool call with model:"opus".
