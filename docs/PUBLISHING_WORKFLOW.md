# Publishing a visual study

1. **Frame the question.** Write what a reader should be able to observe by returning to the passage. Study the primary text and relevant authoritative teachings.
2. **Record evidence and rights.** Add or verify a source registry entry. Record the coverage, acquisition details, limits, and permission for each planned public dataset.
3. **Prepare the data.** Keep raw files local. Store permitted curated records under `data/processed/` with a schema where appropriate. Use notebooks for exploration, then place the repeatable transformation in `data-science/pipelines/`.
4. **Generate the graphic.** Export the vector master to `website/public/graphics/`, cleared data to `website/public/data/`, and printable or screen-ready files to `website/public/downloads/`. Record the exact regeneration command. Compare the output with the source.
5. **Write the story.** Add a Markdown or MDX file under `website/src/content/publications/`. Use a short, stable filename for its permanent URL. The Luke 15 MDX file is a complete working example. Add the explanation, contextual references, discussion questions, and classroom activity.
6. **Connect the collection.** Choose category IDs from `website/src/utils/categories.ts`. Set `evergreen: true` where appropriate. Add week IDs in `weeks` only when the story helps teach that verified lesson. Set `related` to other permanent story IDs where useful.
7. **Review the rendered publication.** Run website and research checks from the README. Inspect the mobile page, keyboard navigation, full-size view, table, actual downloads, and print preview. Check the source passages with another reader.
8. **Publish after review.** Set `draft: false` (the default) and choose the publication date deliberately. The date determines ordering, so use the draft flag for unreleased material. Review the build before merging for publication.

## Required story frontmatter

The example below illustrates the required shape with existing paths. Replace all editorial values, dates, source IDs, and filenames for a new study.

```yaml
title: The parables of the lost
subtitle: Read three parables in Luke 15 side by side.
date: '2026-11-29'
categories: [jesus-christ, scriptures]
graphic:
  src: /graphics/parables-of-the-lost.svg
  alt: Three panels show the sheep, the coin, and the home of the two sons.
sources: [luke-15]
methodology: Verse boundaries were manually checked against the official English chapter.
draft: true
```

Optional fields include `tags`, `type`, `evergreen`, `socialGraphic`, `supportingGraphics`, `scripture`, `conference`, `context`, `questions`, `teaching`, `pipeline`, `downloads`, `weeks`, and `related`. See the [collection schemas](../website/src/content.config.ts) for their shapes. Use `downloads` entries with a descriptive label and an existing local asset path. A missing chapter link or unclear reproduction step deserves editorial review even when the schema passes.

## Add a curriculum week

Add one JSON file under `website/src/content/curriculum/`. Use the inclusive start date as the filename and stable week ID. Copy the structure of [the November 23 entry](../website/src/content/curriculum/2026-11-23.json). Verify the year, standard work, inclusive date range, assigned readings, official URL, and verification date. Add or update its curriculum source registry record. The year archive and permanent lesson route are generated automatically, including weeks with zero studies. An unverified week needs no placeholder file.
