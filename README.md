# WANHE Global Ops & Account Environment Safety Kit · 跨境账号与网络环境防封自检工具箱

[![License: MIT](https://img.shields.io/badge/License-MIT-emerald.svg)](LICENSE)
[![Live Web Auditor](https://img.shields.io/badge/GitHub%20Pages-Live%20Auditor-09090b.svg)](https://wanhelove-max.github.io/wanhe-global-ops-env-kit/)
[![Scope](https://img.shields.io/badge/Scope-Claude%20%7C%20WhatsApp%20%7C%20TikTok%20%7C%20Soft--Router-2563eb.svg)](#)

> **Zero-network-request, open-source Cross-Border Account Hygiene & Network Environment Safety toolkit** built for developers, foreign-trade sellers, and social media operators using **Claude Pro/Max/API, WhatsApp Business, TikTok Shop/Live, X/IG, and US Apple ID**.  
> 面向 AI 重度开发者、外贸团队与跨境社媒运营的开源 **浏览器环境一致性自检 + 新号 72 小时冷启动防封打卡 + 软路由硬件多 WiFi 隔离规划 + 本地 OS 环境巡检 Python CLI**。

🔗 **在线免安装自检工具（GitHub Pages 纯本地运行，零网络请求/零上报）**: https://wanhelove-max.github.io/wanhe-global-ops-env-kit/  
🌐 **WANHE AI 官网（安心静默家宽 / TikTok 直播专线 / 软路由硬件一体化套餐）**: https://ai.wanhe.info/network-env/ · https://wanhe.info

---

## ✨ Why This Exists / 解决哪些高频封号痛点

Many cross-border accounts (**Claude Pro/Max**, **WhatsApp Business**, **TikTok Shop**, **Instagram / X**) are not suspended because of content — they are suspended due to **environment mismatch & noisy shared datacenter IPs**:

- **Claude Account Bans**: Logging in from high-fraud shared proxy nodes, frequent cross-country IP hops during coding sessions, or timezone/locale mismatch against billing region.
- **WhatsApp Business Bans**: New numbers firing bulk outbound messages on Day 1 from dirty datacenter IPs or switching exit cities mid-session.
- **TikTok 0-Views / Shadowban**: Datacenter ASN detection, DNS/WebRTC leaks, or multiple phones sharing one poorly configured software proxy.
- **Team Operations Chaos**: Staff forgetting to toggle proxy clients on phones/laptops → instant real-IP leak → multi-account linkage.

---

## 📦 What's Inside / 核心模块一览

| Module | Type | Purpose / 作用 |
| :--- | :---: | :--- |
| **`docs/index.html`** | Interactive Web App (GitHub Pages) | **3 合 1 零网络请求浏览器工具**：① 本地时区 / 语言 / UTC 偏移 / 屏幕与自动化特征一致性检测；② Claude / WhatsApp / TikTok / 美区 Apple ID 72 小时新号养号打卡（支持导出 Markdown）；③ 软路由多 WiFi 硬件隔离映射表与 IP 纯净度送检清单 |
| **`scripts/env_audit_report.py`** | Python CLI Automation | 零第三方依赖的本地操作系统环境巡检脚本：核对本机时区、语言 Locale、平台参数与目标地区（US/UK/DE/JP/SG）是否匹配，一键生成 Markdown 预检报告 |
| **`guides/claude-whatsapp-tiktok-ban-prevention.md`** | Open Playbook | 2026 Claude / ChatGPT / WhatsApp 外贸号 / TikTok 零播放 / 美区 Apple ID 安全登录避坑手册 |
| **`guides/soft-router-multi-wifi-isolation.md`** | Hardware Architecture Guide | 软路由硬件直连方案架构解析：手机连独立 WiFi / 电脑插网线即直连海外纯净网络，一机一 WiFi 物理级隔离如何彻底告别代理软件误关漏 IP |

---

## 🚀 Quick Start / 快速上手

### 1. 在线秒测本地浏览器环境一致性（无需安装）
直接打开 **[WANHE Global Ops Environment Auditor](https://wanhelove-max.github.io/wanhe-global-ops-env-kit/)**（纯前端本地读取，不向任何外部服务器发包）：
- 选择你的业务目标地区（美国美西 / 美东 / 英国 / 德国 / 日本 / 新加坡）
- 自动核对当前浏览器时区、语言首选项、UTC 偏移、WebDriver 标记是否存在环境割裂
- 规划软路由多设备 WiFi 隔离表并导出团队交付文档

### 2. 运行本地 Python 环境预检 CLI（零第三方依赖）

```bash
git clone https://github.com/wanhelove-max/wanhe-global-ops-env-kit.git
cd wanhe-global-ops-env-kit

# 检查本机系统时区/语言是否与 US (美国美西/美东) 业务环境冲突，并生成 Markdown 报告
python scripts/env_audit_report.py --region US

# 检查日本或英国业务环境，并输出 JSON 供自动化流水线集成
python scripts/env_audit_report.py --region JP --format json
```

---

## 🛡️ Software Proxy vs Pre-Configured Soft-Router Hardware

| Dimension | Shared Software Proxy | Dedicated Dual-ISP Residential | Managed Soft-Router Hardware (软路由直连方案) |
| :--- | :--- | :--- | :--- |
| **Ease of Use** | Install & toggle client on every device | Needs per-device proxy config | **Plug & Play — Connect WiFi / Ethernet directly** |
| **Leak Risk** | High (client crash / forgot to enable) | Medium | **Near Zero** — Gateway-level hardware routing |
| **Multi-Device / Live Team** | Messy & prone to linkage | Manual isolation required | **1 Device = 1 Dedicated SSID/Port Isolation** |
| **24/7 Maintenance** | Self-managed troubleshooting | Self-managed | **Managed 24/7 server & node monitoring** |

---

## 🔗 Related Open-Source Ecosystem by WANHE AI

- 🛠️ **[wanhe-ad-automation-kit](https://github.com/wanhelove-max/wanhe-ad-automation-kit)** — Meta/TikTok/Google Ads Automation, ROAS Watchdog & Compliance Kit ([Live Tools](https://wanhelove-max.github.io/wanhe-ad-automation-kit/))
- 🛡️ **[wanhe-global-ops-env-kit](https://github.com/wanhelove-max/wanhe-global-ops-env-kit)** — Cross-Border Account & Network Safety Auditor ([Live Tools](https://wanhelove-max.github.io/wanhe-global-ops-env-kit/))
- 🔐 **[wanhe-offline-2fa-vault](https://github.com/wanhelove-max/wanhe-offline-2fa-vault)** — Zero-Network Offline RFC 6238 TOTP 2FA Generator ([Live Tools](https://wanhelove-max.github.io/wanhe-offline-2fa-vault/))
- 📘 **[wanhe-ai-subscription-guide](https://github.com/wanhelove-max/wanhe-ai-subscription-guide)** — 2026 AI Subscription Selection, Stripe Decline & Anti-Ban Handbook
- 🎨 **[WANHE Studio](https://wanhe.info)** — Node-based AI Creative Canvas & 26+ E-Commerce Ad Visual Tools

---

## License
Released under the [MIT License](LICENSE). PRs and regional environment checklists are welcome!
