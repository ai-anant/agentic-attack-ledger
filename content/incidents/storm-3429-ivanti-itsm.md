---
title: "Storm-3429: Ivanti ITSM secrets signed in to Entra ID"
standfirst: "An AOF automated a campaign using client secrets stored in Ivanti ITSM, signing in as tenant application integrations and reading Microsoft Graph and mailboxes."
actor: "Storm-3429"
actor_class: "unattributed"
frameworks: ["Unspecified AOF"]
weakness: "Valid Ivanti ITSM integration client secrets from a breached Ivanti credential database"
vector: "exposed-secret"
zero_day: false
cwe: ["CWE-522"]
target: "Organisations using Ivanti ITSM with Microsoft 365 integrations"
sector: "Cross-sector"
first_seen: "18–21 December 2026"
outcome: "Graph enumeration, new client secrets and certificates added to other applications, storage account keys and AKS admin credentials retrieved, mailbox searches"
class_note: "Client secrets stored in a third-party ITSM database, then used as Entra application credentials. No CVE involved."
date: 2026-12-18
sources:
  - name: "Microsoft Security Blog, Storm-3429 uses AOFs and targets Ivanti integration credentials for Microsoft Graph reconnaissance and mailbox access, 22 December 2026"
    url: "https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/"
  - name: "Ivanti IT Service Management Security Incident advisory, 21 December 2026"
    url: "https://hub.ivanti.com/s/article/Ivanti-IT-Service-Management-Security-Incident?language=en_US"
---

Since 18 December 2026 Microsoft Defender Experts investigated a campaign it tracks as Storm-3429. Ivanti confirmed that a database storing credentials customers had shared with its ITSM product was accessed, and suspended its ITSM cloud environments. Microsoft assesses that the actor used an agentic offensive framework to automate the work.

## Method

The actor signed in to Microsoft Entra ID as organisations' Ivanti integrations using the applications' client secrets, from rotating cloud-hosted addresses. No user sign-in and no MFA prompt. Within minutes it was enumerating tenants, users, groups, roles, applications and managed devices through Graph. It then added client secrets and certificates to other applications and service principals, read storage account keys and AKS cluster admin credentials where permissions allowed, and searched mailboxes for credential terms.

## What was exploited

Valid application secrets. A secret stored in a third-party SaaS database was enough to sign in as the integration itself.

## What the record does not say

How many tenants were affected, and the full list of what was retrieved. Ivanti's advisory and Microsoft's post agree on the mechanics; the victim count is not in either summary.
