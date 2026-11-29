import { defineConfig } from "astro/config";
import mdx from "@astrojs/mdx";
import sitemap from "@astrojs/sitemap";
import tailwind from "@tailwindcss/vite";

export default defineConfig({
  site: "https://visualsaints.org",
  output: "static",
  trailingSlash: "always",
  integrations: [mdx(), sitemap()],
  vite: { plugins: [tailwind()] },
  devToolbar: { enabled: false },
});
