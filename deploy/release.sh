#!/usr/bin/env bash
# Pull the newest CI-built release. Only the compose file installed by the owner runs here.
set -euo pipefail
cd -- "$(dirname -- "$0")"
state=${STATE_DIRECTORY:-/var/lib/visualsaints}
port=${VISUAL_SAINTS_PORT:-18432}
repo=https://github.com/Jarom-W/visualsaints
project=${COMPOSE_PROJECT_NAME:-visualsaints}
mkdir -p -- "$state"
exec 9>"$state/lock"
flock -x 9

valid_sha() { [[ $1 =~ ^[0-9a-f]{40}$ ]]; }
record() {
  printf '%s\n' "$2" > "$state/$1.tmp"
  mv -f -- "$state/$1.tmp" "$state/$1"
}
activate() {
  local sha=$1 actual
  VISUAL_SAINTS_IMAGE="visualsaints:$sha" docker compose --project-name "$project" -f compose.yaml up -d --wait --wait-timeout 45 || return 1
  actual=$(curl -fsS --max-time 5 "http://127.0.0.1:$port/revision.txt") || return 1
  [[ $actual == "$sha" ]]
}
current=$(cat "$state/current" 2>/dev/null || true)
previous=$(cat "$state/previous" 2>/dev/null || true)
mode=${1:-update}
case "$mode" in
  rollback)
    if ! valid_sha "$previous"; then echo 'There is no previous release to restore.' >&2; exit 1; fi
    target=$previous
    ;;
  update)
    # GitHub lists releases newest first. Project releases use a dedicated tag prefix.
    releases=$(curl -fsSL --retry 2 --max-time 30 'https://api.github.com/repos/Jarom-W/visualsaints/releases?per_page=100')
    release=$(jq -ce 'first(.[] | select(.draft == false and (.tag_name | test("^homelab-[0-9a-f]{40}$"))) | select(any(.assets[]; .name == "visualsaints-linux-amd64.tar.gz")))' <<<"$releases")
    tag=$(jq -r '.tag_name' <<<"$release")
    target=${tag#homelab-}
    valid_sha "$target" || exit 1
    if [[ $target == "$(cat "$state/hold" 2>/dev/null || true)" ]]; then
      echo "Rolled-back release $target remains on hold."
      if valid_sha "$current"; then activate "$current"; fi
      exit 0
    fi
    if [[ $target == "$current" ]] && activate "$target"; then exit 0; fi
    digest=$(jq -er '.assets[] | select(.name == "visualsaints-linux-amd64.tar.gz") | .digest | select(test("^sha256:[0-9a-f]{64}$"))' <<<"$release")
    temp=$(mktemp -d)
    trap 'rm -rf -- "$temp"' EXIT
    archive="$temp/image.tar.gz"
    curl -fLsS --retry 2 --max-time 180 "$repo/releases/download/$tag/visualsaints-linux-amd64.tar.gz" -o "$archive"
    printf '%s  %s\n' "${digest#sha256:}" "$archive" | sha256sum -c -
    docker image load --input "$archive"
    ;;
  *) echo 'Usage: release.sh [update|rollback]' >&2; exit 2 ;;
esac
revision=$(docker image inspect --format '{{index .Config.Labels "org.opencontainers.image.revision"}}' "visualsaints:$target")
[[ $revision == "$target" ]] || { echo 'Release label mismatch.' >&2; exit 1; }
if ! activate "$target"; then
  echo "Release $target failed its health check." >&2
  if valid_sha "$current"; then activate "$current" || echo 'Previous release also failed health checks.' >&2; fi
  exit 1
fi
if [[ $current != "$target" ]] && valid_sha "$current"; then record previous "$current"; fi
record current "$target"
if [[ $mode == rollback ]]; then record hold "$current"; fi
if [[ $mode == update && $previous != "$current" && $previous != "$target" ]] && valid_sha "$previous"; then
  docker image rm "visualsaints:$previous" || true
fi
echo "Serving $target on loopback port $port."
