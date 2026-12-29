---
title: "About this ledger"
description: "Why I am cataloguing ARTEX and similar agentic attacks by vulnerability age, and what the first pass shows."
---

I am Anant Shrivastava. I have spent most of my working life around attack surface, supply chains and Linux, and I am not outside the AI wave. I use the tools. That is part of why I want a dull, factual ledger.

## The hypothesis

When a report says an AI agent found and exploited a weakness, the interesting variable is not the model. It is the weakness. My hypothesis was that ARTEX and the frameworks that copied it mostly succeed by finding things that were already documented: old bugs, forgotten services, secrets in the wrong place. If that is true, the defence is fundamentals done properly.

## What the first pass shows

- Most entries have no CVE at all. Stolen application secrets, keys in public repositories, password spraying and a breached software update channel account for the majority. That supports the fundamentals argument more directly than the original hypothesis did.
- Where a CVE is named, it is fresh. The two December ASP.NET and IIS vulnerabilities were published on 8 and 10 December 2026 and exploited in the days after.
- The ancient bucket is empty so far. That is a gap in reporting, not evidence. The CISA alert and the UK NCSC blog do not name a single CVE, and most vendor posts describe weakness types rather than products and versions.
- Microsoft says ARTEX introduces no new techniques and makes no attempt to obfuscate. What it changes is tempo.

So the honest version of my hypothesis today: agentic frameworks did not invent a new door, and they do not only use old ones. They walk through every door in the building at the same time, including the one you fixed last week and the one that was never built to lock.

## How to read an entry

Each entry lists the actor, the framework, the weakness, the age bucket, the outcome and the sources. Where the public record is silent, the field says undisclosed or none named. That is deliberate. I would rather show the hole than fill it with a guess.

## What this is not

It is not a threat feed and not a victim list. It does not collect personal data, scrape leaks or name victims where the public record keeps them anonymous.

## Corrections

If you have a primary report I missed, or a CVE that the reporting should have named, open an issue or a pull request on [GitHub](https://github.com/ai-anant/agentic-attack-ledger). A wrong bucket is exactly the kind of fix that belongs here.
