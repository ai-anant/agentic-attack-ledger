---
title: "Wiz: Storm-0940 probes identity providers"
standfirst: "Wiz observed ARTEX activity against IT and software vendors in October 2026, probing Okta, Entra ID, Cognito and Microsoft 365 integrations."
actor: "Storm-0940 (UNC7228)"
actor_class: "state"
frameworks: ["ARTEX"]
weakness: "Compromised accounts followed by authentication probing: password spraying, OAuth callback manipulation, unsigned JWTs and account-recovery abuse"
vector: "valid-credential"
zero_day: false
cwe: ["CWE-522"]
target: "IT and software vendors; identity providers Okta, Entra ID and AWS Cognito"
sector: "Technology"
first_seen: "October 2026"
outcome: "Data theft from multiple entities in the US and Europe; first compromised account to deep access in about four hours, in one case 15 minutes"
class_note: "No CVE. Wiz describes probing of authentication flows on top of compromised access; password spraying ran at a median one attempt per second."
date: 2026-10-22
sources:
  - name: "Wiz Research, ARTEX in the Wild: Storm-0940 Expands Targeting of IT and Software Vendors, 22 October 2026"
    url: "https://www.wiz.io/blog/artex-in-the-wild-storm-0940-expands-targeting-of-it-and-software-vendors"
  - name: "Google Threat Intelligence Group and Mandiant, ARTEX and Friends: Enter Agentic Offensive Frameworks, 31 October 2026"
    url: "https://cloud.google.com/blog/topics/threat-intelligence/artex-and-friends-enter-agentic-offensive-frameworks"
---

Wiz Research published on 22 October 2026 an account of ARTEX activity throughout October 2026 against IT and software vendors. Wiz held that the activity overlapped with Microsoft's Storm-0940 reporting, which GTIG tracks as UNC7228.

## Method

The pattern Wiz recorded: download JavaScript bundles, source maps, runtime configuration and Swagger or OpenAPI documentation to find internal API routes; probe sign-in flows with fabricated OAuth codes and malformed state parameters; try unsigned JWTs across more than 60 variations of SSO routes in two minutes; spray passwords against Okta and Entra ID at a median one-second gap in bursts of 20 to 60 minutes, aimed at software engineers; abuse password-reset and account-recovery endpoints; register with disposable email addresses and then try to read other tenants' data. When an address was blocked another appeared within minutes.

## What was exploited

No CVE. Wiz identifies targeting, compromise and data theft affecting multiple entities in US and European enterprise software, industrial automation, semiconductor design and telecommunications, typically reaching deep system access from a first compromised account in around four hours, once in 15 minutes.

## What the record does not say

The names of the victims. GTIG notes the activity dates back to at least August 2026.
