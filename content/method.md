---
title: "How entries are classified"
description: "Definitions for the age buckets and exploit classes, and what an entry in the ledger requires."
---

Each incident gets exactly one age bucket, decided by what the public record says about the weakness that was used. I keep two more buckets for the cases where a bucket cannot honestly be assigned: no CVE, and undisclosed.

## Age buckets

- **New CVE**: a CVE published 30 days or less before the recorded exploitation.
- **Recent**: a CVE or documented weakness 31 to 183 days old at exploitation, so under six months.
- **Ancient**: a CVE or documented weakness more than 183 days old at exploitation, so over six months.
- **No CVE**: the weakness is an exposed or stolen credential, a configuration or design gap, a compromised update channel, or the attacker's own exposed infrastructure. No CVE applies.
- **Undisclosed**: the public record does not say what was exploited.

Empty buckets are reported, not hidden. A zero in the ancient bucket means no public report in this catalogue names a weakness older than six months. It does not prove old bugs were not used. Most summaries do not name a CVE at all.

## Exploit classes

- **Credential**: stolen secrets, valid accounts, password spraying, exposed keys.
- **Web application**: injection, file upload, SSRF, authentication bypass, web shells.
- **Cloud identity**: application credentials, OAuth abuse, service principals.
- **Network service**: scanning and attacking exposed services.
- **Supply chain**: updater channels, vendor applications, shared upstream components.
- **Operator exposure**: attacker-side infrastructure left open. Recorded because it is evidence about how these campaigns run, not because a victim was breached.
- **Undisclosed**: the record does not classify it.

## What an entry needs

- A public source that names the framework or agentic tooling, and a victim description or campaign.
- The weakness as reported. If the source does not name a CVE, the entry says so instead of guessing.
- One markdown file under `content/incidents/` with a YAML block. Fields: title, summary, actor, actor_class, frameworks, exploit_class, weakness, cves, cve_published, vuln_age, vuln_age_note, target, sector, first_seen, outcome, date, sources.

The build runs `tools/audit.py` before Hugo. It checks the fields, validates the age bucket against the CVE publication date where one exists, checks that the age buckets add up to the entry count, and fails on banned punctuation or filler in the prose.

## What this is not

A complete incident list. It is a catalogue of what has been published. Absence means the public record is quiet, not that nothing happened.

## Corrections

Open an issue or pull request on [GitHub](https://github.com/ai-anant/agentic-attack-ledger). Every entry links its sources, so a correction can point at the primary document.
