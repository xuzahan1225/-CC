---
name: session-handoff-20260527
description: 2026-05-27 新会话交接 — 飞书方案等二审 + 部署TODO待验收 + gate2修bug
metadata:
  node_type: memory
  type: project
  originSessionId: current
---

# Session Handoff — 2026-05-27

## 当前状态：两条线并行，均在等待环节

### 线A：飞书集成方案（等素问二审）
- 方案 `wiki/synthesis/feishu-integration-plan.md` 已重构完成
- "生态能力全景"章节已按 官方能力→社区模式→产线对号→格式决策 四步重组
- 素问审后要求补四项内容，已全部完成：
  1. 陪审团四站汇总判定卡（Bitable jury_verdict + 全局卡片）
  2. 两轮轮岗标注流程（A1B2C3D4→汇总→A2B3C4D1→diff）
  3. 每站启动读群历史（CLAUDE.md + 5.7 启动规则）
  4. 交互原则四条（结论先行/颜色即语言/按钮代替打字/链接代替内容）
- ⛔ 阻塞：凛冬/见秋的 lark-cli 安装报 EACCES 权限错误（npm global install 无 sudo）
- 等素问二审通过 → 进入阶段一施工

### 线B：部署 TODO 改造（待亲验）
- 三处 TODO 改造全部完成，已提交 `38cfba49`
- TODO①: flow_processor.py + asyncpg PG 读写（见秋 `/opt/jianqiu/`）
- TODO②: agent.py generate → DeepSeek 真实调用（中枢容器内）
- TODO③: 中枢消费后 `UPDATE semi_finished SET gate_status='consumed'`
- 端到端测试脚本: `wiki/synthesis/deploy/e2e_test.sh`
- ⚠️ 容器内 agent.py 和 gate2.py 是 docker cp 注入的，`docker compose down` 会丢失
- 等老徐或素问 SSH 中枢跑 e2e_test.sh 验收

### 线C：gate2 bug 修复（已提交）
- `594f9e31` — placeholder patterns 误伤代码括号，已收紧正则

## 关键路径
| 文件 | 位置 |
|------|------|
| 飞书集成方案 | `wiki/synthesis/feishu-integration-plan.md` |
| 飞书 UX 标准 | `wiki/synthesis/feishu-ux-standard.md` |
| lark-cli 调研 | `wiki/synthesis/larksuite-cli-discovery.md` |
| 部署方案 v5 | `wiki/synthesis/deployment-execution-plan.md` |
| 端到端测试 | `wiki/synthesis/deploy/e2e_test.sh` |
| 中枢 agent.py（本地 src） | `wiki/synthesis/deploy/zhongshu/agent.py` |
| 见秋 flow_processor.py（本地 src）| `wiki/synthesis/deploy/jianqiu/flow_processor.py` |
| workshop 武器包 | `raw/community/` |

## 服务器清单
| 名称 | IP | 角色 |
|------|-----|------|
| 中枢 | 110.42.244.9:2222 | LangGraph Server (Docker) + Gate |
| 数据库(暖春本机) | 101.43.67.178:2222 | PG + Redis |
| 知夏 | 124.221.93.91:22 | ⚠️ 不是旧IP |
| 凛冬 | 124.223.59.128:22 | lark-cli EACCES 待修 |
| 见秋 | 124.221.134.136:22 | flow_processor 部署位 |

## 恢复命令
```bash
# 中枢容器注入（docker compose down 后恢复）
docker cp /opt/langgraph-server/agent.py langgraph-server-langgraph-server-1:/app/agent.py
docker cp /opt/gates/gate2.py langgraph-server-langgraph-server-1:/app/gate2.py
docker compose restart
```

## 尚未提交的改动
git status 显示大量 M 状态 wiki/drafts/ 文件（200+），这是上次 wiki 编译的产出变更，尚未提交。新会话先确认这些是否要提交。

## 新会话启动建议
1. 先读 `wiki/hot.md` → 快速了解当前焦点
2. 读此 handoff → 了解上下文
3. 读 CLAUDE.md → 项目完整规则
4. 检查飞书群最新消息（素问可能已回复二审意见）
5. 如素问指令继续 → 优先推进二审通过的线
