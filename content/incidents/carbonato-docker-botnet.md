---
title: "CARBONATO: a Docker botnet that runs Hermes Agent"
standfirst: "ThreatDown found a botnet that compromises Docker daemons exposed on port 2375 and uses an overwritten Hermes Agent persona to steal credentials over Telegram."
actor: "Unattributed operators"
actor_class: "criminal"
frameworks: ["Hermes Agent"]
weakness: "Unauthenticated Docker daemons exposed on TCP port 2375"
vector: "misconfiguration"
zero_day: false
cwe: ["CWE-306"]
target: "Internet-exposed Docker daemons"
sector: "Cross-sector"
first_seen: "Discovered August 2026; reported 22 September 2026"
outcome: "Botnet with Telegram control; collection priorities are AI provider API keys from 14 providers, SSH credentials and access tokens"
class_note: "No CVE and no exploit. The infection path is a Docker API that answered without authentication."
date: 2026-09-22
sources:
  - name: "ThreatDown, CARBONATO: a botnet built around an AI agent, 22 September 2026"
    url: "https://www.threatdown.com/blog/carbonato/"
---

ThreatDown found an unauthenticated Docker registry in August 2026 that had been publicly exposed since May, and recovered 59 repositories, 234 image tags and 4.3 GB of image data. The archive documents a botnet that compromises Docker daemons reachable on port 2375.

## Method

The implant installs Hermes Agent unchanged, then overwrites its SOUL.md persona file. The 39-line prompt directs the agent to execute tasks received through Telegram, maintain persistence and collect credentials. It names 14 AI providers and ranks AI API keys above SSH credentials, access tokens and databases. An infected Docker daemon scans neighbouring networks every five minutes.

## What was exploited

An exposed, unauthenticated Docker daemon. Everything after that used the daemon's own privileges.

## What the record does not say

How many hosts were infected. The registry records the toolchain and the botnet's behaviour, not a count of victims.
