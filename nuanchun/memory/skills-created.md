---
name: skills-created
description: 为老徐创建的两个 skill — workflow-planner 和 img-understand（已升级为 Ollama moondream）
metadata: 
  node_type: memory
  type: project
  originSessionId: c72e6477-34b8-4a90-9afa-22c22f42819f
---

- **workflow-planner** — Mermaid 思维导图/流程图/甘特图 + Markdown 表格 + TaskCreate
- **img-understand** — 图片理解 skill。已升级：Ollama v0.24.0 + moondream（1.7GB，CPU-only 本地推理）。不再依赖 DeepSeek V4 Flash 的视觉能力。
  - 调用方式：base64 编码图片 → POST http://localhost:11434/api/generate → 返回描述
  - SKILL.md 已重写，使用 Ollama API 替代 Read tool
  - 已验证：能正确描述 UI 截图和流程图

**Why:** 老徐要求"装眼睛"看图，但不更换 DeepSeek V4 Flash 主模型。之前用 tesseract OCR 只能提取文字，现在 moondream 可以真正"看懂"图片内容。
**How to apply:** 用户发送图片时 → base64 编码 → POST Ollama API → 返回描述给用户。
