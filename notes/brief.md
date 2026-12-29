# Brief

What the user asked for (paraphrased from the thread):

- A Hugo-based site hosted on GitHub Pages that identifies and catalogues all ARTEX or similar AI-tool based attacks.
- For each: the methodology used, what was exploited, and a category for the vulnerability age: new CVE, less than 6 months old, ancient vulnerability.
- Working hypothesis: ARTEX is focusing on age-old bugs, so the focus should be fundamentals rather than AI fighting AI.
- Deliverable: create a GitHub repo with Hugo as the base and host it on GitHub Pages.

# Settlement choices

- Account: `ai-anant` (the token available in this environment). Repo `ai-anant/agentic-attack-ledger`. Site at https://ai-anant.github.io/agentic-attack-ledger/.
- Deploy mode: branch publish to `gh-pages` because the token has `repo` but not `workflow` scope.
- Hugo 0.173.2 extended, no theme, no external font or CSS dependency.
- Analytics: Plausible snippet from the standing ai-anant site preference.
- Licence: GPL-3.0.
- Catalogue data lives in the incident markdown front matter; `tools/audit.py` derives the JSON export and validates the buckets.

# What the data showed against the hypothesis

Most public incidents have no CVE at all (stolen app secrets, exposed keys, password spraying, a breached update channel). Where a CVE is named (the December 2026 ASP.NET and IIS pair), it is days old. The ancient bucket is empty because advisories rarely name CVEs, not because old bugs were absent. This is recorded on the About and Method pages rather than smoothed over.
