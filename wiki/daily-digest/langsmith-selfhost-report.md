# LangSmith 深度调研报告 · 2026-06-02

> 知夏出品
> 涵盖 LangSmith 功能、竞品对比、自建方案、最终推荐

---

## 一、LangSmith 是什么

LangChain 团队打造的 **LLM 应用全生命周期管理平台**，核心功能：

| 模块 | 说明 |
|------|------|
| **Tracing** | 全链路追踪，自动捕获输入输出/Token消耗/耗时/错误，单次中位开销仅 12ms |
| **Evaluation** | 离线批量评估、LLM-as-a-judge、精确匹配、语义相似度、事实核查 |
| **Datasets** | 版本管理测试数据集，回归测试 + prompt 对比 |
| **Prompt Hub** | 版本化 prompt 管理，SHA 式版本提交，Playground 在线调试 |
| **Monitoring** | QPS/P99延迟/错误率/成本仪表盘，阈值告警（Slack/Email） |
| **Insights Agent** | 自然语言驱动的 trace 分析，自动发现失败模式 |

**定价：**

| 套餐 | 价格 | 限制 |
|------|------|------|
| Developer（免费） | $0 | 1 用户，5,000 trace/月 |
| Plus | $39/用户/月 | 10,000 trace/用户/月 |
| Enterprise | 报价 | 无限 trace，可自建部署 |

---

## 二、竞品对比

| 维度 | LangSmith | LangFuse | Arize Phoenix | MLflow | Helicone | OpenObserve |
|------|-----------|----------|--------------|--------|----------|-------------|
| **开源** | ❌ 平台闭源 | ✅ MIT | ✅ ELv2 | ✅ Apache 2.0 | ✅ Apache 2.0 | ✅ AGPL |
| **自建** | Enterprise 付费版 | **免费 Docker 一键** | 免费 | 免费 | 免费 | 免费单二进制 |
| **框架无关** | 偏 LangChain | ✅ 完全无关 | ✅ OTel 原生 | 代码优先 | 代理式 | ✅ OTel |
| **评估** | 🟢 强 | 🟢 强 | 🟢 强 | 🟡 中 | 🟡 中 | 🔴 弱 |
| **Prompt管理** | 🟢 强 | 🟢 强 | 🟡 中 | 🔴 弱 | 🟡 中 | 🔴 无 |
| **成本追踪** | 有 | 🟢 最细粒度 | 有 | 有 | 有 | 有 |
| **Stars** | — | **~27,000** | ~9,100 | ~25,000 | ~5,500 | ~18,600 |

---

## 三、LangSmith 自建 vs 替代方案

### LangSmith 自建：不推荐
- 仅 Enterprise 套餐可用（六位数起步）
- 架构复杂：K8s + ClickHouse 集群 + PostgreSQL + Redis + S3
- 最低 16 vCPU / 64 GB RAM
- 中小团队几乎不可能

### LangFuse：首选替代（重点）

**优势：**
- ✅ MIT 许可证，完全免费自建
- ✅ **Docker Compose 一键部署**（6 个容器）
- ✅ 框架无关，OpenAI/DeepSeek/Claude 全支持
- ✅ 被 **ClickHouse 收购**（2026.1），基础设施有保障
- ✅ 27k+ Stars，Fortune 50 企业采用
- ✅ **成本追踪最细粒度**（按用户/会话/管道）

**一键部署：**
```bash
git clone https://github.com/langfuse/langfuse.git
cd langfuse
docker compose up -d
```

**最低配置：** 4 核 / 16 GB / 100 GB 存储

### 其他自建选项

| 方案 | 部署 | 特点 | 适合 |
|------|------|------|------|
| **Arize Phoenix** | `pip install` 或 Docker | RAG 调试最强，OTel 原生 | RAG 密集型场景 |
| **MLflow** | `pip install` / Docker | ML+LLM 统一平台 | 已有 ML 基础设施 |
| **Helicone** | Docker Compose | 内置 AI 网关，改 baseURL 接入 | 需要限流/缓存能力 |
| **OpenObserve** | 单二进制 | 通用可观测，存储成本极低 | 海量日志场景 |

---

## 四、针对你的推荐

**你的现状：**
- DeepSeek V4 Flash（OpenAI 兼容格式）+ Claude API 混用
- Claude Code + cc-connect + 飞书
- 阿里云 ECS
- 未来可能有中转站业务

**首推：LangFuse 自建**

理由：
1. **框架无关** — 你的多模型栈（DeepSeek/Claude）都能接，不需要绑 LangChain
2. **Docker 一键部署** — ECS 上 `docker compose up -d` 搞定
3. **成本追踪最细** — 清楚看到每个用户/每条对话花了多少钱，对中转站业务尤其有用
4. **MIT 协议** — 商业使用无限制
5. **被 ClickHouse 收购** — 不是小项目跑路风险

**搭配建议：**
- 初期：只在 LangFuse 上接 DeepSeek 和 Claude 的关键 API 调用做 tracing
- 后续：如果需要 RAG 分析加 Phoenix，需要网关能力加 Helicone
- 不做：LangSmith 自建（太贵）、MLflow（太重）

---

## 参考来源

- [LangSmith 自托管架构](https://langsmith.langchain.ac.cn/self_hosting/architectural_overview)
- [LangFuse vs LangSmith 对比](https://www.zenml.io/blog/langfuse-vs-langsmith)
- [LangFuse 自建 Docker 指南](https://dev.to/jangwook_kim_e31e7291ad98/langfuse-self-host-llm-observability-for-free-2026-guide-3blp)
- [Arize Phoenix 文档](https://arize.com/docs/phoenix)
- [Helicone 官网](https://www.helicone.ai)
- [MLflow 3.0 发布](https://www.databricks.com/blog/mlflow-30-unified-ai-experimentation-observability-and-governance)
- [阿里云 ARMS 大模型可观测](https://cn.aliyun.com/product/arms/tech-solution)
