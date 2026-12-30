---
title: "First criminal use: South Korean financial institutions"
standfirst: "ARTEX artifacts surfaced in attacks on South Korean banks in late September 2026; ExtraHop reports 16 firms breached and CrowdStrike, which found the operator's sessions, leaves the number unconfirmed."
actor: "Unattributed"
actor_class: "unattributed"
frameworks: ["ARTEX"]
weakness: "Not disclosed in public reporting"
cves: []
vector: "not-recorded"
zero_day: false
cwe: []
target: "South Korean financial institutions (16 firms reported by ExtraHop)"
sector: "Financial services"
first_seen: "Late September 2026"
outcome: "Personal data exfiltrated; ExtraHop reports 16 firms breached, while CrowdStrike leaves the number affected unconfirmed"
class_note: "CrowdStrike's 7 October 2026 report names the tooling, the ARTEX instance and the LLM backends but not the weakness or a CVE, and leaves the number of affected organisations unconfirmed."
date: 2026-09-01
sources:
  - name: "CrowdStrike, Unknown Threat Actor Uses AI-Driven ARTEX to Target South Korean Finance, 7 October 2026"
    url: "https://www.crowdstrike.com/en-us/blog/unknown-threat-actor-uses-artex-to-target-south-korean-finance/"
  - name: "ThreatDefence, ARTEX Agentic Attack Framework: Detection and Hunting (timeline), updated 9 December 2026"
    url: "https://threatdefence.com/article/artex-agentic-attack-framework-detection-hunting"
  - name: "ExtraHop, ARTEX: Inside an Agentic Attack Framework, 15 November 2026"
    url: "https://www.extrahop.com/blog/artext-inside-an-agentic-attack-framework"
  - name: "Wiz Research, ARTEX in the Wild: Storm-0940 Expands Targeting of IT and Software Vendors, 22 October 2026"
    url: "https://www.wiz.io/blog/artex-in-the-wild-storm-0940-expands-targeting-of-it-and-software-vendors"
---

ARTEX was published on GitHub on 26 July 2026. ThreatDefence's timeline dates the first criminal use to within weeks of the release. ExtraHop, citing CrowdStrike, places the high-profile milestone in late September 2026 and reports 16 South Korean financial firms breached. CrowdStrike Intelligence published its own account on 7 October 2026 from open directories it found on threat actor-controlled hosts. It assesses the actor as likely Chinese-speaking and financially motivated with moderate confidence, does not attribute the activity to a named group, and leaves the number of affected organisations unconfirmed.

## Method

CrowdStrike describes a two-server arrangement. A Hong Kong-based address served as primary infrastructure and held Claude Code session histories, ARTEX configuration files and Claude memory files. The address 38.244.50[.]120 hosted the ARTEX instance, with an open directory and a Claude Code markdown file at port 18899 containing a Chinese-language pentesting prompt. CrowdStrike says the instance used DeepSeek v4.1-flash as its main model and that the actor added GLM-5.3 (Zhipu AI) and Grok 4.6 in other Claude Code sessions, probably reaching DeepSeek through an API reseller. Industry reporting cited by CrowdStrike describes breaches at one bank's loan progress inquiry service used by financial brokers and at another bank's employee mobile work-support system. In the sessions the actor asked Claude where threat actors sell Korean breach data and for help finding Korean Telegram sales groups. One prompt sought a security researcher résumé carrying the activity's results and included personal details, among them the Telegram handle @YY520CN and a location in Maoming, Guangdong, China; CrowdStrike says it cannot definitively tie those details to the actor. Nine proxy addresses appear in the sessions.

## What was exploited

Not disclosed. Treat this entry as the marker for the start of the timeline rather than as a case study.

## What the record does not say

Which weaknesses were used and how many organisations lost data. CrowdStrike reports the number affected as unconfirmed and does not repeat ExtraHop's figure of 16 firms.
