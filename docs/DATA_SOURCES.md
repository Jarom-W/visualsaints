# Data sources and rights

The machine-readable register lives in [data/sources/registry.json](../data/sources/registry.json). Its [JSON Schema](../data/schemas/source-registry.schema.json) defines the required fields. The website uses the same register for source attribution.

The [research source guide](project/03_SOURCE_REGISTRY.md) supplies discovery notes. Its BYU-01 and BYU-02 entries correspond to the registry IDs `byu-scripture-citation-index` and `byu-general-conference-footnotes`. The machine-readable registry governs published attribution and verification status.

## Recording a source

Assign a stable ID and enter its name, canonical URL, publisher, description, acquisition date, coverage, license, redistribution status, attribution requirements, verification status, and limitations. Use a null acquisition date for a source that was consulted online without taking a copy. Record the review date and scope in the limitations or the specific verified dataset. A verified reference means someone checked the cited material. Reuse permissions are a separate field.

The example cites the official English text of Luke 15. Its downloadable JSON consists of original observations, passage boundaries, and verse references. The weekly records contain verified dates and reading references with direct links to official lessons. Both types of record let the reader consult the publisher's text.

The BYU Scripture Citation Index and BYU General Conference Footnotes Database are candidate sources. Their inclusion in the register records research interest. Review the license, publisher terms, permitted fields, version, and attribution before using or offering an export. Apply the same process to conference publications, Church statistical reports, and historical records. If an authority supplies written permission, retain its scope and date in the rights record.

## Storage and publication

- Keep raw third-party files in ignored `data/raw/`. Only intentionally redistributable files belong in a tracked source collection after review.
- Review derived files as well as inputs. A processed table can still contain protected text. `website/public/` is part of the distributable site, including unlinked files.
- Prefer official links and short original summaries for primary-source reading. Acquisition by scraping or reverse engineering is outside the project scaffold.
- Preserve required notices, citations, edition details, and limitations. Check future changes in publisher terms before incorporating new material.

The proposed MIT license would cover original software and permit downstream commercial software use. The project's own operating commitment remains noncommercial. The owner will decide how to license original editorial work and data separately. Third-party rights remain with their existing holders. [MIT License text](https://opensource.org/license/mit)
