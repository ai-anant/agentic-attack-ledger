---
title: "Dragos: canary keys that named the framework"
standfirst: "AWS keys planted as canary tokens were stolen and tested by ARTEX, which announced itself in CloudTrail as artex-agent and artex-judge-r121."
actor: "Unattributed"
actor_class: "unattributed"
frameworks: ["ARTEX"]
exploit_class: "credential"
weakness: "Stolen AWS keys, planted as canary tokens, tested from attacker infrastructure"
cves: []
vuln_age: "not-a-cve"
vuln_age_note: "No CVE. The keys were planted on purpose as a tripwire."
target: "Dragos canary tokens"
sector: "Security research"
first_seen: "Reported 19 November 2026"
outcome: "Keys tested; the framework identified itself in CloudTrail"
date: 2026-11-19
sources:
  - name: "ThreatDefence, ARTEX Agentic Attack Framework: Detection and Hunting (timeline), updated 9 December 2026, summarising Dragos, 19 November 2026"
    url: "https://threatdefence.com/article/artex-agentic-attack-framework-detection-hunting"
---

Dragos reported on 19 November 2026 that AWS keys it had planted as canary tokens were stolen and tested. The activity showed up in CloudTrail under the names artex-agent and artex-judge-r121.

## Method

A planted key does two jobs. It tells you someone is reading where they should not, and it shows you what they do next. Here it also named the tool.

## What was exploited

Nothing. The tokens were bait, and the attacker took it.

## What the record does not say

Where the keys were found. A canary is most useful when you know which surface leaked it, and the summary does not say.
