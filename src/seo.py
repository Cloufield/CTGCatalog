"""Search metadata: per-page <title>, description, robots and sitemap flags.

Runs last, over the generated Markdown, and adds front matter keys that
docs/overrides/main.html and docs/overrides/sitemap.xml read:

  seo_title     full <title> text (nav labels and page headings are not affected)
  description   <meta name="description">
  robots        "noindex, follow" on tag pages with too few entries
  seo_sitemap   false: leave the page out of sitemap.xml
  seo_canonical new page name, on pages that moved

Titles and descriptions come from src/seo_pages.yaml. Running it twice gives the same result,
so it is safe to repeat after a script rewrites a page:  python src/seo.py
"""
from __future__ import annotations

import html
import re
from pathlib import Path

import yaml

from i18n import IS_ZH, pick
from redirects import MOVED_PAGES

DOCS_DIR = Path(__file__).resolve().parents[1] / "docs"
PAGES_FILE = Path(__file__).with_name("seo_pages.yaml")

SITE_NAME = "CTGCatalog"

# Tag pages repeat cards from the listing pages. With fewer entries than this a tag page adds
# nothing to search results: it stays on the site but is not offered to search engines.
MIN_TAG_ENTRIES = 2
# Search results cut long descriptions; name fewer entries when their names are long.
MAX_TAG_NAMES_LENGTH = 80

_FRONT_MATTER = re.compile(r"\A---\n(.*?)\n---\n", re.S)
_CARD = '<article class="catalog-entry-card"'
_CARD_TITLE = re.compile(
    r'class="catalog-entry-card__title"[^>]*>\s*(?:<a[^>]*>)?([^<]*)'
)
_KEYS = ("seo_title", "description", "robots", "seo_sitemap", "seo_canonical")


def _entry_names(body: str) -> list[str]:
    names = [html.unescape(n).strip() for n in _CARD_TITLE.findall(body)]
    return list(dict.fromkeys(n for n in names if n))


def _listed(names: list[str], *, more: bool) -> str:
    if IS_ZH:
        text = "、".join(names)
        return text + ((" 等" if text[-1].isascii() else "等") if more else "")
    if more:
        return ", ".join(names) + " and more"
    return " and ".join([", ".join(names[:-1]), names[-1]]) if len(names) > 1 else names[0]


def _describe(what: str, names: list[str], total_names: int, entries: int) -> str:
    text = what
    if names:
        text += pick(": ", "：") + _listed(names, more=total_names > len(names))
    noun = "entry" if entries == 1 else "entries"
    return text + pick(
        f". {entries} {noun} with links and citations.",
        f"。共 {entries} 条，附链接与引用文献。",
    )


def _page_meta(rel: str, body: str, spec: dict) -> dict:
    title, what = spec["zh" if IS_ZH else "en"]
    meta = {"seo_title": f"{title} | {SITE_NAME}"}
    entries = body.count(_CARD)
    if not entries or rel == "Journals":
        meta["description"] = what
        return meta
    on_page = _entry_names(body)
    lowered = [n.casefold() for n in on_page]
    names = []
    for name in spec.get("names", ()):
        if any(name.casefold() in n for n in lowered):
            names.append(name)
        else:
            print(f"seo_pages.yaml: {rel}: '{name}' is no longer on the page, left out")
    meta["description"] = _describe(what, names, len(on_page), entries)
    return meta


def _tag_meta(tag: str, body: str) -> dict:
    entries = body.count(_CARD)
    on_page = _entry_names(body)
    names = on_page[:3]
    while len(names) > 1 and len(", ".join(names)) > MAX_TAG_NAMES_LENGTH:
        names.pop()
    meta = {
        "seo_title": pick(f"{tag}: Tagged Resources", f"标签“{tag}”下的资源") + f" | {SITE_NAME}",
        "description": _describe(
            pick(f"CTGCatalog resources tagged {tag}", f"CTGCatalog 中带有“{tag}”标签的资源"),
            names,
            len(on_page),
            entries,
        ),
    }
    if entries < MIN_TAG_ENTRIES:
        meta["robots"] = "noindex, follow"
        meta["seo_sitemap"] = False
    return meta


def _fallback_meta(rel: str, body: str, fm: dict) -> dict:
    """A page not in seo_pages.yaml yet: heading plus file name keeps the title unique."""
    print(f"seo_pages.yaml: no block for {rel}, using a generated title")
    heading = re.search(r"^# (.+)$", body, re.M)
    label = str(fm.get("title") or (heading.group(1) if heading else rel)).strip()
    section = rel.split("_")[0].split("/")[0]
    title = label if section.casefold() in label.casefold() else f"{label} ({section})"
    return _page_meta(rel, body, {"en": [title, title], "zh": [title, title]})


def apply_seo(docs_dir: Path = DOCS_DIR) -> int:
    specs = yaml.safe_load(PAGES_FILE.read_text(encoding="utf-8"))
    count = 0
    seen = set()
    for path in sorted(docs_dir.rglob("*.md")):
        rel = path.relative_to(docs_dir).with_suffix("").as_posix()
        text = path.read_text(encoding="utf-8")
        match = _FRONT_MATTER.match(text)
        fm = (yaml.safe_load(match.group(1)) or {}) if match else {}
        body = text[match.end():] if match else "\n" + text
        seen.add(rel)

        if rel in MOVED_PAGES:
            meta = {"seo_sitemap": False, "seo_canonical": MOVED_PAGES[rel]}
        elif rel in specs:
            meta = _page_meta(rel, body, specs[rel])
        elif rel.startswith("tags/"):
            heading = re.search(r"^# (.+)$", body, re.M)
            meta = _tag_meta(heading.group(1).strip(), body)
        else:
            meta = _fallback_meta(rel, body, fm)

        for key in _KEYS:
            fm.pop(key, None)
        fm.update(meta)
        dumped = yaml.safe_dump(fm, allow_unicode=True, sort_keys=False, width=10_000)
        path.write_text(f"---\n{dumped}---\n{body}", encoding="utf-8")
        count += 1

    for rel in specs.keys() - seen:
        print(f"seo_pages.yaml: block for {rel}, but no such page")
    return count


if __name__ == "__main__":
    print(f"SEO metadata: {apply_seo()} pages")
