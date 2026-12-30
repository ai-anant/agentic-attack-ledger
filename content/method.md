---
title: "How entries are classified"
description: "Definitions for entry vectors, CVE age, zero-days and CWE mapping, and what an entry in the ledger requires."
---

Each incident gets exactly one entry vector from the list below. CVE age applies only when the vector is a named CVE. Zero-day and CWE are recorded separately, so a gap in one column does not blur the others.

## Entry vectors

- **Named CVE**: a specific CVE identifier is exploited in the report.
- **Exposed secret**: keys, tokens or credentials found where they should not have been, such as a public repository, a configuration file or an exposed service.
- **Valid credential**: valid credentials obtained elsewhere and reused, with no software flaw needed in the target.
- **Application flaw**: a weakness in the application with no CVE assigned in the report, such as anonymous file upload or server-side request forgery.
- **Vulnerability, CVE unnamed**: the report describes a software vulnerability being exploited but does not name a CVE.
- **Supply chain**: a compromised vendor channel, update server or upstream component.
- **Attacker-side exposure**: the attacker's own infrastructure was left open. Recorded as evidence about how campaigns run, not as a victim entry vector.
- **Not recorded**: the public record does not describe how access was gained. It does not imply a CVE was involved.

## CVE age (named CVE only)

- **New CVE**: 30 days or less between CVE publication and the recorded exploitation.
- **Recent**: 31 to 183 days.
- **Ancient**: more than 183 days.

Zero-days exploited before publication are counted as new CVEs, with the publication date in `cve_published`.

Empty buckets are reported, not hidden. A zero in the ancient column means no public report here names an older CVE. It does not prove old bugs were not used.

## Zero-days

A zero-day means exploitation of a vulnerability that was unknown when it was used. The field is true only where a source says so. A zero-day later assigned a CVE keeps `zero_day: true` and `cve_age: "new-cve"`. The field is false where no source reports one, including entries whose vector is not recorded; the About page explains that gap.

## CWE mapping

A CWE identifier is recorded only where the report describes the mechanism well enough to name the class. The table lives in `tools/audit.py`, so an unfamiliar identifier fails the build instead of being typed in by hand. Every CWE in the ledger is a long-established entry in the public CWE catalogue. Where the mechanism is not described, the CWE stays empty.

## What an entry needs

- A public source that names the framework or agentic tooling, and a victim description or campaign.
- The weakness as reported. If the source does not name a CVE, the entry says so instead of guessing.
- One markdown file under `content/incidents/` with a YAML block. Fields: title, standfirst, actor, actor_class, frameworks, weakness, vector, zero_day, cwe, target, sector, first_seen, outcome, class_note, date, sources. `cves`, `cve_age` and `cve_published` are required only when the vector is `cve`.

The build runs `tools/audit.py` before Hugo. It checks the fields, validates CVE age against the CVE publication date, checks CWE identifiers against the known table, checks that the vector classes sum to the entry count, and fails on banned punctuation or filler in the prose.

## What this is not

A complete incident list. It is a catalogue of what has been published. Absence means the public record is quiet, not that nothing happened.

## Corrections

Open an issue or pull request on [GitHub](https://github.com/ai-anant/agentic-attack-ledger). Every entry links its sources, so a correction can point at the primary document.
