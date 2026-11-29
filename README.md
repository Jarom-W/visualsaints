# Visual Saints

*See the gospel in a new light.*

Visual Saints is a free, independent educational publication that helps people study the gospel of Jesus Christ through original graphics, scripture, and reproducible analysis. A teacher can open a permanent study page and download a classroom slide or a printable handout. The intended domain is **visualsaints.org**.

## Run the website

Use Node **24.22.3** (pinned in `website/.node-version`) with npm 10.8.2 or newer. From the repository root, run the following commands. The development server prints its local address, normally `http://localhost:4321`.

```sh
cd website
npm ci
npm run dev
```

To reproduce the production checks and serve the built files locally, run these commands from `website/`. The site tests inspect the build output, so run the build first.

```sh
npm run lint
npm run check
npm run build
npm test
npm run preview
```

Visit `/journal/parables-of-the-lost/` for the worked example. Visit `/come-follow-me/` for the weekly assignment and archive. All pages, fonts, public data, and downloads are included in `website/dist/`.

## Run the research environment

Use Python 3.12–3.14, uv, and the Cairo system library. On Ubuntu the library package is `libcairo2`. CI uses Python 3.14 and uv 0.13.10. From the repository root run the following.

```sh
cd data-science
uv sync --locked
uv run ruff check .
uv run pytest
uv run python -m pipelines.parables
```

For exploration, run `uv sync --locked --group notebooks` and `uv run --group notebooks jupyter lab`. The pipeline reads a manually curated outline, validates it, and exports the SVG, two PNGs, PDF, and JSON. To inspect an export before updating the public files, pass `--public /tmp/visual-saints-review`. Website development and production hosting need only the committed exports.

## Repository guide

| Location | Purpose |
| --- | --- |
| `website/src/content/` | Publication Markdown/MDX and verified weekly JSON |
| `website/src/content.config.ts` | Collection schemas for studies and weekly metadata |
| `website/src/pages/, layouts/, components/` | Static routes, article layouts, figures, and archive views under `src/` |
| `website/src/visualizations/, styles/, utils/` | D3 reading guide, visual system, dates, and taxonomy under `src/` |
| `website/public/` | Original graphics, classroom downloads, datasets, and font notices |
| `data-science/` | Independent Python environment, notebooks, pipelines, figure sources, and tests |
| `data/` | Local raw inputs, curated data, schemas, and source registry |
| `docs/` | Project decisions and publishing guidance |
| `.github/workflows/ci.yml` | Independent website and research checks |

## Publishing and deployment

Start with the [publishing workflow](docs/PUBLISHING_WORKFLOW.md) and [editorial guidelines](docs/EDITORIAL_GUIDELINES.md). The [project state](docs/PROJECT_STATE.md) records verified content and open decisions. The [architecture guide](docs/ARCHITECTURE.md) describes the Ubuntu hosting model. The [project charter](docs/project/02_VISION.md) connects the repository with the editorial and research workspace.

Software licensing is pending owner review. See [licensing boundaries](LICENSE) and the [source registry guide](docs/DATA_SOURCES.md). Visual Saints is not affiliated with or endorsed by The Church of Jesus Christ of Latter-day Saints.
