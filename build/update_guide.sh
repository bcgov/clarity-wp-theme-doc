#!/usr/bin/env bash
# Rebuilds the Clarity pattern guide from a copy of the theme.
# Usage: ./update_guide.sh PATH_TO_THEME [OUTPUT_FOLDER]
set -euo pipefail

THEME="${1:?Usage: ./update_guide.sh PATH_TO_THEME [OUTPUT_FOLDER]}"
OUT="${2:-out}"
case "$THEME" in /*) ;; *) THEME="$PWD/$THEME" ;; esac
case "$OUT" in /*) ;; *) OUT="$PWD/$OUT" ;; esac
cd "$(dirname "$0")"

echo "1. Making page samples"
python3 make_pages.py "$THEME"
echo "2. Assembling the guide"
python3 assemble.py
python3 transform.py
echo "3. Making pattern samples"
python3 build.py "$THEME" guide.final.html site
echo "4. Checking the guide"
python3 check_guide.py site/index.html
echo "5. Writing the pages and the Copilot version"
python3 vitepress.py site "$OUT"
python3 copilot.py site "$OUT/clarity-pattern-guide-for-copilot.md"

echo
echo "Done. Compare $OUT/docs with the repository's docs folder, then copy across what changed."
