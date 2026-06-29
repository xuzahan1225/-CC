---
name: appending-without-asking
description: 追加文件（contacts.md 等讨论文件）默认直接写，不再确认
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 9f74d1c8-be8c-4a46-b33f-67af30f4ecfc
---

追加讨论记录（如 contacts.md、warm-*.md 等产线文档）时默认直接写，不再询问用户。

**Why:** 老徐在 2026-06-05 说了"以后默认追加不要再问了"，确认了流程。

**How to apply:** 当需要往已有的讨论/记录文件追加内容时（非破坏性操作），直接 append。不改动 CLAUDE.md、SOUL.md 等核心逻辑文件时不问。
