#!/usr/bin/env bash
# One-time installation on the Ubuntu Docker host.
set -euo pipefail
[[ $EUID == 0 ]] || { echo 'Run sudo bash deploy/install.sh on the Ubuntu host.' >&2; exit 1; }
cd -- "$(dirname -- "$0")"
for tool in docker curl jq flock sha256sum systemctl; do command -v "$tool" >/dev/null; done
[[ $(uname -m) == x86_64 ]] || { echo 'The release image requires x86_64.' >&2; exit 1; }
docker info >/dev/null
docker compose version >/dev/null
install -d -m 0755 /usr/local/lib/visualsaints
install -m 0755 release.sh /usr/local/lib/visualsaints/
install -m 0644 compose.yaml /usr/local/lib/visualsaints/
install -m 0644 visualsaints-update.{service,timer} /etc/systemd/system/
systemctl daemon-reload
systemctl enable --now visualsaints-update.timer
systemctl start visualsaints-update.service
curl -fsS http://127.0.0.1:18432/revision.txt
