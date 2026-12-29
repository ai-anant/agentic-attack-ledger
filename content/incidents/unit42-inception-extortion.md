---
title: "Unit 42: Inception extortion actor ran ARTEX"
standfirst: "Unit 42 tied ARTEX to Inception (CL-CRI-1331), a Com-affiliated extortion brand, after an operator exposed an ARTEX console on port 8787 during an incident."
actor: "Inception (CL-CRI-1331)"
actor_class: "criminal"
frameworks: ["ARTEX"]
weakness: "Credentials obtained through vishing and phishing kits, the group's usual initial access"
vector: "valid-credential"
zero_day: false
cwe: []
target: "Healthcare, manufacturing, high technology and retail organisations"
sector: "Cross-sector"
first_seen: "Reported 15 December 2026"
outcome: "ARTEX console briefly exposed on port 8787; attacker directories, temporary email addresses and task files left in logs"
class_note: "No software vulnerability named. Unit 42 describes the group's standard entry as vishing and phishing kits."
date: 2026-12-15
sources:
  - name: "Unit 42, ARTEX Agentic Offensive Framework Use Tied to CL-CRI-1331 (Inception Extortion Brand), 15 December 2026"
    url: "https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/blob/main/2026-12-15-ARTEX-use-in-CL-CRI-1331-activity.txt"
---

Unit 42 published a timely threat intelligence note on 15 December 2026 linking ARTEX use to Inception, tracked as CL-CRI-1331, a Com-affiliated extortion brand. The note says the group behind CL-CRI-1331, or actors working with it, introduced ARTEX into their playbook.

## Method

Unit 42 investigated an Inception extortion incident in which an actor enumerated infrastructure with the api-recon skill. The source IP address briefly exposed an ARTEX console on port 8787. The attackers left directories prefixed with i####, temporary email addresses using an `artex` prefix and a number, and task files. Unit 42 said its initial investigation showed wider targeting of healthcare, manufacturing, high-technology and retail organisations.

## What was exploited

Not named. Unit 42's background describes Com-affiliated clusters getting initial access through vishing and phishing kits tailored to victim login portals; the ARTEX note does not attach a CVE.

## What the record does not say

The victim count and the specific entry point for the investigated incident. The published indicators are user-agent strings and the port 8787 console.
