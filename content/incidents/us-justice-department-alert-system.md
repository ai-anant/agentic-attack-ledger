---
title: "US Justice Department: ARTEX logs led researchers to a breached alert system"
standfirst: "Gambit Security traced an intrusion into a crisis communications system for federal staff after the attackers left logs on an ARTEX server. Files were copied on 10 December 2026."
actor: "Unattributed"
actor_class: "unattributed"
frameworks: ["ARTEX"]
weakness: "A vulnerability in a widely used Microsoft platform, not publicly identified"
vector: "software-vulnerability-unnamed"
zero_day: false
cwe: []
target: "US Department of Justice crisis communications and emergency alert system for federal employees"
sector: "Government"
first_seen: "10 December 2026"
outcome: "Files copied from the system's databases on 10 December; Gambit Security said the data is believed to include phone numbers and text communications; the department took the system offline and reported no significant service disruptions"
class_note: "The reporting describes a Microsoft platform flaw used to reach the system and says the exact vulnerability was not publicly identified, so the entry is recorded as an unnamed software vulnerability."
date: 2026-12-16
sources:
  - name: "POLITICO, Justice Department investigating cyberattack on legacy system, 16 December 2026 (archived copy)"
    url: "https://web.archive.org/web/20261217031517/https://www.politico.com/news/2026/12/16/doj-cyberattack-legacy-system-ai-microsoft-01216051"
  - name: "The Hacker News, Hackers Breach U.S. Justice Department Emergency Alert System Using AI-Assisted Attack Tools, 17 December 2026"
    url: "https://thehackernews.com/2026/12/hackers-breach-us-justice-department.html"
---

The US Department of Justice confirmed on 16 December 2026 that it was investigating a cyberattack on a legacy system. A department spokesperson told Reuters and other outlets that the affected system was being decommissioned, that it had been taken offline, and that there were no significant service disruptions.

POLITICO reported on a Gambit Security report describing a system used to send crisis communications to federal employees during an emergency. Gambit Security is an Israeli firm. The Hacker News, relaying Forbes, said the target was the department's alert system, run by its Office of the Chief Information Officer, and that the server was hosted on Amazon GovCloud and offline as of 13 December. The department and Gambit did not name the system publicly.

## Method

The Hacker News reported that Eyal Sela, research lead at Gambit Security, found the intrusion after the attackers left their own logs on a server running ARTEX. Gambit declined to name the victim; a source with knowledge of the attacks told Forbes that it was the alert system. The reporting says the logs indicated stolen data on federal law enforcement personnel.

Gambit's report says the attackers copied files, including files from the system's databases, on 10 December 2026, and used artificial intelligence to study the system's weaknesses and identify other potential targets. "We believe the data includes phone numbers as well as textual communication," Gambit said, according to POLITICO. Researchers alerted the department in the days before the 16 December reports. The department has not confirmed what was taken, how many people are affected, or whether any alerts were missed while the system was offline.

The intrusion came during the wave of attacks on Microsoft IIS servers running classic ASP.NET that exploited CVE-2026-142748, called NemesIIS. Microsoft said its analysts directly observed ARTEX in many of those attacks, and that in earlier ARTEX attacks the tool's agents searched compromised servers for ASP.NET machine keys and database credentials. Reuters reported that around 80 government agencies, including NASA, the Department of Energy and the US Patent Office, were hit in the same wave, a count of organisations rather than servers. SOCRadar told Forbes another group had put the same alert system on a target list but did not attack it.

## What was exploited

Not publicly identified. The reports say the attackers reached the system through a vulnerability in a widely used Microsoft platform, and the department said it was assessing the impact of the Microsoft vulnerability and moving to fix it. The exact flaw used in this intrusion has not been named.

## What the record does not say

Who carried out the intrusion, what data was confirmed taken, and how many federal employees were affected. No public account ties this intrusion to a named actor or to the operator records in the Infrawatch NemesIIS campaign.
