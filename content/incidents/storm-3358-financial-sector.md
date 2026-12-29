---
title: "Storm-3358: ARTEX against financial institutions"
standfirst: "A Cambodia-based intrusion cluster used ARTEX alongside automated scanners to exploit anonymous file upload and SSRF, then planted open-source RATs."
actor: "Storm-3358"
actor_class: "criminal"
frameworks: ["ARTEX"]
weakness: "Anonymous file upload and server-side request forgery in internet-facing web applications"
vector: "application-flaw"
zero_day: false
cwe: ["CWE-434", "CWE-918"]
target: "Financial organisations in South-East Asia, plus a smaller number of large organisations globally"
sector: "Financial services"
first_seen: "October 2026"
outcome: "Persistence and lateral movement with the WISP, vshell and AdaptixC2 remote access trojans"
class_note: "Anonymous file upload and server-side request forgery in web applications. No CVE is named in Microsoft's report."
date: 2026-11-06
sources:
  - name: "Microsoft Security Blog, ARTEX abuse expands as cybercriminals target financial sector, 6 November 2026"
    url: "https://www.microsoft.com/en-us/security/blog/2026/11/06/artex-abuse-expands-as-cybercriminals-target-financial-sector/"
---

Storm-3358 is a financially motivated cluster Microsoft tracks as Cambodia-based, mainly targeting financial organisations in South-East Asia. From October 2026 it used ARTEX together with conventional automated tooling.

## Method

Agents scanned internet-connected systems and exploited anonymous file upload and server-side request forgery. They then used netcat and curl to download open-source remote access trojans: WISP, vshell and AdaptixC2. Microsoft publishes example commands from those downloads.

## What was exploited

Web application flaws, with no CVE named. The mechanics of a file upload bug or an SSRF have not changed. What has changed is how many of them get tried on the same night.

## What the record does not say

Which victims were affected, and whether the access led to payment fraud. The report documents the tooling and tradecraft, not the losses.
