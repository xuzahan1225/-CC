---
name: vision-setup
description: 暖春视觉能力安装记录 — Ollama + moondream，CPU-only，不替换 DeepSeek V4 Flash
metadata: 
  node_type: memory
  type: reference
  originSessionId: b04cb287-133f-496f-b89e-7c6f407346a0
---

# Vision Setup — Ollama + moondream

## 状态：✅ 已安装

暖春现在具备图片理解能力，通过本地 Ollama moondream 模型实现。

## 架构

```
图片路径 → base64 → POST http://localhost:11434/api/generate → 描述文本
```

- **主模型**：DeepSeek V4 Flash（不变，无视觉能力）
- **视觉模型**：moondream（via Ollama v0.24.0，CPU-only 推理）
- **模型大小**：1.7GB（828MB moondream + ~909MB 支撑 blob）
- **量化**：Q4_0
- **后端**：Phi2 + CLIP

## 调用方式

```python
import base64, json, urllib.request
with open('/path/to/image.png', 'rb') as f:
    b64 = base64.b64encode(f.read()).decode()
data = json.dumps({
    'model': 'moondream',
    'prompt': 'Describe this image',
    'images': [b64],
    'stream': False
}).encode()
req = urllib.request.Request('http://localhost:11434/api/generate', data=data, headers={'Content-Type': 'application/json'})
result = json.loads(urllib.request.urlopen(req).read())
print(result.get('response', ''))
```

## 局限

- CPU-only，推理较慢（数秒）
- 1B 参数模型，精度有限
- 不支持视频
- 不支持多图对比

## Skill

.claude/skills/img-understand/SKILL.md 已重写，使用 Ollama API 替代 Read tool。

## 安装记录

- 2026-05-28: Ollama v0.24.0 通过 SOCKS5 代理安装
- 2026-05-28: moondream 模型拉取完成（两个 blob：828MB + 909MB）
- 2026-05-28: 测试通过，能正确描述 UI 截图和流程图
- 2026-05-29: 分发到四个工位（中枢/知夏/见秋/凛冬），全部安装验证通过

**Why:** 老徐要求"装眼睛"看图，但不更换 DeepSeek V4 Flash 主模型。用本地视觉模型是最低成本方案。
**How to apply:** 用户发送图片时 → base64 编码 → POST Ollama API → 返回描述给用户。
