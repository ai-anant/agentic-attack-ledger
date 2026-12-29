---
title: "Google TAG: an agent that reads patch diffs"
standfirst: "Google TAG described exploit_agent, which compares web application code before and after a patch, drafts an exploit and runs it, and reported the Cairn framework in a US aerospace intrusion."
actor: "Unattributed (Cairn)"
actor_class: "unattributed"
frameworks: ["Cairn", "exploit_agent"]
exploit_class: "web-app"
weakness: "N-day exploitation from source or patch differences"
cves: []
vuln_age: "undisclosed"
vuln_age_note: "No CVE named. Google describes patch-diff exploitation, which implies recently fixed code, but does not attach a CVE."
target: "A US aerospace target (Cairn); web applications generally (exploit_agent)"
sector: "Aerospace and defence"
first_seen: "Reported 16 November 2026"
outcome: "Described as an inflection point; no victim losses published"
date: 2026-11-16
sources:
  - name: "ThreatDefence, ARTEX Agentic Attack Framework: Detection and Hunting (timeline), updated 9 December 2026, summarising Google Threat Intelligence Group, 16 November 2026"
    url: "https://threatdefence.com/article/artex-agentic-attack-framework-detection-hunting"
  - name: "Google Threat Intelligence, agentic threat activity blog, 16 November 2026"
    url: "https://cloud.google.com/blog/topics/threat-intelligence/agentic-threat-activity-crosses-a-significant-threshold"
---

Google Threat Intelligence Group reported on 16 November 2026 that agentic threat activity had reached an inflection point. It described two pieces of work. exploit_agent is a private tool that compares a web application's code before and after a patch, drafts an exploit and runs it with no person involved. Cairn is a framework seen in an intrusion against a US aerospace target.

## Method

Patch diffs are a map. A human researcher reads them when there is time. An agent can read them for every patch, every week, and try the exploit before defenders have triaged the release notes.

## What was exploited

Not named. Google's description implies freshly patched code, which would put this in a recent or new CVE bucket. Without a CVE I have left it as undisclosed rather than guess.

## What the record does not say

The product, the CVE, and how long after the patch the intrusion happened.
