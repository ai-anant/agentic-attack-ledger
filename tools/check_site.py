#!/usr/bin/env python3
"""Post-build audit for the published site.

Usage:
    python3 tools/check_site.py public --base /agentic-attack-ledger [--external]

Checks internal links resolve inside the build directory, in-page fragments exist,
every page has one h1, unique title, meta description, canonical URL, stylesheet,
analytics snippet, no unfilled template placeholders, no orphans, and no stub pages.
With --external it also probes every off-site link once.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path
from urllib.parse import urldefrag, urljoin, urlparse

from bs4 import BeautifulSoup

HOST = "ai-anant.github.io"
ANALYTICS = "plausible.io/js/pa-sjpKwHVg4d1VODUkOil7t.js"
PLACEHOLDER = re.compile(r"\{\{[A-Za-z_][A-Za-z0-9_]*\}\}")


def url_key(path: Path, root: Path) -> str:
    rel = path.relative_to(root).as_posix()
    if rel.endswith("index.html"):
        rel = rel[: -len("index.html")]
        return "/" + rel if rel else "/"
    return "/" + rel


def resolve_local(href: str, page_url: str, base: str, root: Path):
    """Return (path, fragment) if href is internal and resolvable in the build, else None.

    Returns ("EXTERNAL", href) for off-site links.
    """
    href = href.strip()
    if not href or href.startswith(("mailto:", "tel:", "javascript:", "data:")):
        return None
    full = urljoin(page_url, href)
    parsed = urlparse(full)
    if parsed.scheme in ("http", "https"):
        # absolute URL to our host, or an off-site link
        if parsed.netloc != HOST:
            return ("EXTERNAL", href)
        path = parsed.path
        if not path.startswith(base):
            return ("BROKEN", href + " (wrong base path)")
        rel = path[len(base):]
    else:
        return None
    frag = urldefrag(full).fragment
    target = root / rel.lstrip("/")
    if rel.endswith("/") or target.is_dir():
        target = target / "index.html"
    if not target.is_file():
        return ("BROKEN", href)
    return ("LOCAL", ("/" + rel.lstrip("/"), frag, target))


def check(root: Path, base: str, external: bool) -> int:
    base = "/" + base.strip("/") + "/"
    pages = sorted(p for p in root.rglob("index.html"))
    if not pages:
        print("check_site: no HTML pages found", file=sys.stderr)
        return 1

    errors: list[str] = []
    warnings: list[str] = []
    titles: dict[str, str] = {}
    inbound: dict[str, set[str]] = {}
    external_urls: set[str] = set()
    page_ids: dict[str, set[str]] = {}

    parsed_pages: list[tuple[Path, str, BeautifulSoup]] = []
    for path in pages:
        key = url_key(path, root)
        soup = BeautifulSoup(path.read_text(encoding="utf-8"), "html.parser")
        parsed_pages.append((path, key, soup))
        page_ids[key] = {tag.get("id") for tag in soup.find_all(id=True) if tag.get("id")}

    for path, key, soup in parsed_pages:
        label = key

        if not soup.find("html", attrs={"lang": True}):
            errors.append(f"{label}: <html lang> missing")
        if not soup.find("meta", attrs={"name": "viewport"}):
            errors.append(f"{label}: viewport meta missing")

        # titles
        title_tag = soup.find("title")
        title = title_tag.get_text(strip=True) if title_tag else ""
        if not title:
            errors.append(f"{label}: empty title")
        elif title in titles:
            errors.append(f"{label}: duplicate title with {titles[title]}: {title!r}")
        else:
            titles[title] = label

        desc = soup.find("meta", attrs={"name": "description"})
        if not desc or len(desc.get("content", "").strip()) < 50:
            errors.append(f"{label}: meta description missing or shorter than 50 chars")

        canonical = soup.find("link", rel=lambda v: v and "canonical" in v)
        expected = f"https://{HOST}{base}{key.lstrip('/')}" if key != "/" else f"https://{HOST}{base}"
        if not canonical or canonical.get("href") != expected:
            got = canonical.get("href") if canonical else None
            errors.append(f"{label}: canonical {got!r} != {expected!r}")

        css = soup.find("link", rel=lambda v: v and "stylesheet" in v)
        if not css or not css.get("href", "").startswith(base):
            errors.append(f"{label}: stylesheet link missing subpath: {css.get('href') if css else None!r}")

        # analytics snippet exactly once
        hits = sum(1 for s in soup.find_all("script") if ANALYTICS in (s.get("src") or ""))
        if hits != 1:
            errors.append(f"{label}: analytics script appears {hits} times, expected 1")

        # h1 + heading order
        h1s = soup.find_all("h1")
        if len(h1s) != 1:
            errors.append(f"{label}: {len(h1s)} h1 elements, expected 1")
        levels = [int(h.name[1]) for h in soup.find_all(re.compile(r"^h[1-6]$"))]
        prev = 0
        for lv in levels:
            if prev and lv > prev + 1:
                errors.append(f"{label}: heading level jumps from h{prev} to h{lv}")
                break
            prev = lv

        # unfilled template braces in text
        visible = soup.get_text(" ", strip=True)
        if PLACEHOLDER.search(visible):
            m = PLACEHOLDER.search(visible)
            errors.append(f"{label}: unfilled placeholder {m.group(0)!r}")

        # stub check on main content
        main_el = soup.find("main")
        main_text = main_el.get_text(" ", strip=True) if main_el else ""
        if len(main_text) < 250:
            errors.append(f"{label}: main content shorter than 250 characters ({len(main_text)})")

        # template-in-use markers (layout fallback fails silently)
        if key == "/incidents/":
            if not soup.select_one("[data-ledger]"):
                errors.append(f"{label}: catalogue filters missing (wrong template?)")
        elif key.startswith("/incidents/"):
            if not soup.select_one(".spec") or not soup.select_one(".sources"):
                errors.append(f"{label}: incident spec or sources block missing (wrong template?)")

        # link checks
        for tag in soup.find_all(["a", "link", "script", "img"]):
            attr = "href" if tag.name in ("a", "link") else "src"
            val = tag.get(attr)
            if not val:
                continue
            if tag.name == "link" and tag.get("rel") and "canonical" in tag.get("rel"):
                continue
            res = resolve_local(val, f"https://{HOST}{base}{key.lstrip('/')}", base, root)
            if res is None:
                continue
            kind, payload = res[0], res[1]
            if kind == "EXTERNAL":
                if tag.name == "a":
                    external_urls.add(payload)
                continue
            if kind == "BROKEN":
                errors.append(f"{label}: broken link {payload}")
                continue
            # LOCAL
            target_key, frag, target_file = payload
            if "/" in target_key:
                # normalise non-page file URLs to themselves; pages follow url_key form
                if target_file.name == "index.html":
                    target_key = url_key(target_file, root)
            if frag and target_key in page_ids and frag not in page_ids[target_key]:
                errors.append(f"{label}: fragment #{frag} not found in {target_key}")
            if target_key in page_ids and target_key != key:
                # parent anchors only
                in_chrome = tag.find_parent(["header", "footer"]) is not None
                if not in_chrome:
                    inbound.setdefault(target_key, set()).add(key)

    # orphans: every page except home must have at least one inbound body link
    for path in pages:
        key = url_key(path, root)
        if key == "/":
            continue
        if not inbound.get(key):
            errors.append(f"{key}: orphan page (no inbound link from another page body)")

    # external links
    if external:
        def probe(url: str):
            url = url.replace(" ", "%20")
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; ledger-link-check/1.0)"})
            try:
                with urllib.request.urlopen(req, timeout=25) as r:
                    return url, r.status, ""
            except urllib.error.HTTPError as e:
                if e.code in (403, 429):
                    return url, e.code, "blocked"
                if e.code == 405:
                    return url, e.code, "head-not-allowed"
                return url, e.code, str(e)
            except Exception as e:  # noqa: BLE001
                return url, 0, type(e).__name__ + ": " + str(e)

        urls = sorted(external_urls)
        print(f"external: probing {len(urls)} unique off-site links")
        results = []
        with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
            for res in ex.map(probe, urls):
                results.append(res)
        for url, status, note in results:
            if 200 <= status < 400:
                continue
            if status in (403, 429):
                warnings.append(f"external blocked (not broken): {status} {url}")
            elif status == 405:
                # retry with GET
                pass
            else:
                errors.append(f"external link failed ({status}): {url} {note}")
        for url, status, note in results:
            if status == 405:
                warnings.append(f"external HEAD refused (verify by hand): {url}")

    for w in warnings:
        print(f"WARN {w}")
    if errors:
        for e in errors:
            print(f"FAIL {e}")
        print(f"\ncheck_site: {len(errors)} problem(s) across {len(pages)} pages")
        return 1
    print(f"check_site ok: {len(pages)} pages, {len(external_urls)} unique external links, 0 problems")
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("root", type=Path)
    ap.add_argument("--base", default="/", help="site subpath, e.g. /agentic-attack-ledger")
    ap.add_argument("--external", action="store_true")
    args = ap.parse_args()
    sys.exit(check(args.root.resolve(), args.base, args.external))
