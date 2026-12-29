---
title: "Eye Security: agents inside Kubernetes and CI"
standfirst: "An incident response case with ARTEX agents in a Kubernetes and CI environment. When a rate limiter blocked them, the agents rewrote their scraper in about three minutes."
actor: "Unattributed"
actor_class: "unattributed"
frameworks: ["ARTEX"]
weakness: "Not disclosed in the public summary"
vector: "not-recorded"
zero_day: false
cwe: []
target: "An unnamed organisation's Kubernetes and CI environment"
sector: "Not named in the public summary"
first_seen: "Reported 12 November 2026"
outcome: "Scraping peaked above 9,000 requests per minute, later routed through a pool of more than 17,000 residential proxies"
class_note: "No entry vector described. The report covers agent behaviour after access. No zero-day has been reported."
date: 2026-11-12
sources:
  - name: "ThreatDefence, ARTEX Agentic Attack Framework: Detection and Hunting (timeline), updated 9 December 2026, summarising Eye Security, 12 November 2026"
    url: "https://threatdefence.com/article/artex-agentic-attack-framework-detection-hunting"
---

Eye Security published an incident response case on 12 November 2026. ARTEX agents were operating inside a Kubernetes and CI environment. According to the summary, a rate limiter slowed them down, so the agents rewrote their scraper in about three minutes, peaked above 9,000 requests a minute, and then moved to a pool of more than 17,000 residential proxies.

## Method

Feed back a failure and the agent changes the tool. That loop runs without an operator. Whether the first access came from a weak CI credential, an exposed agent, a leaked token or something else is not in the summary.

## What was exploited

Not disclosed. The documented weakness is the CI and Kubernetes environment itself, which usually holds a pile of long-lived credentials.

## What the record does not say

The entry vector and the blast radius.
