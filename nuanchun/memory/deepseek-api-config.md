---
name: deepseek-api-config
description: DeepSeek API 并发限制、user_id 隔离、Claude Code 环境变量配置
metadata: 
  node_type: memory
  type: reference
  originSessionId: 795b7a6d-eaa5-44aa-94e6-09d395c84778
---

## 并发限制（账号粒度，与 API Key 无关）

| 模型 | 并发限制 |
|------|---------|
| deepseek-v4-pro | 500 |
| deepseek-v4-flash | 2500 |

- 请求从发出到模型响应完成之间记为一个并发
- 超过并发限制返回 HTTP 429
- 扩容申请：https://trtgsjkv6r.feishu.cn/share/base/form/shrcnda9jNKvhyYr8xb843xLEzc（不增加额外费用）

## user_id 隔离

通过传递 `user_id` 参数实现同一账号下细粒度管理：
- 内容安全隔离
- KVCache 隔离（隐私管理）
- 调度隔离
- 普通用户：所有 `user_id` 合并计算并发限速
- 扩容后用户：每个 `user_id` 独立限速（pro=500, flash=2500），空 id 视为一个特殊 `user_id`
- `user_id` 正则：`[a-zA-Z0-9\-_]+`，最大 512 字符，不要包含隐私信息

### Anthropic 接口设置 user_id

```json
{
  "model": "deepseek-v4-pro",
  "messages": [...],
  "metadata": {"user_id": "your_user_id"},
  "max_tokens": 1024
}
```

Anthropic SDK:

```python
message = client.messages.create(
    model="deepseek-v4-pro",
    messages=[{"role": "user", "type": "text", "content": "Hello!"}],
    metadata={"user_id": "your_user_id"},
    max_tokens=1024
)
```

## 请求保活机制

- 非流式：持续返回空行
- 流式：持续返回 SSE keep-alive 注释（`: keep-alive`）
- 10 分钟后未开始推理则关闭连接

## Claude Code 环境变量配置

```bash
export ANTHROPIC_BASE_URL=https://api.deepseek.com/anthropic
export ANTHROPIC_AUTH_TOKEN=<DeepSeek API Key>
export ANTHROPIC_MODEL=deepseek-v4-pro[1m]
export ANTHROPIC_DEFAULT_OPUS_MODEL=deepseek-v4-pro[1m]
export ANTHROPIC_DEFAULT_SONNET_MODEL=deepseek-v4-pro[1m]
export ANTHROPIC_DEFAULT_HAIKU_MODEL=deepseek-v4-flash
export CLAUDE_CODE_SUBAGENT_MODEL=deepseek-v4-flash
export CLAUDE_CODE_EFFORT_LEVEL=max
```
