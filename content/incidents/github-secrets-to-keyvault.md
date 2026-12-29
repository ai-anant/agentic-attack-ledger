---
title: "Public repository secrets to Azure Key Vault"
standfirst: "ARTEX agents searched GitHub for exposed credentials and, in one case, went from a public repo secret to an Azure Key Vault read in about five minutes."
actor: "Unattributed (multiple actors)"
actor_class: "unattributed"
frameworks: ["ARTEX"]
weakness: "Secrets committed to public GitHub repositories: credentials, application secrets, AI API keys"
vector: "exposed-secret"
zero_day: false
cwe: ["CWE-798"]
target: "Organisations with leaked secrets in public repositories"
sector: "Cross-sector"
first_seen: "October–November 2026"
outcome: "Azure Key Vault and Storage Account access, and abuse of Azure AI services in some cases"
class_note: "Secrets published in public GitHub repositories. No software vulnerability involved."
date: 2026-11-05
sources:
  - name: "Microsoft Security Blog, Threat actors use agentic AI tooling to find and abuse exposed secrets, 5 November 2026"
    url: "https://www.microsoft.com/en-us/security/blog/2026/11/05/threat-actors-use-agentic-ai-tooling-to-find-and-abuse-exposed-secrets/"
---

Microsoft observed threat actors using an agentic framework to search public GitHub repositories for secrets: credentials, application credentials and AI inference keys. Searching public code for keys is an old technique. The difference here is that the agent can read the repository, judge whether a key is useful and use it without a human operator in between.

## Method

Agents scan public code for keys, then test them against the service they belong to. Microsoft describes follow-on activity from 28 October 2026: successful service principal sign-ins from 199.19.77[.]84 across multiple application IDs, cloud resource discovery, and credential and data exfiltration from Azure Key Vault and Storage accounts. One case went from a GitHub scan to a Key Vault read in five minutes. Two further addresses, 65.87.223[.]26 and 157.22.126[.]128, showed vulnerability probing and reconnaissance of Azure AI workloads.

## What was exploited

Secrets that were already public. No CVE, no exploit, no misconfigured service. The victim published the key.

## What the record does not say

Which organisations were affected, and how many of the keys found were still valid. Microsoft's advice is the unglamorous list: scan your repositories, rotate what leaked, enable push protection.
