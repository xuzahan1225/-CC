---
name: session-handoff-20260604-feishu-mention-gate
description: 2026-06-04 会话交接：素问 @mention 闸门调查 + cc-connect 重启。新会话第一优先读 STATUS.md 断点续传节
metadata: 
  node_type: memory
  type: project
  originSessionId: 10244f65-d0c8-41ba-b01f-dcfb5aa20eb4
---

# Session Handoff — 2026-06-04

> 本轮焦点：素问 @mention 闸门问题 → 搁置。cc-connect 暖春待重启。

## 会话上下文

老徐指令：所有 bot 群聊必须机制化（非自觉）只响应 @ 消息。涉及四个层面：
1. Claude Code 四站（暖春/凛冬/见秋/知夏）— cc-connect ✅ 配置正确
2. 中枢 LangGraph bot（端午）— ✅ 上轮已修复
3. **素问 Hermes（本轮回焦）** — ❌ 搁置
4. 暖春 cc-connect 重启 — ⏳ 待执行

## Bot 状态总表

| Bot | 框架 | @mention 机制 | 状态 |
|:---|:---|---|:---:|
| 中枢(端午) | LangGraph WS bot on 110.42.244.9 | feishu_suwen_bot.py lines 146-152 | ✅ 已修复 |
| 素问 | Hermes on 111.229.210.33 | feishu.py _should_accept_group_message | ❌ 搁置 |
| 暖春 | cc-connect v1.3.3-beta.4 on 101.43.67.178 | group_reply_all=false | ✅ 配置正确待重启 |
| 凛冬 | cc-connect | group_reply_all=false | ✅ 已生效 |
| 知夏 | cc-connect | group_reply_all=false | ✅ 已生效 |
| 见秋 | cc-connect | group_reply_all=false | ✅ 已生效 |

## 素问 @mention 闸门 — 调查结论

### 已做的调查（不要重做）
1. **lark_oapi SDK v1.5.5** — `EventMessage.mentions` 类型 `Optional[List[MentionEvent]]`。JSON 无 key → None，null → None，[] → []。`getattr(msg,"mentions",None) or []` 三种情况全处理。
2. **Config bridge** — `config.py` line 585-588 正确映射 `feishu.require_mention=true` → `extra["require_mention"]=True`
3. **.env** — `FEISHU_BOT_OPEN_ID=ou_c8bfd8e5ba3afa5da1a8412c61169268` 通过 `load_hermes_dotenv()` / `override=True` 加载
4. **代码路径** — WS: `Frame` → `_handle_data_frame` → `do_without_validation` → `P2ImMessageReceiveV1Processor.do` → `_on_message_event` → `_handle_message_event_data` → gate check line 2003 → `_process_inbound_message`。无绕过。
5. **`_should_accept_group_message` 逐行分析** — 对非 @ text 消息应返回 False。但运行时返回 True。
6. **debug info 日志验证** — 在 `_should_accept_group_message` 入口加了 `logger.info` 打印 `_require_mention` / `_bot_open_id` / `_bot_name` / `chat_type` / `msg_type` / `content_preview`。但消息处理太快日志已被覆盖，重启后才生效。第二次重启前 debug 日志已还原。

### 未定位的原因推测
- `_require_mention` 可能在运行时是 False（但代码配了 true）
- `_bot_open_id` 可能在运行时是空（但 .env 配了）
- 最可能是网关进程启动时某些配置未正确加载，但代码静默 fallback 到 false/空
- 老徐决策：**不纠结了，等换框架时一起处理**

### Hermes 服务器信息
| 项 | 值 |
|---|---|
| IP | 111.229.210.33 |
| 用户 | agentuser |
| SSH key | `~/.ssh/id_ed25519-cc` (nuanchun-cc-20260528) |
| SSH 修复 | 修复了 `/home/agentuser` 757 权限 → 去 o+w |
| 服务 | `systemctl --user hermes-gateway.service` |
| 重启命令 | `systemctl --user restart hermes-gateway` |
| 源码 | `/home/agentuser/.hermes/hermes-agent/gateway/platforms/feishu.py` |
| 配置 | `/home/agentuser/.hermes/config.yaml` (feishu.require_mention=true) |
| .env | `/home/agentuser/.hermes/.env` (FEISHU_BOT_OPEN_ID=ou_c8bfd8e5ba3afa5da1a8412c61169268) |
| 日志 | `/home/agentuser/.hermes/logs/agent.log` (agent) / `errors.log` (error) |
| lark_oapi | 1.5.5, site-packages `.../venv/lib/python3.11/site-packages/lark_oapi/` |

## 暖春 cc-connect 配置

配置文件: `~/.cc-connect/config.toml`
版本: v1.3.3-beta.4
关键:
- `group_reply_all = false` ✅
- `resolve_mentions = true` ✅
- `peer_bots` 五站全 ✅
- webhook 端口 9111, token `nuanchun-pipeline-2026`

进程: PID 3459113 (started Jun03), `/usr/local/bin/cc-connect run`
Claude: PID 3504100, `--model deepseek-v4-flash --permission-mode bypassPermissions`

重启会断当前对话。下次会话直接 `kill PID` 再起即可。

## 此服务器信息

| 项 | 值 |
|---|---|
| IP | 101.43.67.178 |
| 用途 | 暖春 + 数据库 |
| SSH 端口 | 2222 |
| Shell | `ssh root@101.43.67.178 -p 2222` (root) 或 `ssh ubuntu@101.43.67.178 -p 2222` (ubuntu, cc-connect 运行用户) |
| PG | 已装 |
| Redis | 已装 |
| 项目 | `/opt/xinghan/kb-cc-test` |

## 其他 Bot 服务器

| Bot | IP | SSH 端口 | 用户 |
|:---|:---:|:---:|:---:|
| 中枢 | 110.42.244.9 | 22 | ubuntu (SSH key 可能过期, 110.42.244.9:2222 Permission denied) |
| 知夏 | 124.221.93.91 | 22 | root |
| 凛冬 | 124.223.59.128 | 2222 | root |
| 见秋 | 124.221.134.136 | 22 | root |

## 参考链接
- [[identity-roles]] — 老徐=主公，素问=上级
- [[session-handoff-20260529-crossval]] — 上次部署交叉验证
- [[session-handoff-20260531-dify-rebuild]] — 知夏 Dify 重建
