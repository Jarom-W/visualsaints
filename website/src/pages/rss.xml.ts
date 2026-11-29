import rss from "@astrojs/rss";
import type { APIContext } from "astro";
import { publications, storyUrl } from "../utils/library";
export async function GET({ site }: APIContext) {
  return rss({
    title: "Visual Saints",
    description: "Original visual studies for gospel learning.",
    site: site!,
    items: (await publications()).map((p) => ({
      title: p.data.title,
      description: p.data.subtitle,
      pubDate: new Date(p.data.date),
      link: storyUrl(p),
    })),
  });
}
