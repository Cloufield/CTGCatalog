import subprocess
import sys
import os
import shutil
import pandas as pd
from pathlib import Path
import print_level
import cross_links
import entry_links
from load_data import load_table_and_ref
from process_md import write_md
from process_homepage import write_homepage
from process_mkdocs import write_mkdcos
from tag_pages import prepare_tag_index
from process_major_databases import write_major_databases_md
from validate_catalog import validate_catalog, validate_databases_json
from check_docs_links import run_link_check
from process_highlights import validate_highlights, write_highlights
from redirects import write_redirect_pages
from seo import apply_seo


def _emit_trending_pages() -> None:
    """Write Trending hub + nested PubMed GWAS page so URLs match docs/Trending/...."""
    root = Path(__file__).resolve().parents[1]
    script = root / "scripts" / "render_trending_pubmed_gwas.py"
    primary = subprocess.run(
        [sys.executable, str(script)],
        cwd=str(root),
        capture_output=True,
        text=True,
    )
    if primary.returncode == 0:
        return
    stub = subprocess.run(
        [sys.executable, str(script), "--stub"],
        cwd=str(root),
        capture_output=True,
        text=True,
    )
    if stub.returncode != 0:
        print(stub.stderr or stub.stdout or primary.stderr, file=sys.stderr)
        sys.exit(1)


if validate_catalog() != 0 or validate_databases_json() != 0 or validate_highlights() != 0:
    sys.exit(1)

# Load Data and Ref
table_and_ref = load_table_and_ref()
entry_links.check_fields(table_and_ref)

_tag_buckets, _tag_slug_map, _tag_card_rows = prepare_tag_index(table_and_ref)
print_level.TAG_SLUG_MAP = _tag_slug_map
write_md(table_and_ref)
print_level.TAG_SLUG_MAP = None
print(f"Manifest: {cross_links.write_manifest(table_and_ref)} entries -> docs/manifest.json")
print(f"GWAS links: {entry_links.write_gwas_links_page(table_and_ref)} entries -> docs/{entry_links.GWAS_LINKS_PAGE}.md")
print(f"Redirects: {write_redirect_pages()} moved pages")

write_major_databases_md()
n_milestones, n_drug_cases = write_highlights(table_and_ref)
print(f"Highlights: {n_milestones} milestones, {n_drug_cases} drug cases")

write_homepage(
    table_and_ref,
    extra_counts={
        "Highlights_Sequencing": n_milestones,
        "Highlights_Drugs": n_drug_cases,
        "tags": len(_tag_buckets),
    },
)

write_mkdcos(
    tag_buckets=_tag_buckets,
    tag_slug_map=_tag_slug_map,
    tag_card_rows=_tag_card_rows,
)

_emit_trending_pages()

print(f"Related links resolved: {entry_links.resolve_placeholders()}")
print(f"SEO metadata: {apply_seo()} pages")

if run_link_check() != 0:
    sys.exit(1)

from i18n import missing_report

if missing_report():
    print(missing_report())