# Homelab hosting direction
2026-11-29 · Original hosting brief. The implemented container release model is documented in [Architecture](ARCHITECTURE.md). See [project state](PROJECT_STATE.md) for rollout status.

Build the static Astro site with the pinned toolchain, validate it in GitHub CI, and serve only reviewed website/dist output from the owner's Ubuntu Server. No runtime Node, Python or database is needed. Prefer a small static web server (Caddy or nginx); inspect the existing environment before choosing. Cloudflare DNS or Tunnel is optional, not a configured service.

Proposed release strategy: a versioned release directory, least-privilege read-only serving, atomic switch and rollback. No secrets or private host details in the public repo. Avoid exposing other home services or running untrusted pull request jobs on the homelab. Test deep URLs, true 404s, MIME types, downloads, RSS, HTTPS and rollback. Do not actually deploy, purchase or change DNS without owner approval.
