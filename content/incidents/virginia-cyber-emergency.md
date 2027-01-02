---
title: "Virginia declares cyber emergency after AI-enabled attacks on state agencies"
standfirst: "Governor Spanberger signed Executive Order 27 on 31 December 2026 after attacks on social services, unemployment and wildlife systems, citing artificial intelligence that speeds attacks up."
actor: "Unattributed"
actor_class: "unattributed"
frameworks: ["Unspecified AOF"]
weakness: "Not recorded; the order cites a .NET attack on eight systems across four agencies plus attacks on social services, unemployment and a wildlife vendor"
vector: "not-recorded"
zero_day: false
cwe: []
target: "Virginia state agencies, including the Department of Social Services and the Department of Wildlife Resources, and a third-party vendor"
sector: "Government"
first_seen: "24 and 25 December 2026"
outcome: "45-day state of emergency from 31 December 2026, up to USD 12 million in emergency funds, National Guard activated to state active duty, emergency procurement authorised"
class_note: "The order attributes the escalation to artificial intelligence speeding up attacks and names no framework, entry vector or CVE, so the record stays at class level."
date: 2026-12-31
sources:
  - name: "Governor of Virginia, Governor Spanberger Declares State of Emergency in Response to Escalating Cyber Threats Across Virginia, 31 December 2026"
    url: "https://www.governor.virginia.gov/newsroom/news-releases/2026/december-releases/name-1131771-en.html"
  - name: "Governor of Virginia, Executive Order 27 (2026): Declaration of a State of Emergency Due to Escalating Cyber Threats, 31 December 2026"
    url: "https://www.governor.virginia.gov/media/governorvirginiagov/governor-of-virginia/pdf/eo/eo-27-declaration-of-a-state-of-emergency-due-to-escalating-cyber-threats.pdf"
  - name: "BleepingComputer, Virginia declares state of emergency over escalating AI cyberattacks, 31 December 2026"
    url: "https://www.bleepingcomputer.com/news/security/virginia-declares-state-of-emergency-over-escalating-ai-cyberattacks/"
---

On 31 December 2026 Governor Abigail Spanberger signed Executive Order 27 declaring a state of emergency in response to cyber threats and ongoing cyberattacks affecting agencies across Virginia. The order runs for 45 days from 31 December. It authorises up to USD 12 million in state funds, USD 2 million of it for the Department of Military Affairs, activates the Virginia National Guard to state active duty, continues the Virginia Emergency Support Team and its access to the Emergency Management Assistance Compact, lets agency heads waive state requirements and contract for cybersecurity, incident response and defence without normal procedures, and requires all cyber incidents and threats involving state agencies to be reported to the Cyber Center.

## Method

The order lists attacks through December. It says the mobilisation of a Virginia National Guard Cyber Team group on 15 December was needed because of widespread attacks on unemployment systems and a .NET attack that targeted eight systems across four agencies and an external vendor. It then records attacks between 24 and 25 December against the Virginia Department of Social Services, affecting multiple systems and applications including CommonHelp and the Virginia Case Management System, and against the Department of Wildlife Resources through its vendor Brandt Information Services, which hosts the Go Outdoors Virginia website. Both departments said they would contact affected Virginians as the scope became known. The order says artificial intelligence is materially increasing the speed, scale and optimisation of attacks and that existing response capability is insufficient.

BleepingComputer reports that Virginia is at least the fifth US state to declare an emergency in December, after Maryland, Missouri, Kansas and Wyoming, and places the declarations alongside a wave of AI-powered penetration testing frameworks such as ARTEX and Cairn. Neither the order nor the governor's release names a framework.

## What was exploited

Not recorded. The order describes a .NET attack on eight systems across four agencies and an external vendor, attacks on unemployment systems, and the December attacks on social services and wildlife systems, without naming a vulnerability, misconfiguration, CVE or entry point.

## What the record does not say

Which systems were accessed, what data was taken and how many Virginians were affected. The order names no actor and no framework. It cites a 3,000% increase in global incident-response calls since 1 December 2026 without identifying the providers.
