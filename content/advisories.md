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
- [JPCERT/CC alert JPCERT-AT-2026-0030, 8 October 2026, updated 23 October 2026](https://www.jpcert.or.jp/at/2026/at260030.html): Japanese incidents; case E covers Cairn, CyberStrikeAI and ARTEX against web applications and WSUS servers.

## Vendor research

- [Microsoft Security Blog, ARTEX tag](https://www.microsoft.com/en-us/security/blog/tag/artex/): the deepest public technical series, from the 21 October supply-chain report through the 25 November architecture write-up, the 11 December ASP.NET and IIS exploitation post, the 14 December DEUTZ supply-chain case, the 21 December defender capabilities post and the 23 December analysis of attacker conversations.
- [Unit 42, "Breaking the Agentic Attack Lifecycle: Tactical Defense Against Agentic Offensive Frameworks", 21 December 2026](https://unit42.paloaltonetworks.com/defense-against-agentic-offensive-frameworks/): counts 38 AOF platforms, with ARTEX, CyberStrikeAI and PentAGI the most observed from October to December 2026, and Cortex Xpanse scans averaging about 4,000 AOF detections a day in the first half of October and about 8,300 in the first half of December.
- [ThreatDefence, "ARTEX Agentic Attack Framework: Detection and Hunting", updated 9 December 2026](https://threatdefence.com/article/artex-agentic-attack-framework-detection-hunting): running timeline, TTPs, indicators and detection rules.
- [Amazon Threat Intelligence, 13 November 2026](https://aws.amazon.com/blogs/security/amazon-threat-intelligence-observes-threat-actors-running-cybercrime-campaigns-with-artex-ai-agents/): decoy capture of ARTEX agent context.
- [Google Threat Intelligence Group, 16 November 2026](https://cloud.google.com/blog/topics/threat-intelligence/agentic-threat-activity-crosses-a-significant-threshold): agentic threat activity, exploit_agent and Cairn.
- [Google GTIG and Mandiant, "ARTEX and Friends: Enter Agentic Offensive Frameworks", 31 October 2026](https://cloud.google.com/blog/topics/threat-intelligence/artex-and-friends-enter-agentic-offensive-frameworks): ARTEX, PentAGI, CAIRN and Hexstrike in incident response engagements since August 2026.
- [CrowdStrike, "VAPOR PANDA Uses AI-Driven ARTEX to Grow Global Espionage Campaign", October 2026](https://www.crowdstrike.com/en-us/blog/vapor-panda-uses-artex-to-scale-global-campaign/), and the [10 December 2026 follow-up](https://www.crowdstrike.com/en-us/blog/new-details-vapor-panda-global-artex-campaign/) with agent-session counts, model usage costs and operator transcripts.
- [Wiz Research, "ARTEX in the Wild: Storm-0940 Expands Targeting of IT and Software Vendors", 22 October 2026](https://www.wiz.io/blog/artex-in-the-wild-storm-0940-expands-targeting-of-it-and-software-vendors)
- [Datadog Security Labs, "On the hunt for ARTEX: understanding agentic attacks in AWS environments", 9 November 2026](https://securitylabs.datadoghq.com/articles/artex-agentic-attacks-aws-environments/)
- [Gambit Security, "AI Agents Are Hacking Online Retailers for $25 a Company", 22 September 2026](https://gambit.security/blog-posts/autonomous-ai-agents-online-retailers-25-a-company)
- [ThreatDown, "CARBONATO: a botnet built around an AI agent", 22 September 2026](https://www.threatdown.com/blog/carbonato/)
- [Unit 42 timely threat intel, 15 December 2026](https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/blob/main/2026-12-15-ARTEX-use-in-CL-CRI-1331-activity.txt): ARTEX tied to the Inception extortion brand.
- [ExtraHop, "ARTEX: Inside an Agentic Attack Framework", 15 November 2026](https://www.extrahop.com/blog/artext-inside-an-agentic-attack-framework)
- [NorForge, "Inside Cairn", 19 October 2026](https://norforge.com/blog/inside_cairn): exposed Cairn control panels.
- [Lupovis, "Inside CyberStrikeAI: 221 tool executions and a disabled approval gate", 17 November 2026](https://huntback.io/blog/inside-cyberstrikeai-221-tool-executions-disabled-approval-gate)

## Detection content and source-code reviews

- [ThreatDefence, agentic-attack-detections](https://github.com/ThreatDefence/agentic-attack-detections), MIT licence, updated 29 December 2026: detection rules, indicators and decoys for 85 framework folders. At the time of writing the repository carries 2,030 sourced indicators and 2,013 rules mapped to 151 MITRE ATT&CK techniques, with decoys for Entra ID, Microsoft 365, Azure and AWS. It also keeps a dated list of internet-exposed agent consoles: 7,495 addresses in the 25 November 2026 snapshot, 3,273 of them ARTEX or AntiFox. The snapshot's own caveat is worth repeating: one network holds 432 services that look like decoys or a mass deployment rather than 432 operators, and should be left out before quoting a count. ARTEX has its own folder of KQL hunts, Sigma, Suricata, YARA and Zeek content. The per-framework `source-code-signals.md` files are the source for the [capabilities page]({{< relref "/capabilities" >}}).
- The same repository publishes ATT&CK Navigator layers per framework and one combined layer. If you need ATT&CK coverage, use theirs; this ledger maps entry vectors and CWEs instead.
- [Wiz Research, "Inside Agentic Offensive Frameworks: Intent IDs", 25 November 2026](https://www.wiz.io/blog/agentic-offensive-frameworks-intent-ids-artex-cairn): ARTEX stores intents, facts, findings, hints and digests in one PostgreSQL table behind a single sequence that does not reset, while Cairn formats Intent IDs as zero-padded three digits and resets its counter per project. The research covers 539 worker transcripts (about 10,900 shell commands) from an exposed ARTEX instance, and 36 Intent IDs on the AWS side and 34 on the Azure side of one intrusion from the same climbing sequence. The markers appear in account names, User-Agent strings, CI workflows, cloud resource names and leaked run-directory paths. The authors treat pacing as a corroborating signal, not standalone attribution.

## CVE records used

- [CVE-2026-105519](https://www.cve.org/CVERecord?id=CVE-2026-105519), IIS path-equivalence remote code execution, published 10 December 2026.
- [CVE-2026-142748](https://www.cve.org/CVERecord?id=CVE-2026-142748), .NET Framework code injection, published 8 December 2026.