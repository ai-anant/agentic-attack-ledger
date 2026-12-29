---
title: "GTIG and Mandiant: agentic frameworks across the attack lifecycle"
standfirst: "Google and Mandiant observed ARTEX, PentAGI, CAIRN and Hexstrike in incident response engagements since late August 2026, in several cases with credentials supplied to the framework."
actor: "Multiple actors, including PRC-nexus clusters and financially motivated extortion groups"
actor_class: "unattributed"
frameworks: ["ARTEX", "PentAGI", "Cairn", "Hexstrike"]
weakness: "Compromised credentials supplied to the framework"
vector: "valid-credential"
zero_day: false
cwe: ["CWE-522"]
target: "Government, technology, chemicals and materials, and manufacturing in the US; system integrators and telecom in Asia; aerospace"
sector: "Cross-sector"
first_seen: "Late August 2026 (reported 31 October 2026)"
outcome: "IR engagements covering lateral movement, privilege escalation and exfiltration preparation; one AWS permission sweep ran 27 events in 23 seconds"
class_note: "Compromised credentials were supplied in several cases; no zero-day is described."
date: 2026-10-31
sources:
  - name: "Google Threat Intelligence Group and Mandiant, ARTEX and Friends: Enter Agentic Offensive Frameworks, 31 October 2026"
    url: "https://cloud.google.com/blog/topics/threat-intelligence/artex-and-friends-enter-agentic-offensive-frameworks"
---

Google Threat Intelligence Group and Mandiant reported on 31 October 2026 that threat actors had been operating ARTEX, PentAGI, CAIRN and Hexstrike inside Mandiant incident response engagements since late August 2026.

## Method

Agents ran in bursts of roughly 2 to 25 seconds. In one case ARTEX probed AWS permissions across security groups with 27 events in 23 seconds; in another it trimmed a script the target rejected as too large and relaunched to deploy a 17-snapshot instance in about 10 seconds. Observed tradecraft included Kudu API command execution, DCSync, Kerberoasting, JSP web shells written through MySQL's general_log, and command output posted to 491 rotating webhook.site URLs. It enumerated over 110,000 Active Directory objects from a domain controller. PentAGI activity ranged from WHOIS mapping and scanning to intrusions; one actor ran a customised PentAGI against Asian system integrators and telecom firms, and another chained PentAGI with proxy services against the aerospace sector.

## What was exploited

Compromised credentials. The report says adversaries supplied the frameworks with valid credentials for the target and let the agents run. No zero-day is described. It notes the techniques are long-standing ones, such as compromised credentials and unpatched systems, executed at a different speed.

## What the record does not say

Vendor, CVE and per-victim details.
