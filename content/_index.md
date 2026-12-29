---
title: "Agentic Attack Ledger"
description: "A catalogue of ARTEX and similar AI-agent framework intrusions, classified by what was exploited and how old that weakness was."
---

I have spent this month reading ARTEX reporting. Most of the discussion around it kept turning into AI fighting AI: guardrails, model routing, agent detection, prompt injection. All of that may matter later. Before any of it, I wanted one plain answer. What did the attackers actually break?

The working hypothesis was simple. An autonomous framework is a speed multiplier. It cannot make an old bug new. So most of the success should sit on weaknesses that were already documented, and mostly on boring ones: exposed keys, weak passwords, unpatched software, a web form nobody looked at since 2019.

A few weeks of public reporting in, the record says something slightly different and more useful. Where a CVE is named, it is fresh. Where the damage is serious, there is often no CVE at all: a secret committed to a public repository, an application credential that outlives its owner, an update channel anyone could write to. I have not found a public case that names an ancient CVE yet, which is not the same as proving one was not used.

Every entry is classified by what was exploited and how old that weakness was. The definitions live on the [method]({{< relref "/method" >}}) page, the reasoning is on the [about]({{< relref "/about" >}}) page, and the primary advisories and detection repositories are listed on the [advisories]({{< relref "/advisories" >}}) page. If you have a report I have missed, open an issue on [GitHub](https://github.com/ai-anant/agentic-attack-ledger).
