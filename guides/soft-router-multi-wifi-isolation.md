# Soft-Router Multi-WiFi Isolation Architecture · 软路由硬件直连与多设备隔离指南

> Why scaling cross-border teams move from software proxy clients to **pre-configured Soft-Router (SD-WAN) hardware**: zero client toggling, plug-and-play WiFi/Ethernet, and physical-layer isolation.

---

## 1. The Core Problem with Software Proxy Clients on Phones & PCs
1. **Human Error**: An operator restarts a phone or laptop, forgets to re-enable the proxy app, opens TikTok / WhatsApp / Claude, and immediately leaks their domestic office IP.
2. **App / OS Interference**: iOS background suspension kills VPN tunnels during standby; Windows proxy hooks conflict with Docker, Git, Claude Code CLI, or OBS Studio live streaming.
3. **Multi-Account Linkage**: Running multiple accounts through one local software client often shares DNS resolvers, WebRTC candidates, or overlapping exit IPs.

---

## 2. How Soft-Router Hardware Solves This at the Gateway Layer
A pre-configured soft-router sits directly between your office broadband and your dedicated work devices:

```text
[Office Broadband]
        │
        ▼
[Pre-Configured Managed Soft-Router Hardware]
   ├── WiFi SSID: OPS-US-01 (Bound to Static Residential IP #1) ──▶ TikTok Live Phone #1
   ├── WiFi SSID: OPS-US-02 (Bound to Static Residential IP #2) ──▶ WhatsApp Business Phone #2
   └── LAN Port 3 (Bound to Clean US ISP IP #3)               ──▶ Developer PC (Claude Code / BM)
```

### Operational Advantages
- **Plug & Play (像连家里普通 WiFi 一样简单)**: Phones connect to WiFi, PCs plug into Ethernet — no client software, no rule subscriptions, no proxy ports to configure.
- **Zero Accidental IP Leaks**: Even if a phone reboots or wakes from sleep, every packet exits through the assigned clean overseas gateway.
- **Full Compatibility**: Works seamlessly with Claude Code CLI, OBS TikTok Live, Shopify Admin, Meta BM, and iOS/Android native apps without proxy-bypass glitches.
- **24/7 Server & Line Health**: When paired with a managed service, node monitoring, failover tuning, and line maintenance happen upstream without interrupting daily operations.

---

## 3. Team Deployment Checklist
1. Label each physical device (Phone #1, PC #2) with its assigned SSID / LAN port.
2. Disable "Auto-Join" on your regular domestic office WiFi on dedicated overseas phones.
3. Verify each SSID's exit IP, timezone, and DNS leak status once during onboarding (use our [Live Environment Auditor](https://wanhelove-max.github.io/wanhe-global-ops-env-kit/)).
4. Document the mapping table in your internal ops handbook (you can export one directly from Tab 3 of the web tool).
