---
title: "DEUTZ SerDia updater: a breached update channel"
standfirst: "An AOF, potentially an ARTEX derivative, turned a compromised DEUTZ update server into credential theft on over a thousand devices."
actor: "Unattributed"
actor_class: "unattributed"
frameworks: ["ARTEX derivative (suspected)"]
exploit_class: "supply-chain"
weakness: "Compromised software update server (deutz-diagnose.de)"
cves: []
vuln_age: "not-a-cve"
vuln_age_note: "No CVE. The attackers wrote to an update channel that the installed software trusted."
target: "Users of DEUTZ SerDia engine diagnostic software"
sector: "Manufacturing"
first_seen: "2–3 December 2026"
outcome: "Credential-stealing malware on over a thousand devices across hundreds of organisations"
date: 2026-12-02
sources:
  - name: "Microsoft Security Blog, Agentic offensive framework used in software supply chain attack affecting hundreds, 14 December 2026"
    url: "https://www.microsoft.com/en-us/security/blog/2026/12/14/agentic-offensive-framework-used-software-supply-chain-attack-affecting-hundreds/"
---

On 14 December 2026 Microsoft published an investigation into a supply-chain attack that delivered credential-stealing malware through the updater for SerDia, DEUTZ's engine diagnostic software. Microsoft says an agentic framework, potentially an ARTEX derivative, was used. The hosting service for the update channel had been breached and was used to push malicious updates and collect stolen credentials.

## Method

The official updater began installing beacons on 2 December 2026 from 19:00 UTC, with wide distribution on 3 December. Microsoft observed the collection script revised and re-delivered seven times in under two hours. More than a thousand devices across hundreds of enterprises were affected.

## What was exploited

A trusted update channel. There was no vulnerability in the software. Whoever controlled the update server controlled the update.

## What the record does not say

Microsoft is explicit that iterative scripts and naming patterns do not prove an agentic framework directed the operation. The extent of AI involvement is still an open question, which is why this entry is labelled suspected.
