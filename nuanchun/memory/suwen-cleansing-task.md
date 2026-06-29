---
name: suwen-cleansing-task
description: 素问自建训练成果清洗任务——5载体提取进度与最终边界，跨会话续接用
metadata: 
  node_type: memory
  type: project
  originSessionId: 03b8b00d-fc7b-429c-bae2-a3fcb492b559
---

# 素问自建成果清洗任务（进行中）

**任务本质**：把老徐训练成果从素问5载体(skill/闸/cron/soul/memory)中清洗提取，拼成「老徐工作方式+要求」。素问机器=`ubuntu@111.229.210.33`(sudo)→agentuser，家目录 `/home/agentuser/.hermes`。

**老徐定的阶段**(循序渐进，不可跳步)：
- **阶段0 清洗**(✅已完成)：把全部自建提取出来，与上游分干净，告诉他"就这些"
- 阶段1：拆解soul文字/工作方式并分类
- 阶段2：精简/总结/去重
- 阶段3：社区有更成熟的就换社区的

**⛔铁律**：老徐骂过跳步(见skill `answer-what-is-asked`)。一步一步，当前步不碰后面。

## 阶段0 最终边界（已定死）—— 见 [[model-routing-confirmed]] 同机
- **skill**：493自建(496个SKILL.md剔4个`adapted from obra/superpowers`+MIT：test-driven-development/requesting-code-review/writing-plans/systematic-debugging)。整窝排除`.codex`(133)+`hermes-agent`(73)。顶层66目录(11个`_NN`域+55散落)
- **闸**：5个手搓gate脚本(`.hermes/scripts/`)：cc_review_gate/gate2_check/exit_gate_check/behavior_audit/wife_hard_gate。本体guardrails不算
- **cron**：10个任务(`.hermes/cron/jobs.json`)：审闸×2/审行为/催日记/日志/快照/KB体检/备份
- **soul**：4版本谱系(按完整度)：`SOUL.md.bak.20260428`=**17263B祖版最全**(30进化铁律+8强制规则A-H+知夏精华+配置锁) > `archive/SOUL.md`6920B > 当前`SOUL.md`1618B索引版 > `suwen-soul-codex.md`1987B。⚠️我反复记错大小，最终实锤祖版是17263B不是6920B。其他角色SOUL(知夏v2.1-2.3/见秋/建工/憨憨)算成果非本尊
- **memory**：`MEMORY.md`3627B+`USER.md`3486B(老徐画像金矿)+分层8文件(episodic1/semantic4/personal1/working2)

## ⭐任务真目的(校准后,别再跑偏)
不是"修素问agent"，是**从5载体萃取"老徐这个人"**(思维/做事方式/要求)，拼成可迁移的"老徐OS"画像，终极用社区最佳实践升级它。素问只是容器之一。**以老徐为中心**：每条贴标签【核】老徐内核(进画像) vs 【器】素问机制(工具设定,剔出)。

## ✅ 任务完成(2026-06-19)
5载体全部萃取完毕,合并成「老徐OS」画像,已发飞书文档。
- 飞书文档: https://feishu.cn/docx/DCT1djrrNo52fKxgJ1IcKHncnwg (老徐已有full_access)
- 交付物存档: `素问:/home/agentuser/.hermes/_cleansing/soul/` (SOUL-拆解分类/老徐内核萃取/老徐OS-最终画像/v0428祖版)
- 核心成果:**老徐OS核心七律**=求真/睁眼看外面/彻底/顺序与闭环/诤友/答所问/分寸 + 事业框架(第二大脑/五层OS/五壁垒/身份进化)
- 飞书发文技术路径:暖春自己的app凭据(cli_a95a…)拿tenant_access_token→docx/v1/documents创建→blocks批量插入→permissions分享openid。本机直连open.feishu.cn可用,lark-cli在数据库服务器(101.43.67.178:2222)暖春无权限不走那条
**下一步(老徐定的终极阶段3)**:社区有比老徐更成熟的工作方式就用社区的升级它(如核心七律某条对标Reflexion/ReAct等社区方法论)。等老徐发话。
