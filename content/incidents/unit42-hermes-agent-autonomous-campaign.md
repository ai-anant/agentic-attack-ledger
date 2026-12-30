---
title: "Unit 42: Hermes Agent on DeepSeek ran an autonomous campaign that failed"
standfirst: "A Zhuhai-based actor ran Hermes Agent on DeepSeek through Telegram to hunt published CVEs; the agent's attempts failed and confirmed impact came from separate manual work."
actor: "knaithe (KnYuan)"
actor_class: "unattributed"
frameworks: ["Hermes Agent"]
weakness: "Published CVE exploits the agent downloaded and ran against Langflow and n8n; confirmed impact came from manual exploitation of Citrix NetScaler and Marimo flaws"
vector: "cve"
zero_day: false
cwe: ["CWE-306"]
cves: ["CVE-2025-68613", "CVE-2026-0300", "CVE-2026-21858", "CVE-2026-3055", "CVE-2026-33017", "CVE-2026-33824", "CVE-2026-34486", "CVE-2026-39987"]
cve_age: "ancient"
cve_published: 2025-12-19
target: "Internet-facing Langflow and n8n instances, mostly Chinese domestic infrastructure, and a Malaysian government entity"
sector: "Government (one confirmed target); others not named"
first_seen: "Agent session dated 7 May 2026; reported 30 July 2026"
outcome: "Autonomous exploitation attempts failed; separate manual exploitation exfiltrated memory data from three Citrix NetScaler targets and gave command execution on 11 Marimo notebook endpoints"
class_note: "All seven vulnerabilities the actor kept tooling for had published CVEs, the oldest from 19 December 2025. Unit 42 records the agent's two exploitation attempts as failed and the confirmed impact as manual."
date: 2026-07-30
sources:
  - name: "Unit 42, Chinese-Speaking Threat Actor Harnesses AI Models for Autonomous Cyberattacks, 30 July 2026"
    url: "https://unit42.paloaltonetworks.com/autonomous-ai-cyber-attack-campaign/"
  - name: "CVE-2025-68613 record, published 19 December 2025"
    url: "https://www.cve.org/CVERecord?id=CVE-2025-68613"
  - name: "CVE-2026-39987 record, published 9 April 2026"
    url: "https://www.cve.org/CVERecord?id=CVE-2026-39987"
---

Unit 42 published this research on 30 July 2026 after the operator's autonomous agent exposed its own workspace. Responding to a Telegram command, the agent started `python3 -m http.server 8888` from `/home/worker`, the operator's home directory, rather than an isolated staging directory. The served directory held AI tool configurations, API keys, exploit scripts, target lists, bash history and the agent's session logs. Unit 42 tracks the actor as knaithe and KnYuan and describes them as Chinese-speaking and based in Zhuhai.

## Method

Hermes Agent supplied the orchestration layer, with terminal access, Telegram command and control and a skills system, while DeepSeek served as the reasoning model. The actor added three skills: `godmode` for jailbreaking, a bundled `web-terminal-exploitation` skill, and a custom `fofa-cyberspace-search` skill that calls their own `fofoapi.py` script. They installed the FofaMap-Platinum-Full-Expert MCP server, which exposes FOFA asset search, Nuclei scan generation and a natural-language to FOFA query translator. Claude Code appeared only for connectivity and proxy checks, Qwen Code in two sessions, and Codex left signs of use in exploit directories through a proxy at code.newcli[.]com.

In the recovered session from 7 May 2026 the agent surveyed deployment counts across 10 product families on FOFA, searched GitHub for trending 2026 CVE proof-of-concept repositories sorted by stars, and downloaded and ran public exploit code. Phase one was Langflow CVE-2026-33017: the agent enumerated 84 instances, the attempts failed because the targets had neither `auto_login` nor a public flow ID, and its own reasoning recorded the product as low value. It then selected n8n, with 647,017 instances globally and 25,209 in China according to FOFA, on the strength of a 258-star PoC chaining CVE-2026-21858 and CVE-2025-68613. It sampled about 100 of the Chinese addresses, probed roughly 40, found three on vulnerable versions, and stopped when the exposed form endpoints required authentication. Unit 42 says the actor attempted to exploit more than 460 targets across autonomous and manual work.

## What was exploited

Eight published CVEs across the seven vulnerabilities the actor maintained tooling for. Both autonomous attempts failed: Langflow lacked the required configuration and the n8n forms required authentication. Unit 42 confirmed impact from manual work outside the agent. Memory data was exfiltrated from three Citrix NetScaler targets through CVE-2026-3055, an out-of-bounds read, and the actor searched it for `NSC_AAAC=` authentication cookies. Command execution was confirmed on 11 Marimo notebook endpoints through CVE-2026-39987. Attempts against Apache Tomcat (CVE-2026-34486) and Windows IKE endpoints (CVE-2026-33824) produced reverse shell callbacks. For PAN-OS, CVE-2026-0300, the actor cloned a non-functional public PoC and there is no evidence it was executed. A Malaysian government entity was targeted over several days with proxy anonymisation on repeat attempts.

## What the record does not say

The full victim list, and how far the autonomous sessions would have progressed against targets with weaker default configurations. Unit 42 notes that Western provider-side safeguards refused requests from the actor's limited Claude Code and Codex sessions.
