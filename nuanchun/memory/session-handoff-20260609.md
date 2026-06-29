---
name: session-handoff-20260609
description: 2026-06-09 会话交接：向量化v2完成，待老徐验收后启动③方案
metadata: 
  node_type: memory
  type: project
  originSessionId: ba00444c-f439-4000-bf19-341b35c840d7
---

# 2026-06-09 会话交接

**新会话第一优先读 STATUS.md 断点节。**

## ✅ 本次完成
- **向量化v2确认完成** — 940 vectors, bge-m3(1024d)→PGVectorStore
  - 数据库表: `wiki_knowledge_bge_m3_20260608`
  - 清洗 595文件 100%保留率
  - chunk_size=1000, overlap=200, 含中文标点分隔符
- STATUS.md 已更新（压缩历史，当前断点优先）
- hot.md 已更新

## ⏳ 待办（按优先级）
1. **老徐验收向量化结果** → 通过后写③方案 → 做③
2. **cc-connect 重启** — 跨多个会话未执行（config已配，`group_reply_all=false`）
3. **中枢公网SSH** — 110.42.244.9:2222 SDN拦截，需腾讯云侧排查
4. **Layer 3 开门** — 等素问二审确认

## 📌 重要上下文
- 中枢双Python环境：系统.local vs `/opt/xinghan/langgraph/.venv/`（生产）
- LangGraph 1.2.2 + SDK 0.3.15 锁定（1.2.3 yanked）
- Engine 部署在凛冬 `/opt/analysis_engine/`, crontab */15
- 飞书集成已搁置（老徐决策，待产线跑通再议）
- 知夏Dify已重建 v1.14.2，插件→DeepSeek→LangFuse 全链路通
- 素问 @mention 闸门搁置，待换框架时处理

## 关键文件
| 文件 | 用途 |
|------|------|
| `wiki/drafts/clean_docs.py` | 清洗脚本 |
| `wiki/drafts/vectorize_wiki_v2.py` | 向量化v2脚本 |
| `wiki/synthesis/knowledge-pipeline-v2.md` | 知识库流水线v2方案 |
| `wiki/synthesis/vector-knowledge-base-architecture.md` | 向量知识库架构 |

## 决策快照
- 四大家族角色: 仅 LangGraph API Server 需部署容器
- LangGraph版本锁定 1.2.2，等官修再升
- AI制造机=5张纸+四大家族

**Why:** 每次新会话需要快速恢复上下文，避免重新扫描STATUS.md全文。
**How to apply:** 新会话第一件事读 STATUS.md 断点节 + 本文件。
