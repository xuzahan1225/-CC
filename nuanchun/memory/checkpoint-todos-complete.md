---
name: checkpoint-todos-complete
description: 2026-05-26 三处 TODO 改造完成，待老徐/素问 SSH 验收 e2e_test.sh
metadata: 
  node_type: memory
  type: project
  originSessionId: 23fc48ea-55c3-48f9-a83c-7e07d6afdb51
---

## 状态：三处 TODO 改造全部完成，待验收

### 已完成
- **TODO①**: flow_processor.py + asyncpg PG 读写（见秋 `/opt/jianqiu/`）
- **TODO②**: agent.py generate → DeepSeek 真实调用（中枢容器）
- **TODO③**: 中枢消费后 `UPDATE semi_finished SET gate_status='consumed'`

### 关键文件路径
- agent.py（中枢容器内）: docker cp 自 `/opt/langgraph-server/agent.py`
- gate2.py（中枢容器内）: docker cp 自 `/opt/gates/gate2.py`
- flow_processor.py（见秋）: `/opt/jianqiu/flow_processor.py`
- 本地源代码: `wiki/synthesis/deploy/zhongshu/agent.py`
- 本地源代码: `wiki/synthesis/deploy/jianqiu/flow_processor.py`
- 端到端测试: `wiki/synthesis/deploy/e2e_test.sh`

### 容器部署警告
中枢容器的 agent.py 和 gate2.py 是 `docker cp` 注入的，`docker compose down` 会丢失。
恢复命令：
```
docker cp /opt/langgraph-server/agent.py langgraph-server-langgraph-server-1:/app/agent.py
docker cp /opt/gates/gate2.py langgraph-server-langgraph-server-1:/app/gate2.py
docker compose restart
```

### 下一步
1. 老徐或素问 SSH 中枢，跑 `e2e_test.sh`
2. 验证四站 gate_status 正确流转
3. 如全 PASS → 阶段五完成
4. 如需持久化容器修改 → 改 Dockerfile 重建镜像

**Why:** 老徐指令"先出草案，不改造"→素问审过草案→老徐"改完三处TODO"→暖春改完待验收。
**How to apply:** 新会话先读 hot.md，如素问回来验收则直接 SSH 亲验 e2e_test.sh。
