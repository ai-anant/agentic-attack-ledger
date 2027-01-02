---
title: "Orlando Health: Epic EHR offline during ARTEX intrusion"
standfirst: "Orlando Health took select systems offline on 20 December 2026, later named ARTEX as the tool behind the attack, and restored its Epic health record on 31 December."
actor: "Unattributed"
actor_class: "unattributed"
frameworks: ["ARTEX"]
weakness: "Not disclosed; the health system has not said how the attack began"
vector: "not-recorded"
zero_day: false
cwe: []
target: "Orlando Health hospitals and facilities in Florida and Alabama"
sector: "Healthcare"
first_seen: "20 December 2026"
outcome: "Epic electronic health record offline from 20 December and restored across hospitals and facilities in Florida and Alabama on 31 December, emergency rooms open, MyChart partly unavailable, repeated staff password resets, other systems reconnected in phases"
class_note: "The health system's notices name ARTEX and the systems affected but describe no entry point, no weakness and no CVE, so the vector is left not recorded."
date: 2026-12-29
sources:
  - name: "BleepingComputer, Orlando Health confirms disruption caused by AI-powered ARTEX cyberattack, 26 December 2026"
    url: "https://www.bleepingcomputer.com/news/security/orlando-health-confirms-ai-powered-artex-cyberattack/"
  - name: "WBRC, Orlando Health aims to have systems back online by Thursday morning after cyberattack, 29 December 2026"
    url: "https://www.wbrc.com/2026/12/29/orlando-health-aims-have-systems-back-online-by-thursday-morning-after-cyberattack/"
  - name: "Osceola News Gazette, UPDATE: Orlando Health reports full restoration of digital system following Christmas week cyberattack, 31 December 2026"
    url: "https://www.aroundosceola.com/news/update-orlando-health-reports-full-restoration-digital-system-following-christmas-week"
---

Orlando Health, a hospital system in Florida, said it took select information technology systems offline on the evening of 20 December 2026 out of an abundance of caution following a cyberattack. Its notices, kept dated on the health system's own updates page at orlandohealth.com/updates, named the tool on 24 December: it was actively defending select systems against Artex, an AI-enabled hacking tool affecting organisations worldwide. Its public FAQ dates the shutdown to the evening of 20 December.

## Method

The health system published dated staff updates rather than a technical report. Epic, its electronic health record, went offline with the other systems, and staff worked from pen and paper. MyChart features returned in part on 24 December, while appointment scheduling, bill payment and prescription refill requests stayed unavailable. Prescriptions were written on paper forms carrying a specially authorised watermark; BleepingComputer reported that government agencies had approved their temporary use. The organisation required password resets for staff, and Epic provided 400 secure Chromebooks during the outage. On 26 December Orlando Health said it believed the attack was contained and was working with consultants to verify that systems were safe before restoration. Teams then reconciled the hospital census across its hospitals, and on 29 December the health system said it was on an aggressive schedule to bring systems back online by Thursday morning, 31 December. Its update page said all Orlando Health emergency rooms in Florida were open. On 31 December the health system reported that it had completed restoration of its Epic record across its hospitals and facilities in Florida and Alabama and coordinated a go-live at all its facilities that day, with other systems reconnected and monitored in phases. Chief executive David Strong said teams had performed thousands of surgeries and procedures during the outage.

## What was exploited

Not disclosed. Neither Orlando Health nor the reports that quote it describe an entry point, a vulnerability, a CVE or a stolen credential.

## What the record does not say

Who was behind the attack, how it began, and whether patient or employee data was accessed or stolen. The health system has not said that the intrusion started with a CVE or a leaked secret, and its notices name no group. BleepingComputer reported that Orlando Health had not disclosed how the attackers gained access.
