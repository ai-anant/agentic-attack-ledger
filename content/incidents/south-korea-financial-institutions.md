---
title: "First criminal use: South Korean financial institutions"
standfirst: "ARTEX artifacts surfaced in attacks on South Korean banks in late September 2026; ExtraHop reports 16 financial firms breached. No public report names the weakness."
actor: "Unattributed"
actor_class: "unattributed"
frameworks: ["ARTEX"]
weakness: "Not disclosed in public reporting"
cves: []
vector: "not-recorded"
zero_day: false
cwe: []
target: "South Korean financial institutions (16 firms reported)"
sector: "Financial services"
first_seen: "Late September 2026"
outcome: "16 South Korean financial firms breached; personal data exfiltrated, according to ExtraHop's account of CrowdStrike's findings"
class_note: "Public summaries name the tooling and the victim count but not the weakness or a CVE."
date: 2026-09-01
sources:
  - name: "ThreatDefence, ARTEX Agentic Attack Framework: Detection and Hunting (timeline), updated 9 December 2026"
    url: "https://threatdefence.com/article/artex-agentic-attack-framework-detection-hunting"
  - name: "ExtraHop, ARTEX: Inside an Agentic Attack Framework, 15 November 2026"
    url: "https://www.extrahop.com/blog/artext-inside-an-agentic-attack-framework"
  - name: "Wiz Research, ARTEX in the Wild: Storm-0940 Expands Targeting of IT and Software Vendors, 22 October 2026"
    url: "https://www.wiz.io/blog/artex-in-the-wild-storm-0940-expands-targeting-of-it-and-software-vendors"
---

ARTEX was published on GitHub on 26 July 2026. ThreatDefence's timeline dates the first criminal use to within weeks of the release. ExtraHop, citing CrowdStrike, places the high-profile milestone in late September 2026, when 16 South Korean financial firms were breached by an actor described as a Chinese-speaking, financially motivated group. That actor used ARTEX with DeepSeek against internet-facing applications and exfiltrated personal data; recovered sessions showed it looking for online marketplaces and Telegram groups to sell the data. Wiz notes ARTEX artifacts in attacks on Japanese companies in October.

## Method

The public record stops at the fact of the intrusions and the tooling used. No report I have found names the weakness used to get in.

## What was exploited

Not disclosed. Treat this entry as the marker for the start of the timeline rather than as a case study.

## What the record does not say

Which weaknesses were used and which of the 16 firms lost data.
