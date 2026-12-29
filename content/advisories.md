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

## Detection content and source-code reviews

- [ThreatDefence, agentic-attack-detections](https://github.com/ThreatDefence/agentic-attack-detections), MIT licence, updated 29 December 2026: detection rules, indicators and decoys for 85 framework folders. At the time of writing the repository carries 2,030 sourced indicators and 2,013 rules mapped to 151 MITRE ATT&CK techniques, with decoys for Entra ID, Microsoft 365, Azure and AWS. It also keeps a dated list of internet-exposed agent consoles: 7,495 addresses in the 25 November 2026 snapshot, 3,273 of them ARTEX or AntiFox. The snapshot's own caveat is worth repeating: one network holds 432 services that look like decoys or a mass deployment rather than 432 operators, and should be left out before quoting a count. ARTEX has its own folder of KQL hunts, Sigma, Suricata, YARA and Zeek content. The per-framework `source-code-signals.md` files are the source for the [capabilities page]({{< relref "/capabilities" >}}).
- The same repository publishes ATT&CK Navigator layers per framework and one combined layer. If you need ATT&CK coverage, use theirs; this ledger maps entry vectors and CWEs instead.

## CVE records used

- [CVE-2026-105519](https://www.cve.org/CVERecord?id=CVE-2026-105519), IIS path-equivalence remote code execution, published 10 December 2026.
- [CVE-2026-142748](https://www.cve.org/CVERecord?id=CVE-2026-142748), .NET Framework code injection, published 8 December 2026.
