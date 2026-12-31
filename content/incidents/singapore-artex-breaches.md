---
title: "Singapore police and CSA tie data breaches to ARTEX"
standfirst: "SPF and CSA said recent data breaches in Singapore involved agentic offensive frameworks, particularly ARTEX, and that police have identified suspects based overseas."
actor: "Unattributed"
actor_class: "unattributed"
frameworks: ["ARTEX", "CyberStrikeAI", "Cairn"]
weakness: "Credentials or secrets exposed in public assets, misconfigured systems, and inadequately secured internet-facing applications and APIs"
vector: "not-recorded"
zero_day: false
cwe: []
target: "Organisations in Singapore"
sector: "Cross-sector"
first_seen: "not recorded in the advisory"
outcome: "Data breaches at multiple Singapore organisations; police have identified individuals possibly linked to some attacks and sought help from foreign counterparts; no figures published"
class_note: "SPF and CSA name three classes of weakness behind the breaches but attribute none of them to a specific breach, so no single entry vector is recorded."
date: 2026-12-27
sources:
  - name: "Singapore Police Force and Cyber Security Agency of Singapore, joint advisory on investigations into the cyberattacks in Singapore, including the use of agentic offensive frameworks such as Artex, 27 December 2026"
    url: "https://www.police.gov.sg/media-hub/news/2026/12/20261227_joint_advisory_by_the_singapore_police_force_spf_and_the_cyber_security_agency_of_singapore_csa_on_investigations_into_the_cyberattacks_in_singapore_including_the_use_of_agentic_offensive_frameworks_such_as_artex"
  - name: "Cyber Security Agency of Singapore, Media Statement on Recent Reported Cyber Incidents, 13 November 2026"
    url: "https://www.csa.gov.sg/news-events/press-releases/media-statement-on-recent-reported-cyber-incidents/"
  - name: "The Straits Times, Recent data breaches involved use of AI tools such as Artex by suspects overseas: Police, CSA, 27 December 2026 (updated 30 December 2026)"
    url: "https://www.straitstimes.com/singapore/recent-data-breaches-involved-use-of-ai-agentic-offensive-frameworks-such-as-artex-police-csa"
---

On 27 December 2026 the Singapore Police Force and the Cyber Security Agency of Singapore published a joint advisory stating that the recent spate of data breaches against organisations in Singapore involved AI-enabled tools, including agentic offensive frameworks, which they believe were deployed by threat actors based overseas.

## Method

The advisory says investigations found that the cybercriminals behind the recent incidents used AOFs, particularly ARTEX, and gives CyberStrikeAI and Cairn as other examples of the class. It describes the frameworks' general capabilities, from searching for and abusing default or compromised credentials through scanning for exposed systems and exploiting vulnerabilities and misconfigurations, exploiting weaknesses in system design and APIs, moving within networks and extracting data. In these breaches the frameworks were used, it says, to discover and exploit fundamental security weaknesses, including credentials or secrets exposed in publicly accessible assets, misconfigured systems, and inadequately secured internet-facing applications and APIs. SPF said it has established the identity of individuals who may be linked to select attacks and has sought assistance from relevant foreign law enforcement counterparts; it declined to give further detail while investigations are ongoing. Separately, in a media statement on 13 November 2026 that named no tool, CSA said reported cyber incidents since September had averaged three times the January to August monthly figure.

## What was exploited

A mix, described only at class level. The advisory lists credentials or secrets exposed in publicly accessible assets, misconfigured systems, and inadequately secured internet-facing applications and APIs, without tying any of these to a named breach or naming a CVE.

## What the record does not say

How many organisations were breached, which sectors were affected, when the breaches happened, and how many individuals the police have identified. The advisory says only that investigations continue and that no further detail can be disclosed.
