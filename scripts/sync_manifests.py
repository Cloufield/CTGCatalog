"""Refresh the committed snapshots of other sites' manifest.json under data/manifests/.

The build only ever reads these snapshots, so it works offline and never depends on
another site being up. Source: a sibling checkout if present, else the live site.

    python scripts/sync_manifests.py            # all sources
    python scripts/sync_manifests.py --url      # ignore sibling checkouts
"""
from __future__ import annotations

import argparse
import json
import sys
import urllib.request
from pathlib import Path

SCHEMA_VERSION = 1
SOURCES = {
    "gwaslab-blog": (
        "../gwaslab-blog/docs/manifest.json",
        "https://gwaslab.org/manifest.json",
    ),
}
ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "data" / "manifests"


def fetch(local: str, url: str, prefer_url: bool) -> tuple[str, str]:
    path = (ROOT / local).resolve()
    if path.exists() and not prefer_url:
        return path.read_text(encoding="utf-8"), str(path)
    with urllib.request.urlopen(url, timeout=30) as resp:
        return resp.read().decode("utf-8"), url


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--url", action="store_true", help="fetch from the live site even if a sibling checkout exists")
    args = parser.parse_args(argv)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    status = 0
    for name, (local, url) in SOURCES.items():
        try:
            text, origin = fetch(local, url, args.url)
            data = json.loads(text)
        except Exception as exc:  # noqa: BLE001 - report and keep the old snapshot
            print(f"{name}: not updated ({exc})", file=sys.stderr)
            status = 1
            continue
        if data.get("schema_version") != SCHEMA_VERSION:
            print(f"{name}: schema_version {data.get('schema_version')!r} != {SCHEMA_VERSION}; not updated",
                  file=sys.stderr)
            status = 1
            continue
        (OUT_DIR / f"{name}.json").write_text(
            json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
        )
        print(f"{name}: {len(data.get('objects', []))} objects from {origin}")
    return status


if __name__ == "__main__":
    sys.exit(main())
