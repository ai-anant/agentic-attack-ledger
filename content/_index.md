---
title: "Agentic Attack Ledger"
description: "A catalogue of ARTEX and similar AI-agent framework intrusions, classified by how access was gained and what was exploited."
---

I have spent this month reading ARTEX reporting. Most of the discussion kept turning into AI fighting AI: guardrails, model routing, agent detection, prompt injection. All of that may matter later. Before any of it, I wanted one plain answer. What did the attackers actually break?

The working hypothesis was simple. An autonomous framework is a speed multiplier. It cannot make an old bug new. So most of the success should sit on weaknesses that were already documented, and mostly on boring ones: exposed keys, weak passwords, unpatched software, a web form nobody looked at since 2019.

A few weeks of public reporting in, the record is blunter than the hypothesis. No report in this ledger describes a zero-day. Where the entry vector is described at all, most entries are not CVEs: a secret in a public repository, a valid application credential, an application flaw with no CVE, exposed gateway keys, a breached update channel. Where a CVE is named, it is days old. Every CWE the ledger maps already existed in the public catalogue. The ancient bucket is empty so far, which is a reporting gap: the CISA, NCSC and FBI advisories do not name a single CVE.

Every entry states how access was gained, what was exploited, and which existing CWE the weakness maps to. The definitions are on the [method]({{< relref "/method" >}}) page, the reasoning on the [about]({{< relref "/about" >}}) page, the mitigations this evidence supports on the [mitigations]({{< relref "/mitigations" >}}) page, and the primary advisories and detection repositories on the [advisories]({{< relref "/advisories" >}}) page. If you have a report I have missed, open an issue on [GitHub](https://github.com/ai-anant/agentic-attack-ledger).
