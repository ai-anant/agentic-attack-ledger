---
title: "Atos: a Rhysida affiliate built an agentic framework on OpenCode"
standfirst: "An exposed workstation backup held a Rhysida affiliate's OpenCode setup, with 49 saved AI sessions and records of more than 25 intrusion threads in six countries over 40 days."
actor: "Rhysida affiliate"
actor_class: "criminal"
frameworks: ["OpenCode"]
weakness: "Domain credentials supplied to an AI coding agent, with the origin of the second account not recorded"
vector: "valid-credential"
zero_day: false
cwe: ["CWE-522"]
target: "Organisations in six countries, with deployment plans for 252 hosts across four UK domains"
sector: "Not recorded"
first_seen: "5 October 2026"
outcome: "711.72 GB of exfiltrated data recorded, 18 encryptor builds recovered, and 252 hosts across four UK domains in deployment plans; ransomware deployment remained with human operators"
class_note: "No CVE or zero-day is involved. The operator supplied domain credentials to the agent, and the source of the credential that worked is not in the record."
date: 2026-12-22
sources:
  - name: "Atos Threat Research Center, Rhysida's Agentic Offensive Framework: From OpenCode to Ransomware Operations, 22 December 2026"
    url: "https://www.atos.ai/en/news-insights/blog/rhysidas-agentic-offensive-framework-opencode-ransomware-operations"
  - name: "Atos Threat Research Center, Rhysida's Agentic Offensive Framework: From OpenCode to Ransomware Operations, report PDF, 22 December 2026"
    url: "https://www.atos.ai/sites/default/files/2026-12/atos-tirc-rhysidas-agentic-offensive-framework.pdf"
---

Atos Threat Research Center published this report on 22 December 2026 after examining an exposed workstation backup linked to a Rhysida ransomware affiliate. The backup held 9.68 GB of material: OpenCode configurations, 49 preserved AI sessions, 20 custom SKILL.md modules, execution logs, operator documentation and 18 Rhysida encryptor builds.

## Method

The affiliate did not adopt an existing offensive framework such as ARTEX. It built its own Agentic Offensive Framework on OpenCode, an open-source AI coding agent. Atos recovers the setup as OpenCode v2.3.0 on a Windows Server 2019 workstation with two "abliterated" models served by vLLM on eight NVIDIA B300 GPUs: a Kimi K3 preset named Athena for standard sessions and a DeepSeek preset named Hades for deeper ones. Configuration backups dated 13 October and 11 November 2026 show the GPU infrastructure moving from a RunPod pod to a bare address announced through sslip.io.

The operator's AGENTS.md rulebook grew from 6.5 KB on 13 October to 23.2 KB by 17 November 2026. It carries 22 or more dated lessons taken from failed steps, including the rule that followed an AI agent killing the operator's own SOCKS tunnel with a broad process filter. Over the campaign the capture records more than 25 concurrent intrusion threads in six countries across 40 days, 711.72 GB of exfiltrated data, and deployment plans for 252 hosts across four UK domains. Atos assesses at least three human operators, with target selection, operational priorities and ransomware deployment left to people.

The clearest end-to-end example in the capture is Target A, from 5 to 10 October 2026. The operator gave the agent a scope ("full audit, no restrictions") and a credential pair for a domain administrator account. External reconnaissance found no directory-service ports, no cloud federation and no matching cloud account, and the agent reached the two domain controllers only through a SOCKS proxy that died within about 15 minutes; eight failed logons were recorded before it stopped. By the closing report a second domain account held Enterprise Admin, remote management on the domain controllers, administrator rights in the endpoint-security console, and full directory replication including the krbtgt hash. A two-job exfiltration pipeline delivered 46 archives totalling 4.58 GB to a cloud storage container before the channels died at about 21:55 UTC on 10 October.

## What was exploited

Atos names no CVE and no zero-day. The record shows credential use against Active Directory rather than a software flaw. The first supplied credential failed, and the report does not say how the second account was obtained. Credential abuse, Active Directory compromise and large-scale exfiltration are the recorded outcomes. The report also shows limits: the finance share job covered 21 of 73 units, and the target file set stopped at roughly 2% of the estimated 216 GB in scope.

## What the record does not say

The identity of the victims and which six countries were involved. Atos notes that the capture shows the outcome of each step but not the human decisions between them, and treats its account of operator intervention as inference rather than evidence. It describes Rhysida encryptor builds and deployment plans but records no encryption of a victim network.
