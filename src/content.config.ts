import { defineCollection, z } from 'astro:content';
import { docsLoader } from '@astrojs/starlight/loaders';
import { docsSchema } from '@astrojs/starlight/schema';

export const collections = {
  docs: defineCollection({
    loader: docsLoader(),
    schema: docsSchema({
      extend: ({ image }) =>
        z.object({
          // Publish date. Articles without one are not listed anywhere.
          date: z.coerce.date().optional(),
          // Cover image, 8:5.
          cover: image().optional(),
          // Shown large at the top of the home page (the newest featured article wins).
          featured: z.boolean().default(false),
          // Chinese on the left, English on the right. See CLAUDE.md for the markup.
          bilingual: z.boolean().default(false),
          // Where a reposted article comes from.
          source: z
            .object({
              title: z.string(),
              author: z.string(),
              url: z.string().url(),
              site: z.string(),
              date: z.coerce.date(),
            })
            .optional(),
          // Links under the title of a section page.
          links: z.array(z.object({ name: z.string(), url: z.string().url() })).optional(),
          // One talk, podcast or interview in 土豆姐. Rendered by Talk.astro.
          talk: z
            .object({
              no: z.number(),
              kind: z.string(),
              show: z.string(),
              original: z.string(),
              duration: z.string(),
              // The recording: a YouTube video id, or the X post it was published in.
              youtube: z.string().optional(),
              x: z.string().url().optional(),
              // Our own bilingual subtitles in public/subs/<slug>.vtt (Chinese line, then English).
              subtitles: z.boolean().default(false),
              // Mirror with Chinese subtitles or dubbing.
              bilibili: z.object({ id: z.string(), label: z.string() }).optional(),
              figures: z.array(z.object({ value: z.string(), label: z.string() })).default([]),
            })
            .optional(),
        }),
    }),
  }),
};
