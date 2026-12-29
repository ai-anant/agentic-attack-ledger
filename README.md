# Agentic Attack Ledger

A Hugo site that catalogues ARTEX and similar agentic offensive framework (AOF) intrusions, and classifies each one by what was actually exploited and how old that weakness was.

Live site: https://ai-anant.github.io/agentic-attack-ledger/

## What it is

- One page per documented incident under `content/incidents/`.
- Age buckets: **new CVE** (30 days or less), **recent** (31 to 183 days), **ancient** (over 183 days), **no CVE** (credentials, secrets, configuration, supply chain), **undisclosed** (the public record is silent).
- Exploit classes: credential, web-app, cloud-identity, network-service, supply-chain, operator-exposure, undisclosed.
- A filterable catalogue at `/incidents/` and a small JSON export at `/data/incidents.json`.

## Repository layout

```
hugo.yaml                  site config
content/
  _index.md                home page copy
  about.md                 hypothesis and what the first pass shows
  method.md                bucket and class definitions
  advisories.md            primary advisories and detection repos
  incidents/               one markdown file per incident (source of truth)
layouts/                   base template, catalogue, incident detail
assets/                    css and filter js (fingerprinted)
tools/
  audit.py                 front matter, bucket and style gate; writes the JSON export
  check_site.py            post-build link, orphan, heading and metadata gate
  build.sh                 audit + build + checks
  publish.sh               build and push public/ to the gh-pages branch
notes/                     brief, decisions, source list
```

## Add an incident

1. Copy an existing file in `content/incidents/` and fill the front matter. Every field is required. `standfirst` is the one-line summary shown on the page.
2. Write the body with at least `## Method` and `## What was exploited`.
3. Run `python3 tools/audit.py`. If the bucket disagrees with the CVE publication date, the audit fails.
4. Run `./tools/build.sh` then `./tools/publish.sh`.

## Licence

GPL-3.0. See `LICENSE`.
