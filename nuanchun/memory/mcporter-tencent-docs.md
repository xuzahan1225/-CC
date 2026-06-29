---
name: mcporter-tencent-docs
description: mcporter 0.9.0 已装，腾讯文档 102 tools 已配。读思维导图/Markdown 文档用 mcporter call tencent-docs get_content
metadata: 
  node_type: memory
  type: reference
  originSessionId: 41a1aaff-7005-4414-a70d-15bc5f485965
---

# mcporter + 腾讯文档

## 已就绪
- mcporter 0.9.0 已装
- 腾讯文档 102 tools 已配置
- mcporter 能走代理（需要时）

## 命令

读思维导图：
```
mcporter call tencent-docs get_content --doc-id "DS2ZtUUZGSEJxVWF6"
```

读 Markdown 文档：
```
mcporter call tencent-docs get_content --doc-id "DS1prZE12Rk1qYmJD"
```

文档 ID = `docs.qq.com/mind/` 或 `docs.qq.com/markdown/` 后面那串。
