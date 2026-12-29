---
title: "VAPOR PANDA: ARTEX on DeepSeek against espionage targets"
standfirst: "CrowdStrike tied VAPOR PANDA to ARTEX running on DeepSeek, with agents chaining credentials, SAML, XXE and container orchestration flaws across nine organisations."
actor: "VAPOR PANDA"
actor_class: "state"
frameworks: ["ARTEX"]
weakness: "Unrotated credentials from a 2022 mail-server directory export and a VPN configuration from a 2024 email leak"
vector: "valid-credential"
zero_day: false
cwe: ["CWE-522"]
target: "Pharmaceutical, semiconductor, defence, nuclear, financial and telecom organisations"
sector: "Cross-sector"
first_seen: "Reported October 2026"
outcome: "Post-exploitation at nine organisations; BLOODALCHEMY backdoor at two ministries; about 1.4 billion input tokens in one intrusion"
class_note: "No CVE. Supplied credentials opened the path; the agents then chained identity, cloud and container weaknesses."
date: 2026-10-29
sources:
  - name: "CrowdStrike, VAPOR PANDA Uses AI-Driven ARTEX to Grow Global Espionage Campaign, October 2026"
    url: "https://www.crowdstrike.com/en-us/blog/vapor-panda-uses-artex-to-scale-global-campaign/"
---

CrowdStrike reported that VAPOR PANDA ran ARTEX mainly on the Chinese-origin DeepSeek model, with a second commercial model it could not confirm, against organisations in pharmaceuticals, semiconductors, defence, nuclear and finance, and telecom providers in the United States, Belgium and the Philippines.

## Method

CrowdStrike confirmed post-exploitation at nine organisations and password-spraying or credential scanning against at least 12 more, including US think tanks and European government entities. In one intrusion the planning agents consumed around 1.4 billion input tokens. Recovered transcripts showed an operator issuing instructions in Chinese and directing the agents to write web shells, extract domain administrator passwords and inventory endpoint sensor coverage.

## What was exploited

At a Greek government entity the operator supplied a 2022 directory export from the mail server, with authentication keys apparently not rotated since, and a VPN client key described as originating from a May 2024 email leak. At US pharmaceutical victims the agents chained an unsigned SAML assertion and an XXE flaw to query the cloud instance metadata service, and used an unauthenticated orchestration service to obtain root in a production container, read LAPS passwords and abuse resource-based constrained delegation.

## What the record does not say

The full victim list. The report names sectors and countries, and two ministries where BLOODALCHEMY was deployed.
