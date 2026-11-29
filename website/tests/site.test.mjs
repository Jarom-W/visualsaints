import { test } from "node:test";
import assert from "node:assert/strict";
import { readFile, readdir, stat } from "node:fs/promises";
import { resolve } from "node:path";

const dist = resolve("dist");
async function files(dir) {
  const children = await readdir(dir, { withFileTypes: true });
  return (
    await Promise.all(
      children.map((child) =>
        child.isDirectory()
          ? files(resolve(dir, child.name))
          : resolve(dir, child.name),
      ),
    )
  ).flat();
}
test("every built page references existing local pages and assets", async () => {
  const pages = (await files(dist)).filter((path) => path.endsWith(".html"));
  assert.ok(pages.length > 0);
  for (const path of pages) {
    const html = await readFile(path, "utf8");
    assert.match(html, /<html lang="en"/);
    assert.match(html, /rel="canonical"/);
    for (const match of html.matchAll(/(?:href|src)="(\/[^"]*)"/g)) {
      const pathname = match[1].split(/[?#]/)[0];
      const target = resolve(
        dist,
        "." + pathname + (pathname.endsWith("/") ? "index.html" : ""),
      );
      assert.ok((await stat(target)).isFile(), path + " points to " + pathname);
    }
  }
});
test("RSS, sitemap and publication downloads are present", async () => {
  assert.match(
    await readFile(resolve(dist, "rss.xml"), "utf8"),
    /parables-of-the-lost/,
  );
  assert.match(
    await readFile(resolve(dist, "sitemap-index.xml"), "utf8"),
    /sitemap-0.xml/,
  );
  const story = await readFile(
    resolve(dist, "journal/parables-of-the-lost/index.html"),
    "utf8",
  );
  assert.match(story, /<table>/);
  assert.ok([...story.matchAll(/<a [^>]*download(?:[ =]|>)/g)].length >= 5);
});
