---
name: review-standards-research
description: 凛冬 2026-06-01 GitHub 审核实践调研——8 维审查、严重性标签、LGTM 模式
metadata: 
  node_type: memory
  type: project
  originSessionId: e20d49cb-c74a-43e3-b45b-414ca92f3283
---

# 凛冬审核标准升级 — GitHub 调研成果

## 来源
调研了以下项目的审核实践：
- **google/eng-practices** — 谷歌工程实践（CL 作者指南 + 审查者指南）
- **Kubernetes Prow** — OWNERS 双门控体系（/lgtm + /approve）
- **mgreiler/code-review-checklist** — Michaela Greiler 博士 11 维度 50+ 检查项清单
- **OWASP ASVS** — 应用安全验证标准，17 类别 203 项
- **Django 补丁审查清单** — 官方文档审查标准
- **Sentry 性能审查** — 严重性分级矩阵
- **Reviewdog** — 差异感知自动化审查工具

## 关键采纳

### 1. 谷歌"不追求完美"哲学
只要 CL 能改善系统整体代码健康，审查者应倾向于批准。不完美 ≠ 返工。

### 2. 严重性标签体系
| 标签 | 来源 | 含义 |
|:----:|:----|:-----|
| 🔴 BLOCKER | 凛冬自定义 | 必须修，修完再审 |
| 🟡 ISSUE | 凛冬自定义 | 标记出来，素问决策 |
| ⚪ SUGGEST | Google Optional/Nit | 建议非强制 |
| ℹ️ FYI | Google FYI | 仅供参考 |

### 3. Kubernetes 双门控：/lgtm + /approve
凛冬只判断内容质量（/lgtm），素问做最终批准（/approve）。

### 4. 8 维审查（Google 8 维 + 凛冬安全+伦理扩展）
设计、功能性、复杂度、测试/验证、命名、文档、安全（红方9项）、伦理（AI偏见/数据隐私）

### 5. 性能审查严重性矩阵（Sentry 模式）
不是所有问题都要修——区分严重/高/中/低。

## 与飞书 v2.0 角色校准的关系
- "凛冬=哨兵，不出方案" → 仍有效。SUGGEST 标签是审查中的改进建议，不是提新方向。
- "凛冬审，素问批" → 与 /lgtm + /approve 双门控一致。
- 伦理审查维度是新增，v2.0 未覆盖。

## 实施日期
2026-06-01，写入 CLAUDE.md。
