"""Pages that moved: write a small page at each old address that sends readers to the new one.

The AI section was reorganised by type in December 2026 (Development / Application /
Clinical & multimodal → Models / AI for GWAS / Agents / Datasets & benchmarks). Old page
names are kept here so links from outside the site keep working.
"""
from __future__ import annotations

from pathlib import Path

from i18n import pick

DOCS_DIR = Path(__file__).resolve().parents[1] / "docs"

# old page stem -> new page stem
MOVED_PAGES: dict[str, str] = {
    "AI_Development_Genomic_language_model": "AI_Models_DNA_language_models",
    "AI_Development_Sequence_to_function": "AI_Models_Sequence_to_function",
    "AI_Development_Protein": "AI_Models_Protein",
    "AI_Development_Single_cell": "AI_Models_Single_cell",
    "AI_Development_Benchmark": "AI_Datasets_and_benchmarks",
    "AI_Application_GWAS": "AI_GWAS",
    "AI_Application_Variant_interpretation": "AI_Models_Variant_effect",
    "AI_Application_Agents": "AI_Agents",
    "AI_Clinical_multimodal_Pathology": "AI_Models_Clinical_and_pathology",
    "AI_Clinical_multimodal_Clinical_EHR": "AI_Models_Clinical_and_pathology",
    "AI_Clinical_multimodal_Physiological_signals": "AI_Datasets_and_benchmarks",
    "AI_Clinical_multimodal_Health_survey": "AI_Datasets_and_benchmarks",
    "AI_Clinical_multimodal_Chemistry_drug": "AI_Agents",
    "AI_Clinical_multimodal_Research_automation": "AI_Agents",
}


def not_in_nav_paths() -> list[str]:
    return [f"{old}.md" for old in MOVED_PAGES]


def write_redirect_pages(docs_dir: Path = DOCS_DIR) -> int:
    for old, new in MOVED_PAGES.items():
        if not (docs_dir / f"{new}.md").exists():
            raise FileNotFoundError(f"redirect target docs/{new}.md was not written")
        # Pages are served as directories (old/ -> ../new/); keep the #anchor the reader came with.
        page = f"""---
hide:
  - navigation
  - toc
search:
  exclude: true
---

# {pick("This page has moved", "本页已移动")}

<meta http-equiv="refresh" content="0; url=../{new}/">
<script>location.replace("../{new}/" + location.hash);</script>

{pick(f"The AI section is now grouped by type. This page is now [here]({new}.md).", f"AI 栏目已改为按资源类型分组。本页现在位于[这里]({new}.md)。")}
"""
        (docs_dir / f"{old}.md").write_text(page, encoding="utf-8")
    return len(MOVED_PAGES)
