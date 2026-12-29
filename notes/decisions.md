# Decisions

| # | Decision | Status | Why |
|---|---|---|---|
| 1 | Site title `Agentic Attack Ledger`, repo `agentic-attack-ledger` | settled | Neutral enough to cover ARTEX and other AOFs; the hypothesis is not baked into the name. |
| 2 | Hugo 0.173.2 extended binary, no theme | settled | Requested Hugo; hand-built templates keep the build dependency-free and easy to audit. |
| 3 | Source of truth is one markdown file per incident | settled | Editable from GitHub web UI, reviewable in PRs, and Hugo reads front matter directly. |
| 4 | Age buckets plus two non-CVE buckets (`not-a-cve`, `undisclosed`) | settled | Most incidents in the public record have no CVE; forcing them into an age bucket would be a guess. Empty age buckets stay visible in the summary because the zero is a finding. |
| 5 | Branch publish to `gh-pages` | settled | Available token scopes are `repo`, `gist`, `project`, `read:org`; no `workflow`. |
| 6 | Filters are client-side without a framework | settled | 16 rows, static table complete without JS; counts recompute against active filters. |
| 7 | Plausible analytics in the shared head partial | settled | Standing preference for ai-anant sites; cookieless. |
| 8 | `tools/audit.py` and `tools/check_site.py` gate every build | settled | Bucket/CVE-date consistency and link/orphan checks must run on the publish path. |
| 9 | GPL-3.0 licence | settled | Standing preference; not MIT. |
| 10 | Invite `anantshri` as collaborator (push) after publishing | open | Grant is an invitation the user must accept. |
| 11 | Replace `exploit_class` + `vuln_age` with `vector` + `cve_age`; add `zero_day` and `cwe` | settled | User feedback: "undisclosed CVE" conflated misconfiguration with missing evidence. One entry vector per incident, CVE age only for named CVEs, explicit zero-day and CWE fields. |
| 12 | No ATT&CK mapping for now | settled | Entry vector and CWE answer the zero-day and fundamentals question; ATT&CK adds labour without new signal. Revisit if a question needs it. |
| 13 | Attribute and use ThreatDefence agentic-attack-detections | settled | MIT licence. Its per-framework `source-code-signals.md` files give CVE-specific capability findings with file/line, now the `/capabilities/` page. Its repo-level totals (85 framework folders, 2,030 indicators, 2,013 rules over 151 ATT&CK techniques) and the 25 Nov 2026 exposed-console snapshot (7,495 addresses, 3,273 ARTEX/AntiFox) are cited on `/advisories/`. Their ATT&CK layers replace any per-entry ATT&CK mapping for now. |
| 14 | Tie the ledger to reducetheattacksurface.com | settled | Via the mitigation page and the footer link. The RTA site itself is untouched: its deploy is a manual rsync and its content needs editorial approval. |
| 15 | Remove the home "Why this is an attack surface reduction argument" callout | settled | User feedback: too on the nose. Replaced with a `/mitigations/` page that argues from the data (most entry vectors are hygiene, not new CVEs) that defender energy belongs in reducing attack surface, with one link to the manifesto at the end. About "Tied project" section also removed. |
| 16 | Home and About rewritten fact-first; stricter prose gate | settled | User feedback: home should be plain facts, not a speech. Removed kicker, metaphors and rhetorical lines; tagline is now "ARTEX and similar agentic attacks, classified by entry vector". Audit bans the wider AI-diction list and manufactured-contrast patterns ("It is not X. It is Y."). |
| 17 | CVE publication-year bar view on `/capabilities/` | settled | Shortcode `cve-year-bars` renders bars from `cve_years` front matter; audit checks that data and body mention the same CVE set two ways and that year prefixes match. Counts are capability rows, not incident use. |
| 18 | Home page reduced to title, one-line tagline, derived facts and recent entries | settled | User feedback: still too much text; describe the project in one line. Body prose removed from `content/_index.md`; navigation carries the other pages. Orphan check now counts global nav and footer links as inbound, because top-level pages are intentionally reachable from nav alone; detail pages still need a body link. |
