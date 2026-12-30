#!/usr/bin/env python3
"""Check search metadata in the built sites (site/ and site/zh/). Exit 1 on any problem.

Every page: one non-empty title and description, canonical, hreflang pair pointing to pages that
exist. Indexable pages of one language: no two share a title or description. Sitemaps hold
exactly the indexable pages.
"""
from __future__ import annotations

import html
import re
import sys
from collections import defaultdict
from pathlib import Path

SITE = Path(__file__).resolve().parents[1] / "site"
BASE = "https://catalog.gwaslab.org/"


def _find(pattern: str, head: str) -> list[str]:
    return [html.unescape(m).strip() for m in re.findall(pattern, head)]


def _file_for(url: str) -> Path:
    return SITE / url.removeprefix(BASE) / "index.html"


def main() -> int:
    problems: list[str] = []
    indexable: dict[str, set[str]] = {"en": set(), "zh": set()}
    same: dict[tuple[str, str, str], list[str]] = defaultdict(list)
    counts = defaultdict(int)

    for path in sorted(SITE.rglob("index.html")):
        rel = path.parent.relative_to(SITE).as_posix()
        rel = "" if rel == "." else rel + "/"
        if rel.startswith("assets/"):
            continue
        lang = "zh" if rel.startswith("zh/") else "en"
        page = rel.removeprefix("zh/")
        head = path.read_text(encoding="utf-8").split("</head>", 1)[0]
        titles = _find(r"<title>(.*?)</title>", head)
        descs = _find(r'<meta name="description" content="(.*?)">', head)
        canon = _find(r'<link rel="canonical" href="(.*?)">', head)
        links = set(re.findall(r'<link rel="alternate" href="([^"]*)" hreflang="([^"]*)">', head))
        noindex = "noindex" in "".join(_find(r'<meta name="robots" content="(.*?)">', head))

        def bad(msg: str) -> None:
            problems.append(f"{rel or '/'}: {msg}")

        if len(canon) != 1:
            bad(f"{len(canon)} canonical links")
            continue
        if not _file_for(canon[0]).is_file():
            bad(f"canonical points to a missing page: {canon[0]}")
        if canon[0] != BASE + rel:
            counts[f"{lang} moved"] += 1
            if links:
                bad("moved page has hreflang links")
            continue

        if len(titles) != 1 or not titles[0]:
            bad(f"titles: {titles}")
            continue
        if len(descs) != 1 or not descs[0]:
            bad(f"descriptions: {descs}")
            continue
        want = {(BASE + page, "en"), (f"{BASE}zh/{page}", "zh"), (BASE + page, "x-default")}
        if links != want:
            bad(f"hreflang links: {sorted(links)}")
        for url, _ in want:
            if not _file_for(url).is_file():
                bad(f"no such translated page: {url}")

        if noindex:
            counts[f"{lang} noindex"] += 1
            continue
        counts[f"{lang} indexable"] += 1
        indexable[lang].add(BASE + rel)
        same[lang, "title", titles[0]].append(rel)
        same[lang, "description", descs[0]].append(rel)

    for (lang, kind, text), pages in same.items():
        if len(pages) > 1:
            problems.append(f"{lang}: same {kind} on {', '.join(pages)}: {text}")
    for lang, name in (("en", "sitemap.xml"), ("zh", "zh/sitemap.xml")):
        locs = set(re.findall(r"<loc>(.*?)</loc>", (SITE / name).read_text(encoding="utf-8")))
        for url in sorted(locs ^ indexable[lang]):
            problems.append(f"{name}: {'extra' if url in locs else 'missing'} {url}")
    robots = SITE / "robots.txt"
    if not robots.is_file() or "zh/sitemap.xml" not in robots.read_text(encoding="utf-8"):
        problems.append("robots.txt missing or without both sitemaps")
    if not indexable["en"] or not indexable["zh"]:
        problems.append("no indexable pages found")

    print("SEO check: " + ", ".join(f"{k} {v}" for k, v in sorted(counts.items())))
    for p in problems[:50]:
        print("  " + p)
    if problems:
        print(f"SEO check failed: {len(problems)} problem(s)")
        return 1
    print("SEO check: OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
