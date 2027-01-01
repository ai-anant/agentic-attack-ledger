---
title: "BOSSAI: a twelve-agent mesh that reached emergency services data"
standfirst: "Acronis traced a lone Taiwan-based operator who ran twelve AI agents against hundreds of organisations in eleven countries, with confirmed data theft in three."
actor: "Unattributed (lone operator based in Taiwan)"
actor_class: "unattributed"
frameworks: ["Hermes Agent", "HexStrike AI", "Oktos", "CyberStrike"]
weakness: "SQL injection, unauthenticated records platforms, a hardcoded AES-256 key in frontend JavaScript and default database root credentials across separate targets"
vector: "application-flaw"
zero_day: false
cwe: ["CWE-306", "CWE-798", "CWE-89"]
target: "Hundreds of organisations in eleven countries, including Taiwanese emergency services and a lending firm, universities in Thailand and Mexican phone directories"
sector: "Multiple: emergency services, finance, education, e-commerce and gambling"
first_seen: "Twelve days of activity observed; reported 4 November 2026"
outcome: "Confirmed data exfiltration or system access at roughly 10 targets in three countries, including medical data and PII; about 15 more targets attacked without confirmed compromise"
class_note: "Separate targets fell to separate flaws, from SQL injection in university and lender databases to records platforms that answered without credentials, so the entry records the campaign's classes rather than one bug."
date: 2026-11-04
sources:
  - name: "Acronis Threat Research Unit, \"BOSSAI: Inside the AI attack mesh that targeted Taiwan's emergency services\", 4 November 2026"
    url: "https://www.acronis.com/en/tru/posts/bossai-inside-the-ai-attack-mesh-that-targeted-taiwans-emergency-services/"
---

Acronis Threat Research Unit published this account on 4 November 2026 after recovering about 9GB of operator material: attack orchestration logs, agent conversations, operator command histories, exploit tooling, credentials and victim data. It describes a single operator based in Taiwan running a mesh of twelve AI agents that the unit calls BOSSAI.

## Method

The agents had separate roles. Acronis lists Grok, OpenClaw, Claude Code and Codex as builders that assembled and maintained the infrastructure, and Hermes as the primary offensive agent, with Cursor, Trae and CyberStrike scanning targets and building exploits. HalberdStrike, a pentesting harness based on PenTestGPT, and a cracked Acunetix Web Vulnerability Scanner fed structured vulnerability reports into the pipeline. The MCP stack was trimmed to HexStrike AI, a Kali MCP server and a Ghidra bridge. Hermes cycled through at least nine models over 19 days, and the operator gave it standing authority to act without asking and report back only when a vulnerability was confirmed exploitable. Acronis says commercial models refused the offensive prompts, so the operator turned to locally run abliterated models, which hallucinated vulnerabilities and inflated findings. One reported critical Apache remote code execution was fabricated: the port was filtered, no Apache version was confirmed, and the platform's own re-examination downgraded every finding.

## What was exploited

Several different weaknesses. In Taiwan, agents found a Taipei fire-department patient-care records platform that exposed ECG readings, ambulance video and patient vital signs without credentials, and pulled case records from a city 119 emergency dispatch system's API covering seven Taipei districts. They surfaced a hardcoded AES-256 key in frontend JavaScript that exposed session-cookie contents including an administrator identity, and a partial SSRF relay path, without confirming full compromise of that system. At a Taiwanese lending-services firm they confirmed 16 SQL injection points in a MSSQL 2017 backend and extracted data from an account-information table. A mobile-payment provider's card-binding flow accepted the wrong CVV in a validation bypass the agents demonstrated end to end. A fire-dispatch technology vendor's database administration panel accepted default root credentials and exposed 18 or more database tables. In Thailand, automated SQL injection testing covered 489 potential targets across 45 universities, and Acronis confirmed extraction at three: an Oracle 9.2.0.4.0 database with a 2,563-row administrator table, full extraction of database tables at a second, and student information at a third. In Mexico the agents assembled about 206,800 residential phone records with names, addresses and postal codes from government statistical databases, postal-code registries and telecommunications authority data, and scraped about 124,000 records from a yellow-pages directory.

## What the record does not say

Which universities and emergency agencies were affected beyond the country and city details, when each intrusion began, and what a known-CVE webshell attempt against the fire-dispatch vendor targeted, beyond the fact that it failed. Acronis names no CVE for the successful access.
