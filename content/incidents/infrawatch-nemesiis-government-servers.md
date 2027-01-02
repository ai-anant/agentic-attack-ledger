---
title: "Infrawatch: ARTEX put web shells on 81 US government servers in 13 hours"
standfirst: "An operator's own register listed 144 web shells across 92 servers between 9 and 10 December 2026, a day after Microsoft patched the NemesIIS flaw."
actor: "Unattributed, assessed as a Chinese-speaking actor"
actor_class: "unattributed"
frameworks: ["ARTEX"]
weakness: "CVE-2026-142748 (NemesIIS) in Microsoft IIS and classic ASP.NET"
vector: "cve"
zero_day: false
cwe: ["CWE-94"]
cves: ["CVE-2026-142748"]
cve_age: "new-cve"
cve_published: 2026-12-08
target: "US federal, state and local government web servers"
sector: "Government"
first_seen: "9 December 2026"
outcome: "Web shells recorded on 92 servers, 81 of them US government servers with 123 working; full SYSTEM access on 31 servers; database secrets taken from a county land-records server"
class_note: "The CVE record was published on 8 December 2026 and the actor's own task records begin on 9 December, so the entry is a new-CVE case."
date: 2026-12-11
sources:
  - name: "Infrawatch, Chinese-speaking ARTEX actor gains access to over 80 U.S. government servers in under 13 hours, 11 December 2026"
    url: "https://infrawatch.com/blog/artex-us-government-servers-nemesiis"
  - name: "CVE-2026-142748 record, published 8 December 2026"
    url: "https://www.cve.org/CVERecord?id=CVE-2026-142748"
---

Infrawatch published this account on 11 December 2026 from an open directory on the operator's staging server. The actor kept a register of every web shell it planted, with the address, access key and its own test result. The register lists 144 web shells across 92 servers. On 81 US government servers at least one web shell answered the actor's test, for 123 working shells: 10 federal entities, 10 state agencies and 45 cities, counties and towns, across 65 organisations. The activity ran from the afternoon of 9 December to the early hours of 10 December 2026, under 13 hours.

## Method

Microsoft published the patch for CVE-2026-142748 on 8 December 2026. Infrawatch sensors recorded the first exploit attempt at 07:28 UTC on 9 December, and the actor's first register entry at 13:24 already showed a working web shell on a city server. The last entry is at 02:09 on 10 December.

The logs carry a task number on each line. In under 13 hours the counter advanced by 928, from 3726 to 4654. Infrawatch assessed ARTEX or a fork as almost certain: the logs call each numbered task an "intent", the scripts ran from the same task directory as ARTEX's official container image, and helper script names matched ARTEX working folders from unrelated intrusions. The exploit tooling had been written by a model inside the framework; the agent did not rely wholly on the public proof of concept but built a harness with 23 variants aimed at WAFs and load balancers, and sent upwards of 363 HTTP requests at one target. Where the main address was blocked it moved traffic to the staging server. Infrawatch saw the actor download the public proof of concept through command-line history and attempt the vulnerability manually against US military mail and portal servers first. Working notes in the register are partly in Chinese.

The register records 70 of the servers across 28 states at state and local level, plus two system-level web shells on a server belonging to a foreign ministry in Central Asia. Attempts against at least 1,386 US military servers all failed, as did attempts against a defence contractor and two federal health agencies. On 31 servers the actor reached NT AUTHORITY\SYSTEM with public privilege-escalation tools including EfsPotato and PrintSpoofer. It copied database secrets from a county land-records server on 10 December.

The activity became visible because the actor left its own working folder publicly readable from 09:46 UTC on 10 December, including the web-shell register, access keys, deployment scripts, command history and logs. Infrawatch collected the files at 13:18. It separately recorded 510K internet-facing servers running Microsoft IIS with classic ASP.NET on 11 December, 110K of them in the United States, and says it cannot assess whether a host is vulnerable from its version number alone.

## What was exploited

CVE-2026-142748, called NemesIIS, allows an unauthenticated attacker to run code on a Microsoft IIS server running older versions of ASP.NET. CISA added it to the Known Exploited Vulnerabilities catalog on 9 December 2026. Infrawatch puts the interval from Microsoft's patch to working access at about 23 hours, and says the first entry shows a shell already in place, so the real interval was probably shorter.

The web shells require the actor's key to run a command and can list, read and write files. They also carry the ability to extract the ASP.NET machine keys used to encrypt user sessions. Infrawatch advises rotating those keys after clean-up because a stolen key permits session hijacking after a shell is deleted, and searching web folders for hidden `.aspx` files and for any unfamiliar page extension such as `.q7x`.

## What the record does not say

The names of the 65 organisations. Infrawatch published counts by tier and state, not the victim list. It does not name the actor or link the campaign to any other activity.
