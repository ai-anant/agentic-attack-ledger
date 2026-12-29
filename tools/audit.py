#!/usr/bin/env python3
"""Pre-build audit for the ledger.

Checks every incident file's front matter, validates the age bucket against the
CVE publication date, validates prose rules, and writes static/data/incidents.json.
Exits non-zero on the first category of failure found so a bad build never ships.
"""

from __future__ import annotations

import datetime as dt
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INCIDENTS = ROOT / "content" / "incidents"
CONTENT = ROOT / "content"

REQUIRED = [
    "title", "standfirst", "actor", "actor_class", "frameworks", "exploit_class",
    "weakness", "cves", "vuln_age", "vuln_age_note", "target", "sector",
    "first_seen", "outcome", "date", "sources",
]
ACTOR_CLASSES = {"state", "criminal", "unattributed"}
EXPLOIT_CLASSES = {
    "credential", "web-app", "cloud-identity", "network-service",
    "supply-chain", "operator-exposure", "undisclosed",
}
AGE_BUCKETS = ["new-cve", "recent", "ancient", "not-a-cve", "undisclosed"]
CVE_RE = re.compile(r"^CVE-\d{4}-\d{4,}$")

BANNED = [
    r"\bdelve\b", r"\bleverage\b", r"\blandscape\b", r"\bthrilled\b",
    r"\bgame[- ]changer\b", r"\bseamless\b", r"\bcutting[- ]edge\b",
    r"\bin today's\b", r"\blet's dive\b", r"\bunlock the\b",
]
EM_DASH = "\u2014"


def parse_front_matter(text: str, path: Path):
    if not text.startswith("---\n"):
        raise ValueError(f"{path}: missing opening front matter fence")
    end = text.find("\n---\n", 4)
    if end == -1:
        raise ValueError(f"{path}: missing closing front matter fence")
    raw = text[4:end]
    body = text[end + 5:]
    try:
        import yaml
    except ImportError:
        raise SystemExit("PyYAML is required for the audit (pip install pyyaml)")
    data = yaml.safe_load(raw) or {}
    return data, body


def as_date(value, path: Path, field: str) -> dt.date:
    if isinstance(value, dt.datetime):
        return value.date()
    if isinstance(value, dt.date):
        return value
    if isinstance(value, str):
        return dt.date.fromisoformat(value)
    raise ValueError(f"{path}: {field} must be an ISO date, got {type(value).__name__}")


def check_prose(text: str, label: str, errors: list[str]):
    if EM_DASH in text:
        line = text[: text.index(EM_DASH)].count("\n") + 1
        errors.append(f"{label}:{line}: em dash found")
    for pattern in BANNED:
        for m in re.finditer(pattern, text, flags=re.IGNORECASE):
            line = text[: m.start()].count("\n") + 1
            errors.append(f"{label}:{line}: banned phrase {m.group(0)!r}")


def audit() -> int:
    import yaml  # noqa: F401  (ensured inside parse too)

    errors: list[str] = []
    records: list[dict] = []
    files = sorted(INCIDENTS.glob("*.md"))
    files = [p for p in files if p.name != "_index.md"]
    if not files:
        print("audit: no incident files found", file=sys.stderr)
        return 1

    for path in files:
        label = path.relative_to(ROOT).as_posix()
        try:
            data, body = parse_front_matter(path.read_text(encoding="utf-8"), path)
        except Exception as exc:  # noqa: BLE001
            errors.append(f"{label}: {exc}")
            continue

        for key in REQUIRED:
            if key not in data:
                errors.append(f"{label}: missing field {key!r}")

        slug = path.stem
        title = str(data.get("title", ""))
        summary = str(data.get("standfirst", ""))
        if not (40 <= len(summary) <= 240):
            errors.append(f"{label}: standfirst length {len(summary)} outside 40-240 chars")
        frameworks = data.get("frameworks") or []
        if not isinstance(frameworks, list) or not frameworks or not all(isinstance(f, str) and f.strip() for f in frameworks):
            errors.append(f"{label}: frameworks must be a non-empty list of strings")
        actor_class = data.get("actor_class")
        if actor_class not in ACTOR_CLASSES:
            errors.append(f"{label}: actor_class {actor_class!r} not in {sorted(ACTOR_CLASSES)}")
        exploit_class = data.get("exploit_class")
        if exploit_class not in EXPLOIT_CLASSES:
            errors.append(f"{label}: exploit_class {exploit_class!r} not in {sorted(EXPLOIT_CLASSES)}")
        age = data.get("vuln_age")
        if age not in AGE_BUCKETS:
            errors.append(f"{label}: vuln_age {age!r} not in {AGE_BUCKETS}")

        cves = data.get("cves") or []
        if not isinstance(cves, list):
            errors.append(f"{label}: cves must be a list")
            cves = []
        for cve in cves:
            if not isinstance(cve, str) or not CVE_RE.match(cve):
                errors.append(f"{label}: bad CVE id {cve!r}")
        if cves != sorted(set(cves)):
            errors.append(f"{label}: cves must be sorted and unique")

        try:
            obs = as_date(data.get("date"), path, "date")
        except Exception as exc:  # noqa: BLE001
            errors.append(f"{label}: {exc}")
            obs = None

        if age in {"new-cve", "recent", "ancient"}:
            if not cves:
                errors.append(f"{label}: bucket {age!r} requires at least one CVE")
            pub_raw = data.get("cve_published")
            if pub_raw is None:
                errors.append(f"{label}: bucket {age!r} requires cve_published")
            elif obs is not None:
                try:
                    pub = as_date(pub_raw, path, "cve_published")
                except Exception as exc:  # noqa: BLE001
                    errors.append(f"{label}: {exc}")
                else:
                    days = (obs - pub).days
                    if days < 0:
                        errors.append(f"{label}: date {obs} is before cve_published {pub}")
                    else:
                        expected = "new-cve" if days <= 30 else ("recent" if days <= 183 else "ancient")
                        if expected != age:
                            errors.append(
                                f"{label}: vuln_age {age!r} but {days} days after CVE publication implies {expected!r}"
                            )
        else:
            if cves:
                errors.append(f"{label}: bucket {age!r} must not list CVEs")
            if data.get("cve_published") is not None:
                errors.append(f"{label}: bucket {age!r} must not set cve_published")

        sources = data.get("sources") or []
        if not isinstance(sources, list) or not sources:
            errors.append(f"{label}: sources must be a non-empty list")
            sources = []
        for s in sources:
            if not isinstance(s, dict) or not s.get("name") or not s.get("url"):
                errors.append(f"{label}: each source needs name and url")
            elif not str(s["url"]).startswith(("http://", "https://")):
                errors.append(f"{label}: source url {s['url']!r} is not http(s)")

        for heading in ("## Method", "## What was exploited"):
            if heading not in body:
                errors.append(f"{label}: body missing heading {heading!r}")
        if len(body.strip()) < 450:
            errors.append(f"{label}: body shorter than 450 characters")
        check_prose(body, label, errors)
        check_prose("\n".join([title, summary, str(data.get("weakness", "")), str(data.get("vuln_age_note", ""))]), label, errors)

        cve_pub = data.get("cve_published")
        if isinstance(cve_pub, (dt.date, dt.datetime)):
            cve_pub = cve_pub.isoformat()

        records.append({
            "slug": slug,
            "url": f"/incidents/{slug}/",
            "title": title,
            "standfirst": summary,
            "actor": data.get("actor"),
            "actor_class": actor_class,
            "frameworks": frameworks,
            "exploit_class": exploit_class,
            "weakness": data.get("weakness"),
            "cves": cves,
            "cve_published": cve_pub,
            "vuln_age": age,
            "vuln_age_note": data.get("vuln_age_note"),
            "target": data.get("target"),
            "sector": data.get("sector"),
            "first_seen": data.get("first_seen"),
            "outcome": data.get("outcome"),
            "date": obs.isoformat() if obs else None,
            "sources": sources,
        })

    # style checks on the authored pages too
    for page in [CONTENT / "about.md", CONTENT / "method.md", CONTENT / "_index.md",
                 CONTENT / "advisories.md", CONTENT / "incidents" / "_index.md"]:
        if page.exists():
            check_prose(page.read_text(encoding="utf-8"), page.relative_to(ROOT).as_posix(), errors)

    # partition check: each single-valued facet must sum to the total
    age_counts = {k: sum(1 for r in records if r["vuln_age"] == k) for k in AGE_BUCKETS}
    class_counts = {k: sum(1 for r in records if r["exploit_class"] == k) for k in sorted(EXPLOIT_CLASSES)}
    total = len(records)
    if sum(age_counts.values()) != total:
        errors.append(f"partition: age buckets sum to {sum(age_counts.values())}, expected {total}")
    if sum(class_counts.values()) != total:
        errors.append(f"partition: exploit classes sum to {sum(class_counts.values())}, expected {total}")

    if errors:
        for e in errors:
            print(f"FAIL {e}", file=sys.stderr)
        print(f"\naudit failed: {len(errors)} problem(s) across {len(files)} incidents", file=sys.stderr)
        return 1

    records.sort(key=lambda r: (r["date"] or "", r["slug"]), reverse=True)
    out = ROOT / "static" / "data" / "incidents.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps({
        "generated": "by tools/audit.py",
        "count": total,
        "age_buckets": age_counts,
        "exploit_classes": class_counts,
        "incidents": records,
    }, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print(f"audit ok: {total} incidents, {len(files)} files")
    print("  age:   " + ", ".join(f"{k}={v}" for k, v in age_counts.items()))
    print("  class: " + ", ".join(f"{k}={v}" for k, v in class_counts.items() if v))
    print(f"  wrote {out.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(audit())
