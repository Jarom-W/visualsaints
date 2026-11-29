# Working on Visual Saints

Preserve a free, independent, static publication. Design for a teacher who has a few minutes to find, inspect, and display a meaningful graphic. Keep the independence statement in the shared footer. Use the site's own wordmark and illustrations.

## Before editing

- Read the [project instructions](docs/project/01_PROJECT_INSTRUCTIONS.md), [vision](docs/project/02_VISION.md), and [canonical project state](docs/PROJECT_STATE.md) before substantial work. Read the relevant guide in `docs/`. For a new story, start with `PUBLISHING_WORKFLOW.md`. Consult `PROJECT_STATE.md` for open decisions.
- Use the Node version in `website/.node-version` and the research environment in `data-science/pyproject.toml`. Commit lockfile changes with dependency changes.
- Respect the existing worktree and retain published story IDs and week IDs. A title can change independently of its permanent URL.

## Editorial work

- Verify each reading assignment against the official weekly manual. Only enter weeks that have been checked. A gap and an empty collection are valid.
- Distinguish the primary text, a measured result, and an editorial interpretation. Include passage context, limitations, discussion prompts, and source links.
- Keep third-party raw data local. Check permission for each downloadable dataset separately. Link to an official source when permission is unknown.
- Add content under `website/src/content/` and real public assets under `website/public/`. Use Markdown for ordinary studies and MDX for a component such as a reading guide. Register a new category only when the existing taxonomy does not fit.

## Engineering work

- Keep data processing independent of the website build. Validate the inputs, use deterministic exports, and document the command that reproduces the graphic. Keep D3 logic on the build side when the result can use native links or HTML controls.
- Preserve keyboard operation, semantic headings, useful alt text, data tables for charts, local fonts, and print layouts. Keep core reading and downloads usable with JavaScript disabled.
- Run website lint, type checks, build, and tests in that order. Run research lint and tests for data or pipeline changes. For a visual change, inspect the production preview on a narrow screen and a desktop.
- Record material changes in `docs/PROJECT_STATE.md`. Deployment, account configuration, domain changes, and licensing choices require the owner's direction.
