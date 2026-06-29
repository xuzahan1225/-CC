---
name: skills-created
description: 为老徐创建的两个 skill — workflow-planner 和 img-understand
metadata: 
  node_type: memory
  type: project
  originSessionId: c72e6477-34b8-4a90-9afa-22c22f42819f
---

- **workflow-planner** — Mermaid 思维导图/流程图/甘特图 + Markdown 表格 + TaskCreate
- **img-understand** — 图片理解 skill。cc-connect 飞书已确认支持图片转发 (✅ v1.3.2 Feishu images & files)
- **当前限制**: 模型跑 deepseek-v4-flash（纯文本），不支持多模态视觉输入。图片靠 tesseract OCR 提取文字来理解
- **改进方案**: 换 Claude Sonnet 4.6（原生支持图片理解）或确认 DeepSeek V4 Pro 是否支持视觉

**Why:** 老徐测试了 img-understand，发了一张火山方舟控制台截图，OCR 成功提取了菜单文字但模型无法直接"看懂"图片。
**How to apply:** 老徐再发图片时，用 tesseract OCR 提取文字作为 fallback；如需完整图片理解能力，建议切 Claude Sonnet。
