---
title: "NorForge: exposed Cairn control panels"
standfirst: "NorForge found more than 20 internet-exposed Cairn panels whose targets, instructions, secrets and compromise status were readable from the open web."
actor: "Unattributed operators and legitimate red teams"
actor_class: "unattributed"
frameworks: ["Cairn"]
weakness: "Internet-exposed Cairn control panels"
vector: "operator-exposure"
zero_day: false
cwe: ["CWE-200"]
target: "Cairn panels operated by attackers and red teams"
sector: "Not applicable"
first_seen: "September–October 2026 (reported 19 October 2026)"
outcome: "Targets, instructions, account secrets, API keys and compromise status readable; some panels appear to belong to legitimate red teams"
class_note: "Attacker-side and operator exposure, not a victim entry vector. No CVE."
date: 2026-10-19
sources:
  - name: "NorForge, Inside Cairn: Open Windows into massive AI-Driven Cyber Operations, 19 October 2026"
    url: "https://norforge.com/blog/inside_cairn"
---

NorForge published on 19 October 2026 on publicly exposed AI-driven penetration testing panels, focusing on Cairn. It said more than 20 exposed Cairn panels were identified as likely linked to malicious activity, and that a considerable number of apparently legitimate red-team operations were also exposed.

## Method

Starting from Gambit's September reporting, NorForge searched Shodan and Censys for hosts running AI harnesses. Most required authorisation; a number were left open. The exposed panels showed how operators select targets, direct agents, record weaknesses found, hold account secrets and API keys, and track whether a target is compromised. NorForge redacted the material it published.

## What was exploited

Nothing on the victim side. The weakness is operational: the operator left the control panel reachable without authentication.

## What the record does not say

The identities of the operators. NorForge describes the activity but withholds targets and secrets.
