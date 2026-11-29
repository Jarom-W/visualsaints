#!/usr/bin/env bash
set -euo pipefail
base=${1:?Pass the origin URL}
revision=${2:?Pass the expected commit SHA}
[[ $(curl -fsS "$base/revision.txt") == "$revision" ]]
for path in / /journal/parables-of-the-lost/ /come-follow-me/ /rss.xml /sitemap-index.xml; do
  curl -fsS -o /dev/null "$base$path"
done
check_type() {
  local mime
  mime=$(curl -fsS -o /dev/null -w '%{content_type}' "$base$1")
  [[ $mime == "$2"* ]] || { echo "Unexpected MIME for $1: $mime" >&2; exit 1; }
}
check_type /graphics/parables-of-the-lost.svg image/svg+xml
check_type /data/parables-of-the-lost.json application/json
check_type /downloads/parables-of-the-lost.pdf application/pdf
check_type /downloads/parables-of-the-lost-classroom.png image/png
body=$(mktemp)
trap 'rm -f -- "$body"' EXIT
[[ $(curl -sS -o "$body" -w '%{http_code}' "$base/a-missing-study/") == 404 ]]
grep -Fq 'Page not found' "$body"
