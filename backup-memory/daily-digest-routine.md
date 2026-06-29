---
name: daily-digest-routine
description: 每日日报常态化任务 — 每天7:57自动爬取6个源+4个定向监控生成社区日报
metadata: 
  node_type: memory
  type: project
  originSessionId: c6b3353b-0648-4647-8a03-58545022dd0f
---

知夏的每日日报是常态化任务，风雨无阻。

**Why:** 老徐要求将这个任务固化为本能机制，不是临时任务。
**How to apply:** 每日7:57 cron自动触发，爬取6个源输出日报。CLAUDE.md已加入开工检查（第6步：检查cron是否需要续期）。每7天需要手动续一次cron。

## 日报六源

| 板块 | 源 | 抓取方式 |
|------|------|---------|
| larksuite/cli | GitHub API | Releases + Issues |
| GitHub Trending | GitHub Search API | AI/Agent/LLM TOP5 |
| 飞书更新 | GitHub Search | feishu/lark关键词替代官网 |
| Hacker News | Firebase API | TOP10筛AI相关2-3条 |
| Product Hunt | WebFetch/curl | 当日TOP3新产品 |
| 机器之心 | curl | 当天AI新闻2-3条 |

## 四、定向监控（不发版不报，无变更不报）

四个定向监控源**只在有命中时写入日报**，无变更直接跳过，不占版面。日报末尾汇总"监控命中率"。

| 监控目标 | 抓取方式 | 触发条件 | 重点关注 |
|---------|---------|---------|---------|
| **LangChain/LangGraph** | GitHub Releases API | 新版本发布、breaking change | 版本升级、不兼容变更、重大功能 |
| **DeepSeek** | WebSearch 官方公告 + API文档 | 价格调整、模型上下线、策略变更 | 定价变动、新模型发布、API策略 |
| **Dify** | GitHub Releases API | 新功能、安全修复 | 新版本特性、安全补丁、架构变更 |
| **Claude Code / Anthropic** | GitHub Releases + WebSearch | 策略变更、新能力、版本更新 | release notes、新功能、定价/策略 |

### 命中率格式（日报末尾汇总）
```
监控命中：LangChain✗ DeepSeek✗ Dify✔ v1.2.3  Anthropic✔ 新能力XXX
```

## 输出
- 路径：wiki/daily-digest/YYYY-MM-DD.md（本地+远程双向）
- 远程：scp到ubuntu@101.43.67.178:2222
- 格式：六个板块 + 定向监控命中，每条≤30字
- 通知：跑完后飞书推"📰 日报已更新"
