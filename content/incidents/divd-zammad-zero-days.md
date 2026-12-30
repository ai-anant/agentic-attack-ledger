---
title: "DIVD breach: two Zammad zero-days, then a likely ARTEX operator"
standfirst: "DIVD and Merlon Security found two Zammad zero-days chained from session theft to root, then 990 agent-written scripts they say point towards ARTEX."
actor: "Unattributed"
actor_class: "unattributed"
frameworks: ["ARTEX"]
weakness: "Zammad WebSocket header leak giving session hijack (CVE-2026-102489), chained to root through the DEB package layout (CVE-2026-102490)"
vector: "cve"
zero_day: true
cwe: ["CWE-200", "CWE-732"]
cves: ["CVE-2026-102489", "CVE-2026-102490"]
cve_age: "new-cve"
cve_published: 2026-09-30
target: "DIVD's Zammad CSIRT ticketing server and the internal Jira, Confluence and mail services reached from it"
sector: "Non-profit security research"
first_seen: "21 September 2026 (forensic report published 24 November 2026)"
outcome: "990 custom-written scripts, 3,259 output files and 228 output directories on one Zammad server; 2,806 files and about 41,000 ticket titles exfiltrated; 4,121 email addresses, 34 phone numbers and 3 home addresses leaked"
class_note: "Two Zammad zero-days exploited on 21 September 2026 and published on 30 September; both CVEs cover the chain from unauthenticated session theft to root."
date: 2026-09-21
sources:
  - name: "DIVD CSIRT, case DIVD-2026-00014, last modified 25 November 2026"
    url: "https://csirt.divd.nl/cases/DIVD-2026-00014/"
  - name: "Merlon Security, Investigating the breach of DIVD's internal network (Project Fazant), version 1.5, 24 November 2026"
    url: "https://www.divd.nl/documents/DIVD-2026-00014-forensics-report.pdf"
  - name: "CVE-2026-102489 record, published 30 September 2026"
    url: "https://www.cve.org/CVERecord?id=CVE-2026-102489"
  - name: "CVE-2026-102490 record, published 30 September 2026"
    url: "https://www.cve.org/CVERecord?id=CVE-2026-102490"
---

DIVD published case DIVD-2026-00014 and, with Merlon Security, the Project Fazant forensic report on 24 November 2026. The attacker first probed DIVD's external perimeter at 07:40 UTC on 21 September 2026 and breached the Zammad CSIRT ticketing server at 19:27:58 UTC that day. DIVD contained the attack at 23:24 UTC on 22 September, about 26 hours after first access. The attacker exfiltrated 2,806 files and about 41,000 Zammad ticket titles; the leaked personal data covered 4,121 email addresses, 34 phone numbers and 3 home addresses, including 207 DIVD members.

## Method

The attacker stole the session cookie of a Zammad administrator who signed in at 18:53:50 UTC on 21 September. The cookie came from a bug in Zammad's WebSocket endpoint that leaked other users' HTTP headers, which Merlon describes as heartbleed-like. Seven minutes later the attacker reused the cookie. A package upload wrote a malicious Ruby email template, and a request to the user API rendered it and gave code execution as the zammad user. Nineteen minutes after that, the attacker wrote a file into `/etc/zammad/conf.d/` and killed the web worker; systemd restarted as root, ran the file and left a setuid copy of bash at `/var/tmp/i95/i95rootsh`.

From there the actor searched the Zammad API and database for passwords, deploy keys, private keys and WireGuard material, read the CSIRT mailbox with stolen IMAP credentials, and used ARP poisoning to sit between Confluence and its PostgreSQL database. A forged session token written into the database gave Confluence administrator access, and the same position was used against Jira. Merlon says no successful lateral movement beyond these systems was observed.

Merlon found 990 custom-written Python, Ruby and Bash scripts in `/tmp` and `/opt/zammad/public/`, with 3,259 output files and 228 output directories. Files carry names such as `i13245sched.sh`, matching the intent numbers ARTEX puts on its work. Two names contain the framework: the Zammad account `artex.ops@divd.nl`, created at 23:31:48 UTC on 21 September, and the API token `artex-i13033`, first seen at 23:24:21 UTC. Merlon says observations point towards ARTEX and that several indicators support the inference. The report also records ARP poisoning, packet injection, credential harvesting, backdooring of Zammad authentication and cron entries that ran webroot scripts as root.

## What was exploited

Zammad CVE-2026-102489, a session hijack through the WebSocket header leak that leads to remote code execution, and CVE-2026-102490, a local privilege escalation in the DEB and RPM packages where service processes started as root and ran files writable by the zammad account. Both were published on 30 September 2026, nine days after the intrusion, and Zammad fixed them in releases 7.2 and 7.2.2. DIVD reported them to Zammad on 24 September. The report notes that the package file-write behaviour was previously reported in 2021 as CVE-2021-42094 and that it remains part of Zammad's design.
