---
name: glm52-direct-connect
description: GLM-5.2 直连智谱官方端点配置，砍掉本地代理的根因记录
metadata: 
  node_type: memory
  type: project
  originSessionId: 1ed63ca3-efa1-4360-8a23-a3acf052f721
---

2026-06-24 老徐说"GLM-5.2 配给知夏后没正常过"。排查发现真因不是模型挂了，而是三套配置打架 + 两个本地代理并存。

**旧链路（乱的根源）**：
- `~/.claude/settings.json` / `settings.local.json` / 项目 `settings.local.json` 三份 BASE_URL 互相冲突（3456 vs 3457）
- 进程实际跑 `ANTHROPIC_BASE_URL=127.0.0.1:3457`（ccr-next），但 ANTHROPIC_MODEL 被串成 `deepseek-v4-flash`
- 两个 systemd 代理服务：`ccr.service`(3457, ccr-next, 走 OpenAI chat/completions 格式) + `model-router.service`(3456, python, 走原生 /api/anthropic)
- 都是 `Restart=always` + `enabled`，kill 掉会自动复活

**新链路（方案A，2026-06-24 落地）**：
- 三份 settings 全部统一：`ANTHROPIC_BASE_URL=https://open.bigmodel.cn/api/anthropic`，token=智谱key，模型全部 `glm-5.2`（含 HAIKU/SUBAGENT，不再串 deepseek）
- 砍掉两个本地代理。需 `sudo systemctl stop/disable ccr.service model-router.service`（CLAUDE.md deny sudo，知夏不能自执行，需老徐跑）
- 已实测官方原生端点支持：tool_use / stream(SSE) / system prompt，无需 ccr-next 的 enhancetool 转换器

**注意**：当前 cc-connect 拉起的 Claude Code 会话环境变量是启动时注入的 3457，改 settings 对当前会话无效，要重启 cc-connect 才生效。备份在 `~/.zhixia-config-backup-20260624-211920/`。

关联 [[model-routing-confirmed]] [[session-20260614]]。
