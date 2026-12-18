"""Highlights: selective background pages built from json/highlights/ (not catalog entries).

- json/highlights/sequencing/*.json -> docs/Highlights_Sequencing.md (timeline)
- json/highlights/drugs/*.json      -> docs/Highlights_Drugs.md (cases + evidence papers)
- docs/Highlights.md hub

Links to catalog entries are written as ``ctg-entry:<id>`` placeholders and resolved by
entry_links.resolve_placeholders(), which fails the build if an ID has no card.
"""

from __future__ import annotations

import html
import json
import sys
from pathlib import Path

from catalog_sources import repo_json_dir

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
SCHEMA = ROOT / ".design" / "highlight-entry.schema.json"
HL_DIR = repo_json_dir() / "highlights"

from i18n import heading, pick, tr

HUB = "Highlights"
SEQ_PAGE = "Highlights_Sequencing"
DRUG_PAGE = "Highlights_Drugs"

SEQ_TITLE = "Sequencing & genotyping"
DRUG_TITLE = "Genetics-supported drugs"

_STATUS_CLASS = {
    "Approved": "approved",
    "Phase 2/3": "trial",
    "Phase 3 ongoing": "trial",
    "Phase 3 negative": "negative",
}


def _esc(s) -> str:
    return html.escape(str(s), quote=True)


def _load(sub: str) -> list[tuple[str, dict]]:
    folder = HL_DIR / sub
    out = []
    for p in sorted(folder.glob("*.json")):
        out.append((p.stem, json.loads(p.read_text(encoding="utf-8"))))
    return out


def validate_highlights() -> int:
    """Validate json/highlights/ against .design/highlight-entry.schema.json. Returns 0 if OK."""
    if not HL_DIR.is_dir():
        return 0
    from jsonschema import Draft202012Validator

    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    defs = schema["$defs"]

    def validator(name):
        return Draft202012Validator({"$defs": defs, "$ref": f"#/$defs/{name}"})

    errors = []
    for slug, d in _load("sequencing"):
        errors += [f"sequencing/{slug}: {e.message}" for e in validator("milestone").iter_errors(d)]
    for slug, d in _load("drugs"):
        kind = "evidence_paper" if d.get("KIND") == "evidence" else "drug_case"
        errors += [f"drugs/{slug}: {e.message}" for e in validator(kind).iter_errors(d)]
    n = len(_load("sequencing")) + len(_load("drugs"))
    if errors:
        print("Schema check (highlights): FAILED", file=sys.stderr)
        for e in errors:
            print("  " + e, file=sys.stderr)
        return 1
    print(f"Schema check (highlights): {n} file(s) OK.")
    return 0


def _refs_html(refs: list[dict]) -> str:
    return " · ".join(
        f'<a href="https://pubmed.ncbi.nlm.nih.gov/{r["PMID"]}/">{_esc(r["LABEL"])}</a>' for r in refs
    )


def _related_html(ids: list[str], names: dict[str, str]) -> str:
    if not ids:
        return ""
    parts = [f'<a href="ctg-entry:{_esc(i)}">{_esc(names.get(i, i))}</a>' for i in ids]
    return f'<p class="ctg-hl__related"><span>{pick("In the catalog:", "目录中的相关条目：")}</span> ' + " · ".join(parts) + "</p>\n"


def _reviewed(items: list[dict]) -> str:
    months = sorted(d["LAST_REVIEWED"] for d in items)
    return months[0] if months else ""


def _front(title_tags: list[str]) -> str:
    return "---\nhide:\n  - tags\ntags:\n" + "".join(f"  - {t}\n" for t in title_tags) + "class: catalog-section-Highlights\n---\n\n"


def _write_sequencing(names: dict[str, str]) -> int:
    items = sorted(_load("sequencing"), key=lambda x: (x[1]["YEAR"], x[1]["REFERENCES"][0]["PMID"]))
    lines = [
        _front(["Highlights", "Sequencing"]),
        f"# {tr(SEQ_TITLE)}\n\n",
        '<div class="catalog-nav-lead" markdown="block">\n\n'
        + pick(
            "Where genotypes come from, and how each step in genotyping and sequencing changed what GWAS can do. "
            "Selective by design: main milestones only, not platform or product updates. "
            f"Reviewed {_reviewed([d for _, d in items])}.",
            "基因型从哪里来，以及基因分型和测序的每一步如何改变了 GWAS 能做的事。"
            "有意精选：只列主要里程碑，不收平台和产品更新。"
            f"复核于 {_reviewed([d for _, d in items])}。",
        )
        + "\n\n</div>\n\n",
        '<ol class="ctg-timeline">\n',
    ]
    for slug, d in items:
        lines.append(
            f'<li class="ctg-timeline__item" id="{_esc(slug)}">\n'
            f'<span class="ctg-timeline__year">{d["YEAR"]}</span>\n'
            '<div class="ctg-timeline__body">\n'
            f'<p class="ctg-hl__area">{_esc(d["AREA"])}</p>\n'
            f'<h3 class="ctg-hl__title">{_esc(d["NAME"])}</h3>\n'
            f'<p>{_esc(d["WHAT_CHANGED"])}</p>\n'
            f'<p class="ctg-hl__refs">{_refs_html(d["REFERENCES"])}</p>\n'
            + _related_html(d.get("RELATED", []), names)
            + "</div>\n</li>\n"
        )
    lines.append("</ol>\n")
    (DOCS / f"{SEQ_PAGE}.md").write_text("".join(lines), encoding="utf-8")
    return len(items)


def _status_badge(status: str) -> str:
    cls = _STATUS_CLASS.get(status, "trial")
    return f'<span class="ctg-hl__status ctg-hl__status--{cls}">{_esc(tr(status))}</span>'


def _case_rank(d: dict) -> tuple:
    statuses = [x["STATUS"] for x in d["DRUGS"]]
    if "Approved" in statuses:
        first = min(x.get("YEAR", 9999) for x in d["DRUGS"] if x["STATUS"] == "Approved")
        return (0, first)
    if any(s in ("Phase 2/3", "Phase 3 ongoing") for s in statuses) and "Phase 3 negative" not in statuses:
        return (1, 0)
    return (2, 0)


def _write_drugs(names: dict[str, str]) -> int:
    loaded = _load("drugs")
    cases = sorted([(s, d) for s, d in loaded if d["KIND"] == "case"], key=lambda x: (_case_rank(x[1]), x[1]["NAME"]))
    evidence = sorted([(s, d) for s, d in loaded if d["KIND"] == "evidence"], key=lambda x: x[1]["REFERENCES"][0]["PMID"])
    lines = [
        _front(["Highlights", "Drug discovery"]),
        f"# {tr(DRUG_TITLE)}\n\n",
        '<div class="catalog-nav-lead" markdown="block">\n\n'
        + pick(
            "From a genetic finding to a drug. Each case has clear human genetic evidence for the target "
            "(loss- or gain-of-function variants, GWAS or Mendelian randomization) and a drug that is approved or has reached phase 3. "
            "Cases where the outcome trial failed are kept: genetic support raises the odds, it does not guarantee success. "
            f"Statuses change; every case is reviewed at least once a year. Reviewed {_reviewed([d for _, d in loaded])}.",
            "从遗传发现到药物。每个案例的靶点都有明确的人类遗传学证据"
            "（功能缺失或功能获得变异、GWAS 或孟德尔随机化），且药物已获批或进入 3 期。"
            "结局试验失败的案例也保留：遗传学支持能提高成功率，但不能保证成功。"
            f"状态会变化，每个案例每年至少复核一次。复核于 {_reviewed([d for _, d in loaded])}。",
        )
        + "\n\n</div>\n\n",
        "## " + heading("Why genetic support matters") + "\n\n",
        '<ul class="ctg-hl__evidence">\n',
    ]
    for _, d in evidence:
        lines.append(f'<li><strong>{_refs_html(d["REFERENCES"])}</strong>: {_esc(d["SUMMARY"])}</li>\n')
    lines.append("</ul>\n\n## " + heading("Cases") + "\n\n")
    # Overview table
    lines.append(
        '<table class="ctg-hl__table"><thead><tr>'
        + "".join(f"<th>{tr(h)}</th>" for h in ("Target", "Drug", "Indication", "Status"))
        + "</tr></thead><tbody>\n"
    )
    for slug, d in cases:
        drugs = "<br>".join(_esc(x["NAME"]) for x in d["DRUGS"])
        stat = "<br>".join(_status_badge(x["STATUS"]) + (f' {x["YEAR"]}' if x.get("YEAR") else "") for x in d["DRUGS"])
        lines.append(
            f'<tr><td><a href="#{_esc(slug)}">{_esc(d["NAME"])}</a></td><td>{drugs}</td>'
            f'<td>{_esc(d["INDICATION"])}</td><td>{stat}</td></tr>\n'
        )
    lines.append("</tbody></table>\n\n")
    # Case cards
    lines.append('<div class="ctg-hl__cases">\n')
    for slug, d in cases:
        role_refs = {}
        for r in d["REFERENCES"]:
            role_refs.setdefault(r.get("ROLE", "genetics"), []).append(r)
        drug_items = []
        for x in d["DRUGS"]:
            year = f' {x["YEAR"]}' if x.get("YEAR") else ""
            note = f' — {_esc(x["NOTE"])}' if x.get("NOTE") else ""
            drug_items.append(
                f'<li><strong>{_esc(x["NAME"])}</strong> <span class="ctg-hl__muted">({_esc(x["MODALITY"])})</span> '
                f'{_status_badge(x["STATUS"])}{year}{note}</li>'
            )
        ref_lines = "".join(
            f'<p class="ctg-hl__refs"><span>{tr(label)}:</span> {_refs_html(role_refs[key])}</p>\n'
            for key, label in (("genetics", "Genetics"), ("trial", "Trial"), ("approval", "Approval"))
            if key in role_refs
        )
        chips = "".join(f'<span class="ctg-hl__chip">{_esc(t)}</span>' for t in d["EVIDENCE_TYPE"])
        lines.append(
            f'<section class="ctg-hl__case" id="{_esc(slug)}">\n'
            f'<h3 class="ctg-hl__title">{_esc(d["NAME"])} <span class="ctg-hl__muted">· {_esc(d["TARGET"])}</span></h3>\n'
            f'<p class="ctg-hl__area">{_esc(d["INDICATION"])}</p>\n'
            f'<p><span class="ctg-hl__label">{tr("Human genetic evidence")}</span> {_esc(d["GENETIC_EVIDENCE"])} {chips}</p>\n'
            f'<ul class="ctg-hl__drugs">{"".join(drug_items)}</ul>\n'
            + ref_lines
            + _related_html(d.get("RELATED", []), names)
            + "</section>\n"
        )
    lines.append("</div>\n\n")
    lines.append(
        pick(
            "Tools for finding genetically supported targets are listed under "
            "[Drug discovery](Tools_Drug_discovery.md); AI agents for chemistry under "
            "[Agents › Experiment design & lab automation](AI_Agents.md#experiment-design-lab-automation), and therapeutics "
            "benchmarks such as TDC under [Datasets & benchmarks](AI_Datasets_and_benchmarks.md#benchmarks-therapeutics).",
            "寻找有遗传学支持的靶点的工具列在[药物发现](Tools_Drug_discovery.md)中；化学方向的 AI 智能体见"
            "[智能体 › 实验设计与实验室自动化](AI_Agents.md#experiment-design-lab-automation)；TDC 等药物研发基准见"
            "[数据集与基准](AI_Datasets_and_benchmarks.md#benchmarks-therapeutics)。",
        )
        + "\n"
    )
    (DOCS / f"{DRUG_PAGE}.md").write_text("".join(lines), encoding="utf-8")
    return len(cases)


def _write_hub(n_seq: int, n_drug: int) -> None:
    text = (
        _front(["Highlights"])
        + f"# {tr('Highlights')}\n\n"
        + '<div class="catalog-nav-lead" markdown="block">\n\n'
        + pick(
            "Two selective background pages at either end of the catalog: where genotypes come from, and where genetic findings end up. "
            "They show main milestones and cases, not every paper.",
            "位于目录两端的两个精选背景页面：基因型从哪里来，遗传发现最终走向哪里。只列主要里程碑与案例，不罗列所有论文。",
        )
        + "\n\n</div>\n\n"
        + pick(
            f"- [{SEQ_TITLE}]({SEQ_PAGE}.md): {n_seq} milestones, from HapMap to biobank-scale whole genomes.\n"
            f"- [{DRUG_TITLE}]({DRUG_PAGE}.md): {n_drug} targets with human genetic evidence and a drug approved or in phase 3.\n",
            f"- [{tr(SEQ_TITLE)}]({SEQ_PAGE}.md)：{n_seq} 个里程碑，从 HapMap 到生物样本库规模的全基因组测序。\n"
            f"- [{tr(DRUG_TITLE)}]({DRUG_PAGE}.md)：{n_drug} 个有人类遗传学证据、且药物已获批或进入 3 期的靶点。\n",
        )
    )
    (DOCS / f"{HUB}.md").write_text(text, encoding="utf-8")


def write_highlights(table) -> tuple[int, int]:
    names = {str(r["CTG_ID"]): str(r["NAME"]).strip() for _, r in table.iterrows()}
    n_seq = _write_sequencing(names)
    n_drug = _write_drugs(names)
    _write_hub(n_seq, n_drug)
    return n_seq, n_drug


def nav_lines() -> str:
    return (
        f"    - {tr('Highlights')}:\n"
        f"      - {tr('Highlights')}: {HUB}.md\n"
        f"      - {tr(SEQ_TITLE)}: {SEQ_PAGE}.md\n"
        f"      - {tr(DRUG_TITLE)}: {DRUG_PAGE}.md\n"
    )
