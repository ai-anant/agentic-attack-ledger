# Agentic Attack Ledger

A Hugo site that catalogues ARTEX and similar agentic offensive framework (AOF) intrusions, and classifies each one by how access was gained and what was actually exploited.

Live site: https://ai-anant.github.io/agentic-attack-ledger/

## What it is

- One page per documented incident under `content/incidents/`.
- **Entry vector** (one per incident): `cve`, `exposed-secret`, `valid-credential`, `application-flaw`, `software-vulnerability-unnamed`, `supply-chain`, `operator-exposure`, `not-recorded`.
- **CVE age** for the `cve` vector only: `new-cve` (30 days or less), `recent` (31 to 183 days), `ancient` (over 183 days).
- **zero_day** boolean and a **CWE** list per incident, validated against a known table in `tools/audit.py`.
- Headline numbers on the home page are derived from the incident pages: zero-days reported, incidents with a named CVE, distinct existing CWEs mapped.
- A filterable catalogue at `/incidents/` and a JSON export at `/data/incidents.json`.

## Repository layout

```
hugo.yaml                  site config
content/
  _index.md                home page copy
  about.md                 hypothesis, zero-day argument, what the record shows
  method.md                entry vector, CVE age, zero-day and CWE definitions
  advisories.md            primary advisories and detection repos
  incidents/               one markdown file per incident (source of truth)
layouts/                   base template, catalogue, incident detail
assets/                    css and filter js (fingerprinted)
tools/
  audit.py                 front matter, vector/CVE/CWE and style gate; writes the JSON export
  check_site.py            post-build link, orphan, heading and metadata gate
  build.sh                 audit + build + checks
  publish.sh               build and push public/ to the gh-pages branch
notes/                     brief, decisions, source list
```

## Add an incident

1. Copy an existing file in `content/incidents/` and fill the front matter. Every field is required except `cves`, `cve_age` and `cve_published`, which belong to the `cve` vector only.
2. Write the body with at least `## Method` and `## What was exploited`.
3. Run `python3 tools/audit.py`. A bucket that disagrees with the CVE publication date, an unknown CWE, or a `not-recorded` entry carrying a CWE fails the build.
4. Run `./tools/build.sh --external` then `./tools/publish.sh`.

## Licence

GPL-3.0. See `LICENSE`.
