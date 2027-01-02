#!/usr/bin/env python3
"""Check biobank structure, local evidence keys, registered tags and reciprocal links."""
import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
INVERSE = {
    "includes": "contributes_to", "stores_collection": "collection_at",
    "earlier_phase": "later_phase", "shared_subset": "shared_subset",
    "check_overlap": "check_overlap",
}
INVERSE.update({v: k for k, v in INVERSE.items()})


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def validate(root=ROOT):
    base = root / "json"
    schema = read(root / ".design/biobank.schema.json")
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    tags = {t["tag"] for t in read(base / "tags/valid-tags.json")["tags"]}
    entries = {p.relative_to(base).with_suffix("").as_posix(): read(p)
               for p in sorted((base / "biobanks").rglob("*.json"))}
    errors = []
    if not entries:
        return ["No biobanks found"]
    for key, row in entries.items():
        for error in validator.iter_errors(row):
            errors.append(f"{key} {error.json_path}: {error.message}")
    if errors:
        return errors
    for key, row in entries.items():
        def check(condition, detail):
            if not condition:
                errors.append(f"{key}: {detail}")

        meta = row["_meta"]
        resource = meta["resource"]
        check((resource["geography"] == "single") == bool(resource["country_code"]),
              "country_code must be set only for single-country records")
        check(set(row["TAGS"]) <= tags, "unregistered tag")
        check({"Biobank / cohort", resource["type"]} <= set(row["TAGS"]), "missing class tags")
        refs = {r["id"]: r for r in meta["references"]}
        check(len(refs) == len(meta["references"]), "duplicate reference key")
        primary = refs.get(meta["primary_reference"], {})
        check(primary.get("citation") == row["CITATION"], "primary citation mismatch")
        if row.get("PMID"):
            check(primary.get("pmid") == str(row["PMID"]), "primary PMID mismatch")
        counts = meta["counts"]
        if "cn_review" in meta:
            review = meta["cn_review"]
            keys = [k for k in ("pmid", "doi") if review.get("source_" + k)]
            check(len(keys) == 1 and any(
                str(ref.get(keys[0], "")) == str(review["source_" + keys[0]])
                for ref in refs.values()
            ), "regional genomic evidence requires a single PMID or DOI in the bibliography")
        exception = meta.get("regional_exception")
        if exception:
            check(resource["geography"] == "single", "regional exception needs a country or area")
            check(refs.get(exception["ref"], {}).get("type") == "article",
                  "regional exception needs a published article")
            check(any(c["ref"] == exception["ref"] and c["unit"] == "people"
                      and c["metric"] in {"WGS", "srWGS", "lrWGS", "WES", "array", "genotype"}
                      and c["stage"] != "target" and c.get("n", c["scale"]["value"]) >= 100
                      for c in counts), "regional exception needs genomic evidence for >=100 people")
            if "cn_review" in meta:
                check(meta["cn_review"].get("also_global") is True,
                      "regional exception missing global listing")
        status = ("unknown" if not counts else "target_only"
                  if all(c["stage"] == "target" for c in counts) else "reported")
        check(meta["size_status"] == status, "size status mismatch")
        orders = sorted(c["summary_order"] for c in counts if "summary_order" in c)
        check(bool(orders) == bool(counts) and orders == list(range(1, len(orders) + 1)),
              "summary order must start at one and have no gaps")
        for c in counts:
            check(c["ref"] in refs, f"missing count reference {c['ref']}")
            scale = c["scale"]
            if scale["op"] == "range":
                check(scale["upper"] > scale["value"], "invalid scale range")
            if c["metric"].endswith("_target") or c["metric"] == "target":
                check(c["stage"] == "target", "target treated as observed")
            if "n" in c and scale["op"] in (">", ">="):
                check(scale["value"] <= c["n"], "lower bound exceeds source")
        for name, assay in meta["assays"].items():
            check(set(assay["refs"]) <= refs.keys(), f"missing {name} reference")
            check((assay["status"] == "unknown") == (not assay["refs"]), f"{name} evidence mismatch")
            label = "Genotyping array" if name == "array" else name
            check((label in row["TAGS"]) == (assay["status"] in ("reported", "quantified")),
                  f"assay tag mismatch for {name}")
            if assay["status"] == "quantified":
                metrics = {"WGS", "srWGS", "lrWGS"} if name == "WGS" else {name}
                check(any(c["metric"] in metrics and c["stage"] != "target"
                          and c["ref"] in assay["refs"] for c in counts), f"missing {name} scale")
        links = meta["relationships"]
        check(set(meta.get("overlap_check", [])) == {r["target"] for r in links},
              "overlap_check differs from relationships")
        for r in links:
            other = r["target"]
            check(r["ref"] in refs, "missing relationship reference")
            check(other in entries and other != key, f"invalid target {other}")
            if other in entries:
                check(any(t["target"] == key and t["relation"] == INVERSE[r["relation"]]
                          for t in entries[other]["_meta"]["relationships"]),
                      f"missing reciprocal link from {other}")
    return errors


if __name__ == "__main__":
    issues = validate()
    if issues:
        print("\n".join(issues), file=sys.stderr)
        sys.exit(1)
    print("Biobank schema, evidence, tags and cross-record checks passed.")
