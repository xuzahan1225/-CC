---
name: glm-cache-findings
description: GLM-5.2不启用上下文缓存，glm-4.6命中——烧钱根因与切模型决策的铁证
metadata: 
  node_type: memory
  type: project
  originSessionId: 1ed63ca3-efa1-4360-8a23-a3acf052f721
---

2026-06-24 老徐问"几句话烧12块为什么"。闭环排查到根因：**glm-5.2 模型本身不启用智谱上下文缓存**，跟 key/端点/CC header 都无关。

**铁证（对照实验，同key同system 7800token）**：
- `/api/anthropic` + glm-5.2：cache_read_input_tokens 3次全0（含15s长间隔）
- `/api/anthropic` + glm-4.6：第3次命中 cache_read=7808（input降到4）✅
- `/api/paas/v4` + glm-4.6：第2次起命中 cached_tokens=7808 ✅
- `/api/paas/v4` + glm-5.2：3次全0
- glm-4-flash：cached_tokens 字段缺失（flash系列不参与缓存）

glm-4.6 命中后延迟从 50s→9s，命中部分按标准价50%计费。glm-5.2（2026-06-13发布）太新，智谱文档写"支持GLM-5.2缓存"但功能实际未上线。

**之前我误判链**（老徐批评"巧妙避开问题"）：单测glm-5.2不命中→误以为"端点不支持/key不支持/CC的x-anthropic-billing-header污染前缀"。对照组glm-4.6一上来就推翻所有假设。教训：**排查缓存必须做模型对照实验，别单点下结论。** GitHub ccr#1343讲的header污染是真实存在但不是本案主因。

**决策（已落地）**：知夏日常模型 glm-5.2→glm-4.6（缓存命中省钱省时），glm-5.2保留为OPUS（重任务`/model opus`切回）。三份settings + cc-connect config.toml 全部统一。直连/api/anthropic端点不用回代理路线（已验证glm-4.6在该端点命中）。

**还待办**：CC升级2.1.172→2.1.187（修第三方auto-compact回归，需老徐sudo）；EFFORT_LEVEL=max仍在（reasoning模型拉满思考烧钱，待降）；全队推广等知夏验证完。关联 [[glm52-direct-connect]] [[session-20260614]]。
