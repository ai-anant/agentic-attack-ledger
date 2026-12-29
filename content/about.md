---
title: "About this ledger"
description: "Why I am cataloguing ARTEX and similar agentic attacks by entry vector, and what the record says about zero-days, CVEs and CWEs."
---

I am Anant Shrivastava. I have spent most of my working life around attack surface, supply chains and Linux, and I am not outside the AI wave. I use the tools. That is part of why I want a dull, factual ledger.

## The hypothesis

When a report says an AI agent found and exploited a weakness, the interesting variable is not the model. It is the weakness. My hypothesis was that ARTEX and the frameworks that copied it mostly succeed by finding things that were already documented: old bugs, forgotten services, secrets in the wrong place. If that is true, the defence is fundamentals done properly.

## What the first pass shows

- **Zero-days: none reported.** No entry in the ledger describes the use of a vulnerability that was unknown when it was used. Several entries do not describe the entry vector at all, so this is an absence of reporting rather than proof that no zero-day was tried.
- **Most recorded entry vectors are not CVEs.** Exposed secrets, valid credentials, application flaws with no CVE, exposed gateway keys and one breached update channel make up the bulk. The entries that name CVEs are the exception.
- **The named CVEs are fresh.** CVE-2026-142748 and CVE-2026-105519 were published on 8 and 10 December 2026 and exploited in the days that followed. They are not old bugs given a second life.
- **No new CWE.** Every weakness the ledger maps is an existing CWE identifier: path equivalence, code injection, unrestricted upload, server-side request forgery, insufficiently protected credentials, hard-coded credentials, download without an integrity check, information exposure. Some of those identifiers are older than the people running the tooling. Where the record does not describe the mechanism, the CWE is left empty.
- **The ancient bucket is empty.** The CVEs named here are days old at exploitation. The government advisories describe weakness classes and name no CVEs at all.

## Why the zero matters

The question that kept coming back was how many zero-days ARTEX and its clones have actually deployed. On the public record, zero. The follow-up question is whether a zero-day would even be a new kind of mistake. Unlikely. An undiscovered bug usually sits inside a weakness class that already has a name; the code simply had not been read closely enough. That is a capacity problem in review, not a new taxonomy.

So the honest version of my hypothesis today: agentic frameworks did not invent a new door, and they do not only use old ones. They walk through every door in the building at the same time, including the one you fixed last week and the one that was never built to lock. What changed is throughput through known-broken doors.

## How to read an entry

Each entry lists the entry vector, the weakness, the CVE and age where one exists, the CWE class, whether a zero-day was reported, the outcome and the sources. Where the public record is silent, the field says not recorded or none named. That is deliberate. I would rather show the hole than fill it with a guess.

## What this is not

It is not a threat feed and not a victim list. It does not collect personal data, scrape leaks or name victims where the public record keeps them anonymous. I am also not mapping ATT&CK per entry yet. Entry vectors and CWEs cover the argument here; no need to decorate the data with a matrix until there is a question it answers.

## Tied project

This catalogue is the evidence file behind the [Attack Surface Reduction Manifesto](https://reducetheattacksurface.com/). The manifesto argues that security improves by deleting software, exposure and standing access. The ledger supplies recent numbers for that argument: entry vectors that are secrets, credentials, exposed consoles and update channels, and an internet-exposed console count that removal would shrink.

## Corrections

If you have a primary report I missed, or a CVE that the reporting should have named, open an issue or a pull request on [GitHub](https://github.com/ai-anant/agentic-attack-ledger). A wrong vector is exactly the kind of fix that belongs here.
