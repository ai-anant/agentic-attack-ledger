---
title: "Unit 42: CL-STA-1238 ran a Cairn fork against semiconductor, defence and civil-society targets"
standfirst: "A Chinese-speaking actor used a customised Cairn fork for 25 operations against 19+ organisations, with access or data retrieval at 10."
actor: "CL-STA-1238"
actor_class: "state"
frameworks: ["Cairn"]
weakness: "Known classes only: authentication bypass, insecure direct object reference, mass assignment, weak and default credentials, exposed cloud APIs, dated public CVEs"
vector: "application-flaw"
zero_day: false
cwe: ["CWE-287", "CWE-639", "CWE-915"]
target: "Advanced semiconductor manufacturing, US defence policy and civil society"
sector: "Cross-sector"
first_seen: "August–September 2026 (reported 12 November 2026)"
outcome: "25 operations against at least 19 organisations; unauthorised access or data retrieval at 10, including over a million personal records at one"
class_note: "Unit 42 lists only known weakness classes, with no CVE named for the intrusions."
date: 2026-08-01
sources:
  - name: "Palo Alto Networks Unit 42, Attackers Use Autonomous AI to Target Semiconductor, Defense and Civil Society Sectors, 12 November 2026"
    url: "https://unit42.paloaltonetworks.com/cairn-framework-ai-autonomous-attacks/"
---

Unit 42 reported on 12 November 2026 that a Chinese-speaking actor it tracks as CL-STA-1238 used a customised fork of Cairn for 25 operations against at least 19 organisations between August and September 2026. It assesses with moderate confidence that the activity is China-nexus intelligence collection.

## Method

Attackers supplied a target or root domain and a one-line goal, and in some tasks added environment information gathered earlier, such as VPN gateway addresses, group names and shared group passwords for several sites. Cairn paired the work with the Chinese models Zhipu GLM and DeepSeek from a controller hosted in Hong Kong (154.44.31[.]4) with an egress and staging node in the US (82.29.129[.]54). Access or data retrieval was confirmed at 10 organisations. Among the results Unit 42 lists roughly 500 user records from a defence-policy programme's identity platform, including .mil and .gov accounts, about 150,000 internal documents at an industrial-automation manufacturer, and more than one million personal records at one organisation.

## What was exploited

Known weakness classes, according to Unit 42: authentication bypasses, insecure direct object references, mass-assignment privilege escalation, weak and default credentials, exposed cloud APIs and dated public CVEs. No zero-day is described.

## What the record does not say

The names of the victims and the full list of affected organisations.
