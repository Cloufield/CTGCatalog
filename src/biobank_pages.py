"""Two biobank listings built from the same catalog IDs and references."""
from collections import Counter
from html import escape

from i18n import IS_ZH, pick
from biobank_countries import LAYOUTS, NAMES

TOPIC = "China"
TITLE = pick("Mainland China, Hong Kong, Macao and Taiwan", "中国大陆及港澳台")
GLOBAL = pick("Major global cohorts", "全球主要队列")
REGIONS = {
    "CN": pick("Mainland China", "中国大陆"),
    "HK": pick("Hong Kong", "香港"),
    "MO": pick("Macao", "澳门"),
    "TW": pick("Taiwan", "台湾"),
    "unknown": pick("Site unconfirmed", "地点待核"),
}


def route_biobank(rec, meta):
    """Route once for tag links, the manifest, listings and related-resource links."""
    if rec.get("SECTION") != "Biobanks":
        return
    resource = meta["resource"]
    rec["BANK_LOCATION"] = resource["country_code"] or (
        "multi" if resource["geography"] == "multinational" else "unknown"
    )
    if "regional_exception" in meta:
        rec["REGIONAL_REVIEW_DATE"] = meta["regional_exception"]["reviewed_on"]
    review = meta.get("cn_review")
    if not review or not review.get("threshold_met"):
        return
    code = meta["resource"]["country_code"]
    region = "unknown" if review.get("site_status") == "Chinese population, recruitment site not confirmed" else code
    rec["CN_REVIEW"] = dict(review, region=region)
    if not review.get("also_global"):
        rec["TOPIC"] = TOPIC


def hub_intro(rows):
    total = len(rows)
    regional = rows["CN_REVIEW"].notna()
    global_rows = rows["TOPIC"] != TOPIC
    n_global, n_region = global_rows.sum(), regional.sum()
    shared = (global_rows & regional).sum()
    left = pick("Explore major biobanks and genomic resources by continent.", "按大洲浏览代表性生物样本库、队列和基因组计划。")
    right = pick("Browse by region or search for a trait, cohort or PMID.", "按地区浏览，收录大型队列、地方研究和论文中的研究样本。")
    note = pick(f"{shared} entries appear in both collections. {total} unique records.",
                f"两栏共有 {shared} 条相同记录，去重后共 {total} 条。")
    criteria_title = pick("How we select genomic cohorts", "全球目录的基因组队列收录标准")
    criteria = pick(
        "We prioritize cohorts with about 3,000 or more people with WGS or WES, or 10,000 or more with genome-wide array data. "
        "A cohort with genomic data for at least 100 people also qualifies if it is the only published cohort identified in its country or region during the latest literature review.",
        "按实际有基因组数据的人数，优先收录全基因组或全外显子测序约 3,000 人以上、或全基因组芯片分型约 1 万人以上的队列。"
        "若最近一次文献检索仅找到该国家或地区的一个已发表基因组队列，有基因组数据者达到 100 人即可收录。"
    )
    unit = pick("entries", "条")
    topic = pick("Regional focus", "地区专题")
    return f"""<div class="biobank-choices">
<a href="#biobanks-world-map"><strong>{GLOBAL}</strong><b>{n_global} {unit}</b><span>{left}</span></a>
<a href="Biobanks_{TOPIC}.md"><strong>{TITLE}</strong><b>{n_region} {unit}</b><span>{topic} · {right}</span></a>
</div>
<p class="biobank-note">{note}</p>
<details><summary>{criteria_title}</summary><p>{criteria}</p></details>

"""


# Keep the standard province order, with Hong Kong, Macao and Taiwan at the end.
TILE_NAMES = {
    "BJ": ("Beijing", "北京"), "TJ": ("Tianjin", "天津"), "HE": ("Hebei", "河北"),
    "SX": ("Shanxi", "山西"), "NM": ("Inner Mongolia", "内蒙古"), "LN": ("Liaoning", "辽宁"),
    "JL": ("Jilin", "吉林"), "HL": ("Heilongjiang", "黑龙江"), "SH": ("Shanghai", "上海"),
    "JS": ("Jiangsu", "江苏"), "ZJ": ("Zhejiang", "浙江"), "AH": ("Anhui", "安徽"),
    "FJ": ("Fujian", "福建"), "JX": ("Jiangxi", "江西"), "SD": ("Shandong", "山东"),
    "HA": ("Henan", "河南"), "HB": ("Hubei", "湖北"), "HN": ("Hunan", "湖南"),
    "GD": ("Guangdong", "广东"), "GX": ("Guangxi", "广西"), "HI": ("Hainan", "海南"),
    "CQ": ("Chongqing", "重庆"), "SC": ("Sichuan", "四川"), "GZ": ("Guizhou", "贵州"),
    "YN": ("Yunnan", "云南"), "XZ": ("Tibet", "西藏"), "SN": ("Shaanxi", "陕西"),
    "GS": ("Gansu", "甘肃"), "QH": ("Qinghai", "青海"), "NX": ("Ningxia", "宁夏"),
    "XJ": ("Xinjiang", "新疆"), "HK": ("Hong Kong", "香港"), "MO": ("Macao", "澳门"),
    "TW": ("Taiwan", "台湾"),
}


def tile_codes(review):
    region = review["region"]
    codes = [region] if region in ("HK", "MO", "TW") else review.get("province_codes", [])
    if len(codes) != len(set(codes)) or not set(codes) <= TILE_NAMES.keys():
        raise ValueError(f"Invalid provincial tags for {review['name_zh']}")
    return codes


def map_legend():
    return "".join(f'<span><i data-level="{i}"></i>{text}</span>'
                   for i, text in enumerate(["1", "2–3", "4–6", "7–9", "10+"], 1))


def tile_button(code, name, short, count, *, position=None):
    style = f'style="grid-area:{position[0]}/{position[1]}" ' if position else ""
    level = sum(count >= threshold for threshold in (1, 2, 4, 7, 10))
    label = escape(pick(f"{name} · {count} {'entry' if count == 1 else 'entries'}", f"{name} · {count} 条"))
    return (
        f'<button type="button" data-tile="{code}" data-level="{level}" '
        f'{style}aria-pressed="false" title="{label}" '
        f'aria-label="{label}" data-name="{escape(name)}">'
        f'<span>{escape(short)}</span><abbr>{escape(code)}</abbr><b>{count}</b></button>'
    )


SPECIAL = {
    "multi": pick("Multinational", "跨国项目"),
    "unknown": pick("Location unconfirmed", "地点待核"),
}


def country_name(code):
    return SPECIAL[code] if code in SPECIAL else pick(*NAMES[code])


# Keep the relative positions of covered regions without reserving space for
# every country. If coverage expands, fall back to the complete layout.
COMPACT_MAPS = {
    "ASIA": (".. .. .. CN KR JP", "IL .. PK IN HK TW", ".. QA AE MY MO PH", ".. .. .. SG .. .."),
    "EUROPE": ("IS .. NO FI .. ..", ".. .. DK EE LV RU", ".. GB NL DE AT ..", ".. ES CH .. .. .."),
    "AMERICA": (".. CA ..", ".. US ..", "MX .. BR"),
    "AFRICA": (".. .. EG", "NG .. UG", ".. ZA .."),
    "OCEANIA": ("AU",),
}


def filled_grid(continent, counts):
    present = counts.keys() - SPECIAL.keys()
    rows = COMPACT_MAPS.get(continent, ())
    if not present.issubset(" ".join(rows).split()):
        rows = LAYOUTS[continent]
    # Strip any empty rows and columns, including when a resource is retired.
    data = [line.split() for line in rows if present.intersection(line.split())]
    columns = [col for col in zip(*data) if present.intersection(col)]
    return list(zip(*columns))


def continent_controls(continent, codes):
    """Each catalog ID belongs to one country/region or a separate scope bucket."""
    counts = Counter(codes)
    rows = filled_grid(continent, counts)
    columns = len(rows[0]) if rows else 1
    title = pick("Entries by region", "各地区条目数")
    search = pick("Search by country, region, study or PMID", "搜国家、地区、研究或 PMID")
    tiles = []
    placed = set()
    for y, line in enumerate(rows, 1):
        for x, code in enumerate(line, 1):
            if not counts[code]:
                continue
            placed.add(code)
            name = country_name(code)
            short = name
            if IS_ZH:
                if len(name) > 6:
                    short = code
            elif code == "AE":
                short = "UAE"
            tiles.append(tile_button(code, name, short, counts[code], position=(y, x)))
    if missing := counts.keys() - placed - SPECIAL.keys():
        raise ValueError(f"Missing {continent} map positions for {sorted(missing)}")
    total = len(codes)
    filters = [f'<button type="button" data-region="" aria-pressed="true">{pick("All", "全部")} <b>{total}</b></button>']
    for code, name in SPECIAL.items():
        if counts[code]:
            filters.append(f'<button type="button" data-tile="{code}" data-name="{name}" aria-pressed="false">{name} <b>{counts[code]}</b></button>')
    note = pick("Select a tile to filter this page.",
                "点击方块筛选本页条目。")
    if counts["multi"]:
        note += pick(" Multinational projects are counted separately.", "跨国项目单独统计。")
    overview = (
        '<div class="study-map country-map">\n'
        f'<div class="study-map-key"><strong>{title}</strong><div>{map_legend()}</div></div>\n'
        f'<div class="study-grid" role="group" aria-label="{title}" style="--rows:{len(rows)};--cols:{columns}">\n'
        + "\n".join(tiles) +
        f'\n</div>\n<p>{note}</p>\n</div>\n'
    ) if tiles else ""
    return (
        '<div class="biobank-filter" hidden>\n'
        + overview +
        f'<div class="study-scope" role="group" aria-label="{title}">{"".join(filters)}</div>\n'
        f'<input type="search" placeholder="{search}" aria-label="{search}">\n'
        '<output aria-live="polite"></output>\n</div>\n\n'
    )


def regional_overview(reviews):
    counts = Counter(code for r in reviews for code in tile_codes(r))
    missing = sum(not tile_codes(r) for r in reviews)
    title = pick("Entries by region", "各地区研究条目数")
    legend = map_legend()
    tiles = []
    for code, names in TILE_NAMES.items():
        if counts[code]:
            name = pick(*names)
            tiles.append(tile_button(code, name, name, counts[code]))
    stats = pick(f"{len(reviews) - missing} of {len(reviews)} entries assigned to a region",
                 f"已标注 {len(reviews) - missing} / {len(reviews)} 条")
    if missing:
        other = pick("Unassigned", "未细分")
        label = pick("Region unspecified", "未细分地区")
        tiles.append(
            f'<button type="button" data-tile="unmapped" data-name="{label}" aria-pressed="false" '
            f'title="{label}" aria-label="{label} · {missing}"><span>{other}</span><b>{missing}</b></button>'
        )
    note = pick("Select a tile to filter. Each entry counts once per listed study site or population region. National and other entries without a specific region are grouped separately.",
                "点击方块筛选。按已记录的研究地点或人群来源统计，跨地区研究在每地各计一次。未细分地区包括未列明省份的全国性研究。")
    return (
        '<div class="study-map regional-grid">\n'
        f'<div class="study-map-key"><strong>{title}</strong><div>{legend}</div></div>\n'
        f'<div class="study-grid" role="group" aria-label="{title}">\n'
        + "\n".join(tiles) +
        f'\n</div>\n<div class="study-map-summary">{stats}</div>\n'
        f'<p>{note}</p>\n</div>\n'
    )


def regional_controls(reviews):
    counts = Counter(r["region"] for r in reviews)
    search = pick("Search by name, region, trait or PMID", "搜名称、地区、表型或 PMID")
    region = pick("Region", "地区")
    buttons = []
    for code, name in [("", pick("All", "全部")), *REGIONS.items()]:
        n = counts[code] if code else len(reviews)
        if n:
            buttons.append(f'<button type="button" data-region="{code}" aria-pressed="{str(not code).lower()}">{name} <b>{n}</b></button>')
    return (
        '<div class="biobank-filter" hidden>\n'
        f'{regional_overview(reviews)}'
        f'<div class="study-scope" role="group" aria-label="{region}">{"".join(buttons)}</div>\n'
        f'<input type="search" placeholder="{search}" aria-label="{search}">\n'
        '<output aria-live="polite"></output>\n</div>\n\n'
    )


def genomic_source_link(review, *, compact=False):
    """Use the paper supporting the measured subset, even before PubMed indexing."""
    if review.get("source_pmid"):
        pmid = escape(str(review["source_pmid"]))
        url = f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/"
        label = pmid if compact else f"PMID {pmid}"
    else:
        doi = escape(review["source_doi"])
        url = f"https://doi.org/{doi}"
        label = "DOI" if compact else f"DOI {doi}"
    return f'<a href="{url}" title="{url}">{label}</a>'


def regional_table(file, rows):
    headers = [pick("Study", "研究名称"), pick("Region", "地区"), pick("Genomic data", "检测方式"),
               pick("Sample size", "基因组样本量"), "PMID / DOI"]
    file.write('<table class="biobank-regional"><thead><tr>')
    for h in headers:
        file.write(f'<th>{h}</th>')
    file.write('</tr></thead><tbody>\n')
    for _, row in rows.iterrows():
        r = row["CN_REVIEW"]
        main, alt = (r["name_zh"], row["_NAME"]) if IS_ZH else (row["_NAME"], r["name_zh"])
        codes = tile_codes(r)
        places = ", ".join(TILE_NAMES[c][0] for c in codes)
        area = r["area_zh"] if IS_ZH else (places or REGIONS[r["region"]])
        if IS_ZH and area.startswith("中国"):
            area = area.removeprefix("中国").removeprefix("人群").lstrip(" ·") or "未细分地区"
        area_html = escape(area)
        if len(codes) > 5:
            summary = pick(f"{len(codes)} regions listed", f"已标注 {len(codes)} 个地区")
            area_html = f"<details><summary>{summary}</summary>{area_html}</details>"
        tags = " ".join(codes) or "unmapped"
        method = r["method_zh"]
        if not IS_ZH:
            method = (method.replace("全基因组分型", "Genome-wide genotyping").replace("芯片", "Array")
                      .replace("外显子测序", "WES").replace("母体分型", "maternal genotyping")
                      .replace("或分型", "or genotyping").replace("基因型填补", "imputation"))
        size = r["scale_zh"] if IS_ZH else row["SAMPLE SIZE"]
        file.write(
            f'<tr data-region="{r["region"]}" data-tiles="{tags}"><td><a href="#{escape(row["NAME_FOR_LINK"])}">{escape(main)}</a>'
            f'<br><span class="catalog-summary-name-zh">{escape(alt)}</span></td>'
            f'<td>{area_html}</td><td>{escape(method)}</td><td>{escape(size)}</td>'
            f'<td>{genomic_source_link(r, compact=True)}</td></tr>\n'
        )
    file.write('</tbody></table>\n')
