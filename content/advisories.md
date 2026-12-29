---
title: "Advisories and public sources"
description: "The primary advisories, vendor research and open detection repositories that the ledger draws on."
---

The ledger is built from public reporting. These are the primary sources worth reading directly, in rough order of how much technical detail they carry.

## Government advisories

- **FBI FLASH, 13 November 2026**: "Threat Overview of ARTEX Autonomous Penetration Testing Framework". Not published openly; referenced from the FBI PSA below.
- [FBI PSA I-120526-PSA, 5 December 2026](https://www.ic3.gov/PSA/2026/PSA261205): TTPs and indicators, including 102 IP addresses, the user agent `artex-auth-pentest` and naming patterns.
- [CISA alert, 30 November 2026, updated 8 and 15 December 2026](https://www.cisa.gov/news-events/alerts/2026/11/30/defending-against-malicious-use-agentic-offensive-frameworks): "Defending Against Malicious Use of Agentic Offensive Frameworks". Names ARTEX, Cairn, PentAGI, HexStrike and CyberStrikeAI. The December updates add resources and a SIGMA rule.
- [UK NCSC blog, 24 November 2026](https://ncsc.gov.uk/blogs/familiar-weaknesses-exploited-faster-defending-against-agentic-cyber-attacks): "Familiar weaknesses, exploited faster: defending against agentic cyber attacks". Names ARTEX, Cairn, PentAGI, RedAmon, Xalgorix and Darkmoon.

## Vendor research

- [Microsoft Security Blog, ARTEX tag](https://www.microsoft.com/en-us/security/blog/tag/artex/): the deepest public technical series, from the 21 October supply-chain report through the 25 November architecture write-up, the 11 December ASP.NET and IIS exploitation post, the 14 December DEUTZ supply-chain case and the 23 December analysis of attacker conversations.
- [ThreatDefence, "ARTEX Agentic Attack Framework: Detection and Hunting", updated 9 December 2026](https://threatdefence.com/article/artex-agentic-attack-framework-detection-hunting): running timeline, TTPs, indicators and detection rules.
- [Amazon Threat Intelligence, 13 November 2026](https://aws.amazon.com/blogs/security/amazon-threat-intelligence-observes-threat-actors-running-cybercrime-campaigns-with-artex-ai-agents/): decoy capture of ARTEX agent context.
- [Google Threat Intelligence Group, 16 November 2026](https://cloud.google.com/blog/topics/threat-intelligence/agentic-threat-activity-crosses-a-significant-threshold): agentic threat activity, exploit_agent and Cairn.

## Detection content

- [ThreatDefence detection repository](https://github.com/ThreatDefence/agentic-attack-detections): KQL for Microsoft Sentinel and Defender XDR, Sigma, Splunk, Elastic, Suricata, Zeek, YARA, osquery, WAF rules and STIX feeds, released under the MIT licence, with more than 300 ARTEX-specific indicators.

## CVE records used

- [CVE-2026-105519](https://www.cve.org/CVERecord?id=CVE-2026-105519), IIS path-equivalence remote code execution, published 10 December 2026.
- [CVE-2026-142748](https://www.cve.org/CVERecord?id=CVE-2026-142748), .NET Framework code injection, published 8 December 2026.
