---
name: session-handoff-20260531-dify-rebuild
description: 知夏 Dify v1.14.2 重建完成：插件→DeepSeek→LangFuse 全链路已通。新对话验收
metadata: 
  node_type: memory
  type: project
  originSessionId: 41a1aaff-7005-4414-a70d-15bc5f485965
---

# Session Handoff 2026-05-31 — Dify 重建完成

## 背景
Docker volume 迁移后数据库丢失，需要重建 Dify 产线助手 app。之前安装的 openai_api_compatible 插件虽在 daemon 中运行，但未关联 tenant。

## 完成的工作
1. **上传并安装 openai_api_compatible 插件** — 从 daemon 存储复制 .difypkg → POST /upload/pkg → POST /install/pkg，绕过无互联网的 marketplace 限制
2. **创建 DeepSeek 模型凭证** — 通过 POST /models/credentials 配置：endpoint_url=https://api.deepseek.com/v1，context_size=65536，mode=chat
3. **设置 app model config** — POST /apps/{id}/model-config 配 deepseek-chat
4. **启用 LangFuse tracing** — 关键修复：trace_app_config 表有记录但 apps.tracing 字段未设。执行 UPDATE 后链路才通

## 当前状态
- **知夏** (124.221.93.91): Dify 全容器运行，产线助手 app 使用 deepseek-chat
- **凛冬** (124.223.59.128:3000): LangFuse v3.175.0，已有 traces（含最新 message trace）
- SSH 用户: ubuntu@124.221.93.91（key auth, port 22）

## Dify 关键信息
| 项目 | 值 |
|------|-----|
| 登录邮箱 | admin@xinghan.com |
| 密码 | Nuanchun2026!! |
| 产线助手 app_id | c730b6cd-cda4-4971-a1c5-75cd4c53af8a |
| API Key | app-t2Iq6HV107xcmHBE85LCp1xS |
| DeepSeek Key 路径 | ~/.claude/ds-key on 暖春, /tmp/ds-key on 知夏 |
| Provider | langgenius/openai_api_compatible/openai_api_compatible |
| LangFuse host | http://124.223.59.128:3000 |

## 注意
- apps.tracing 字段必须设才会发送 trace，光设 trace_app_config 表不够
- 插件安装需要两步（upload → install），不能只调用 install
- 数据库连接：docker exec docker-db_postgres-1 psql -U postgres -d dify

## 后续
新会话验收：确认 Dify API 调用 → DeepSeek 响应 → LangFuse trace 完整闭环。产线集成按 deferred-enterprise-items 推进。
