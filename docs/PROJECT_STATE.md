# Project state

## 2026-11-29 · Initial local scaffold

The site builds 23 static pages, an RSS feed, and an XML sitemap. Its first study, **The parables of the lost**, has a permanent journal URL, an original three-panel infographic, an accessible verse-span guide and table, discussion questions, teaching notes, references, and a reproducible classroom package. The direct download formats are SVG, high-resolution PNG, 16:9 classroom PNG, US Letter landscape PDF, and original JSON.

Three weekly assignments have been checked against the official 2026 Old Testament manual. The archive covers November 16 through December 6. The Luke 15 study stands independently of those Old Testament assignments. All eleven collection pages are available. Empty collections identify their status.

## Decisions in place

- Astro 7, strict TypeScript, Tailwind CSS, and local fonts supply the static editorial site. New stories are content files. Site visitors need no account.
- D3 computes the verse guide during the build. Standard passage links provide interaction. The optional browser code handles the current local date, journal search, copying links, and printing.
- Python and uv have their own lockfile and environment. The website consumes committed exports. Raw third-party files are ignored. The registry distinguishes verified references from candidate sources and records permissions.
- The sample uses a manually verified reading outline and original visual interpretation. Source text and proprietary databases remain with their publishers.
- The software license proposal is MIT. The owner still needs to decide the scope and grant for original code, writing, graphics, and data. Font license notices ship with the website.

## Local verification

A clean npm installation from the lockfile, ESLint, Astro type checking, the production build, and four website tests passed. The site tests cover date boundaries, built local links and assets, publication downloads, RSS, and sitemap output. The independent Python environment synchronized from its lock, Ruff passed, and four tests passed. Two exports in the same environment produced byte-identical classroom packages. Rendering PNG/PDF on a different system can depend on installed fonts and Cairo.

A local Chromium session exercised lesson selection on November 29 and November 30 and a missing week in 2027. It opened a lesson, downloaded the printable PDF, copied a story URL, searched the journal, applied print CSS, and read a story with JavaScript disabled. Home and story layouts were checked at 320, 390, 768, and 1024 CSS pixels, with a desktop view at 1400 pixels.

Automated axe checks reported zero WCAG 2 A/AA and 2.1 A/AA violations on nine representative routes. Keyboard, screen-reader, projection, and print review with real readers remains valuable.

The CI definition is present. A hosted GitHub Actions result, Cloudflare deployment, domain attachment, physical print test, and in-class projection test remain pending.

## Next editorial decisions

1. Read Luke 15:1–32 with the graphic and a second reviewer. In particular, check whether readers follow the shift to the elder son in verses 25–32.
2. Give a Sunday School teacher the slide and one discussion question. Ask what they can read from the back of the room. Print the PDF and revise labels or contrast if needed.
3. Agree on original asset reuse terms and the code license. Confirm attribution and permission for each downloadable item.
4. Select the next visual question and identify its smallest verifiable unit of data. One candidate is a two-account Resurrection reading guide, with each observation tied to a verse and differences preserved.
5. Add verified curriculum weeks as needed. The homelab release process below supersedes the original Pages proposal.

## 2026-11-29 · Ubuntu release pipeline

The imported ChatGPT project guides establish the editorial workspace, research playbook, and owner-operated hosting direction. The repository content schemas and machine-readable source register remain authoritative. The existing Luke 15 graphic and five classroom downloads are the first release payload.

The release workflow targets Ubuntu Docker and a separately managed Cloudflare Tunnel. GitHub Actions builds and tests the static site and container, then publishes versioned images from main. Host installation and public HTTPS verification are independent rollout steps. See the [hosting architecture](ARCHITECTURE.md).

**Verified rollout.** All four [GitHub Actions jobs](https://github.com/Jarom-W/visualsaints/actions/runs/46295146892) passed for `92b9cdf`, including the two-way rollback rehearsal. The Ubuntu timer retrieved the [versioned image](https://github.com/Jarom-W/visualsaints/releases/tag/homelab-92b9cdf943ca3ee71b7c2df9315349c3abdf9b1a), verified its SHA-256 digest, and started a healthy container. The exact revision, homepage, article, weekly archive, feed, sitemap, asset MIME types, classroom downloads, and custom 404 passed smoke checks at the local origin and through a temporary Cloudflare HTTPS tunnel. The public apex returned NXDOMAIN during rollout. The permanent custom hostname and named-tunnel route remain pending. A physical classroom and print review is still open.

## 2026-11-29 · Sunday classroom review

The named staging tunnel served the verified site revision. The homelab editor now prepares five original classroom graphics on Sundays at 8 a.m. Mountain time. The first packet for November 30–December 6 was emailed for review. The saved draft and sent copy contained all five exact 1920 × 1080 PNGs. Personal addresses and correspondence are kept outside Git.

The Sunday timer and ten-minute reply timer are enabled. A scheduled mailbox check succeeded. A private rehearsal generated five outlines for the following week. An isolated Git remote exercised publication and an idempotent retry, and the resulting Astro build generated all five study pages and linked them to the lesson. The first real approval and subsequent deployment depend on the reviewer's reply.
