"""Entry metadata fields: preprint flag, dates, GWAS links, and related entries.

Fields (all optional; see .design/SCHEMA.md):

* ``PREPRINT`` (bool): the main source is a preprint. When absent, an entry with no PMID
  whose DOI (or ``PREPRINT_DOI``) is from bioRxiv / medRxiv / arXiv counts as a preprint.
* ``ADDED`` / ``LAST_REVIEWED`` (``YYYY-MM``): when the entry was added / last checked.
* ``GWAS_LINK`` (list): where a resource meets GWAS; values in ``GWAS_LINK_VALUES``.
* ``RELATED`` (list of CTG IDs): entries this one is used with. If any of them is a
  genetic-analysis entry, an entry with ``GWAS_LINK`` shows "Used in genetics", else
  "Potential".

Cards cannot know where another card lives until every page is written, so they emit
placeholder links (``ctg-entry:<id>`` and ``ctg-page:<stem>#<anchor>``) that
``resolve_placeholders`` rewrites into relative URLs after all pages exist.
"""
from __future__ import annotations

import html
import re
from pathlib import Path

import pandas as pd

import cross_links
from i18n import IS_ZH, pick, tr

_ROOT = Path(__file__).resolve().parents[1]
DOCS_DIR = _ROOT / "docs"
GWAS_LINKS_PAGE = "AI_GWAS_links"

# value -> (position, one-line meaning); order is the reading order on the page.
GWAS_LINK_VALUES: dict[str, tuple[str, str]] = {
    "phenotyping": ("Upstream", "Extract or define phenotypes from images, signals or records."),
    "analysis": ("Core", "Run the association test itself: covariate modelling, power, gene-level tests."),
    "interpretation": ("Downstream", "Explain loci with tissue, cell or clinical features; help prioritise genes."),
    "prediction": ("Downstream", "Combine polygenic scores with imaging or clinical data for risk prediction."),
    "validation": ("Downstream", "Validate scores or variant effects in clinical cohorts; PheWAS."),
    "translation": ("Downstream", "Move from targets to drugs."),
    "automation": ("Throughout", "Agents that run or assist genetic analysis."),
}

_PREPRINT_DOI_RE = re.compile(r"^(10\.1101/|10\.64898/|10\.48550/|arxiv)", re.I)


def as_list(value) -> list[str]:
    """List-valued field as a clean list of strings (JSON array, or ';'/','-separated text)."""
    if value is None:
        return []
    if isinstance(value, (list, tuple)):
        items = value
    else:
        try:
            if pd.isna(value):
                return []
        except (TypeError, ValueError):
            pass
        items = re.split(r"[;,]", str(value))
    return [str(v).strip() for v in items if str(v).strip()]


def _text(row, key) -> str:
    if key not in row.index:
        return ""
    v = row[key]
    if v is None or (isinstance(v, float) and pd.isna(v)):
        return ""
    return str(v).strip()


def is_preprint(row) -> bool:
    flag = row["PREPRINT"] if "PREPRINT" in row.index else None
    if isinstance(flag, bool):
        return flag
    if _text(row, "PMID"):
        return False
    return any(_PREPRINT_DOI_RE.match(_text(row, k)) for k in ("DOI", "PREPRINT_DOI"))


def is_genetic_entry(ctg_id: str, section: str) -> bool:
    """Complex-trait-genetics entries, plus AI applied to GWAS."""
    return section != "AI" or ctg_id.startswith("ai/gwas/")


# ctg_id -> (NAME, SECTION); filled by check_fields().
_ENTRIES: dict[str, tuple[str, str]] = {}


def check_fields(table: pd.DataFrame) -> None:
    """Fail the build on unknown RELATED IDs or GWAS_LINK values."""
    _ENTRIES.clear()
    for _, row in table.iterrows():
        _ENTRIES[row["CTG_ID"]] = (str(row["NAME"]).strip(), str(row.get("SECTION") or ""))
    errors = []
    for _, row in table.iterrows():
        cid = row["CTG_ID"]
        if "RELATED" in row.index:
            for ref in as_list(row["RELATED"]):
                if ref not in _ENTRIES:
                    errors.append(f"{cid}: RELATED has unknown ID {ref!r}")
                elif ref == cid:
                    errors.append(f"{cid}: RELATED lists itself")
        if "GWAS_LINK" in row.index:
            for v in as_list(row["GWAS_LINK"]):
                if v not in GWAS_LINK_VALUES:
                    errors.append(f"{cid}: GWAS_LINK has unknown value {v!r}")
    if errors:
        raise SystemExit("Entry field errors:\n  " + "\n  ".join(errors))


def usage_status(row) -> str | None:
    """'used' / 'potential' for entries with GWAS_LINK; None otherwise."""
    if "GWAS_LINK" not in row.index or not as_list(row["GWAS_LINK"]):
        return None
    if is_genetic_entry(row["CTG_ID"], str(row.get("SECTION") or "")):
        return "used"
    for ref in as_list(row["RELATED"]) if "RELATED" in row.index else []:
        name_section = _ENTRIES.get(ref)
        if name_section and is_genetic_entry(ref, name_section[1]):
            return "used"
    return "potential"


STATUS_LABELS = {"used": "Used in genetics", "potential": "Potential"}


# ── Card fragments (print_level._write_entry_card) ─────────────────────────


def header_badges_html(row) -> str:
    out = []
    if is_preprint(row):
        out.append(f'<span class="catalog-badge catalog-badge--preprint">{tr("Preprint")}</span>')
    status = usage_status(row)
    if status:
        out.append(
            f'<span class="catalog-badge catalog-badge--status-{status}">{tr(STATUS_LABELS[status])}</span>'
        )
    return "".join(out)


def _section(label: str, value_html: str, extra_class: str) -> str:
    return (
        f'  <section class="catalog-entry-card__section catalog-entry-card__section--{extra_class}">\n'
        f'    <div class="catalog-entry-card__field-name">{html.escape(tr(label))}</div>\n'
        f'    <div class="catalog-entry-card__value">{value_html}</div>\n'
        "  </section>\n"
    )


def field_sections_html(row) -> str:
    out = []
    links = as_list(row["GWAS_LINK"]) if "GWAS_LINK" in row.index else []
    if links:
        parts = [
            f'<a href="ctg-page:{GWAS_LINKS_PAGE}#{v}">'
            + (
                f"{tr(GWAS_LINK_VALUES[v][0])} · {html.escape(tr(v))}</a>"
                if IS_ZH
                else f"{GWAS_LINK_VALUES[v][0].lower()} · {html.escape(v)}</a>"
            )
            for v in links
            if v in GWAS_LINK_VALUES
        ]
        out.append(_section("Where it meets GWAS", " / ".join(parts), "gwas-link"))
    related = as_list(row["RELATED"]) if "RELATED" in row.index else []
    if related:
        parts = [
            f'<a href="ctg-entry:{html.escape(r, quote=True)}">'
            f"{html.escape(_ENTRIES.get(r, (r, ''))[0])}</a>"
            for r in related
        ]
        out.append(_section("Used with", " · ".join(parts), "related"))
    dates = []
    if _text(row, "ADDED"):
        dates.append(f"{tr('Added')} {html.escape(_text(row, 'ADDED'))}")
    if _text(row, "LAST_REVIEWED"):
        dates.append(f"{tr('Reviewed')} {html.escape(_text(row, 'LAST_REVIEWED'))}")
    if dates:
        out.append(f'  <p class="catalog-entry-card__dates">{" · ".join(dates)}</p>\n')
    return "".join(out)


# ── GWAS links page ─────────────────────────────────────────────────────────


def write_gwas_links_page(table: pd.DataFrame) -> int:
    rows = [r for _, r in table.iterrows() if "GWAS_LINK" in r.index and as_list(r["GWAS_LINK"])]
    lines = [
        "---",
        f"title: {tr('AI by GWAS step')}",
        "---",
        "",
        f"# {tr('AI by GWAS step')}",
        "",
        '<div class="catalog-nav-lead" markdown="block">',
        "",
        pick(
            "AI models, agents, datasets and GWAS studies grouped by the step of a genetic study "
            "they serve: upstream as phenotypes, in the association analysis itself, downstream "
            "for interpretation, prediction, validation and translation, or throughout as "
            "automation. **Used in genetics** means the catalog lists a genetic study or method "
            "that uses it (see *Used with* on its card); **Potential** means none is listed yet.",
            "AI 模型、智能体、数据集和 GWAS 研究，按其服务于遗传研究的哪一步分组：上游提供表型，"
            "中间是关联分析本身，下游用于解读、预测、验证和转化，或者作为自动化贯穿全流程。"
            "**已用于遗传学研究**表示目录中列有使用它的遗传研究或方法（见卡片上的*配合使用*）；"
            "**潜在**表示目前还没有列出。",
        ),
        "",
        "</div>",
        "",
    ]
    for value, (position, meaning) in GWAS_LINK_VALUES.items():
        members = sorted(
            (r for r in rows if value in as_list(r["GWAS_LINK"])),
            key=lambda r: (usage_status(r) != "used", str(r["NAME"]).lower()),
        )
        lines += [f'<h2 id="{value}">{tr(position)} · {tr(value)}</h2>', "", tr(meaning), ""]
        if not members:
            lines += [tr("*No entries yet.*"), ""]
            continue
        for r in members:
            status = tr(STATUS_LABELS[usage_status(r)])
            lines.append(f'- <a href="ctg-entry:{r["CTG_ID"]}">{html.escape(str(r["NAME"]).strip())}</a> · {status}')
        lines.append("")
    (DOCS_DIR / f"{GWAS_LINKS_PAGE}.md").write_text("\n".join(lines), encoding="utf-8")
    return len(rows)


# ── Placeholder resolution (after every page is written) ───────────────────

_PLACEHOLDER_RE = re.compile(r'href="ctg-(entry|page):([^"#]+)(?:#([^"]*))?"')


def resolve_placeholders(docs_dir: Path = DOCS_DIR) -> int:
    missing: list[str] = []
    count = 0
    for md in docs_dir.rglob("*.md"):
        text = md.read_text(encoding="utf-8")
        if "ctg-entry:" not in text and "ctg-page:" not in text:
            continue
        # Relative to the .md file: the site generator rewrites it for the page's directory URL.
        up = "../" * (len(md.relative_to(docs_dir).parts) - 1)

        def sub(m):
            nonlocal count
            kind, target, frag = m.group(1), m.group(2), m.group(3)
            if kind == "page":
                stem, anchor = target, frag or ""
            else:
                loc = cross_links.CARD_LOCATIONS.get(html.unescape(target))
                if not loc:
                    missing.append(f"{md.relative_to(docs_dir)} -> {target}")
                    return m.group(0)
                stem, anchor = loc
            count += 1
            return f'href="{up}{stem}/{"#" + anchor if anchor else ""}"'

        md.write_text(_PLACEHOLDER_RE.sub(sub, text), encoding="utf-8")
    if missing:
        raise SystemExit("Related entries without a card:\n  " + "\n  ".join(sorted(set(missing))))
    return count
