#!/usr/bin/env python3
"""Check a repost: every English block has its translation, same links, same list items, no TODO left.

  python3 -I check.py <slug>      (from the repo root)
"""
import os, re, sys

slug = sys.argv[1]; f = f'src/content/docs/reposts/{slug}.md'
_, fm, body = open(f).read().split('---\n', 2); bad = []
if 'TODO' in fm + body: bad.append(f'{(fm + body).count("TODO")} TODO left')
if re.search(r'^description:', fm, re.M): bad.append('description: reposts carry no text of our own')
for k in ('bilingual: true', 'url:', 'author:', 'title:', 'cover:'):
    if k not in fm: bad.append(f'frontmatter lacks {k}')
body = re.sub(r'```.*?```', 'CODE', body, flags=re.S)
parts = re.split(r'<div lang="en">\n\n(.*?)\n\n</div>', body, flags=re.S)
alone = lambda b: b.startswith(('![', '<video ')) or b in ('CODE', '---')
links = lambda t: sorted(re.findall(r'\]\(<?([^)>\s]+)>?\)', t))
items = lambda t: len(re.findall(r'^\s*(?:-|\d+\.) ', t, re.M))
if any(not alone(b) for b in parts[0].split('\n\n') if b.strip()): bad.append('text before the first English block')
n = 0
for en, after in zip(parts[1::2], parts[2::2]):
    n += 1; bl = [b for b in after.strip().split('\n\n') if b]; at = en[:50].replace('\n', ' ')
    if not bl or alone(bl[0]): bad.append(f'no translation: {at}'); continue
    zh, rest = bl[0], bl[1:]
    if 'TODO' in zh: continue
    if not re.search(r'[\u4e00-\u9fff]', zh) and re.search(r'[a-z]{3}', re.sub(r'<?https?://\S+|\S+/\S+', '', en)): bad.append(f'translation has no Chinese: {at}')
    if links(en) != links(zh): bad.append(f'links differ: {at}')
    if items(en) != items(zh): bad.append(f'list items differ: {at}')
    if re.search(r'\*\*[^*\n]*[。：，；！？”）]\*\*[\u4e00-\u9fff]', zh): bad.append(f'bold will not render, move the punctuation outside **: {at}')
    if any(not alone(b) for b in rest): bad.append(f'Chinese text without an original after: {at}')
imgs = re.findall(r'^!\[(.*?)\]\((.*?)\)', body, re.M)
for alt, p in imgs + [('cover', re.search(r'cover: (\S+)', fm)[1])]:
    if not alt: bad.append(f'no alt text: {p}')
    if not os.path.exists(os.path.join(os.path.dirname(f), p)): bad.append(f'missing file: {p}')
print(f'{n} pairs, {len(imgs)} images'); print('\n'.join(bad) or 'ok'); sys.exit(bool(bad))
