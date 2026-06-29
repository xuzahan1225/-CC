---
name: checkpoint-phase2-20260525
description: 阶段一完成，阶段二进行中 — LangGraph API Server 已构建镜像，卡在 license key
metadata: 
  node_type: memory
  type: project
  originSessionId: c9587ee2-174f-4eab-b7a3-3a9657a773cd
---

# Checkpoint: 2026-05-25 晚

## 已完成

### 阶段一：打地基 ✅（素问已验收）
- [x] 数据库建库建用户（langgraph 库 + lguser，密码 `lg_temp_2026_first`）
- [x] 中枢装 Docker 29.5.2 + Compose v5.1.4（腾讯云镜像源）
- [x] 网络打通（中枢 10.0.4.16 ↔ 数据库 10.0.4.12，同 VPC 同子网）
- [x] 防火墙（DB 开 UFW + DOCKER-USER，只放行中枢 IP）

### 阶段二：装设备（进行中）
- [x] 项目目录 `/opt/langgraph-server` 创建
- [x] `langgraph.json`、`agent.py`、`docker-compose.yml`、`.env` 全部就位
- [x] `langgraph-cli 0.4.26` 已安装（uv tool install）
- [x] Docker 镜像 `xinghan-langgraph:latest` 构建成功（基于 `langchain/langgraph-api:3.11`）
- [x] PG 扩展已手动创建：`btree_gin`、`ltree`、`pg_trgm`
- [x] PG 连通 ✅、Redis 连通 ✅、Go 核心服务启动 ✅
- [ ] ❌ **卡住：License 验证失败** — 需要 `LANGSMITH_API_KEY` 或 `LANGGRAPH_CLOUD_LICENSE_KEY`

## 明天继续的条件
开新会话后，先读 hot.md → 找到这个 checkpoint，然后：

1. 素问/老徐决定：提前阶段三注册 LangSmith 拿 API Key，还是提供现有 license key
2. 拿到 key 后配进 `/opt/langgraph-server/.env` 和 `docker-compose.yml`
3. `docker compose up -d` 重启
4. 验证 `/health` 和检查点读写
5. 跑 `verify-deploy.py`
6. 汇报素问进入阶段三

## 关键技术细节
- DB_HOST 用内网 IP `10.0.4.12`（不是公网 101.43.67.178）
- 镜像构建命令：`langgraph build -t xinghan-langgraph:latest`（在 `/opt/langgraph-server/` 目录）
- 密码文件 `.env` 权限 600，属主 root
- `langgraph-cli` 路径：`/home/ubuntu/.local/bin/langgraph`
- 容器端口 `127.0.0.1:2024:8000`（不暴露公网）
- Redis URI: `redis://10.0.4.12:6379/0`
- PG URI: `postgres://lguser:lg_temp_2026_first@10.0.4.12:5432/langgraph?sslmode=disable`

## 相关文件
- 执行方案：`wiki/synthesis/deployment-execution-plan.md`
- 项目目录：`/opt/langgraph-server/`
- 记忆索引：`memory/MEMORY.md`
