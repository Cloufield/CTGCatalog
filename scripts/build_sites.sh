#!/bin/bash
# Build both language sites: English at site/, Chinese shell at site/zh/.
#
# The generator writes into docs/ and is run twice: first with CTG_LANG=zh (its output is
# copied to docs_zh/, config to mkdocs.zh.yml), then in English, which leaves docs/ and
# mkdocs.yml exactly as a plain `python main.py` run would.
#
#   scripts/build_sites.sh          # generate + build both
#   scripts/build_sites.sh --gen    # generate only (docs/, docs_zh/), no zensical build
set -euo pipefail
cd "$(dirname "$0")/.."

gen() {
  rm -f docs/*.md
  ( cd src && python main.py ) || exit 1
  python3 scripts/render_trending_pubmed_gwas.py || python3 scripts/render_trending_pubmed_gwas.py --stub
  python3 src/seo.py || exit 1  # again: the line above rewrote the Trending pages
  python3 scripts/minify_extra_css.py || echo "(css minify skipped)"
}

echo "== zh =="
CTG_LANG=zh gen
rm -rf docs_zh
cp -R docs docs_zh
rm -f docs_zh/robots.txt  # only the one at the site root counts

echo "== en =="
gen

if [[ "${1:-}" == "--gen" ]]; then
  exit 0
fi

# English first: --clean wipes site/, which would remove an earlier site/zh/.
zensical build --clean
zensical build -f mkdocs.zh.yml
python3 scripts/check_seo.py
