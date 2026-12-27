// @ts-check
import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';

// https://astro.build/config
export default defineConfig({
  site: 'https://monksofmarket.com',
  output: 'static',
  // 2026-12-27: framework 3-5-7 article merged into the queue article.
  // Static redirect page (meta refresh + canonical) so the old URL never 404s;
  // public/_redirects adds a true 301 at the Cloudflare edge on top.
  redirects: {
    '/articles/what-is-the-3-5-7-rule-in-trading': '/articles/the-3-5-7-rule-in-trading/',
  },
  integrations: [
    sitemap({
      filter: (page) => !page.includes('/articles/what-is-the-3-5-7-rule-in-trading'),
    }),
  ],
});
