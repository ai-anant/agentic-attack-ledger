# Source list used while compiling the ledger (29 December 2026)

## Primary advisories

- FBI PSA I-120526-PSA, 5 December 2026: https://www.ic3.gov/PSA/2026/PSA261205
- CISA alert, 30 November 2026, updated 8 and 15 December 2026: https://www.cisa.gov/news-events/alerts/2026/11/30/defending-against-malicious-use-agentic-offensive-frameworks
- UK NCSC blog, 24 November 2026: https://ncsc.gov.uk/blogs/familiar-weaknesses-exploited-faster-defending-against-agentic-cyber-attacks

## Vendor research read directly

- Microsoft, 21 October 2026: Storm-0940 and ConnectWise supply-chain compromise: https://www.microsoft.com/en-us/security/blog/2026/10/21/storm-0940-uses-artex-agentic-ai-connectwise-supply-chain-compromise/
- Microsoft, 5 November 2026: exposed secrets on GitHub: https://www.microsoft.com/en-us/security/blog/2026/11/05/threat-actors-use-agentic-ai-tooling-to-find-and-abuse-exposed-secrets/
- Microsoft, 6 November 2026: Storm-3358 and financial sector: https://www.microsoft.com/en-us/security/blog/2026/11/06/artex-abuse-expands-as-cybercriminals-target-financial-sector/
- Microsoft, 25 November 2026: defenders' guide to ARTEX: https://www.microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex-agentic-ai-framework-threat-actors-abuse/
- Microsoft, 11 December 2026: ASP.NET and IIS exploitation + patching: https://www.microsoft.com/en-us/security/blog/2026/12/11/beyond-patching-protecting-your-business-against-ai-enabled-attacks-like-artex/
- Microsoft, 14 December 2026: DEUTZ SerDia supply chain: https://www.microsoft.com/en-us/security/blog/2026/12/14/agentic-offensive-framework-used-software-supply-chain-attack-affecting-hundreds/
- Microsoft, 22 December 2026: Storm-3429 and Ivanti integration credentials: https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/
- Microsoft, 23 December 2026: exposed attacker AOF conversations: https://www.microsoft.com/en-us/security/blog/2026/12/23/behind-the-prompts-what-agentic-attackers-own-conversations-reveal/
- ThreatDefence, updated 9 December 2026: ARTEX detection and hunting, used for the running timeline entries (Arctic Wolf, Eye Security, Amazon, Google TAG, Dragos, Unit 42, EU Commission, US federal systems): https://threatdefence.com/article/artex-agentic-attack-framework-detection-hunting
- Google Threat Intelligence, 16 November 2026: https://cloud.google.com/blog/topics/threat-intelligence/agentic-threat-activity-crosses-a-significant-threshold
- Amazon Threat Intelligence, 13 November 2026: https://aws.amazon.com/blogs/security/amazon-threat-intelligence-observes-threat-actors-running-cybercrime-campaigns-with-artex-ai-agents/
- Ivanti advisory, 21 December 2026: https://hub.ivanti.com/s/article/Ivanti-IT-Service-Management-Security-Incident?language=en_US

## CVE records

Queried via the CVE Services API on 29 December 2026:

- CVE-2026-105519, published 2026-12-10: IIS path-equivalence remote code execution.
- CVE-2026-142748, published 2026-12-08: .NET Framework code injection.

## Gaps

- The FBI FLASH of 13 November 2026 is posted at TLP:CLEAR on the IC3 site and was read directly on 30 December 2026: https://www.ic3.gov/CSA/2026/261113.pdf
- Unit 42, Arctic Wolf, Eye Security and Dragos primary posts were read through the ThreatDefence timeline summaries, not fetched directly. Their entries say so.
- EU Commission and US federal system entries rest on press reporting relayed by the same timeline.

# Revision 29 December 2026 (second)

- Read ThreatDefence's agentic-attack-detections repository (MIT, clone of 29 December 2026) for attribution and useful content. Cited on `/advisories/` with its repo-level totals; added `/capabilities/` from its per-framework `source-code-signals.md` CVE findings (Samba CVE-2007-2447, Struts CVE-2017-5638, Drupalgeddon2 CVE-2018-7600, Zerologon CVE-2020-1472, NetScaler CVE-2025-7775/7776/8424, PaperCut CVE-2026-81578/82078, php2shell CVE-2026-109618), with CVE dates verified from cveawg.
- Exposed-console snapshot (25 November 2026) from that repo: 7,495 addresses, 3,273 ARTEX/AntiFox. Used in the home callout and About.
- Tied the ledger to reducetheattacksurface.com on home, about and footer. RTA site not edited; it deploys via rsync and its repo asks for editorial approval.
