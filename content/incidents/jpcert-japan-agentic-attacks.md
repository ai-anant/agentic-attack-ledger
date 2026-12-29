---
title: "JPCERT/CC: Cairn, CyberStrikeAI and ARTEX against Japanese organisations"
standfirst: "JPCERT/CC warned of attack attempts using three agentic frameworks against internet-facing web applications and exposed WSUS servers in Japan."
actor: "Unattributed"
actor_class: "unattributed"
frameworks: ["Cairn", "CyberStrikeAI", "ARTEX"]
weakness: "Scanning for various known vulnerabilities and taking configuration or backup files from misconfigured hosts"
vector: "software-vulnerability-unnamed"
zero_day: false
cwe: []
target: "Internet-facing web applications and WSUS servers at Japanese organisations"
sector: "Cross-sector"
first_seen: "September–October 2026"
outcome: "Attack attempts and scanning across multiple products; source IP addresses published"
class_note: "JPCERT/CC describes scanning for several known vulnerabilities and taking configuration and backup files from misconfigured hosts. No specific CVE is named in the framework case."
date: 2026-10-08
sources:
  - name: "JPCERT/CC, JPCERT-AT-2026-0030, published 8 October 2026, updated 23 October 2026"
    url: "https://www.jpcert.or.jp/at/2026/at260030.html"
---

JPCERT/CC published JPCERT-AT-2026-0030 on 8 October 2026, updated on 23 October 2026, about a run of unauthorised access incidents at Japanese organisations. Case E of the alert covers attack attempts that abused AI-based penetration testing platforms: Cairn, CyberStrikeAI and ARTEX.

## Method

JPCERT/CC said the platforms were used mainly against internet-exposed web applications, scanning for and attempting to exploit various vulnerabilities, and against management oversights such as taking environment configuration files and backup files. The attempts included internet-exposed WSUS servers. The alert publishes source IP addresses observed between late September and late October 2026 and notes Tor exit nodes and residential proxies.

## What was exploited

A mix of known vulnerabilities and misconfigured hosts, without a single CVE named for the framework case. The alert's other cases cover API abuse, including stolen API keys, NoSQL injection and the Metabase SQL injection CVE-2026-72898.

## What the record does not say

Which product vulnerabilities were successfully exploited and how many organisations were breached.
