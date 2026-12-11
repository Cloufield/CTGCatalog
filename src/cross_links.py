"""Cross-site links between CTGCatalog and other public sites.

Two directions, both through ``manifest.json`` files (format: ``schema_version`` 1):

* **Out:** ``write_manifest()`` writes ``docs/manifest.json`` — every catalog entry that has
  a card on a section page, with its stable ID (``ctg:<path under json/ without .json>``),
  page path + anchor, title, homepage and PMID. Other sites read it to link here.
* **In:** ``notes_for(ctg_id)`` returns the articles of other sites whose manifest links to
  that entry (their ``links.ctg``). The build reads committed snapshots under
  ``data/manifests/`` only; refresh them with ``scripts/sync_manifests.py``. A missing
  snapshot means "no links", never a failed build.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

import pandas as pd

SCHEMA_VERSION = 1
ID_PREFIX = "ctg"

_ROOT = Path(__file__).resolve().parents[1]
MANIFEST_PATH = _ROOT / "docs" / "manifest.json"
SNAPSHOT_DIR = _ROOT / "data" / "manifests"

# Filled by print_level._write_entry_card while section pages are written:
# ctg_id -> (page stem, anchor). First card wins; tag-page copies are not registered.
CARD_LOCATIONS: dict[str, tuple[str, str]] = {}

_notes_index: dict[str, list[dict]] | None = None


def register_card(ctg_id, page_file: str, anchor: str) -> None:
    if not isinstance(ctg_id, str) or not ctg_id:
        return
    CARD_LOCATIONS.setdefault(ctg_id, (Path(page_file).stem, anchor))


def _site_url() -> str:
    text = (_ROOT / "mkdocs.yml").read_text(encoding="utf-8")
    m = re.search(r"^site_url:\s*(\S+)", text, re.M)
    url = m.group(1) if m else ""
    return url if url.endswith("/") else url + "/"


def _first_http_url(value) -> str | None:
    if value is None or (isinstance(value, float) and pd.isna(value)):
        return None
    m = re.search(r"https?://[^\s\)\]>,;\"']+", str(value))
    return m.group(0) if m else None


def write_manifest(table: pd.DataFrame) -> int:
    """Write docs/manifest.json from the loaded table and the registered card locations."""
    objects = []
    for _, row in table.iterrows():
        ctg_id = row.get("CTG_ID")
        loc = CARD_LOCATIONS.get(ctg_id)
        if not loc:
            continue
        stem, anchor = loc
        obj = {
            "id": f"{ID_PREFIX}:{ctg_id}",
            "path": f"{stem}/#{anchor}",
            "title": str(row["NAME"]).strip(),
            "section": str(row.get("SECTION") or ""),
        }
        homepage = _first_http_url(row.get("URL"))
        if homepage:
            obj["homepage"] = homepage
        pmid = row.get("PMID")
        if isinstance(pmid, str) and pmid.isdigit():
            obj["pmid"] = pmid
        objects.append(obj)
    objects.sort(key=lambda o: o["id"])
    manifest = {
        "schema_version": SCHEMA_VERSION,
        "site": "ctgcatalog",
        "id_prefix": ID_PREFIX,
        "base_url": _site_url(),
        "objects": objects,
    }
    MANIFEST_PATH.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
    )
    return len(objects)


def _load_notes_index() -> dict[str, list[dict]]:
    index: dict[str, list[dict]] = {}
    if not SNAPSHOT_DIR.is_dir():
        return index
    for snap in sorted(SNAPSHOT_DIR.glob("*.json")):
        data = json.loads(snap.read_text(encoding="utf-8"))
        if data.get("schema_version") != SCHEMA_VERSION:
            raise SystemExit(
                f"{snap}: schema_version {data.get('schema_version')!r}, expected {SCHEMA_VERSION}. "
                "Update cross_links.py together with the snapshot."
            )
        base = data["base_url"]
        for obj in data.get("objects", []):
            for ref in (obj.get("links") or {}).get("ctg", []):
                ctg_id = ref.split(":", 1)[1] if ref.startswith(f"{ID_PREFIX}:") else ref
                index.setdefault(ctg_id, []).append(
                    {"title": obj["title"], "url": base + obj["path"], "site": data["site"]}
                )
    return index


def notes_for(ctg_id) -> list[dict]:
    global _notes_index
    if _notes_index is None:
        _notes_index = _load_notes_index()
    if not isinstance(ctg_id, str):
        return []
    return _notes_index.get(ctg_id, [])
