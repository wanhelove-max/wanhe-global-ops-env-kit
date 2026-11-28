#!/usr/bin/env python3
"""
WANHE Global Ops Local Environment Consistency Auditor (Stdlib Only)

Audits local OS timezone, UTC offset, system locale, and basic environment hygiene
against a target cross-border business region (US, UK, DE, JP, SG) without making
external network requests. Outputs Markdown or JSON.
"""

from __future__ import annotations

import argparse
import datetime
import json
import locale
import os
import platform
import sys
import time
from typing import Dict, List, Any

REGION_PROFILES: Dict[str, Dict[str, Any]] = {
    "US": {
        "name": "United States (US West / US East)",
        "utc_offsets_hours": [-8.0, -7.0, -6.0, -5.0, -4.0],
        "expected_locales": ["en_US", "en-US"],
        "tz_hints": ["America/Los_Angeles", "America/New_York", "America/Chicago", "Pacific", "Eastern"],
    },
    "UK": {
        "name": "United Kingdom (London)",
        "utc_offsets_hours": [0.0, 1.0],
        "expected_locales": ["en_GB", "en-GB"],
        "tz_hints": ["Europe/London", "GMT", "BST"],
    },
    "DE": {
        "name": "Germany (Frankfurt / Berlin)",
        "utc_offsets_hours": [1.0, 2.0],
        "expected_locales": ["de_DE", "de-DE", "en_GB"],
        "tz_hints": ["Europe/Berlin", "CET", "CEST"],
    },
    "JP": {
        "name": "Japan (Tokyo)",
        "utc_offsets_hours": [9.0],
        "expected_locales": ["ja_JP", "ja-JP", "en_US"],
        "tz_hints": ["Asia/Tokyo", "JST"],
    },
    "SG": {
        "name": "Singapore",
        "utc_offsets_hours": [8.0],
        "expected_locales": ["en_SG", "en-SG", "en_US"],
        "tz_hints": ["Asia/Singapore", "SGT"],
    },
}


def get_local_utc_offset_hours() -> float:
    now = datetime.datetime.now().astimezone()
    offset = now.utcoffset()
    if offset is None:
        return 0.0
    return round(offset.total_seconds() / 3600.0, 2)


def get_local_tz_name() -> str:
    now = datetime.datetime.now().astimezone()
    tz_env = os.environ.get("TZ")
    if tz_env:
        return tz_env
    return now.tzname() or (time.tzname[0] if time.tzname else "Unknown")


def detect_proxy_env_vars() -> List[str]:
    keys = ["HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY", "http_proxy", "https_proxy", "all_proxy"]
    return [k for k in keys if os.environ.get(k)]


def audit_environment(region_code: str) -> Dict[str, Any]:
    region_code = region_code.upper()
    if region_code not in REGION_PROFILES:
        raise ValueError(f"Unsupported region '{region_code}'. Choose from: {', '.join(REGION_PROFILES.keys())}")

    profile = REGION_PROFILES[region_code]
    utc_offset = get_local_utc_offset_hours()
    tz_name = get_local_tz_name()
    sys_locale = locale.getlocale()[0] or os.environ.get("LANG") or "Unknown"
    proxy_vars = detect_proxy_env_vars()

    checks: List[Dict[str, str]] = []

    # 1. Timezone / UTC Offset check
    tz_match = utc_offset in profile["utc_offsets_hours"]
    checks.append({
        "check": "Timezone & UTC Offset Alignment",
        "status": "PASS" if tz_match else "WARN",
        "observed": f"UTC{utc_offset:+g} ({tz_name})",
        "expected": ", ".join(f"UTC{o:+g}" for o in profile["utc_offsets_hours"]),
        "advice": "Timezone matches target region." if tz_match else (
            f"OS/Browser UTC offset differs from {profile['name']}. Align device/profile timezone "
            f"(e.g., {', '.join(profile['tz_hints'][:2])}) before signing into Claude, WhatsApp, or TikTok."
        ),
    })

    # 2. Locale check
    locale_norm = sys_locale.replace("-", "_").lower()
    locale_match = any(exp.replace("-", "_").lower() in locale_norm for exp in profile["expected_locales"])
    checks.append({
        "check": "System / Browser Locale Alignment",
        "status": "PASS" if locale_match else "WARN",
        "observed": sys_locale,
        "expected": " / ".join(profile["expected_locales"]),
        "advice": "Locale matches target market." if locale_match else (
            "Consider matching browser Accept-Language & system display language to target market in an isolated profile or dedicated device."
        ),
    })

    # 3. Shell Proxy Env Check
    checks.append({
        "check": "Local Software Proxy Env Variables",
        "status": "INFO" if proxy_vars else "PASS",
        "observed": ", ".join(proxy_vars) if proxy_vars else "None detected (clean direct/router path)",
        "expected": "Gateway soft-router or clean dedicated tunnel without conflicting client proxies",
        "advice": (
            "Software proxy env vars detected. Verify no conflicting dual-hop proxy or unexpected exit node jumps."
            if proxy_vars
            else "No conflicting local proxy env vars detected. Ideal when paired with a dedicated soft-router WiFi/LAN gateway."
        ),
    })

    warnings = sum(1 for c in checks if c["status"] == "WARN")
    score = max(0, 100 - warnings * 35)

    return {
        "generated_at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
        "target_region": region_code,
        "target_region_name": profile["name"],
        "os": f"{platform.system()} {platform.release()} ({platform.machine()})",
        "readiness_score": score,
        "checks": checks,
        "prelaunch_reminders": [
            "Verify exit IP ASN & fraud score via ipapi.is and Scamalytics before first login.",
            "Confirm WebRTC & DNS do not leak domestic ISP addresses.",
            "Keep 1 static residential IP / 1 Soft-Router SSID bound to 1 core account cluster.",
            "Never sign in with a US Apple ID inside iOS System Settings (iCloud) — use App Store only.",
        ],
    }


def render_markdown(report: Dict[str, Any]) -> str:
    lines = [
        f"# WANHE Global Ops Environment Audit Report ({report['target_region']})",
        "",
        f"- **Generated**: `{report['generated_at']}`",
        f"- **Target Market**: {report['target_region_name']}",
        f"- **Host OS**: `{report['os']}`",
        f"- **Local Consistency Score**: **{report['readiness_score']} / 100**",
        "",
        "## Audit Checks",
        "| Check | Status | Observed | Expected | Recommendation |",
        "| :--- | :---: | :--- | :--- | :--- |",
    ]
    for c in report["checks"]:
        badge = {"PASS": "PASS", "WARN": "WARN", "INFO": "INFO"}.get(c["status"], c["status"])
        lines.append(
            f"| {c['check']} | **{badge}** | `{c['observed']}` | `{c['expected']}` | {c['advice']} |"
        )
    lines.extend(["", "## Mandatory Pre-Login Checklist"])
    for item in report["prelaunch_reminders"]:
        lines.append(f"- [ ] {item}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Local OS & Environment Consistency Auditor for Cross-Border AI & Social Ops."
    )
    parser.add_argument(
        "--region",
        default="US",
        choices=list(REGION_PROFILES.keys()),
        help="Target account market region (default: US)",
    )
    parser.add_argument(
        "--format",
        default="markdown",
        choices=["markdown", "json"],
        help="Output format (default: markdown)",
    )
    args = parser.parse_args()

    report = audit_environment(args.region)
    if args.format == "json":
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(render_markdown(report))
    return 0


if __name__ == "__main__":
    sys.exit(main())
