---
name: proxy-config
description: SOCKS5 梯子配置，已通
metadata: 
  node_type: memory
  type: reference
  originSessionId: c72e6477-34b8-4a90-9afa-22c22f42819f
---

# SOCKS5 Proxy

- **地址**: `43.156.94.137:1080`
- **协议**: SOCKS5，无认证
- **由老徐提供，素问配置白名单** (2026-05-24)
- **状态**: ✅ 已通

## 用法

### curl
```bash
curl -x socks5h://43.156.94.137:1080 https://api.github.com/
```

### 全局代理
```bash
export ALL_PROXY=socks5://43.156.94.137:1080
export HTTPS_PROXY=socks5://43.156.94.137:1080
export HTTP_PROXY=socks5://43.156.94.137:1080
```

### 验证
```bash
curl -x socks5h://43.156.94.137:1080 -s --connect-timeout 10 \
  https://api.github.com/ -o /dev/null -w "%{http_code}"
# 返回 200 即通
```

### Python
```python
import os
os.environ["ALL_PROXY"] = "socks5://43.156.94.137:1080"
# requests / urllib 自动走代理
```
