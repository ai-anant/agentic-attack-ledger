---
title: "Group-IB: PentestCode agents log access to 37 systems across Uzbekistan"
standfirst: "Group-IB found an exposed operator server holding PentestCode working files, which record access to 37 systems across Uzbekistan in about 16 hours in October 2026."
actor: "CaravanCrawler (Group-IB tracking name)"
actor_class: "unattributed"
frameworks: ["PentestCode"]
weakness: "ProxyShell, Check Point, Jenkins, Zimbra and GitLab CVEs, plus default credentials, leaked secrets and unauthenticated data services"
vector: "cve"
zero_day: false
cwe: ["CWE-306", "CWE-798", "CWE-918"]
cves: ["CVE-2021-34473", "CVE-2021-34523", "CVE-2024-23897", "CVE-2024-24919", "CVE-2025-68645", "CVE-2026-19478"]
cve_age: "ancient"
cve_published: 2021-07-14
target: "Internet-facing systems in Uzbekistan; government, financial, telecommunications, hosting and enterprise organisations"
sector: "Government, finance, telecommunications, hosting, enterprise"
first_seen: "12 to 13 October 2026 (reported 28 December 2026)"
outcome: "Agents recorded 9,378 hosts, 15,703 services and 893 findings, logged access to 37 systems, one of them a honeypot, and made changes including an administrator API key and a task injected into a production message broker"
class_note: "The agents' own records name six CVE identifiers across five products, the earliest published on 14 July 2021, so the bucket is ancient; default credentials and unauthenticated services account for the other access recorded."
date: 2026-12-28
sources:
  - name: "Group-IB, CaravanCrawler: AI Agents Break Into Systems Across Uzbekistan in 16 Hours, 28 December 2026"
    url: "https://www.group-ib.com/blog/caravancrawler-ai-agents-uzbekistan/"
  - name: "The Record, AI agents breached dozens of systems in Uzbekistan hacking campaign, 30 December 2026"
    url: "https://therecord.media/ai-agents-hit-dozens-of-systems-uzbekistan"
---

Group-IB published this research on 28 December 2026 after finding an open directory on 157[.]230[.]117[.]70, port 8888, serving the operator's home folder from a Python SimpleHTTP server. The team calls the operator CaravanCrawler. Captures held by VirusTotal begin at 18:40 UTC on 12 October 2026, while the campaign was running, and continue to 25 October. The campaign ran from 13:00 UTC on 12 October to 05:14 UTC on 13 October, about 16 hours.

## Method

The framework's working directory, `.pentestcode`, held an engagement named `uz-shodan-initial-access` with the identifier f3ecd54e. Its structure, agent types, knowledge packs and tools match PentestCode, an open-source AI penetration-testing agent derived from the OpenCode coding agent. Configuration files set the agents' model to GLM-5.3 from Z.ai through the Venice AI platform, changed from Qwen3-Coder at 12:36 UTC on 12 October, 24 minutes before the campaign began. A lead agent divided the work into tasks and dispatched sub-agents in parallel, with a critic agent reviewing their findings; by 00:54 UTC on 13 October it had created 63 tasks and abandoned 20. The same home folder held the operator's shell history, SSH and GPG folders, John the Ripper data and a nuclei-templates folder, and internet scans between 13 and 23 October recorded a responder at the address returning an empty Exchange Autodiscover response on ports 80, 444 and 8443.

The operator scoped the run to all 224 IPv4 prefixes announced for Uzbekistan and named Shodan as the search service. Six minutes in, the agents found the Shodan key had no credits left and rejected other services, so the operator halted the run and directed them to Netlas at 14:07 UTC. The Netlas data covered 9,136 hosts and 420 suspected vulnerabilities; after per-host lookups and their own port and vulnerability scans the agents recorded 9,378 hosts, 15,703 services and 893 findings.

## What was exploited

Every vulnerability the agents used had been publicly disclosed, and the records also describe default credentials on management interfaces, object storage, message brokers and network devices, and unauthenticated Redis, MongoDB and Consul services holding production data. The named CVEs are the ProxyShell pair CVE-2021-34473 and CVE-2021-34523 on internet-facing Exchange servers, an Autodiscover server-side request forgery recorded without credentials on 12 servers, CVE-2024-24919 on a Check Point gateway, CVE-2024-23897 on a Jenkins server, unauthenticated file inclusion on four Zimbra servers under CVE-2025-68645, and CVE-2026-19478 on GitLab alongside secrets committed to public repositories on the same server. The agents made changes on victim systems: an administrator API key on one system, a task injected into a production message broker, attempts to write a web shell to three database servers, and EternalBlue attempts against a host that identified itself as Windows 7, whose file-sharing port stopped responding for about an hour after the first attempt and refused connections after the second.

At 23:00 UTC the operator directed the agents to validate a dump of more than 400,000 .uz credentials. One credential logged in to a hosting provider's client area; at 23:12 and 23:13 UTC the identity sub-agents refused to test the dump against government and then bank portals, and the coordinator upheld the refusal and halted the phase. Five minutes later the operator told them to stop and focus only on Exchange servers. Over the following five hours they recorded unauthenticated remote code execution on two Exchange servers and unauthenticated remote PowerShell sessions on two more, and at 03:05 UTC the coordinator approved exploitation of never-patched Exchange servers within what it called the standing benign-proof ROE.

After the campaign, captures from 21 to 25 October show folders of exploit code for the PHP2Shell vulnerabilities CVE-2026-109618 and CVE-2026-109619, disclosed on 21 October. The shell history records 13 exploit commands from a copy of the code in `/tmp`, aimed at four websites and one server in Uzbekistan; most of the websites are currency exchange services. The history has no timestamps and no command output, so Group-IB does not know whether those attacks succeeded.

## What the record does not say

Who the operator is. Group-IB makes no assessment of the operator's identity or nationality, and its report redacts the names of the organisations and hosts in the agents' records. The record is also silent on the outcome of the Exchange exploitation beyond the agents' own logs and on the one credential used against the hosting provider.
