---
title: "Storm-0940: ConnectWise Cloud Backup supply-chain abuse"
standfirst: "A China-state actor used ARTEX to automate scanning, password spraying and OAuth application abuse at downstream tenants after a ConnectWise compromise."
actor: "Storm-0940"
actor_class: "state"
frameworks: ["ARTEX"]
weakness: "Valid credentials for a vendor-owned multitenant OAuth application"
vector: "valid-credential"
zero_day: false
cwe: ["CWE-522"]
target: "Hundreds of organisations globally; ConnectWise Cloud Backup customers"
sector: "Cross-sector"
first_seen: "September 2026"
outcome: "Privileged cloud access in under three hours in several cases; Microsoft Graph reconnaissance, application credential changes and privilege edits"
class_note: "A vendor-owned multitenant OAuth application credential was compromised at source and reused against downstream tenants. No CVE involved."
date: 2026-09-01
sources:
  - name: "Microsoft Security Blog, AI-driven, large-scale nation-state campaign using ARTEX enables supply chain compromise, 21 October 2026"
    url: "https://www.microsoft.com/en-us/security/blog/2026/10/21/storm-0940-uses-artex-agentic-ai-connectwise-supply-chain-compromise/"
  - name: "Microsoft Security Blog, Threat actors use agentic AI tooling to find and abuse exposed secrets, 5 November 2026"
    url: "https://www.microsoft.com/en-us/security/blog/2026/11/05/threat-actors-use-agentic-ai-tooling-to-find-and-abuse-exposed-secrets/"
  - name: "Microsoft Security Blog, What defenders need to know about ARTEX, 25 November 2026"
    url: "https://www.microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex-agentic-ai-framework-threat-actors-abuse/"
---

From September 2026, Storm-0940 used ARTEX against hundreds of organisations across more than a dozen industries, including aerospace and defence, energy, financial services, government, semiconductors and think tanks. Microsoft attributes the ConnectWise multi-tenant application compromise to the same actor and says ARTEX accelerated the downstream work: scanning, password spraying and OAuth application abuse.

## Method

The actor did not need a new exploit. The supply-chain step yielded a valid application credential, and ARTEX agents used the access that credential already had. In affected Microsoft 365 tenants, Microsoft observed Graph reconnaissance, credential changes on applications and attempts to raise privileges. In several cases the path from first targeting to privileged cloud access took less than three hours.

## What was exploited

A vendor-owned multitenant OAuth application credential. A later Microsoft report names the pattern directly: a multitenant application credential compromised at the source and used against multiple downstream tenants. There is no CVE because nothing was broken. The credential was working as designed.

## What the record does not say

How the credential was first obtained is not spelled out in the ARTEX reports. Microsoft also notes that an affected application and a successful sign-in do not by themselves prove customer data was accessed.
