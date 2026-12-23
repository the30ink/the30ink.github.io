# the30ink.github.io — public site

The public half of the owner's knowledge system. Built with Astro + Starlight, deployed to GitHub Pages at https://the30ink.github.io on every push to `main`.

The private half is an Obsidian vault in iCloud (`the30ink`), which is NOT in git. Articles are copied from the vault into this repo once they're ready to publish; after that, **this repo's copy is the source of truth**.

The owner writes in Chinese. Article content, titles and UI copy are Chinese; keep them that way.

## Layout

```
src/content/docs/
  index.mdx            Home page (rendered by Home.astro)
  about.md             关于
  tech/                技术 — tech articles and notes
  papers/              论文 — paper notes
  practice/            实践 — hands-on practice write-ups
  reposts/             转载 — other people's articles, translated paragraph by paragraph
  <section>/index.mdx  Section landing page (rendered by PostList.astro)
src/sections.ts               Section names, order and descriptions; article queries
src/routeData.ts              Turns Starlight's sidebar off (navigation is in the header)
src/components/               Header, PageTitle, Footer, TwoColumnContent override
                              Starlight's; Home and PostList render the article lists
src/assets/covers/            Cover images
src/styles/custom.css         All theme customization
src/content.config.ts         Extra frontmatter: date, cover, featured, bilingual, source
astro.config.mjs              Site config
.github/workflows/deploy.yml  Build + deploy to Pages
```

## Writing an article

Create `src/content/docs/<section>/<slug>.md`. Use a short English kebab-case slug for the filename (it becomes the URL); the Chinese title goes in frontmatter.

```yaml
---
title: 中文标题
description: 一句话说明这篇讲什么
date: 2026-12-13        # required to appear on the home and section pages
cover: ../../../assets/covers/<name>.webp  # 8:5, also cropped to 21:9 at the top of the article
featured: true          # optional: the large article on the home page (newest one wins)
---
```

- Images: put them in `src/assets/<slug>/` and reference with a relative path.
- Use standard Markdown links only. No Obsidian `[[wikilinks]]` or `![[embeds]]`.
- No links to anything in the private vault. Articles must stand alone.
- Unfinished: add `draft: true` (excluded from the production build).

## Reposting an article (转载)

Use the `repost` skill (`.claude/skills/repost/`): it covers the whole job, from fetching to going live. The format it follows:

Only repost what the owner asked for. Create `src/content/docs/reposts/<slug>.md` with the frontmatter above plus:

```yaml
bilingual: true
source:
  title: Original title
  author: Original author
  url: https://…          # the original post
  site: X                 # or the site's domain
  date: 2026-12-17        # when the original was published
```

Each English block, in `<div lang="en">` with blank lines inside the div, is followed by its Chinese translation. CSS sets them in one column, the translation close under the original in gray. Pair paragraphs, lists and headings one to one; images stand alone.

```md
<div lang="en">

English paragraph.

</div>

中文段落。
```

- Translation only: no intro, summary or comment of our own, and no `description`.
- Keep the original wording and links untouched. Keep every link in the Chinese too.
- Download the images into `src/assets/<slug>/`, with Chinese alt text.
- X links: fetch `https://api.fxtwitter.com/<user>/status/<id>` instead of x.com. It returns JSON with no API key, including the full text of X Articles (`tweet.article.content.blocks`) and image URLs. Source: github.com/FxEmbed/FxEmbed.

## Adding a section

1. Add it to `sections` in `src/sections.ts`.
2. Create `src/content/docs/<dir>/index.mdx`, copying another section's.

## Design rules

Minimal and quiet. Keep to the existing system in `custom.css`:
- One accent color only: 石青 `#2E6A86` (light) / `#6FA6C0` (dark). No new colors in the interface.
- Noto Serif SC with Newsreader for Latin (`--ink-display`) for headings only. English originals use Newsreader (`--ink-latin`). Chinese body text uses the system sans stack.
- The logo is the wordmark *the***30***ink* in Newsreader. No drop, no symbol.
- 土豆姐 covers are the videos' own thumbnails, 16:9, in `src/assets/poteto/<slug>.jpg`. The owner asked for these instead of drawings. Episodes are numbered by release date (01 is the oldest) and listed newest first.
- Other covers are one warm illustrated scene per article, drawn from what the article says: cream, apricot, ochre, terracotta, brick and plum, with one small touch of 石青, paper grain and a tiny figure. No text in them.
- No contents list (“本页内容”) on any page; it's off in `astro.config.mjs`. The owner finds it cluttered.
- No boxed cards, shadows, gradients or decorative icons. Structure with whitespace and thin rules.
- Check both light and dark themes and a ~390px mobile width after visual changes.

## Commands

```bash
npm install
npm run dev       # http://localhost:4321
npm run build     # must pass before pushing
```

## Privacy

Never publish content about family or personal development, or anything the owner hasn't explicitly asked to publish. When copying from the vault, strip private references, names and internal links.
