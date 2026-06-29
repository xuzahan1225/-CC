# Prompt Engineering 社区观点全景调研

> 2026-06-02 · 知夏出品
> 涵盖普通用户 / 行业大咖 / 企业实践 / 官方指南 四个视角

---

## 一、普通用户视角

### Reddit 核心共识：短 Prompt 打败长 Prompt

最高赞 Prompt（400+ upvotes）只有三行：
> "Before responding, ask me any clarifying questions until you are 95% confident you can complete this task successfully."

**最火技巧：**

| 技巧 | 说明 |
|------|------|
| **角色扮演（Act as an Expert）** | 2026 年进化版：3 个意见冲突的专家组成辩论小组，暴露真实权衡 |
| **Few-shot** | 1-2 个高质量示例 > 10 个低质量示例 |
| **Chain-of-Thought** | 强推理任务有效；但 **GPT-5.5 / Claude 4.x 上不要用**（增加延迟无收益） |
| **单字反馈法** | 输出不好时回复"mid"（平庸），模型会 panic 重写 |
| **Don't Paradox** | 不要写"别太正式"，反而更正式。只写正向指令 |

**社区总结框架：**
- **CRTSE**：Context → Role → Task → Standards → Examples
- **KERNEL**：Keep simple → Easy verify → Reproducible → Narrow scope → Explicit constraints → Logical structure

**最常见困惑：**
1. 为什么越详细反而效果越差？—— 模型变强后过度细节成为噪声
2. 为什么同一 Prompt 每次输出不同？—— 概率性本质
3. 模型忽略中间部分指令 —— "Lost in the Middle" 现象

### 知乎
> "模型越来越聪明，不需要再为'让它听懂人话'而费力，但这不代表 Prompt 工程消亡。门槛在降低，天花板依然很高。"

学习路径：基础语法 → 语义控制 → 高级优化 → 自动化（RAG/Agent）

### 小红书（2025-2026）
痛点从"怎么让 AI 写出东西"转向**"怎么写出像真人写的东西"**。
热门技巧：角色扮演法、三层结构选题法、去塑料感（替代"首先/其次/最后"）

典型语录：
> "AI 是高速草稿机，人牢牢握着情绪开关、平台节奏和不可复制的真实皱褶。"

---

## 二、行业大咖视角

### Andrej Karpathy（OpenAI 联合创始人）

核心观点：
- **提议"上下文工程"替代"提示词工程"**："+1 for 'context engineering' over 'prompt engineering'"
- **LLM 是"模拟器"，不是"实体"**：不要问 AI"你怎么看"，因为根本没有"你"存在。正确方式："什么样的一群人适合探索这个话题？他们会怎么说？"
- **"锯齿状智能"**：LLM 在某些任务上表现超人，在简单问题上却失败（如 9.11 > 9.9）

### Greg Brockman（OpenAI 总裁）

认为 Prompt engineering **没有死，而是在演变**：
> "I actually think that in some aspects, prompt engineering may be more vibrant than before."

角色转变：从"老师"（详细分解任务）→ "监督者"（给高层次目标让模型自主执行）
挑战：验证更难了——"It just does things."

### Lilian Weng（前 OpenAI）

她的《Prompt Engineering》博客是社区最重要个人教程之一。
个人观点：
> "有些 prompt engineering 论文不值得写 8 页，因为技巧一两句话就能说清，剩下的只是跑 benchmark。"

### Andrew Ng（DeepLearning.AI）

课程评分 4.7/5，被称为"最好的入门课程"。
缺点是：不覆盖 CoT/RAG/Agent、太基础。

### Amanda Askell（Anthropic "Claude Whisperer"）

Time 100 最具影响力 AI 人物，年薪 $150K 的 Prompt 技能。
核心原则：
- **Prompting 是经验科学，不是规则手册**
- **清晰高于一切**——写 Prompt 的核心技能是把复杂想法提炼为清晰表达
- **把 AI 视为"聪明但有失忆症的新员工"**：明确说明想要什么、背景是什么、风格是什么

### "Prompt Engineering is Dead" 争论（2025-2026）

| 时间 | 事件 |
|------|------|
| 2025.06 | Shopify CEO + Karpathy 推"Context Engineering"概念 |
| 2025.06 | Gartner 宣布"prompt engineering is out" |
| 2025.09 | Anthropic 工程文章：瓶颈转向"配置上下文" |
| 2026.04 | Google I/O 弱化手动提示词，转向意图驱动 |

**共识（2026年已形成）：**
Prompt engineering 没有死——但瓶颈已经转移。
2023 年：一个好的措辞可以翻倍输出质量。
2026 年：真正瓶颈是 **你提供了什么上下文**，而不是你怎么措辞。

---

## 三、企业实践者视角

### 国内大厂

**字节跳动（Trae IDE）：**
- 80% 内部工程师使用，从"生成代码"升级为"交付软件"
- 核心理念：上下文工程——自动抓取需求文档/代码仓库/浏览器上下文

**阿里巴巴（百炼 + Qwen3-Coder）：**
- 多 Agent 架构（规划→编码→反思），简单需求 50% AI 开发
- 强调"从原理出发理解提示词如何影响输出"

**通用方法论：** "立角色 + 述问题 + 定目标 + 补要求"四步框架

### 硅谷企业

**Notion（2025 年 GPT-5 重构）：**
从"提示词链"转向"中央推理模型协调模块化子智能体"架构。

## Prompt Engineer 岗位：泡沫破裂

| 时间 | 薪资/热度 |
|------|---------|
| 2023 年高峰 | $200K-$335K，29% 公司计划招聘 |
| 2026 年 | $38K-$111K，降幅 60%+ |
| Microsoft 内部调查 | Promp Engineer = 2026 年第二不想要新职位 |
| Indeed 热度 | 从 144/百万降至 20-30/百万 |

**泡沫破裂原因：**
1. 模型变强了（GPT-5.4、Claude 4.x 自然语言即可）
2. 价值转移到更高层：RAG/Agent/工具调用/Prompt 缓存
3. 技能变成基本素养——相当于当年的"Excel 能力"

**真正赢家：** 领域专家 + AI 技能 + AI 系统工程师。
纯 Prompt 工程师是"桥梁职业"——时间窗口已关闭。

---

## 四、官方视角（OpenAI / Anthropic / Google / DeepSeek）

### OpenAI 官方指南（GPT-5.5，2026）

**核心转变：结果优先，而非过程优先**
> "Shorter, outcome-first prompts usually work better than process-heavy prompt stacks."

**7 条核心原则：**
1. 定义目标，而非过程
2. 不要直接迁移旧 Prompt（旧 Prompt 是给弱模型写的）
3. "必须/永远/绝不"只用于不可变规则
4. 设定检索预算（Stop Rules）
5. 区分事实与创意
6. 自验证
7. Preamble 减少感知延迟

**7 部分结构：** Role → Personality → Goal → Success Criteria → Constraints → Output → Stop Rules

**已淘汰的做法：**
- 逐步指令 → 只给目标+约束
- 推理模型上用 CoT → 增加延迟无收益
- 默认高 reasoning_effort → 从 none/low 起步

---

### Anthropic 官方指南（Claude 4.x）

**Breaking Change：** Claude 4.x 让旧 Prompt 技巧失效，成功率下降 30-40%。

**最重要的技术：XML 标签**
Claude 在大量 XML 数据上训练，XML 标签是原生格式。
效果：任务准确率 +23%，格式一致性 +41%，无关内容 -37%。

**6 大核心元素：**
1. Task Context（角色定义）
2. Tone & Confidence（语气）
3. Background Details（知识预加载）
4. Detailed Instructions（推理顺序）
5. Examples & Output Format（XML 标签）
6. Final Reminder（不要猜、引用证据）

**关键建议：** 好的 Claude 系统 Prompt 读起来像"短期合同"——清晰、有边界、易于检查。

---

### Google Gemini 官方指南

**核心框架：PTCF（Persona + Task + Context + Format）**
- 最小可行 Prompt：至少包含一个动词/命令

**独特主张：**
- **指令优先排序**：任务指令放在第一行，不要埋在第 2400 行
- **21 词规则**：有效 Prompt 平均约 21 个词
- **Power Prompt**（Gemini Advanced）：前缀 "Make this a power prompt"——Gemini 自动优化
- **对温度不降反升**：推荐保持 Temperature = 1.0，不同于 OpenAI 的 0

---

### DeepSeek 官方建议

**5W1H + 约束框架：** Role → Task → Context → Output → Verification

**核心技巧：**
- 结构化指令：完成率 +42%
- 角色绑定：准确率 68%→91%
- 上下文控制：使用 `<<Important>>` 标签
- CoT：算法设计正确率 53%→82%

**温度建议：** 代码/数学 0.2-0.5、通用写作 0.6-0.8、创意 0.8-1.0

---

### 四家官方对比

| 维度 | OpenAI | Anthropic | Google | DeepSeek |
|------|--------|-----------|--------|----------|
| 推荐格式 | Markdown 标题 | XML 标签 | 原始数据+指令 | 结构化 TAGPRIME |
| 对 CoT | 推理模型上不要用 | 推荐非推理模型 | 推理模型上不要用 | 内置 <think> |
| 温度立场 | 事实任务=0 | 无需特殊调温 | 保持 1.0 | 按任务 0.2-1.0 |
| 最特殊推荐 | 检索预算、自验证 | XML 标签、Prefilling | Power Prompt | 角色绑定 |

**四家共同趋势（2026）：**
1. 从逐步指令转向目标+约束驱动
2. 推理模型上不再需要显式 CoT
3. JSON Schema 结构化输出成标配
4. 指令优先排序（不要埋没在上下文中段）
5. Prompt 管理工具化、版本化、可测试化

---

*知夏 · 2026-06-02 · 来源：Reddit/知乎/OpenAI/Anthropic/Google/DeepSeek/GitHub 社区*
