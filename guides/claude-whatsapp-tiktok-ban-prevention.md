# 2026 Claude / WhatsApp / TikTok / US Apple ID Anti-Ban Operations Playbook

> Practical, repeatable account hygiene SOPs for cross-border operators. Every rule below targets the #1 root cause of sudden bans: **inconsistent network reputation + aggressive day-1 behavior**.

---

## 1. Claude Pro / Max / Claude Code Anti-Ban Rules
1. **Never use shared public VPN or noisy datacenter exit nodes**: Anthropic aggressively scores IP ranges shared by thousands of users or automated scrapers.
2. **Lock one stable residential exit**: Avoid hopping from Los Angeles → Tokyo → London in the same week while using Claude Web or Claude Code CLI.
3. **Align payment & environment**: Avoid mixing high-risk prepaid cards with unstable IPs. Use clean billing methods (official gift/App Store recharge or verified payment methods) with a consistent IP region.
4. **Separate personal vs multi-seat team usage**: Do not share one Pro/Max cookie across 5 teammates in different cities simultaneously.

---

## 2. WhatsApp Business (Foreign Trade / 外贸号) 72-Hour Warm-Up SOP
- **Hour 0–24 (Silent Setup)**: Register on a clean, dedicated static IP matching the phone number's region (or consistent business country). Upload avatar, business description, and catalog; receive 2–3 real inbound messages from known contacts first.
- **Hour 24–48 (Natural Two-Way Chats)**: Keep replies organic and conversational. Avoid sending identical copy-pasted broadcast links to cold prospects who haven't saved your contact.
- **Hour 48–72 (Gradual Scale)**: Increase outreach slowly; keep block/report rate near zero by leading with value and asking permission before sending links or PDFs.
- **Golden Rule**: Never log out and switch exit countries on the same WhatsApp Business device.

---

## 3. TikTok Shop & Live Streaming 0-Views Diagnostic Checklist
When videos stall at 0–200 views or live streams lag/drop:
1. **IP ASN Check**: Check whether your exit IP is tagged as Hosting/Datacenter instead of ISP/Residential (`ipapi.is` / `Scamalytics`).
2. **SIM & Timezone Leakage**: Remove domestic SIM cards on dedicated TikTok phones, disable GPS location, and match device language + timezone to the exit IP city.
3. **Bandwidth & Jitter (Live Streaming)**: Shared proxies collapse during RTMP/OBS live push. Use dedicated high-bandwidth residential/live lines with isolated bandwidth guarantees.
4. **Hardware Isolation**: Bind **1 TikTok device → 1 dedicated WiFi SSID (via soft-router)** so staff can never accidentally switch back to office broadband.

---

## 4. US Apple ID Safety Rule (Critical!)
- **ONLY sign in inside the App Store** (tap top-right profile icon → Sign Out → Sign In with US Apple ID).
- **NEVER sign in inside iOS System Settings → iCloud / Find My iPhone**. Signing into iCloud with a third-party or shared Apple ID risks device Activation Lock.
- Always back up your own recovery email / 2FA secret when managing a personal long-term US Apple ID.
