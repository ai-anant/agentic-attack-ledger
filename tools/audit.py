#!/usr/bin/env python3
"""Pre-build audit for the ledger.

Checks every incident file's front matter, validates the entry-vector class against
the CVE data that backs it, validates CWE identifiers against the known set, checks
prose rules, and writes static/data/incidents.json. Exits non-zero on the first
category of failure found so a bad build never ships.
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
    "title", "standfirst", "actor", "actor_class", "frameworks", "weakness",
    "vector", "zero_day", "cwe", "target", "sector", "first_seen", "outcome",
    "class_note", "date", "sources",
]
ACTOR_CLASSES = {"state", "criminal", "unattributed"}
VECTOR_CLASSES = [
    "cve", "exposed-secret", "valid-credential", "application-flaw",
    "misconfiguration", "software-vulnerability-unnamed", "supply-chain",
    "operator-exposure", "not-recorded",
]
CVE_AGE_BUCKETS = ["new-cve", "recent", "ancient"]
CVE_RE = re.compile(r"^CVE-\d{4}-\d{4,}$")
CWE_RE = re.compile(r"^CWE-\d+$")

CWE_NAMES = {
    "CWE-915": "Improperly Controlled Modification of Dynamically-Determined Object Attributes",
    "CWE-639": "Authorization Bypass Through User-Controlled Key",
    "CWE-287": "Improper Authentication",
    "CWE-22": "Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')",
    "CWE-41": "Improper Resolution of Path Equivalence",
    "CWE-89": "Improper Neutralization of Special Elements used in an SQL Command (SQL Injection)",
    "CWE-305": "Authentication Bypass by Primary Weakness",
    "CWE-306": "Missing Authentication for Critical Function",
    "CWE-470": "Use of Externally-Controlled Input to Select Classes or Code ('Unsafe Reflection')",
    "CWE-732": "Incorrect Permission Assignment for Critical Resource",
    "CWE-94": "Improper Control of Generation of Code (Code Injection)",
    "CWE-200": "Exposure of Sensitive Information to an Unauthorized Actor",
    "CWE-434": "Unrestricted Upload of File with Dangerous Type",
    "CWE-494": "Download of Code Without Integrity Check",
    "CWE-522": "Insufficiently Protected Credentials",
    "CWE-798": "Use of Hard-coded Credentials",
    "CWE-863": "Incorrect Authorization",
    "CWE-918": "Server-Side Request Forgery (SSRF)",
}

BANNED = [
    r"\bdelve\b", r"\bleverag\w+\b", r"\blandscape\b", r"\bthrilled\b",
    r"\bgame[- ]chang\w+\b", r"\bseamless\b", r"\bcutting[- ]edge\b",
    r"\bin today's\b", r"\blet's dive\b", r"\bunlock\b", r"\brobust\b",
    r"\bholistic\b", r"\bsynergy\b", r"\bjourney\b", r"\bdive deep\b",
    r"\bat the end of the day\b", r"\bmove the needle\b",
]
CONTRASTS = [
    r"\b(?:it|this|that) is not [^.]{2,70}\.\s+(?:it|this|that) is\b",
    r"\b(?:it|this|that) (?:isn't|is not) (?:about|just) [^.]{2,70}\.\s+(?:it|this|that)(?:'s| is)\b",
    r"\bnot just [^.]{2,60},\s*(?:it|this|that)(?:'s| is)\b",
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
    for pattern in CONTRASTS:
        for m in re.finditer(pattern, text, flags=re.IGNORECASE):
            line = text[: m.start()].count("\n") + 1
            errors.append(f"{label}:{line}: manufactured contrast {m.group(0)!r}")


def audit() -> int:
    import yaml  # noqa: F401  (ensured inside parse too)

    errors: list[str] = []
    records: list[dict] = []
    files = sorted(p for p in INCIDENTS.glob("*.md") if p.name != "_index.md")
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
        standfirst = str(data.get("standfirst", ""))
        if not (40 <= len(standfirst) <= 250):
            errors.append(f"{label}: standfirst length {len(standfirst)} outside 40-250 chars")
        frameworks = data.get("frameworks") or []
        if not isinstance(frameworks, list) or not frameworks or not all(isinstance(f, str) and f.strip() for f in frameworks):
            errors.append(f"{label}: frameworks must be a non-empty list of strings")
        actor_class = data.get("actor_class")
        if actor_class not in ACTOR_CLASSES:
            errors.append(f"{label}: actor_class {actor_class!r} not in {sorted(ACTOR_CLASSES)}")
        vector = data.get("vector")
        if vector not in VECTOR_CLASSES:
            errors.append(f"{label}: vector {vector!r} not in {VECTOR_CLASSES}")
        zero_day = data.get("zero_day")
        if not isinstance(zero_day, bool):
            errors.append(f"{label}: zero_day must be true or false, got {zero_day!r}")

        cwe = data.get("cwe")
        if cwe is None:
            cwe = []
            errors.append(f"{label}: cwe field missing (use [] when none)")
        if not isinstance(cwe, list):
            errors.append(f"{label}: cwe must be a list")
            cwe = []
        for item in cwe:
            if not isinstance(item, str) or not CWE_RE.match(item):
                errors.append(f"{label}: bad CWE id {item!r}")
            elif item not in CWE_NAMES:
                errors.append(f"{label}: CWE {item} not in the known map in tools/audit.py")
        if cwe != sorted(set(cwe)):
            errors.append(f"{label}: cwe must be sorted and unique")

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

        cve_age = data.get("cve_age")
        if vector == "cve":
            if not cves:
                errors.append(f"{label}: vector 'cve' requires at least one CVE id")
            if cve_age not in CVE_AGE_BUCKETS:
                errors.append(f"{label}: vector 'cve' requires cve_age in {CVE_AGE_BUCKETS}")
            pub_raw = data.get("cve_published")
            if pub_raw is None:
                errors.append(f"{label}: vector 'cve' requires cve_published")
            elif obs is not None:
                try:
                    pub = as_date(pub_raw, path, "cve_published")
                except Exception as exc:  # noqa: BLE001
                    errors.append(f"{label}: {exc}")
                else:
                    days = (obs - pub).days
                    if zero_day:
                        if cve_age != "new-cve":
                            errors.append(f"{label}: zero_day true requires cve_age 'new-cve'")
                    elif days < 0:
                        errors.append(f"{label}: date {obs} is before cve_published {pub}")
                    else:
                        expected = "new-cve" if days <= 30 else ("recent" if days <= 183 else "ancient")
                        if expected != cve_age:
                            errors.append(
                                f"{label}: cve_age {cve_age!r} but {days} days after CVE publication implies {expected!r}"
                            )
        else:
            if cves:
                errors.append(f"{label}: vector {vector!r} must not list CVEs")
            if cve_age is not None:
                errors.append(f"{label}: vector {vector!r} must not set cve_age")
            if data.get("cve_published") is not None:
                errors.append(f"{label}: vector {vector!r} must not set cve_published")
            if zero_day and vector != "cve":
                errors.append(f"{label}: zero_day true needs a cve mapping or a dedicated class")

        if vector == "not-recorded" and cwe:
            errors.append(f"{label}: vector 'not-recorded' cannot carry a CWE")

        note = str(data.get("class_note", ""))
        if len(note) < 20:
            errors.append(f"{label}: class_note too short ({len(note)} chars)")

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
        check_prose("\n".join([title, standfirst, str(data.get("weakness", "")), note]), label, errors)

        cve_pub = data.get("cve_published")
        if isinstance(cve_pub, (dt.date, dt.datetime)):
            cve_pub = cve_pub.isoformat()

        records.append({
            "slug": slug,
            "url": f"/incidents/{slug}/",
            "title": title,
            "standfirst": standfirst,
            "actor": data.get("actor"),
            "actor_class": actor_class,
            "frameworks": frameworks,
            "weakness": data.get("weakness"),
            "vector": vector,
            "cve_age": cve_age,
            "zero_day": zero_day,
            "cwe": [{"id": c, "name": CWE_NAMES[c]} for c in cwe if c in CWE_NAMES],
            "cves": cves,
            "cve_published": cve_pub,
            "class_note": note,
            "target": data.get("target"),
            "sector": data.get("sector"),
            "first_seen": data.get("first_seen"),
            "outcome": data.get("outcome"),
            "date": obs.isoformat() if obs else None,
            "sources": sources,
        })

    # capabilities page: the CVE year table and the body must agree both ways
    cap = CONTENT / "capabilities.md"
    if cap.exists():
        try:
            cap_data, cap_body = parse_front_matter(cap.read_text(encoding="utf-8"), cap)
        except Exception as exc:  # noqa: BLE001
            errors.append(f"content/capabilities.md: {exc}")
        else:
            rows = cap_data.get("cve_years") or []
            if not isinstance(rows, list) or not rows:
                errors.append("content/capabilities.md: cve_years missing or empty")
                rows = []
            data_cves: list[str] = []
            for row in rows:
                if not isinstance(row, dict) or not isinstance(row.get("year"), int) or not row.get("cves"):
                    errors.append("content/capabilities.md: each cve_years row needs integer year and cves list")
                    continue
                for c in row["cves"]:
                    if not isinstance(c, str) or not CVE_RE.match(c):
                        errors.append(f"content/capabilities.md: bad CVE id {c!r}")
                        continue
                    if int(c.split("-")[1]) != row["year"]:
                        errors.append(f"content/capabilities.md: {c} listed under {row['year']}")
                    data_cves.append(c)
            if len(data_cves) != len(set(data_cves)):
                errors.append("content/capabilities.md: duplicate CVE in cve_years")
            body_cves = set(re.findall(r"CVE-\d{4}-\d{4,}", cap_body))
            missing = sorted(set(data_cves) - body_cves)
            extra = sorted(body_cves - set(data_cves))
            if missing:
                errors.append(f"content/capabilities.md: cve_years lists CVEs absent from the page: {missing}")
            if extra:
                errors.append(f"content/capabilities.md: page mentions CVEs absent from cve_years: {extra}")

    # tools data (data/tools.json, rendered by layouts/_default/tools.html)
    tools_path = ROOT / "data" / "tools.json"
    if not tools_path.exists():
        errors.append("data/tools.json missing; run tools/make-tools-data.py")
    else:
        try:
            tools = json.loads(tools_path.read_text(encoding="utf-8"))
        except Exception as exc:  # noqa: BLE001
            errors.append(f"data/tools.json: {exc}")
        else:
            opens = tools.get("open_source") or []
            props = tools.get("proprietary") or []
            if not opens or not props:
                errors.append("data/tools.json: open_source and proprietary lists must be non-empty")
            names: list = []
            for t in opens:
                for k in ("name", "what", "seen", "link", "access", "used"):
                    if k not in t:
                        errors.append(f"tools: open-source row missing {k}: {t.get('name')!r}")
                if not str(t.get("link", "")).startswith("https://"):
                    errors.append(f"tools: bad link for {t.get('name')!r}")
                if not isinstance(t.get("used"), bool):
                    errors.append(f"tools: used must be bool for {t.get('name')!r}")
                names.append(t.get("name"))
            for t in props:
                for k in ("name", "type", "what", "seen", "link"):
                    if k not in t:
                        errors.append(f"tools: proprietary row missing {k}: {t.get('name')!r}")
                if not str(t.get("link", "")).startswith("https://"):
                    errors.append(f"tools: bad link for {t.get('name')!r}")
                names.append(t.get("name"))
            if len(names) != len(set(names)):
                errors.append("data/tools.json: duplicate tool names")
            comp = tools.get("comparison") or []
            if not isinstance(comp, list) or len(comp) != 5:
                errors.append("data/tools.json: comparison must list the five frameworks")
            for t in comp if isinstance(comp, list) else []:
                for k in ("name", "public_since", "licence", "human_role", "exposed", "status"):
                    if not t.get(k):
                        errors.append(f"tools: comparison row missing {k}: {t.get('name')!r}")
            counts = tools.get("counts") or {}
            if (counts.get("open_source") != len(opens)
                    or counts.get("proprietary") != len(props)
                    or counts.get("open_source_used") != sum(1 for t in opens if t.get("used") is True)):
                errors.append("data/tools.json: counts block does not match rows; rerun tools/make-tools-data.py")

    # style checks on the authored pages too
    for page in [CONTENT / "about.md", CONTENT / "method.md", CONTENT / "_index.md",
                 CONTENT / "advisories.md", CONTENT / "capabilities.md",
                 CONTENT / "mitigations.md", CONTENT / "tooling.md", CONTENT / "tools.md",
                 CONTENT / "incidents" / "_index.md"]:
        if page.exists():
            check_prose(page.read_text(encoding="utf-8"), page.relative_to(ROOT).as_posix(), errors)

    total = len(records)
    vector_counts = {k: sum(1 for r in records if r["vector"] == k) for k in VECTOR_CLASSES}
    age_counts = {k: sum(1 for r in records if r["cve_age"] == k) for k in CVE_AGE_BUCKETS}
    cwe_ids = sorted({c["id"] for r in records for c in r["cwe"]})
    zero_days = sum(1 for r in records if r["zero_day"])
    if sum(vector_counts.values()) != total:
        errors.append(f"partition: vector classes sum to {sum(vector_counts.values())}, expected {total}")
    if age_counts["new-cve"] + age_counts["recent"] + age_counts["ancient"] != vector_counts["cve"]:
        errors.append("partition: cve_age counts do not sum to the number of cve entries")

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
        "zero_days_reported": zero_days,
        "vector_classes": vector_counts,
        "cve_age_buckets": age_counts,
        "cwe_ids": cwe_ids,
        "incidents": records,
    }, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print(f"audit ok: {total} incidents, {len(files)} files")
    print("  vector: " + ", ".join(f"{k}={v}" for k, v in vector_counts.items()))
    print(f"  cve_age: {age_counts}; zero_days_reported={zero_days}")
    print(f"  cwe: {len(cwe_ids)} distinct across {sum(1 for r in records if r['cwe'])} entries: {', '.join(cwe_ids)}")
    print(f"  wrote {out.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(audit())
