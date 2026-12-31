---
title: "About this ledger"
description: "Why the ledger exists, what the entries show about entry vectors, zero-days and CWEs, and how to read one."
---

I am Anant Shrivastava. I work on attack surface, supply chains and Linux, and I use these tools myself. I keep this ledger because the public reporting on ARTEX was long on autonomy and short on one question: what did the attackers actually exploit?

## The hypothesis

An autonomous framework is a speed multiplier. It does not make an old bug new. My hypothesis was that ARTEX and similar frameworks mostly find weaknesses that were already documented: old bugs, forgotten services, secrets in the wrong place. If that holds, the defence is fundamentals.

## What the record shows

- **Zero-days: two entries.** DIVD recorded two Zammad zero-days exploited on 21 September 2026 and published on 30 September, chained from a stolen session to root. Amazon recorded Cairn agents finding a path traversal in MONAI Label, exploited on 8 September 2026 and published as CVE-2026-133968 on 20 November. The other entries report no zero-day, and several do not describe the entry vector at all, so this is an absence of reporting.
- **Most recorded entry vectors are not CVEs.** Exposed secrets, valid credentials, application flaws with no CVE, exposed gateway keys and one breached update channel make up the bulk. The entries that name CVEs are the exception.
- **Most named CVEs are fresh.** CVE-2026-102489 and CVE-2026-102490 were exploited as zero-days nine days before publication, and CVE-2026-142748 and CVE-2026-105519 were published on 8 and 10 December 2026 and exploited in the days that followed.
- **No new CWE.** Every weakness mapped is an existing CWE identifier: path equivalence, path traversal, authentication bypass, insecure direct object reference, mass assignment, code injection, unrestricted upload, server-side request forgery, insufficiently protected credentials, hard-coded credentials, download without an integrity check, information exposure. Where the record does not describe the mechanism, the CWE is left empty.
- **One entry carries older CVEs.** Unit 42's Hermes Agent case maps eight CVEs the actor kept tooling for, the oldest published on 19 December 2025; its confirmed impact came from manual exploitation. The other named-CVE entries were days old at exploitation.

## How to read an entry

Each entry lists the entry vector, the weakness, the CVE and its age where one exists, the CWE class, whether a zero-day was reported, the outcome and the sources. Where the public record is silent, the field says not recorded or none named.

## What this is not

Not a threat feed and not a victim list. No personal data, no scraped leaks, no victim names where the public record keeps them anonymous. I am not mapping ATT&CK per entry; entry vectors and CWEs answer the question here, and ThreatDefence publishes ATT&CK layers per framework.

## Corrections

If you have a primary report I missed, or a CVE the reporting should have named, open an issue or a pull request on [GitHub](https://github.com/ai-anant/agentic-attack-ledger).
