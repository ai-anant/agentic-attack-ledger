#!/usr/bin/env bash
# Audit, build and check the site. Pass --external to also probe off-site links.
set -euo pipefail
cd "$(dirname "$0")/.."

BASE_SLUG="${BASE_SLUG:-agentic-attack-ledger}"
BASE_URL="${BASE_URL:-https://ai-anant.github.io/${BASE_SLUG}/}"

python3 tools/audit.py
hugo --minify --baseURL "$BASE_URL" --cleanDestinationDir 2>&1 | tee /tmp/ledger-hugo.log
if grep -qE "WARN|ERROR" /tmp/ledger-hugo.log; then
  echo "build failed: Hugo emitted warnings or errors" >&2
  exit 1
fi

if [ "${1:-}" = "--external" ]; then
  python3 tools/check_site.py public --base "/${BASE_SLUG}" --external
else
  python3 tools/check_site.py public --base "/${BASE_SLUG}"
fi
