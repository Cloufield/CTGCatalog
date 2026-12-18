import html
import re
import yaml
from pathlib import Path

import pandas as pd

from catalog_sources import HOMEPAGE_SUMSTATS_SHEETS
from print_level import _SECTION_DEFAULT_BADGES
from i18n import IS_ZH, heading, localize_html, tr
from labels import display_label
import i18n_zh_pages


CHANGELOG_PATH = Path(__file__).parent / "changelog.yaml"


def _load_changelog() -> list[tuple[str, list[str]]]:
    """Load changelog from YAML. Returns [(date_str, [entries]), ...] newest first."""
    if not CHANGELOG_PATH.exists():
        return []
    with open(CHANGELOG_PATH, "r") as f:
        data = yaml.safe_load(f) or {}
    # Sort by date descending
    return sorted(data.items(), key=lambda x: x[0], reverse=True)


def _format_changelog_entry(entry: str) -> str:
    """Render a single changelog line as HTML with markdown-like formatting."""
    import re
    # Bold (**text**)
    entry = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', entry)
    return f"<li>{entry}</li>"


def write_whats_new_page() -> None:
    """Write docs/Whats_New/index.md (full changelog page)."""
    changelog = _load_changelog()
    out_dir = Path(__file__).resolve().parents[1] / "docs" / "Whats_New"
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "index.md"

    # Front matter: hide nav/sidebar
    lines = [
        "---",
        "hide:",
        "  - navigation",
        "  - toc",
        "  - tags",
        "tags:",
        "  - Changelog",
        "---",
        "",
        "# " + tr("What's New"),
        "",
        tr("A running log of additions and updates to the catalog."),
        "",
    ]

    if not changelog:
        lines.append(tr("_No entries yet._") + "\n")
    else:
        for date_str, entries in changelog:
            lines.append(f"## {date_str}\n")
            for entry in entries:
                lines.append(f"- {entry}")
            lines.append("")

    with open(path, "w") as f:
        f.write("\n".join(lines) + "\n")


def _generate_whats_new_preview(changelog: list[tuple[str, list[str]]], max_items: int = 5) -> str:
    """Generate HTML preview of recent changelog entries for the homepage."""
    if not changelog:
        return "<p><em>" + tr("No recent changes.") + "</em></p>"

    items: list[str] = []
    count = 0
    for date_str, entries in changelog:
        for entry in entries:
            if count >= max_items:
                break
            items.append(_format_changelog_entry(
                f"**{date_str}** — {entry}"
            ))
            count += 1
        if count >= max_items:
            break

    if not items:
        return "<p><em>" + tr("No recent changes.") + "</em></p>"

    return "<ul>\n" + "\n".join(items) + "\n</ul>"


def _stats_counts_table_html(df: pd.DataFrame) -> str:
    """HTML table with Count column bars (length ∝ value, anchored to the right)."""
    if df.empty or "Count" not in df.columns:
        return "<p><em>" + tr("No entries in this section.") + "</em></p>\n"

    counts = pd.to_numeric(df["Count"], errors="coerce").fillna(0)
    max_c = float(counts.max())
    if max_c <= 0:
        max_c = 1.0

    cols = list(df.columns)
    lines = [
        '<table class="catalog-stats-table">',
        "<thead><tr>",
    ]
    for c in cols:
        lines.append(f"<th>{html.escape(tr(str(c)))}</th>")
    lines.append("</tr></thead><tbody>")

    for (_, row), num in zip(df.iterrows(), counts):
        lines.append("<tr>")
        for c in cols:
            raw = row[c]
            if c == "Count":
                pct = min(100.0, (float(num) / max_c) * 100.0)
                val = int(num) if pd.notna(raw) else 0
                lines.append(
                    f'<td class="catalog-stats-count" '
                    f'style="--catalog-count-pct:{pct:.2f}%">{val}</td>'
                )
            else:
                shown = display_label(raw) if IS_ZH else str(raw)
                lines.append(f"<td>{html.escape(shown)}</td>")
        lines.append("</tr>")

    lines.append("</tbody></table>")
    return "\n".join(lines) + "\n"

# Homepage: hide left nav + TOC so the article spans the full main row (same width as all three
# columns on Biobanks, etc.). Top tabs / header unchanged; mobile drawer still opens site nav.
# `tags` + `hide: tags` align Material search filters with catalog sections without duplicating badges in the hero.
def _dump_front_matter(fm: dict) -> str:
    return (
        "---\n"
        + yaml.safe_dump(
            fm,
            default_flow_style=False,
            allow_unicode=True,
            sort_keys=False,
        )
        + "---\n\n"
    )

# Same pattern as GWASQuiz (https://cloufield.github.io/GWASQuiz/): Markdown hero first so
# Material parses headings/links in .md-typeset; only the card deck is raw HTML.
_HOMEPAGE_INTRO = """# Complex Trait Genetics Catalog

<div class="catalog-home-hero">
<p><strong>A curated map of resources for complex trait genetics: from genotypes and phenotypes, through GWAS and interpretation, to drugs, with the AI that is changing each step.</strong></p>
<p>I'm Yunye, and I study complex trait genomics. This is the map I keep for my own work: core resources in the centre, AI and clinical data around them, sequencing technology and drugs at either end. It is selective, not exhaustive, and not the <a href="https://www.ebi.ac.uk/gwas/">NHGRI-EBI GWAS Catalog</a>.</p>
<p class="catalog-home-hero__family">Also from GWASLab: <a href="https://cloufield.github.io/gwaslab-agent/">GWASLab</a> Python toolkit · <a href="https://cloufield.github.io/GWASTutorial/">GWASTutorial</a> hands-on · <a href="About/">What gets in</a></p>
</div>

{catalog_map}

<h2 class="catalog-home-group" id="complex-trait-genetics">Complex trait genetics</h2>
<div class="grid cards catalog-home-cards">
<ul>
<li>
<a class="catalog-home-card-link" href="Biobanks/">
<p><span class="catalog-card-icon" aria-hidden="true">🏥</span> <strong>Biobanks &amp; cohorts</strong></p>
<hr>
<p>Population studies and biobanks by world region.</p>
</a>
</li>
<li>
<a class="catalog-home-card-link" href="Sumstats/">
<p><span class="catalog-card-icon" aria-hidden="true">📊</span> <strong>Summary statistics</strong></p>
<hr>
<p>Public GWAS and omics sumstats (imaging, proteomics, transcriptomics, etc.).</p>
</a>
</li>
<li>
<a class="catalog-home-card-link" href="Tools/">
<p><span class="catalog-card-icon" aria-hidden="true">🛠️</span> <strong>GWAS tools</strong></p>
<hr>
<p>Association tests, fine mapping, PRS, visualization, MR, and more.</p>
</a>
</li>
<li>
<a class="catalog-home-card-link" href="Single_Cell/">
<p><span class="catalog-card-icon" aria-hidden="true">🧬</span> <strong>Single cell</strong></p>
<hr>
<p>scRNA-seq tools: QC, annotation, trajectory, networks, harmonization.</p>
</a>
</li>
<li>
<a class="catalog-home-card-link" href="References/">
<p><span class="catalog-card-icon" aria-hidden="true">📚</span> <strong>References</strong></p>
<hr>
<p>Key papers and resources by topic (genome, variant, phenotype, and more).</p>
</a>
</li>
<li>
<a class="catalog-home-card-link" href="Projects/">
<p><span class="catalog-card-icon" aria-hidden="true">🗂️</span> <strong>Projects</strong></p>
<hr>
<p>Large programs (e.g. 1000 Genomes, UK Biobank, GTEx): one page per project, one card per phase.</p>
</a>
</li>
<li>
<a class="catalog-home-card-link" href="Major_Databases/">
<p><span class="catalog-card-icon" aria-hidden="true">🗄️</span> <strong>Major databases</strong></p>
<hr>
<p>National and regional omics archives by country (DDBJ, NBDC, NGDC / CNCB, INSDC partners, and similar).</p>
</a>
</li>
</ul>
</div>

<h2 class="catalog-home-group" id="ai-in-genomics">AI in genomics</h2>
<div class="grid cards catalog-home-cards">
<ul>
<li>
<a class="catalog-home-card-link" href="AI_Models_DNA_language_models/">
<p><span class="catalog-card-icon" aria-hidden="true">🧠</span> <strong>Models</strong></p>
<hr>
<p>DNA language models, sequence-to-function, variant effect, protein, single-cell, and clinical &amp; pathology models.</p>
</a>
</li>
<li>
<a class="catalog-home-card-link" href="AI_GWAS/">
<p><span class="catalog-card-icon" aria-hidden="true">🧬</span> <strong>AI for GWAS</strong></p>
<hr>
<p>Studies and methods that use AI in a genetic study: imaging and EHR phenotypes, association, gene prioritisation.</p>
</a>
</li>
<li>
<a class="catalog-home-card-link" href="AI_Agents/">
<p><span class="catalog-card-icon" aria-hidden="true">🤖</span> <strong>Agents</strong></p>
<hr>
<p>Grouped by what they do: data analysis, diagnosis, hypothesis generation, experiment design, research automation.</p>
</a>
</li>
<li>
<a class="catalog-home-card-link" href="AI_Datasets_and_benchmarks/">
<p><span class="catalog-card-icon" aria-hidden="true">🗃️</span> <strong>Datasets &amp; benchmarks</strong></p>
<hr>
<p>Clinical datasets, population health surveys, and benchmarks for genomic models and agents.</p>
</a>
</li>
<li>
<a class="catalog-home-card-link" href="AI_GWAS_links/">
<p><span class="catalog-card-icon" aria-hidden="true">🔗</span> <strong>AI by GWAS step</strong></p>
<hr>
<p>Every AI resource above, listed by the step of a genetic study it serves, marked used in genetics or potential.</p>
</a>
</li>
</ul>
</div>

<h2 class="catalog-home-group" id="highlights">Highlights</h2>
<div class="grid cards catalog-home-cards">
<ul>
<li>
<a class="catalog-home-card-link" href="Highlights_Sequencing/">
<p><span class="catalog-card-icon" aria-hidden="true">🧪</span> <strong>Sequencing &amp; genotyping</strong></p>
<hr>
<p>Upstream: milestones in genotyping and sequencing, and what each let GWAS do.</p>
</a>
</li>
<li>
<a class="catalog-home-card-link" href="Highlights_Drugs/">
<p><span class="catalog-card-icon" aria-hidden="true">💊</span> <strong>Genetics-supported drugs</strong></p>
<hr>
<p>Downstream: targets with human genetic evidence and a drug approved or in phase 3, including trials that failed.</p>
</a>
</li>
</ul>
</div>

<h2 class="catalog-home-group" id="browse">Browse</h2>
<div class="grid cards catalog-home-cards">
<ul>
<li>
<a class="catalog-home-card-link" href="tags/">
<p><span class="catalog-card-icon" aria-hidden="true">🏷️</span> <strong>Tags</strong></p>
<hr>
<p>One page per tag, with entries from every section. Click a tag on any card to open its page.</p>
</a>
</li>
<li>
<a class="catalog-home-card-link" href="Journals/">
<p><span class="catalog-card-icon" aria-hidden="true">📰</span> <strong>Journals</strong></p>
<hr>
<p>Publication venues cited by the catalog, with links and metadata.</p>
</a>
</li>
<li>
<a class="catalog-home-card-link" href="Catalog_statistics/">
<p><span class="catalog-card-icon" aria-hidden="true">📈</span> <strong>Catalog statistics</strong></p>
<hr>
<p>Item counts by biobank region, sumstats field, AI, GWAS tools, and more.</p>
</a>
</li>
<li>
<a class="catalog-home-card-link" href="Trending/">
<p><span class="catalog-card-icon" aria-hidden="true">🔥</span> <strong>Trending</strong></p>
<hr>
<p>Literature trends from PubMed baseline: GWAS-related terms and journal rankings.</p>
</a>
</li>
<li>
<a class="catalog-home-card-link" href="Whats_New/">
<p><span class="catalog-card-icon" aria-hidden="true">🆕</span> <strong>What's New</strong></p>
<hr>
<p>A running log of additions and updates to the catalog.</p>
</a>
</li>
<li>
<a class="catalog-home-card-link" href="About/">
<p><span class="catalog-card-icon" aria-hidden="true">ℹ️</span> <strong>About</strong></p>
<hr>
<p>What gets in, how entries are maintained, and how to suggest a resource or correction.</p>
</a>
</li>
</ul>
</div>

## What's New

<div class="catalog-whatsnew">
{whats_new_preview}
<p class="catalog-whatsnew-more"><a href="Whats_New/">View full changelog →</a></p>
</div>

"""


_ABOUT_PAGE = """---
hide:
  - navigation
  - tags
tags:
  - About
---

# About

## What this is

A curated map of resources for complex trait genetics, from genotypes and phenotypes through GWAS and interpretation to drugs, with the AI that is changing each step. It is maintained by one researcher and is selective rather than exhaustive.

## What gets in

| Area | Included | Not included |
|---|---|---|
| Complex trait genetics | Resources used for, or developed for, genetic analysis of complex traits: cohorts, summary statistics, tools, references, projects | General genomics resources with no complex-trait use (e.g. tumour-only pipelines) |
| AI in genomics | Models whose input is genomic, genetic or molecular data; AI applied to a genetic or genomic question | General-purpose LLMs and chat assistants; AI coding tools |
| Clinical & multimodal | Clinical, imaging, signal and chemistry resources with at least one point where they can meet GWAS (phenotyping, interpretation, prediction, validation, translation, automation) | Resources with no such point |
| Highlights: sequencing & genotyping | Technology milestones that changed what GWAS can do | Platform and product updates |
| Highlights: genetics-supported drugs | Drugs approved or in phase 3 with clear human genetic evidence for the target | Early-stage programmes; targets without human genetic support |

The two [Highlights](Highlights.md) pages are selective by design: they show the main milestones and cases, not every paper.

AI entries that serve a step of a genetic study are labelled **Used in genetics** when the catalog lists a genetic study that uses them, and **Potential** otherwise. [AI by GWAS step](AI_GWAS_links.md) lists them by step.

An entry also needs a primary source: a peer-reviewed paper (PubMed), or for recent AI work a preprint (bioRxiv / arXiv DOI), marked as such.

## How entries are maintained

Each entry is a JSON file in the [repository](https://github.com/Cloufield/CTGCatalog), with citation metadata pulled from PubMed. Entries record the month they were added where it is known. Changes are listed under [What's New](Whats_New/index.md).

## Related sites

- [GWASLab](https://cloufield.github.io/gwaslab-agent/): Python toolkit for GWAS summary statistics.
- [GWASTutorial](https://cloufield.github.io/GWASTutorial/): hands-on walkthroughs.
- Not to be confused with the [NHGRI-EBI GWAS Catalog](https://www.ebi.ac.uk/gwas/) (variant–trait associations).

## Suggest a resource or correction

Open an issue on [GitHub](https://github.com/Cloufield/CTGCatalog/issues), or email [gwaslab@gmail.com](mailto:gwaslab@gmail.com).
"""


def write_about_page() -> None:
    """Write docs/About.md (scope and maintenance notes; linked from the homepage and footer)."""
    path = Path(__file__).resolve().parents[1] / "docs" / "About.md"
    path.write_text(i18n_zh_pages.ABOUT_PAGE if IS_ZH else _ABOUT_PAGE, encoding="utf-8")


def write_catalog_statistics_page(t: pd.DataFrame) -> None:
    """Write docs/Catalog_statistics.md (counts by section)."""
    if "FIELD" not in t.columns:
        t = t.copy()
        t["FIELD"] = ""

    path = "../docs/Catalog_statistics.md"
    stats_tags = sorted(set(_SECTION_DEFAULT_BADGES.values()) | {"Statistics"})
    with open(path, "w") as f:
        f.write(
            _dump_front_matter(
                {"hide": ["navigation", "tags"], "tags": stats_tags}
            )
        )
        f.write("# " + tr("Catalog statistics") + "\n\n")
        f.write(
            tr(
                "The tables below summarize how many items are indexed in each part of the catalog. "
                "Counts change as the catalog is updated."
            )
            + "\n\n"
        )

    biobanks = t.loc[t["SECTION"] == "Biobanks", :]
    if biobanks.empty:
        counts = pd.DataFrame(columns=["Location", "Count"])
    else:
        counts = (
            biobanks[["NAME", "CONTINENT"]]
            .groupby(["CONTINENT"])
            .count()
            .reset_index()
        )
        counts = counts.rename(columns={"CONTINENT": "Location", "NAME": "Count"})

    with open(path, "a") as f:
        f.write("## " + heading("Biobanks and cohorts") + "\n\n")
        f.write(_stats_counts_table_html(counts))
        f.write("\n")

    sumstats_like = t.loc[t["FIELD"].isin(HOMEPAGE_SUMSTATS_SHEETS), :].copy()
    if sumstats_like.empty:
        counts = pd.DataFrame(columns=["Field", "Category", "Count"])
    else:
        sumstats_like["CATEGORY"] = sumstats_like["CATEGORY"].fillna("MISC")
        counts = (
            sumstats_like[["TOPIC", "NAME", "CATEGORY"]]
            .groupby(["TOPIC", "CATEGORY"])
            .count()
            .reset_index()
        )
        counts = counts.rename(
            columns={"TOPIC": "Field", "NAME": "Count", "CATEGORY": "Category"}
        )

    with open(path, "a") as f:
        f.write("## " + heading("Sumstats") + "\n\n")
        f.write(_stats_counts_table_html(counts))
        f.write("\n")

    ai_sec = t.loc[t["SECTION"] == "AI", :].copy()
    if ai_sec.empty:
        counts = pd.DataFrame(columns=["Field", "Category", "Count"])
    else:
        ai_sec["SUBTOPIC"] = ai_sec["SUBTOPIC"].fillna("MISC")
        counts = (
            ai_sec[["TOPIC", "NAME", "SUBTOPIC"]]
            .groupby(["TOPIC", "SUBTOPIC"])
            .count()
            .reset_index()
        )
        counts = counts.rename(
            columns={"TOPIC": "Field", "NAME": "Count", "SUBTOPIC": "Category"}
        )

    with open(path, "a") as f:
        f.write("## " + heading("AI") + "\n\n")
        f.write(_stats_counts_table_html(counts))
        f.write("\n")

    tools = t.loc[t["SECTION"] == "Tools", :].copy()
    if tools.empty:
        counts = pd.DataFrame(columns=["Field", "Category", "Count"])
    else:
        tools["CATEGORY"] = tools["CATEGORY"].fillna("MISC")
        counts = (
            tools[["TOPIC", "NAME", "CATEGORY"]]
            .groupby(["TOPIC", "CATEGORY"])
            .count()
            .reset_index()
        )
        counts = counts.rename(
            columns={"TOPIC": "Field", "NAME": "Count", "CATEGORY": "Category"}
        )

    with open(path, "a") as f:
        f.write("## " + heading("GWAS Tools") + "\n\n")
        f.write(_stats_counts_table_html(counts))
        f.write("\n")


_JSON_DIR = Path(__file__).resolve().parent.parent / "json"

# Cards whose link opens one sub-page but whose label covers a whole topic.
_CARD_COUNT_KEY = {
    "Models": "AI_Models",
}
_CARD_UNIT = {
    "Projects": "projects",
    "Major_Databases": "resources",
    "Highlights_Sequencing": "milestones",
    "Highlights_Drugs": "cases",
    "tags": "tags",
    "Journals": "journals",
}


def _homepage_counts(t: pd.DataFrame, extra: dict[str, int] | None = None) -> dict[str, int]:
    """Entry counts keyed by page stem (``Tools``, ``AI_Development_Protein``, …).

    A key counts every entry whose SECTION_TOPIC_SUBTOPIC path equals it or starts with it,
    so ``Tools_Association_tests`` covers its sub-pages too.
    """
    parts = t[["SECTION", "TOPIC", "SUBTOPIC"]].fillna("").astype(str)
    stems = parts.apply(lambda r: "_".join(p for p in r if p), axis=1)
    counts: dict[str, int] = {}
    for stem in stems:
        bits = stem.split("_")
        for i in range(1, len(bits) + 1):
            key = "_".join(bits[:i])
            counts[key] = counts.get(key, 0) + 1
    # Population genetics has its own tab, outside "GWAS tools".
    counts["Tools"] = counts.get("Tools", 0) - counts.get("Tools_Population_Genetics", 0)
    projects = t.loc[t["SECTION"] == "Projects", "TOPIC"]
    counts["Projects"] = int(projects.nunique())
    counts["Major_Databases"] = len(list((_JSON_DIR / "databases").glob("*/*.json")))
    if "GWAS_LINK" in t.columns:
        counts["AI_GWAS_links"] = int(
            t["GWAS_LINK"].apply(lambda v: isinstance(v, (list, tuple)) and len(v) > 0).sum()
        )
    # In-page groups, for links such as AI_Datasets_and_benchmarks/#clinical-datasets
    if "CATEGORY" in t.columns:
        for stem, cat in zip(stems, t["CATEGORY"]):
            if isinstance(cat, str) and cat.strip():
                key = f"{stem}#{_heading_slug(cat)}"
                counts[key] = counts.get(key, 0) + 1
    counts.update(extra or {})
    return counts


def _heading_slug(text: str) -> str:
    """Anchor id the site generator gives a heading (lower case, punctuation dropped)."""
    s = re.sub(r"[^\w\s-]", "", html.unescape(text).lower())
    return re.sub(r"[\s-]+", "-", s).strip("-")


def _href_key(href: str) -> str:
    path, _, anchor = href.partition("#")
    page = path.strip("/").split("/")[0]
    return f"{page}#{anchor}" if anchor else page


def _add_homepage_counts(page: str, counts: dict[str, int]) -> str:
    """Show entry counts on the structure map links and on the section cards."""

    def map_item(m: re.Match) -> str:
        n = counts.get(_href_key(m.group(1)))
        if not n:
            return m.group(0)
        return f'{m.group(0)[:-4]} <span class="ctg-map__count">{n}</span></a>'

    # Chips and list items in the map: <li><a href="X/">Label</a></li>
    page = re.sub(r'(?<=<li>)<a href="([^"]+)">[^<]*(?:<sub>[^<]*</sub>[^<]*)?</a>', map_item, page)

    def map_side(m: re.Match) -> str:
        n = counts.get(_href_key(m.group(2)))
        if not n:
            return m.group(0)
        return f'{m.group(1)}{m.group(3)} <span class="ctg-map__count">{n}</span></span>'

    # Highlight boxes at either end of the map: count next to the kicker.
    page = re.sub(
        r'(<a class="ctg-map__side [^"]*" href="([^"]+)"><span class="ctg-map__kicker">)([^<]*)</span>',
        map_side,
        page,
    )

    def card(m: re.Match) -> str:
        href, title = m.group(2), m.group(4)
        key = _CARD_COUNT_KEY.get(title, _href_key(href))
        n = counts.get(key)
        if not n:
            return m.group(0)
        unit = tr(_CARD_UNIT.get(key, "entries"))
        return f'{m.group(0)} <span class="catalog-home-count">{n} {unit}</span>'

    page = re.sub(
        r'(<a class="catalog-home-card-link" href="([^"]+)">\s*<p>.*?)(<strong>([^<]*)</strong>)',
        lambda m: card(m),
        page,
        flags=re.S,
    )
    return page


def write_homepage(table_and_ref: pd.DataFrame, extra_counts: dict[str, int] | None = None):
    write_catalog_statistics_page(table_and_ref)
    write_whats_new_page()
    write_about_page()

    changelog = _load_changelog()
    whats_new_preview = _generate_whats_new_preview(changelog)

    index_path = "../docs/index.md"
    with open(index_path, "w") as homepage:
        homepage.write(
            _dump_front_matter(
                {
                    "hide": ["navigation", "toc", "tags"],
                    "tags": ["Catalog", "Home"],
                }
            )
        )
        catalog_map = (Path(__file__).parent / "templates" / "catalog_map.html").read_text(encoding="utf-8")
        page = _HOMEPAGE_INTRO.format(whats_new_preview=whats_new_preview, catalog_map=catalog_map.strip())
        page = _add_homepage_counts(page, _homepage_counts(table_and_ref, extra_counts))
        if IS_ZH:
            page = localize_html(page)
            page = page.replace("# Complex Trait Genetics Catalog\n", "# " + tr("Complex Trait Genetics Catalog") + "\n", 1)
            page = page.replace("## What's New\n", "## " + heading("What's New") + "\n", 1)
            page = page.replace("NHGRI-EBI GWAS Catalog</a>.</p>", "NHGRI-EBI GWAS Catalog</a>。</p>", 1)
        homepage.write(page)
