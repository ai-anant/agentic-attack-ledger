---
title: "Oktos C2 driven through a Hermes agent against Indonesian payment gateways"
standfirst: "A Chinese-speaking actor used a Hermes agent to drive Oktos's MCP server after leaving an operator directory open, in intrusions targeting Indonesian payment gateways."
actor: "Unattributed (Chinese-speaking actor)"
actor_class: "unattributed"
frameworks: ["Oktos", "Hermes Agent"]
weakness: "Not disclosed in the public report"
vector: "not-recorded"
zero_day: false
cwe: []
target: "Indonesian payment gateways"
sector: "Financial services"
first_seen: "Late September 2026 (reported 16 December 2026)"
outcome: "Compromised hosts registered in the Oktos C2 and internal networks enumerated for hosts, services and credentials; number of payment gateways affected not stated"
class_note: "SOCRadar describes the post-exploitation stage and the exposed operator directory but not how the payment gateways were first entered, so no entry vector is recorded."
date: 2026-09-01
sources:
  - name: "SOCRadar Threat Research Unit, \"Oktos: An Agentic C2 Framework for Post-Exploitation\", 16 December 2026"
    url: "https://socradar.io/research/oktos-agentic-c2-framework/"
---

SOCRadar's Threat Research Unit published this account on 16 December 2026 in a report on Oktos, an agentic post-exploitation framework released on GitHub in late July 2026 as part of the XRED.TEAM suite. In late September 2026, the unit says, a Chinese-speaking threat actor left an open directory exposed at 178[.][.][.]239:8000 that was linked to intrusions targeting Indonesian payment gateways.

## Method

The operator instructed Hermes, an AI agent framework, to use Oktos's MCP server. According to the report the agent registered compromised hosts in the C2, troubleshoot execution errors and enumerated internal networks for live hosts, services and credentials. Oktos runs its capabilities as Beacon Object Files in memory, generates Windows and Linux executables, DLLs, webshells and one-liners, and supports C2 over HTTP/S, WebSockets, RabbitMQ, Redis and cloud object storage on Alibaba Cloud OSS and Tencent Cloud COS. It ships a built-in MCP server and integrates with Claude, GPT, DeepSeek, Kimi and MiMo for a per-session assistant and goal-driven attack orchestration. The open directory belonged to the operator.

## What was exploited

Not disclosed. The report covers the operator's directory, the C2 workflow and the agent's tasking rather than the payment gateways' initial weakness, so no CVE or CWE is recorded for this entry.

## What the record does not say

How many payment gateways were affected, how access was first obtained, and what data or payment flows were reached. The report gives no victim names and no timeline beyond late September 2026.
