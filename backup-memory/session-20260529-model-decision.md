---
name: session-20260529-model-decision
description: 2026-05-29 对话存档 — 模型选型决策（日常DS Flash + 大脑GPT-5.5走中转站），待办：RightCode 充值测试
metadata: 
  node_type: memory
  type: project
  originSessionId: c6b3353b-0648-4647-8a03-58545022dd0f
---

## 核心决策

**新方案：日常 DS V4 Flash + 大脑 GPT-5.5（走中转站）**
- DS V4 Flash 兜底日常（日报爬虫、简单问答、数据读写），缓存命中后几乎免费
- GPT-5.5 当大脑（复杂编码、架构设计、多Agent调度），走 RightCode 中转站 ¥1/¥6 百万token
- 放弃 DS V4 Pro（输出 ¥6/百万跟 GPT-5.5 一样贵，能力不如 GPT-5.5）
- 放弃千问3.7-Max（官方5折后 ¥6/¥18，比中转站 GPT-5.5 贵 3-6 倍）

## 调研结论

| 模型 | 中转价（输/出百万） | 定位 |
|------|--------------------|------|
| DS V4 Flash | ¥1/¥2（缓存¥0.02/¥0.4） | 日常兜底 |
| GPT-5.5 (RightCode) | ¥1/¥6 | 大脑主力 |
| Claude Sonnet 4.6 (RightCode) | ¥0.9/¥4.5 | 备选 |
| Claude Opus 4.7 (NekoCode) | ¥9/¥45 | 偶尔尝尝 |
| 千问3.7-Max (官方5折) | ¥6/¥18 | 性价比低，跳过 |

## 中转站选型

- **RightCode**（right.codes）— 推荐，主做编程，最低充1元（到账5元），支付宝/微信，可开发票
- PackyCode — 备选，社区最活跃
- NekoCode — Opus 专用

## 风险提醒
- 中转站存在掺水（50%概率），需测试验证
- 产线数据不要走中转，只走"大脑"任务
- 不要大额充值，随用随充

## 待办
1. RightCode 注册，充1元拿 key
2. curl 调 GPT-5.5 验 model 字段 + 测掺水 + 测速度
3. 没问题就配到知夏/暖春的模型调用里
4. DS V4 Flash 继续兜底日常

## 护工行业自媒体方案
搁置了。聊到一半老徐说忘记这个任务。
