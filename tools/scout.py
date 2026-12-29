#!/usr/bin/env python3
"""Hourly scout for the Agentic Attack Ledger.

Fetches a fixed list of feeds, GitHub listings and the ThreatDefence detections
repository, keeps only items not seen before, queues them in notes/scout-queue.md
and prints the new candidates for the cron agent to triage.

Usage:
    python3 tools/scout.py            # normal run
    python3 tools/scout.py --seed     # mark everything current as seen, print nothing

State: notes/scout-state.json (seen ids)
Queue: notes/scout-queue.md (checklist the agent triages and annotates)
"""

from __future__ import annotations

import csv
import datetime as dt
import gzip
import io
import json
import os
import re
import subprocess
import sys
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NOTES = ROOT / "notes"
STATE = NOTES / "scout-state.json"
QUEUE = NOTES / "scout-queue.md"
CLONE = ROOT / ".scout" / "aad"

FEEDS = [
    ("The Record", "https://therecord.media/feed"),
    ("CISA advisories", "https://www.cisa.gov/cybersecurity-advisories/all.xml"),
    ("FBI IC3 PSA", "https://www.ic3.gov/PSA/rss"),
    ("Wiz", "https://www.wiz.io/feed/rss.xml"),
    ("CrowdStrike blog", "https://www.crowdstrike.com/en-us/blog/feed/"),
    ("ThreatDefence", "https://threatdefence.com/feed"),
    ("ThreatDown", "https://www.threatdown.com/blog/feed/"),
    ("ReversingLabs", "https://www.reversinglabs.com/blog/rss.xml"),
    ("Unit 42", "https://unit42.paloaltonetworks.com/feed/"),
    ("Microsoft Security Blog ARTEX tag", "https://www.microsoft.com/en-us/security/blog/tag/artex/feed/"),
]
KEYWORDS = re.compile(
    r"artex|antifox|agentic|ai[- ]driven|ai agent|autonomous|pentest|offensive framework|"
    r"hexstrike|hexstrike|cairn|pentagi|strix|hermes agent|darkmoon|xalgorix|redamon|"
    r"exploit[_ -]?agent|\bao[f]\b|\bllm\b|ai[- ]powered|machine speed",
    re.I,
)
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126 Safari/537.36"


def fetch(url: str, timeout: int = 25) -> bytes:
    headers = {"User-Agent": UA, "Accept": "*/*"}
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if "api.github.com" in url and token:
        headers["Authorization"] = "Bearer " + token
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        raw = r.read()
        if raw[:2] == b"\x1f\x8b":
            raw = gzip.decompress(raw)
        return raw


def strip_tags(s: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s or "")).strip()


def parse_date(s: str) -> str:
    s = (s or "").strip()
    if not s:
        return ""
    m = re.search(r"(\d{4}-\d{2}-\d{2})", s)
    if m:
        return m.group(1)
    try:
        from email.utils import parsedate_to_datetime

        return parsedate_to_datetime(s).date().isoformat()
    except Exception:  # noqa: BLE001
        return s[:20]


def feed_items(name: str, url: str) -> tuple[list[dict], str | None]:
    """Return (items, error). Each item: id, source, title, link, date."""
    try:
        raw = fetch(url).decode("utf-8", "replace")
        root = ET.fromstring(raw)
    except Exception as exc:  # noqa: BLE001
        return [], f"{name}: {type(exc).__name__}: {exc}"

    items: list[dict] = []
    # RSS 2.0
    for it in root.iter():
        tag = it.tag.split("}")[-1]
        if tag not in ("item", "entry"):
            continue
        children = {c.tag.split("}")[-1]: c for c in it}
        title = strip_tags(children.get("title").text if children.get("title") is not None else "")
        link = ""
        le = children.get("link")
        if le is not None:
            link = (le.text or "").strip() or le.attrib.get("href", "").strip()
        if not link:
            guid = children.get("guid")
            link = (guid.text or "").strip() if guid is not None else ""
        date = ""
        for k in ("pubDate", "published", "updated", "date"):
            if k in children:
                date = parse_date(children[k].text or "")
                if date:
                    break
        ident = link or title
        if not ident:
            continue
        items.append({"id": f"feed:{ident}", "source": name, "title": title, "link": link, "date": date})
    return items, None


def unit42_items() -> tuple[list[dict], str | None]:
    name = "Unit 42 timely threat intel"
    url = "https://api.github.com/repos/PaloAltoNetworks/Unit42-timely-threat-intel/contents/"
    try:
        rows = json.loads(fetch(url).decode("utf-8", "replace"))
    except Exception as exc:  # noqa: BLE001
        return [], f"{name}: {type(exc).__name__}: {exc}"
    out = []
    for r in rows if isinstance(rows, list) else []:
        n = r.get("name", "")
        if not re.match(r"^\d{4}-\d{2}-\d{2}.*\.txt$", n):
            continue
        link = r.get("html_url", "")
        out.append({
            "id": f"unit42:{n}", "source": name, "title": n, "link": link, "date": n[:10],
        })
    return out, None


def threatdefence_items() -> tuple[list[dict], str | None]:
    name = "ThreatDefence agentic-attack-detections"
    if CLONE.exists():
        subprocess.run(["git", "-C", str(CLONE), "pull", "-q", "--ff-only"], check=False, timeout=60)
    else:
        CLONE.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(
            ["git", "clone", "-q", "--depth", "1",
             "https://github.com/ThreatDefence/agentic-attack-detections", str(CLONE)],
            check=False, timeout=120,
        )
    if not (CLONE / "iocs" / "indicators.csv").exists():
        return [], f"{name}: clone missing"

    items: list[dict] = []
    seen_urls: set[str] = set()
    try:
        with open(CLONE / "iocs" / "indicators.csv", newline="", encoding="utf-8") as fh:
            for row in csv.DictReader(fh):
                u = (row.get("source_url") or "").strip()
                if not u or u in seen_urls:
                    continue
                seen_urls.add(u)
                src = (row.get("source") or "").strip()
                fw = (row.get("framework") or "").strip()
                items.append({
                    "id": f"td-ioc:{u}", "source": name,
                    "title": f"IOC source: {src} [{fw}]".replace("|", "/"),
                    "link": u, "date": "",
                })
    except Exception as exc:  # noqa: BLE001
        return [], f"{name} csv: {type(exc).__name__}: {exc}"

    # new framework folders and release headings
    try:
        for d in sorted(os.listdir(CLONE / "frameworks")):
            if (CLONE / "frameworks" / d).is_dir():
                items.append({
                    "id": f"td-fw:{d}", "source": name,
                    "title": f"Framework folder: {d}",
                    "link": f"https://github.com/ThreatDefence/agentic-attack-detections/tree/main/frameworks/{d}",
                    "date": "",
                })
        cl = (CLONE / "CHANGELOG.md").read_text(encoding="utf-8", errors="replace")[:4000]
        m = re.search(r"^##+\s*(.+)$", cl, flags=re.M)
        if m:
            ver = m.group(1).strip()
            items.append({
                "id": f"td-release:{ver}", "source": name,
                "title": f"Release heading: {ver}",
                "link": "https://github.com/ThreatDefence/agentic-attack-detections/blob/main/CHANGELOG.md",
                "date": "",
            })
    except Exception:  # noqa: BLE001
        pass
    return items, None


def load_state() -> dict:
    if STATE.exists():
        try:
            return json.loads(STATE.read_text(encoding="utf-8"))
        except Exception:  # noqa: BLE001
            pass
    return {"seen": {}}


def main() -> int:
    seed = "--seed" in sys.argv
    STATE.parent.mkdir(parents=True, exist_ok=True)
    state = load_state()
    seen = state.setdefault("seen", {})
    now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%MZ")

    candidates: list[dict] = []
    failures: list[str] = []
    for name, url in FEEDS:
        items, err = feed_items(name, url)
        if err:
            failures.append(err)
        candidates.extend(items)
    for fn in (unit42_items, threatdefence_items):
        items, err = fn()
        if err:
            failures.append(err)
        candidates.extend(items)

    # dedupe by id, keyword filter, drop seen
    unique: dict[str, dict] = {}
    for c in candidates:
        if c["id"] in unique:
            continue
        if not KEYWORDS.search(c["title"] + " " + c.get("link", "")):
            continue
        unique[c["id"]] = c

    new: list[dict] = []
    for ident, c in unique.items():
        if ident in seen:
            continue
        seen[ident] = now
        if not seed:
            new.append(c)

    state["last_run"] = now
    # keep the state file bounded
    if len(seen) > 20000:
        cutoff = sorted(seen.items(), key=lambda kv: kv[1], reverse=True)[:15000]
        state["seen"] = dict(cutoff)
    STATE.write_text(json.dumps(state, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

    if seed:
        print(f"scout seed complete: {len(unique)} matching items now marked seen ({now})")
        return 0

    # queue file
    if not QUEUE.exists():
        QUEUE.write_text("# Scout queue\n\nUnchecked items found by tools/scout.py. Triage each, then annotate the line with -> ADDED <slug> or -> SKIPPED <reason>.\n\n", encoding="utf-8")
    if new:
        lines = [f"- [ ] {c['date'] or '    -    '} | {c['source']} | {c['title']} | {c['link']}" for c in sorted(new, key=lambda x: (x['date'], x['source']))]
        with open(QUEUE, "a", encoding="utf-8") as fh:
            fh.write("\n".join(lines) + "\n")

    pending = 0
    for line in QUEUE.read_text(encoding="utf-8").splitlines():
        if line.startswith("- [ ]"):
            pending += 1

    print(f"SCOUT {now} new={len(new)} pending_in_queue={pending}")
    for f in failures:
        print(f"SOURCE FAILED: {f}")
    for c in sorted(new, key=lambda x: (x["date"], x["source"])):
        print(f"- {c['date'] or 'undated'} | {c['source']} | {c['title']} | {c['link']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
