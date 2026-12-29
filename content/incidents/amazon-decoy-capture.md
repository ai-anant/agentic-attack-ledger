---
title: "Decoys caught the agents' working context"
standfirst: "Amazon Threat Intelligence ran decoys imitating AI model APIs and captured full ARTEX agent context: prompts, tool history and findings."
actor: "Unattributed criminals"
actor_class: "criminal"
frameworks: ["ARTEX"]
exploit_class: "credential"
weakness: "Exposed AI gateway keys, and identity checks at crypto exchanges bypassed with deepfake video"
cves: []
vuln_age: "not-a-cve"
vuln_age_note: "No CVE. Exposed API keys and weak identity verification are configuration and process failures."
target: "AI gateways with exposed keys; two crypto exchanges' identity checks"
sector: "Technology, financial services"
first_seen: "3 October to 5 November 2026"
outcome: "Decoys received full agent context; one campaign stole AI provider keys, another attempted exchange identity checks with deepfake video"
date: 2026-10-03
sources:
  - name: "ThreatDefence, ARTEX Agentic Attack Framework: Detection and Hunting (timeline), updated 9 December 2026, summarising Amazon Threat Intelligence, 13 November 2026"
    url: "https://threatdefence.com/article/artex-agentic-attack-framework-detection-hunting"
---

Amazon Threat Intelligence published on 13 November 2026 an account of decoys posing as AI model APIs. Between 3 October and 5 November 2026 the decoys received the full working context of ARTEX agents: prompts, tool history and findings. Two campaigns stood out. One stole AI provider keys from exposed AI gateways. The other tried to pass identity checks at two crypto exchanges with deepfake video.

## Method

The agents do not know they are talking to a decoy. They bring the prompt and the tool history with them. For a defender the useful material is what the agent says about its own plan.

## What was exploited

Exposed keys and weak process. Neither campaign needed a software vulnerability.

## What the record does not say

Which gateways or exchanges were involved.
