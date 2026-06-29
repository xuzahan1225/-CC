---
name: model-routing-confirmed
description: Model routing — Claude Opus 4.8 主脑 + Sonnet 4.6 子agent，经 right.codes AWS 中转（20260618 老徐切换）
metadata: 
  node_type: memory
  type: reference
  originSessionId: 7b88d1ae-fdaf-4d45-9c90-4690d7adf9bd
---

模型配置 20260618 由老徐切换：DeepSeek 全停用，改走原生 Claude（经 right.codes AWS 中转）。

- **主脑**: claude-opus-4-8（暖春现在的脑子，不再是 DeepSeek）
- **Sonnet 通道 + 子agent**: claude-sonnet-4-6
- **Haiku 兜底**: claude-haiku-4-5-20251001
- **Base URL**: https://right.codes/claude-aws（第三方中转，经手所有请求含源码与 key）
- **凭据**: ~/.claude/settings.json env 段的 ANTHROPIC_AUTH_TOKEN
- **effort**: max

配置生效层级：
- 全局 ~/.claude/settings.json env 段 = 真实生效源（cc-connect 启动时注入）
- ~/.bashrc 旧 DeepSeek 段已由小兔 20260618 注释停用
- 项目 .claude/settings.json + settings.local.json 已对齐到 Claude（20260618 暖春清理）
- CLAUDE.md「环境」「模型规则」两节已更新

历史：原 DeepSeek V4 Flash 直连（api.deepseek.com）因老徐在国内无法直连 Claude API 而采用；现已通过中转解决，~/.claude/ds-key 保留备查。旧的"DeepSeek-only / 无原生 Claude / Agent({model:opus})切Pro"全部作废。

更新 20260618（晚）：老徐校准两处。① BASE_URL 此前 settings.json 实际值是 `https://right.codes/claude`（无 -aws），本次改齐到 `https://right.codes/claude-aws`，与本记忆一致。② AUTH_TOKEN 轮换为新密钥（`sk-5035…` 开头，明文只在 settings.json env 段，不落记忆）。新端点+新密钥实测 HTTP 200、claude-opus-4-8 正常返回。

生效时机（实测 /proc/<pid>/environ 修正）：**改 settings.json 立刻对下一轮 claude 生效**——cc-connect 每起一轮 claude 都重读 settings.json env 注入。不需重开会话、不需重启服务。（早先误记为"当前会话仍跑旧凭据需重开"，已作废。）

隐患两条：① cc-connect.service 的 systemd unit `Environment=` 段焊着整套失效旧 DeepSeek 凭据（BASE_URL=api.deepseek.com / API_KEY=sk-4233… / model=deepseek-v4-flash），现被 settings.json 覆盖才没出事，属双源配置定时炸弹。② 旧 key sk-4233… 明文躺在 systemd unit 里，是泄露面。建议清理 unit 的 Environment 段，让 settings.json 成唯一源（改 unit 需 daemon-reload+重启，会断当前会话，待老徐定）。旧密钥 sk-2c02…（right.codes/claude 那把）也建议中转侧吊销。

## ⚠️ 20260619 端点抉择实锤（curl 亲测，别再听转述瞎切渠道）
**两个端点 + 两把 key 的真实关系：**
- `right.codes/claude-aws` 端点 ↔ key `sk-5035…`（暖春这台真实生效用这套）
- `right.codes/claude` 端点 ↔ key `sk-1302…`
- **key 和端点绑死、不可交叉**：claude-aws 端点配 sk-1302 → 403「API Key 不允许访问该渠道」；这正是 20260619 误以为"aws 被封"的真相——不是渠道封，是 key 不匹配渠道。**AWS 一直是通的**（实测 200/1.5-2.7s）。

**prompt caching 决定性实测（连发两次相同含 cache_control 的大 system prompt 看 cache_read）：**
- **AWS 端点 sk-5035：cache_read 能命中（2533 tokens）✅ 缓存机制透传、生效**
- **/claude 端点 sk-1302：两次 cache 恒为 0 ❌ 完全不支持 caching，每轮全量重算**

**结论：AWS 端点是两者里唯一支持 prompt caching 的，必须用 AWS（claude-aws + sk-5035）。** Claude Code 靠 caching 把 system prompt+16工具schema+历史走缓存不重算；无 caching = 每轮重算十几万 token = 发呆/慢/贵。这是"慢"的物理根源。⛔ 不要因为"/claude 是原生 msg_01 格式更可信"就切过去——只看指纹不看 caching 实测是瞎琢磨，一测缓存高下立判。AWS 唯一小缺陷：中转后端多节点、缓存命中靠运气（不跨节点共享），命中率打折但远胜无缓存。

**慢的另一半根源（与端点无关）：** cc-connect 会话槽位长跑不切，单 session history 堆积（s4 槽位曾 70 条/113KB），叠加无 caching 时雪上加霜。根治需清槽位 agent_session_id + 重启；`/clear` 只清 CC 显示层，cc-connect resume 指针不断。

**文档事实（CC 官方 prompt-caching，走 socks5 梯子抓）：** 缓存默认 5 分钟 TTL，每次命中免费刷新；改工具定义会让整个缓存失效；系统自动把 cache breakpoint 移到最后一个可缓存块、随对话增长前移。

## ⚠️ 20260620 暖春切回 DeepSeek V4 Pro（老徐拍板，opus 太慢太贵）
**根因复盘**：opus 在 right.codes 慢的真因——① `/claude-aws` 文档明标"响应较慢、小概率断流"(旧 settings.json 挂这条才慢)；② `/claude` 官方Max号池"仅可在CC客户端使用"，raw curl 测不出缓存(我一度误判它不缓存，已更正)；③ opus 输出 $25/M 贵且啰嗦。压测：opus 6-9s/次(aws偶发47s尖峰)，**deepseek-v4-pro 仅 2.3s/次**且 3/3 稳。
**最终配置（config.toml，cc-connect 真章）**：
- 端点 `https://right.codes/deepseek/anthropic`（DeepSeek Anthropic 格式，CC 直接能用）
- 模型全部 `deepseek-v4-pro`（主模型+agent选项+DEFAULT_SONNET+SUBAGENT 四处，⛔子agent必须一起改否则去deepseek端点要claude-sonnet会失败）
- key `sk-e209a403…`（right.codes，flash/pro/claude 多渠道通用，亲测）
- 价 $3/$6 每M（opus 是 $5/$25，pro 输出便宜 4 倍）
**right.codes 渠道-key 对应（实测）**：key 与端点不绑死，sk-e209 在 /claude、/claude-aws、/deepseek/anthropic 都认。之前以为"aws被封"实为旧 key sk-5035 权限问题。
**备份**：`~/.cc-connect/config.toml.bak.beforeds.20260620_104327`（opus版，回滚用）。
**待办**：settings.json 仍是旧 opus/claude-aws 残留（被 config.toml 盖过不生效），有空对齐消雷。

**应急回退 20260619（当前生效状态）**：right.codes 中转 + claude-aws 端点双双挂掉，老徐令暖春（春）回退 DeepSeek 直连保命。settings.json env 现状：BASE_URL=`https://api.deepseek.com/anthropic`、MODEL=`deepseek-v4-pro`（实测 HTTP 200 通）、子agent/sonnet=`deepseek-v4-flash`、TOKEN/API_KEY=ds-key（sk-4233…，`~/.claude/ds-key`）。切换前的 AWS 配置已备份到 `~/.claude/settings.json.bak.aws.*`，中转修好后用它切回 claude-opus-4-8。⚠️ DeepSeek 直连无 prompt caching，长会话 system prompt 每轮全量重传，成本高于 Claude 那套，属保命取舍。
