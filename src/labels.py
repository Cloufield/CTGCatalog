"""Readable labels for TOPIC / SUBTOPIC values (nav, section contents, page leads).

Values in the JSON stay as they are (they also build page file names); only the text shown changes.
"""

from i18n import tr

_OVERRIDES = {
    "Clinical_and_pathology": "Clinical & pathology",
    "Datasets_and_benchmarks": "Datasets & benchmarks",
    "Sequence_to_function": "Sequence-to-function",
    "Single_cell": "Single-cell",
    "Gene_set_pathway_analysis": "Gene set & pathway analysis",
    "GxE_interactions": "G×E interactions",
    "Meta_and_Multi_triat": "Meta-analysis & multi-trait",
    "Privacy_Preserving_GWAS_Tool": "Privacy-preserving GWAS",
    "Time_to_event_phenotypes": "Time-to-event phenotypes",
    "Winners_curse": "Winner's curse",
    "UpSet_plots": "UpSet plots",
    "AFRICA": "Africa",
    "AMERICA": "America",
    "ASIA": "Asia",
    "EUROPE": "Europe",
    "OCEANIA": "Oceania",
}


def display_label(value) -> str:
    s = str(value or "").strip()
    return tr(_OVERRIDES.get(s, s.replace("_", " ")))
