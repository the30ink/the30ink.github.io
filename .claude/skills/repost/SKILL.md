---
name: repost
description: 把一篇别人的文章转载到 the30ink 网站：抓原文、逐段中英对照翻译、画暖色封面、出预览、确认后发布。Use when the owner gives a link (X or any site) and asks to 转载, translate or post it on the site, or to redo a repost's translation or cover.
---

# 转载一篇文章

Input: a link. Output: a PR with the translated article and its own cover, screenshots for the owner, and, once they say yes, the live page. Talk to the owner in Chinese. The format and design rules are in `CLAUDE.md`; this is the order of work.

Paths below are from the repo root. `K=.claude/skills/repost/scripts`.

## 1. Fetch

Start a branch from the latest `main`, run `npm install` if `node_modules` is missing, and check `src/content/docs/reposts/` for the same source link: if it is there, say so instead of posting it twice.

```bash
python3 -I $K/fetch.py <url> <slug>            # short English kebab-case slug
python3 -I $K/fetch.py <url> <slug> --in post  # web page without an <article>: class or id that holds the text
```

It writes `src/content/docs/reposts/<slug>.md`, with every English block in place and a `TODO` for each translation, and downloads the images. X links go through `api.fxtwitter.com`.

Then compare the file with the original:
- Remove what is not the article: repeated title, byline, date, share links, newsletter boxes.
- Fix every line that starts with `!` in the output: embeds, videos, nested lists, overlapping formatting.
- Fill in `author` or `date` if they say `TODO`.
- A post without an X Article gives one tweet. For a thread, `https://api.fxtwitter.com/2/thread/<id>` returns every tweet, with images and videos; join them. A numbered tip's first line is its heading.
- Videos: `public/videos/<slug>.mp4` with a `.jpg` poster, as a `<video controls playsinline preload="none">` that stands alone like an image.
- Never change the author's words, not even typos.

If a host is blocked by the network settings, ask the owner to allow it. X needs `api.fxtwitter.com` and `pbs.twimg.com`. If the text can't be fetched in full, say so; never fill gaps from memory.

## 2. Translate

Read the whole article first, then replace each `TODO` by hand. The English blocks stay as fetched.

- Natural Chinese, not word for word, and complete: no block, sentence or link dropped. Keep the author's tone, jokes and hedges.
- Same term, same translation throughout. Leave product names, people and terms commonly used in English (agent, token, RSI) as they are, with a short gloss in brackets the first time if it helps.
- Same links on the matching words, same bold and italics, same number of list items.
- Put Chinese punctuation outside bold: `**理解落差**。`, because `**理解落差。**对于` does not render.
- A space between Chinese and Latin letters or numbers; full-width punctuation; “ ” for quotes.
- Alt text says in Chinese what the picture shows.
- Only when the owner asks for 重点标记: wrap one or two key sentences per section of the Chinese in `<mark>`. Leave the English unmarked.
- Nothing of our own: no intro, summary, comment or `description`. The owner had one removed: 只做转载加翻译就好.

`title` is the Chinese title; quote it if it contains a colon.

## 3. Cover

One warm scene per article, in the same series as the others. First decide what the article is really about and find one picture for it that a reader would connect with the text. The first three:

| Article | Idea | Picture |
|---|---|---|
| Claude Projects | one coordinator, many threads | a figure holding many kites by their threads |
| 软件奇点 | from 1948 punch cards to the event horizon | holes fly off a punch card into a glowing black hole |
| AI 10 倍加速 | people move in a line, capability grows exponentially | walkers on a gentle slope, a ridge shooting up behind |

`kit.py` has the palette, grain, cut-paper edges and the little figure; `covers.py` has the code of those three. Write the new one in a scratch file outside the repo:

```python
import sys; sys.dont_write_bytecode = True; sys.path.insert(0, '.claude/skills/repost/scripts')
from kit import *
b = shape(RECT, APR, grad(TER, 0, 0, 300, 760, .85))
...
save('<slug>', b)   # src/assets/covers/<slug>.webp, and a look sheet in /tmp/covers/<slug>.png
```

- Only the kit's palette. 石青 (`BLUE`) in one small place. One tiny figure. No text, logos or real people.
- A new composition each time: not another sun over a hill if the last one was that.
- Open the look sheet and fix what is off. It shows the full cover, the 21:9 crop of the article page and the phone thumbnail: the idea must survive all three, so keep it between y=170 and y=830.

## 4. Check

```bash
python3 -I $K/check.py <slug>     # pairs, links, lists, TODOs, images
npm run build
npx astro preview --port 4399     # in the background; stop it afterwards
node $K/preview.cjs <slug> <out folder>
```

`preview.cjs` fails on broken images, page errors, sideways scrolling or a wrong 对照 / 中文 / English switch. It needs Playwright with Chromium. Look at its screenshots too, including the whole of `article-full.png`. Then reread the Chinese once against the English: the scripts can't tell whether a translation is right.

## 5. Show, then publish

1. Commit, push the branch and open a PR. Do not merge.
2. Send the owner the PR link and the `home`, `article` and `article-phone` screenshots, with one line on the idea of the cover, plus anything left out or uncertain in the text.
3. Merging deploys the public site, so wait for a clear yes from the owner for this article. A yes to an earlier article does not count. Asked for changes: make them, send new screenshots, wait again.
4. After the yes: squash-merge, wait for the deploy workflow on `main` to succeed, then open the live article, the home page and the images and check that they load. Reply with the live link.

## Settled choices

The owner has already decided these. Don't ask again and don't bring them back:
- English on top, gray Chinese right below, one column as wide as the cover.
- The link to the original at the top and bottom is enough; it comes from `source` in the frontmatter.
- No contents list, no intro. Links stay in both languages.
