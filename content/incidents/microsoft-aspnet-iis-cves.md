---
title: "ASP.NET and IIS: brand-new CVEs, exploited within days"
standfirst: "Microsoft observed ARTEX and other frameworks exploiting two critical ASP.NET and IIS vulnerabilities in December 2026, days after the CVEs were published."
actor: "Multiple actors, unattributed in this report"
actor_class: "unattributed"
frameworks: ["ARTEX", "Unspecified AOFs"]
weakness: "CVE-2026-105519 (IIS path-equivalence remote code execution) and CVE-2026-142748 (.NET Framework code injection)"
vector: "cve"
cve_age: "new-cve"
zero_day: false
cwe: ["CWE-41", "CWE-94"]
target: "Internet-facing ASP.NET and IIS servers"
cves: ["CVE-2026-105519", "CVE-2026-142748"]
cve_published: 2026-12-08
sector: "Cross-sector"
first_seen: "December 2026"
outcome: "Active exploitation tracked; Microsoft warns that patching alone may leave attacker access through stolen keys and credentials"
class_note: "CVE-2026-142748 was published on 8 December 2026 and CVE-2026-105519 on 10 December 2026; Microsoft reported exploitation in the days that followed."
date: 2026-12-08
sources:
  - name: "Microsoft Security Blog, Beyond patching: Protecting your business against AI-enabled attacks like ARTEX, 11 December 2026"
    url: "https://www.microsoft.com/en-us/security/blog/2026/12/11/beyond-patching-protecting-your-business-against-ai-enabled-attacks-like-artex/"
  - name: "CVE-2026-105519 record, published 10 December 2026"
    url: "https://www.cve.org/CVERecord?id=CVE-2026-105519"
  - name: "CVE-2026-142748 record, published 8 December 2026"
    url: "https://www.cve.org/CVERecord?id=CVE-2026-142748"
  - name: "SOCRadar Threat Research Unit, ARTEX Agents Against U.S. Government Networks, 23 December 2026"
    url: "https://socradar.io/research/artex-agents-us-government-networks/"
---

On 11 December 2026 Microsoft reported active exploitation of two critical ASP.NET and IIS vulnerabilities and said ARTEX appeared in many of the ASP.NET attacks it reviewed. The CVEs are as fresh as it gets: CVE-2026-142748, a .NET Framework code injection, was published on 8 December, and CVE-2026-105519, an IIS path-equivalence flaw, on 10 December. Microsoft refers to the pair as NemesIIS and a separate IIS vulnerability.

## Method

The same scanners and web exploitation tooling as every other entry in this ledger. The difference is the clock. The fix and the exploit arrived in the same week.

## What was exploited

CVE-2026-105519 and CVE-2026-142748. Both CVE records describe remote code execution reachable over a network.

SOCRadar reported on 23 December 2026 that the operator behind the global NemesIIS campaign pointed ARTEX agents at 20 U.S. federal portals, mostly for reconnaissance. On a staging server tied to its research, agents deployed web shells at a federal foreign-affairs department, gained sysadmin rights on a database server and exfiltrated 1,221 files, 120 of them marked "Sensitive But Unclassified". See the [SOCRadar campaigns entry]({{< relref "/incidents/socradar-artex-government-campaigns" >}}).

## What the record does not say

Which of the two bugs was used where, and the full victim list. Microsoft's warning is that patching is not enough: an attacker who already holds keys or credentials keeps access after the update.
