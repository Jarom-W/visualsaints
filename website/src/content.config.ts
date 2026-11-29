import { defineCollection } from "astro:content";
import { z } from "astro/zod";
import { glob } from "astro/loaders";
import { categoryIds } from "./utils/categories";
import registry from "../../data/sources/registry.json";

const day = z.iso.date();
const label = z.string().trim().min(1);
const sourceId = label.refine(
  (value) =>
    registry.some(
      (source) =>
        source.id === value && source.verification === "verified-reference",
    ),
  "Source must have a verified registry entry",
);
const asset = z
  .string()
  .regex(/^\/(graphics|downloads|data)\/[a-z0-9][a-z0-9._-]*$/);
const graphic = z.object({ src: asset, alt: label, caption: label.optional() });
const link = z.object({ label, url: z.url({ protocol: /^https$/ }) });

const publications = defineCollection({
  loader: glob({
    base: "./src/content/publications",
    pattern: "**/*.{md,mdx}",
  }),
  schema: z.object({
    title: label,
    subtitle: label,
    date: day,
    draft: z.boolean().default(false),
    categories: z.array(z.enum(categoryIds)).min(1),
    tags: z.array(label).default([]),
    type: label.default("Visual study"),
    evergreen: z.boolean().default(false),
    graphic,
    supportingGraphics: z.array(graphic).default([]),
    scripture: z.array(link).default([]),
    conference: z.array(link).default([]),
    context: label.optional(),
    questions: z.array(label).default([]),
    teaching: z.array(label).default([]),
    sources: z.array(sourceId).min(1),
    methodology: label,
    pipeline: label.optional(),
    downloads: z.array(z.object({ label, path: asset })).default([]),
    socialGraphic: asset.optional(),
    weeks: z.array(label).default([]),
    related: z.array(label).default([]),
  }),
});

const curriculum = defineCollection({
  loader: glob({ base: "./src/content/curriculum", pattern: "**/*.json" }),
  schema: z
    .object({
      year: z.number().int(),
      standardWork: label,
      start: day,
      end: day,
      readings: z.array(label).min(1),
      officialUrl: z
        .url()
        .refine(
          (url) =>
            new URL(url).origin === "https://www.churchofjesuschrist.org" &&
            new URL(url).pathname.startsWith("/study/manual/"),
        ),
      verifiedOn: day,
      source: sourceId,
    })
    .refine((week) => week.end >= week.start, "End date precedes start date"),
});

export const collections = { publications, curriculum };
