---
title: "Mitigations"
description: "What the ledger's evidence implies for defender priorities: most entry vectors are not CVEs, so the work is exposure and hygiene."
---

Most entries that describe an entry vector did not need a new CVE, an exploit chain or an AI detector. They used a secret that was already public, a credential that was valid, an internet-facing server that did not have to be there, or an update channel someone else could write to. The CVE entries describe bugs that were days old.

Patching still matters, especially on internet-facing services, and so do logging and detection. Most entries here turned on neither. They turned on surface that could have been removed or narrowed earlier.

## What the pattern suggests

- **Take consoles and services off the internet.** ThreatDefence's November 2026 snapshot found more than seven thousand addresses serving an agent console to the internet, 3,273 of them ARTEX or AntiFox. The [Unit 42]({{< relref "/incidents/unit42-european-government-entity" >}}) and [December Microsoft]({{< relref "/incidents/microsoft-aspnet-iis-cves" >}}) entries also start with an internet-facing web server. If nobody outside needs it, remove the exposure.
- **Get secrets out of public places and rotate what leaked.** Two entries start with secrets that were readable: a [public GitHub repository]({{< relref "/incidents/github-secrets-to-keyvault" >}}) and a web server's `web.config` in the [AntiFox case]({{< relref "/incidents/arctic-wolf-antifox-iis" >}}). Repository scanning, push protection and rotation cover this.
- **Shrink credential reach and lifetime.** The [ConnectWise]({{< relref "/incidents/storm-0940-connectwise-oauth" >}}), [Ivanti ITSM]({{< relref "/incidents/storm-3429-ivanti-itsm" >}}) and canary-key entries turn on a valid application or cloud credential. Least privilege, short-lived credentials and fewer long-lived client secrets in third-party tools reduce how much one leak yields.
- **Control the update path.** The [DEUTZ SerDia entry]({{< relref "/incidents/deutz-serdia-supply-chain" >}}) delivered credential stealers through the vendor's own updater. Integrity checking, pinned update sources and knowing which update servers can write to your fleet are hygiene work.
- **Patch internet-facing software quickly, and check for persistence.** The [December ASP.NET and IIS CVEs]({{< relref "/incidents/microsoft-aspnet-iis-cves" >}}) were exploited within days. Microsoft's warning still applies: a patched service can hold attacker keys and credentials.

## The general rule

Most of what is recorded here is hygiene failure at higher speed. The defender's work that follows is reducing surface: fewer exposed services, fewer secrets in reach, fewer standing credentials. The [Attack Surface Reduction Manifesto](https://reducetheattacksurface.com/) covers that practice by domain, and this ledger is the recent evidence for it.
