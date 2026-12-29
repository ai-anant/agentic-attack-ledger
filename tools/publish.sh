#!/usr/bin/env bash
# Build with the production baseURL and publish public/ to the gh-pages orphan branch.
set -euo pipefail
cd "$(dirname "$0")/.."

REPO="${REPO:-ai-anant/agentic-attack-ledger}"
BASE_SLUG="${BASE_SLUG:-agentic-attack-ledger}"
BASE_URL="${BASE_URL:-https://ai-anant.github.io/${BASE_SLUG}/}"
STAGE="${STAGE:-/tmp/ledger-ghp}"

python3 tools/audit.py
hugo --minify --baseURL "$BASE_URL" --cleanDestinationDir > /tmp/ledger-hugo.log 2>&1
if grep -qE "WARN|ERROR" /tmp/ledger-hugo.log; then
  cat /tmp/ledger-hugo.log >&2
  echo "build failed: Hugo emitted warnings or errors" >&2
  exit 1
fi
python3 tools/check_site.py public --base "/${BASE_SLUG}"

rm -rf "$STAGE"
mkdir -p "$STAGE"
cp -r public/. "$STAGE/"
touch "$STAGE/.nojekyll"
cd "$STAGE"
git init -q -b gh-pages
git config user.name "ai-anant"
git config user.email "ai-anant@users.noreply.github.com"
git add -A
git commit -q -m "Publish site build"
git remote add origin "https://github.com/${REPO}.git"
git push -q -f origin gh-pages
echo "published ${BASE_URL} from ${STAGE}"
