import { existsSync } from "node:fs";
import { join } from "node:path";
import { getCollection } from "astro:content";
import type { CollectionEntry } from "astro:content";
export type Publication = CollectionEntry<"publications">;
export type Week = CollectionEntry<"curriculum">;
export const storyUrl = (p: Publication) => "/journal/" + p.id + "/";
export const weekUrl = (w: Week) =>
  "/come-follow-me/" + w.data.year + "/" + w.id + "/";

export async function weeks() {
  const rows = (await getCollection("curriculum")).sort((a, b) =>
    a.data.start.localeCompare(b.data.start),
  );
  for (let i = 1; i < rows.length; i++) {
    if (rows[i - 1].data.end >= rows[i].data.start)
      throw new Error("Overlapping curriculum weeks: " + rows[i].id);
  }
  return rows;
}

export async function publications() {
  const rows = (await getCollection("publications", (p) => !p.data.draft)).sort(
    (a, b) =>
      b.data.date.localeCompare(a.data.date) || a.id.localeCompare(b.id),
  );
  const lessons = await weeks();
  const storyIds = new Set(rows.map((row) => row.id));
  const weekIds = new Set(lessons.map((row) => row.id));
  for (const row of rows) {
    // Files can disappear between builds even when cached frontmatter has not changed.
    const paths = [
      row.data.graphic.src,
      ...row.data.supportingGraphics.map((g) => g.src),
      ...row.data.downloads.map((d) => d.path),
      row.data.socialGraphic,
    ];
    for (const path of paths) {
      if (path && !existsSync(join(process.cwd(), "public", path))) {
        throw new Error(row.id + " references missing public asset " + path);
      }
    }
    for (const id of row.data.weeks)
      if (!weekIds.has(id))
        throw new Error(row.id + " references missing week " + id);
    for (const id of row.data.related)
      if (id === row.id || !storyIds.has(id))
        throw new Error(
          row.id + " references invalid related publication " + id,
        );
  }
  return rows;
}
