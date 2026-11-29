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

## Eventual Cloudflare Pages deployment

1. Complete editorial and rights review, then run both CI jobs on the commit intended for release. Review the static preview and test the classroom slide and print PDF.
2. When the owner authorizes deployment, connect the GitHub repository to a **Cloudflare Pages** project. Use production branch `main`, root directory `website`, build command `npm run build`, and output directory `dist` relative to that root. Use Node 24.22.3 from `.node-version` or set `NODE_VERSION` accordingly. Keep the repository checkout intact because the site reads the sibling source registry.
3. Verify the Pages preview. Check a deep article URL, the weekly archive, fonts, downloads, RSS, and the 404 page. For crawlers, production canonicals point to `https://visualsaints.org`.
4. When the owner controls the domain and authorizes activation, add `visualsaints.org` to the Pages project's custom domains, follow its DNS instructions, and verify HTTPS and canonical URLs. Confirm the chosen hosting privacy settings before announcing the site.

The build produces ordinary files and requires no adapter, Cloudflare Functions, secrets, Python runtime, or database at the host. The CI workflow only checks the repository. [Cloudflare Pages Astro deployment guide](https://developers.cloudflare.com/pages/framework-guides/deploy-an-astro-site/)
