# Biobanks and cohorts

One record represents a named resource or phase. The catalog ID is its path below `json/` without the extension. Keep the ID stable. Use the same record for successive data freezes of one resource unless the catalog already treats them as separate projects.

The generic catalog fields remain available to the site. `TAGS` is the label list from `json/tags/valid-tags.json`. Include `Biobank / cohort`, the resource class and supported design or data labels. A technology label means that data exist for at least a subset. A planned assay, combined count or unspecified genotype platform alone does not justify that label. Retain `STUDY TYPE` for the original study description and `CONTINENT` for routing.

## Scale first

Use `SAMPLE SIZE` for a short approximate headline. Use k for thousands, M for millions, ~ for approximate scale, > for a conservative lower bound and ≥ for an inclusive bound. Mark targets explicitly. Say which subset is covered when the available figure comes from a study, subset or repository. Different data releases, assay groups, cohorts and specimen inventories can overlap. Do not sum them.

Each `_meta.counts[]` record describes one observation. The following illustrative record uses a placeholder source.

```json
{
  "metric": "WGS",
  "unit": "people",
  "stage": "release",
  "scale": { "op": "~", "value": 50000 },
  "scope": "Participants with whole genomes in release 2",
  "source": "https://example.org/release-2",
  "ref": "release-2",
  "summary_order": 1
}
```

- `scale` is sufficient. Use `~`, `>`, `>=` or `range` with a positive integer `value`. For a range, add `upper`. Preserve the order of magnitude, usually one or two significant digits. Round lower bounds down if simplifying. No precise current figure is required.
- `n` and `relation` are optional together. These are historical observations from the source, including approximate figures. Avoid interpreting them as current totals. An optional `as_of` belongs to the underlying observation. `counts_checked` is the catalog review date. Neither a paper year nor a review date establishes a release date.
- `summary_order` selects the observations used in the headline. Use consecutive integers starting at one. Other observations remain available for evidence and search.
- `metric` identifies recruitment, inventory, assay or analysis. Preserve short- and long-read WGS, array, WES, imputation and mixed-platform aggregates separately. `unit` distinguishes people, samples, specimens, sequences, genomes, mother–child pairs and trios. `stage` distinguishes target, enrollment, consent, baseline, cohort, inventory, laboratory assay, QC, release, research availability, analysis, imputation and reference panel. See [the schema](biobank.schema.json) for stored values.
- `size_status` is `reported` if any observed measure exists, `target_only` if every entry is planned and `unknown` for an empty list. Unknown is never zero. Historical unsourced size notes are excluded from structured observations.

## Classification and evidence

- `_meta.resource` stores version, main type, geographical scope, ISO 3166-1 alpha-2 country or area code when applicable and recorded access links. Scope refers to recruitment or the resource, independent of ancestry. Empty links mean no dedicated access page recorded. They say nothing about permissions.
- `_meta.assays` gives the state for array, WES and WGS. `quantified` means a separate observed scale for at least one subset. `reported` means documented without a separate scale. `planned` marks a target. `combined` indicates only a mixed-platform figure. `unknown` indicates insufficient information in the curated records. Do not infer array genotyping from GWAS alone.
- `CITATION` is the display citation for `_meta.primary_reference`. `citation_role` distinguishes resource papers, study examples and websites. `_meta.references[]` contains publication identifiers when available, publication or source type, title, link and formatted citation. ID preference is PMID, DOI, then a stable URL key. Website titles may be descriptive. Preprints, news and releases have separate types. `MANUAL_CITATION` retains legacy text. Use structured references for analysis.
- Resolve each count and relationship `ref` and each assay `refs` against that record's bibliography. Count `source` retains the specific evidence link even when the bibliography links to PubMed. Multiple observations can cite one reference.
- `_meta.relationships` uses catalog IDs and reciprocal links for contributors, collections and phases. `shared_subset` indicates documented shared participants in at least one subset. `check_overlap` flags a possible connection for review. Neither implies that all releases overlap. `overlap_check` preserves the original flat target list.

## Validation

Run both commands from the repository root using the development dependencies.

```sh
python3 scripts/validate_catalog_schema.py
python3 scripts/validate_biobanks.py
```

The second check applies the biobank schema, checks tag vocabulary and references, and verifies reciprocal links. It does not verify external page contents. After changing a primary citation, keep the reference and display text synchronized.

## Global and regional listings

The global list uses the original continental pages. The regional feature at
`Biobanks_China/` uses the same JSON IDs, including those shared with the
global list. Keep the JSON topic and continent geographic. Add a reviewed
`_meta.cn_review` with `threshold_met: true` for a study with human genomic
data for at least 100 participants. Include name_zh, area_zh, method_zh,
scale_zh, follow_up_zh, note_zh and source_pmid. For a published article with no verified PMID, use source_doi
instead. The identifier must match a local reference and point to evidence
for the genomic subset, which may differ from the resource profile.
The region follows resource.country_code (CN, HK, MO, TW). For unconfirmed
sites use site_status "Chinese population, recruitment site not confirmed".
Set also_global to true only for a resource also selected for the global list.
The manifest and tag index keep a single canonical location per catalog ID.

### Selection for the global directory

When reviewing a genomic cohort, use any one of these criteria for inclusion.

- About 3,000 or more participants with WGS or WES.
- About 10,000 or more participants genotyped on genome-wide arrays.
- The only published genomic cohort identified in its country or region at
  the latest literature review, with genomic data for at least 100 people.

Use observed genomic sample sizes. Keep the existing 100-person minimum for
the regional feature. Use the country or region shown on the global map,
based on recruitment or study scope. Count independent cohorts once across
papers. A single catalog entry alone cannot establish regional uniqueness.

For the third criterion, record the evidence in `_meta.regional_exception`.
Include the date, the paper's local reference ID, and search sources and terms.
Reassess this exception when another published cohort is identified. Existing
global records remain curated individually. For shared regional entries keep
`_meta.cn_review.also_global` set to true.
