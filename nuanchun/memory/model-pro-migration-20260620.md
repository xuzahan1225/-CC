---
name: model-pro-migration-20260620
description: 全CC从DSeek V4 Flash→V4 Pro迁移，7层配置污染修复，API400修复
metadata: 
  node_type: memory
  type: project
  originSessionId: 51521c3a-3350-4edf-bdd5-3eeae36b8ae0
---

## 模型迁移 DSeek V4 Flash → V4 Pro (2026-06-20)

全CC切换。发现7层配置污染：
- systemd (CC_SERVICE_)
- CLI (命令行参数)
- config.toml (CC原生配置)
- settings.local.json (本地覆盖)
- settings.json (项目级)
- workspace-state (会话状态)
- /etc/ (系统级)

逐一修复。最终生效。

## API 400 修复

根因：CC不认 `deepseek-v4-pro` 模型名，不知道实际 context window 限制(1,048,565 tokens)，不触发 auto-compact。

修复：`CLAUDE_CODE_AUTO_COMPACT_WINDOW=1000000` 写入 settings.local.json

## 当前模型配置

- 主脑：DeepSeek V4 Pro（经中转）
- 原 Claude Opus 4.8 路由已切换

**Why:** 记忆丢失补全。模型配置变更影响所有CC操作。
**How to apply:** 检查 settings.local.json 中 AUTO_COMPACT_WINDOW 是否仍为 1000000。模型名用 `deepseek-v4-pro`。
