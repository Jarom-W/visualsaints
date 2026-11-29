# Architecture

## Two build environments

Astro generates static HTML from validated editorial content. Tailwind's Vite plugin and shared CSS produce a local stylesheet. TypeScript runs in strict mode. Markdown supports prose, and MDX adds selected components to trusted, repository-authored stories. D3 computes the example's verse band widths at build time. Its passage links work with a keyboard and with JavaScript disabled.

Python operates on local inputs. Pandas, NumPy, NetworkX, and Matplotlib are available for investigations, with optional JupyterLab for notebooks and Python's built-in SQLite module for local structured storage. Each investigation can use just the dependencies it needs. The example uses JSON Schema validation and Cairo for vector and raster output.

```text
Official reference → manual review → data/processed/
                                        ↓
data/sources/ + data/schemas/ → Python pipeline + original illustration
                                        ↓
website/src/content/ + website/public/{graphics,data,downloads}
                                        ↓
                              Astro → website/dist/
```

## Routes and publication model

| Route | Source and behavior |
| --- | --- |
| `/` | Newest published entry, weekly assignment, recent studies, collections, and mission |
| `/journal/` | Chronological directory with an optional client-side text filter |
| `/journal/<id>/` | Stable file-derived identifier, original graphic, editorial context, and assets |
| `/come-follow-me/` | Current lesson and archive of all entered weeks |
| `/come-follow-me/<year>/` | Curriculum year grouped by standard work |
| `/come-follow-me/<year>/<week-id>/` | Inclusive dates, readings, official lesson, and any linked studies |
| `/collections/<category>/` | Taxonomy-driven page independent of the publication date |
| `/sources/`, `/rss.xml`, `/sitemap-index.xml` | Source provenance and machine-readable discovery |

The English weekly schedule has one active assignment on a given date. ISO dates compare as calendar strings. The server writes a dated fallback at build time. A small enhancement selects the visitor's local day when the page opens, so a static deployment can roll over to another verified week. A missing interval leads to the archive. With JavaScript disabled, readers see the build's explicitly dated assignment and retain access to the archive. The site validates non-overlapping ranges, source IDs, related story and week IDs, and the existence of declared assets. Draft stories are excluded from publication routes, indexes, and feeds. Public assets are served directly, including assets that a draft references.

The local preview, search, and visit-date calculation use no external APIs. Fonts are self-hosted. The project includes no analytics, subscriber store, or server runtime.

## Production hosting

GitHub-hosted CI validates the website and research environment. A container job packages the tested site output with nginx, exercises deep links, MIME types, downloads, the custom 404 page, and a switch to a previous image and back. Successful pushes to main publish a versioned Linux amd64 container archive in GitHub Releases. Pull requests run on GitHub-hosted infrastructure with read-only repository access.

The Ubuntu host checks releases over outbound HTTPS. The updater verifies the archive digest, matches the image revision to the release commit, and starts the non-root, read-only container through Docker Compose. It retains the previous image for rollback. Replacing the single container can briefly interrupt requests. A host-managed Cloudflare Tunnel can forward the public hostname to the loopback HTTP origin. Deployment and public DNS status belong in the [canonical project state](PROJECT_STATE.md).

The site container serves static files. It requires no Node or Python runtime, credentials, access logs, or Docker socket. The origin and tunnel can be managed independently. See the [hosting direction](HOMELAB_DEPLOYMENT.md).
