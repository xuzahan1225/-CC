---
name: session-handoff-20260627-codex
description: 月儿 Windows Codex Desktop 安装+梯子全链路，kb-cc-test 未推进
metadata: 
  node_type: memory
  type: project
  originSessionId: 82f378d3-3ff0-4446-87e4-7049704fb7d3
---

# Session Handoff — 2026-06-27

## 本会话完成

### 月儿 Codex Desktop (Windows)
1. **Tailscale SSH 打通**: Nuanchun → Windows laptop (100.112.79.72), user=月儿
2. **SSH 排障**: 管理员组 `administrators_authorized_keys` 覆盖 `~/.ssh/authorized_keys` — 写入正确文件 + icacls 权限修复
3. **Codex Desktop 安装**: npm 安装 Node.js → `npm install -g @openai/codex` v0.142.2, API 走 right.codes
4. **中文界面**: 中文语言包需从 `ab.chatgpt.com` 下载 (OpenAI CDN 国内封) → 必须走梯子
5. **梯子全链路**: Windows 系统代理 → Nuanchun(100.113.121.28:8888 python proxy) → Singapore gost(100.114.201.57:1080 SOCKS5)
6. **新加坡节点入 Tailscale**: 绕过 IP 白名单防火墙，Tailscale IP 100.114.201.57
7. **开机自启**: codex-proxy.service(Nuanchun) + gost.service(Singapore) 都 Restart=always
8. **桌面快捷**: `Codex-ON.bat` (开代理+启 Codex) / `Codex-OFF.bat` (关代理)
9. **断网事故**: 系统代理 ON 但 proxy chain 断 → 全断网。用户手动 `inetcpl.cpl` → LAN 设置 → 取消代理恢复。教训: 关代理前先确认链条。

### 重要文件 (Windows)
- `C:\Users\月儿\.codex\config.toml` — openai_base_url = right.codes
- `C:\Users\月儿\.codex\auth.json` — API key
- `C:\Users\月儿\.codex\.env` — HTTP_PROXY / HTTPS_PROXY
- `C:\Users\月儿\Desktop\Codex-ON.bat` — 开代理+启动
- `C:\Users\月儿\Desktop\Codex-OFF.bat` — 关代理
- `C:\ProgramData\ssh\administrators_authorized_keys` — SSH 公钥

### 重要文件 (Nuanchun)
- `/opt/proxy.py` — HTTP→SOCKS5 转发, 监听 100.113.121.28:8888
- `/etc/systemd/system/codex-proxy.service` — 开机自启, Restart=always
- `/etc/apt/sources.list.d/ubuntu.sources` — 从 USTC 改回 HTTPS 官方源

### Codex ↔ 飞书 (未完成)
- 调研确认 cc-connect v1.3.3-beta.4 原生支持 Codex agent type
- Codex CLI 在 Nuanchun 测试通过 (right.codes → WebSocket 回退 HTTP → 正常返回)
- 用户**叫停并删除**了 Nuanchun 上的 Codex CLI
- 未完成: 飞书应用创建、cc-connect 项目配置

## 待完成 (月儿侧)
- [ ] 创建飞书机器人应用 (open.feishu.cn) → 拿到 App ID / Secret
- [ ] cc-connect Codex project 配置
- [ ] Codex Desktop 日常使用习惯: 开 Codex → 先 ON.bat, 关 Codex → OFF.bat 切断代理

## kb-cc-test 状态
- **未推进**。Phase 11 等待 session 记忆积累≥20条 (当前5条)。
- 无新提交，工作树干净。
- STATUS.md 断点续传: Phase 11, 等待条件。

**Why:** 月儿 Codex 安装跨 3 台机器 (Windows/暖春/新加坡), SSH/Tailscale/代理/NAT 多层排障。Codex 飞书方案已调研清楚但用户叫停。
**How to apply:** 新会话读 STATUS.md 断点续传节确认当前进度。如需继续飞书接入：创建飞书应用→cc-connect config 加 Codex project→重启 service。
