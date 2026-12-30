---
title: "PaperCut campaign run from an exposed PentAGI workbench"
standfirst: "Hunt.io recovered a PaperCut exploitation workbench on one host presenting a PentAGI certificate; the operator's own files list 46 Active Directory domains and 45 live SOCKS5 pivots."
actor: "Unattributed"
actor_class: "unattributed"
frameworks: ["PentAGI"]
weakness: "PaperCut NG/MF Tapestry authentication bypass (CVE-2026-81578) chained to unsafe JDBC driver loading (CVE-2026-82078), plus an XML-RPC path where API controls were weak"
vector: "cve"
zero_day: false
cwe: ["CWE-305", "CWE-470"]
cves: ["CVE-2026-81578", "CVE-2026-82078"]
cve_age: "recent"
cve_published: 2026-08-28
target: "Internet-facing PaperCut NG/MF servers, most in the United States and United Kingdom"
sector: "Cross-sector; education in 18 of 46 identified Active Directory domains"
first_seen: "Exploitation from late August 2026; exposed directories observed from 3 September 2026; reported 15 October 2026"
outcome: "Operator files list 1,005 hosts in a reconnaissance pool across at least 45 countries, 45 targets with live reverse SOCKS5 pivots, 46 Active Directory domains and five confirmed Metasploit sessions from 2,165 logged attempts"
class_note: "Both CVEs were published on 28 August 2026 and the operator's notes date from the weeks that followed, putting the exploitation in the recent bucket."
date: 2026-10-15
sources:
  - name: "Hunt.io, Inside a PaperCut Attacker's AI Toolkit: Agent Instructions, Exploit Code, a Second RCE, and Victims Across 45+ Countries, 15 October 2026"
    url: "https://hunt.io/blog/papercut-attacker-ai-toolkit-exploit-code-second-rce"
  - name: "CVE-2026-81578 record, published 28 August 2026"
    url: "https://www.cve.org/CVERecord?id=CVE-2026-81578"
  - name: "CVE-2026-82078 record, published 28 August 2026"
    url: "https://www.cve.org/CVERecord?id=CVE-2026-82078"
---

Hunt.io published this research on 15 October 2026 after finding three open directories on 45.142.193[.]132, a host in Amsterdam. A self-signed certificate on port 33333, issued by a PentAGI CA to `localhost` with the DNS name `pentagi.local`, ties the server to the PentAGI offensive framework. Hunt.io first saw the directory listings on ports 8000, 18080 and 18081 between 22 May and 5 September 2026. The port 18080 listing held 1,924 files across 97 subdirectories, including a working PaperCut exploit project. GreyNoise and Blackpoint Cyber had already reported the campaign; Hunt.io reconstructs it from the operator's own files and cross-checks its country distribution against GreyNoise's.

## Method

The exposed project folder, `pupercut/poc/CVE-2026-81578-82078/`, held exploit scripts, triage results and an `AGENTS.md` file of about 19 KB in Russian and English. According to its header the file was the operating instructions for an AI coding agent run with Codex and a DeepSeek model. It sets workspace directories, asks for a status file roughly every ten minutes and permits up to 25 concurrent internal subagents. It also tells the model to assume the vulnerability exists and to try another approach after two failures. Hunt.io says the same infrastructure included a "GitHub Secret Dorker" with thousands of search patterns and about 2,900 SOCKS proxies, separate from the PaperCut operation.

Exploitation began with a read-only probe of a harmless configuration key to identify vulnerable hosts. Working scripts then sent Tapestry `quickFindForm` and `$Form` requests to change `user-lookup.db-driver`, `user-lookup.db-url` and `user-lookup.id-to-username-sql`. On PaperCut 26.x the chain points the JDBC driver at H2 and uses its `INIT` parameter to run inline Groovy through a Java alias. On 25.x and earlier it uses Derby's `SYSCS_EXPORT_QUERY_LOBS_TO_EXTFILE` to write a compiled class into PaperCut's `lib/` directory. The scripts reset the `user-lookup.*` settings in a `finally` block when they finish, which Hunt.io suggests may have helped the chain go unnoticed for several weeks.

The operator's notes record a second code execution path through the XML-RPC API at `/rpc/api/xmlrpc`. Where the API network allowlist was too permissive or no explicit API token had been configured, the handler fell back to the built-in administrator password as the token. Calls to `api.setConfigValue` and `api.lookUpUserNameByCardNo` then allowed the same Derby export trick without the Tapestry bug. A probe found nine hosts where the API responded.

After access, recovered tooling collected Windows SECURITY and SYSTEM registry hives and LSA secrets, parsed PaperCut database and LDAP credentials, established reverse SOCKS5 pivots through a Java bridge, and ran Metasploit's `papercut_ng_external_user_lookup_rce` module. Linux persistence used a chisel binary, `stage.sh` and `watch.sh` under `/var/tmp/.rs_live46_v5` with cron entries, including an `@reboot` entry, sending a reverse tunnel to port 18443. The port 8000 directory held 44 Metasploit log files with 2,165 logged attempts, 13 of them successful, and five confirmed interactive sessions. Six `kali-kits-*.tar.gz` archives packaged individual victims with credentials, domain details and proxy configurations for reuse.

## What was exploited

CVE-2026-81578, an authentication bypass in PaperCut MF and NG that lets unauthenticated requests reach administrative functions, and CVE-2026-82078, unsafe dynamic class loading in the database connection utilities that permits arbitrary Java bytecode. Both records were published on 28 August 2026, the day after PaperCut's advisory, and assign CWE-305 and CWE-470. Hunt.io recommends versions 26.0.5, 25.0.13 or 24.1.10 and later. A hardened Tapestry chain leaves the XML-RPC path open where that API is reachable with weak access controls.

## What the record does not say

Who the operator is. Hunt.io notes that the PentAGI certificate issuer appears on many unrelated hosts and that the operator's tooling shows up only on this server in its data, so the framework link is not an attribution. Victim organisations are not named; Hunt.io reports 46 distinct Active Directory domains and 45 targets with a live pivot at capture. It also cautions that the 2,165 attempts come from one set of Metasploit logs and that the campaign ran across several weeks.
