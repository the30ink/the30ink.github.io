#!/usr/bin/env python3
"""Fetch an article and write a bilingual skeleton: every English block, then a TODO for its translation.

  python3 -I fetch.py <url> <slug> [--in class-or-id-of-the-article-element]

Writes src/content/docs/reposts/<slug>.md and src/assets/<slug>/. Run from the repo root.
X links go through api.fxtwitter.com; any other link is read as HTML.
"""
import argparse, datetime, io, json, os, re, sys, urllib.parse, urllib.request
from html.parser import HTMLParser

def get(url):
    r = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    return urllib.request.urlopen(r, timeout=40).read()

esc = lambda t: re.sub(r'([\\*_\[\]<`])', r'\\\1', t)
images = []   # (url, file name)

def image(url):
    ext = os.path.splitext(urllib.parse.urlparse(url).path)[1].lower() or '.jpg'
    images.append((url, f'{len(images) + 1}{ext}'))
    return ('img', images[-1][1])

def save_image(data, name):
    """Originals can be 4000px wide: bring those down to 2000px WebP. Needs Pillow, otherwise kept as is."""
    try:
        from PIL import Image
        im = Image.open(io.BytesIO(data))
        if im.width > 2000 and not getattr(im, 'is_animated', False):
            im.thumbnail((2000, 20000)); out = io.BytesIO(); im.save(out, 'WEBP', quality=85); data = out.getvalue(); name = os.path.splitext(name)[0] + '.webp'
    except Exception as e: print('! image kept as downloaded:', name, e, file=sys.stderr)
    open(f'src/assets/{slug}/{name}', 'wb').write(data)
    return name

# ---------- X ----------

def cut(t, a, b):  # X offsets count UTF-16 units
    return t.encode('utf-16-le')[2 * a:2 * b].decode('utf-16-le')

def x_inline(b, links):
    marks = [(e['offset'], e['length'], links[str(e['key'])]) for e in b.get('entityRanges', []) if str(e['key']) in links]
    marks += [(s['offset'], s['length'], {'Bold': '**', 'Italic': '*'}[s['style']])
              for s in b.get('inlineStyleRanges', []) if s['style'] in ('Bold', 'Italic')]
    t, out, pos = b['text'], '', 0
    for o, n, m in sorted(marks, key=lambda m: (m[0], -m[1])):
        if o < pos:
            print('! overlapping formatting, check this block by hand:', t[:60], file=sys.stderr); continue
        raw = cut(t, o, o + n); core = raw.strip()
        if not core: continue
        lead, trail = raw[:len(raw) - len(raw.lstrip())], raw[len(raw.rstrip()):]
        out += esc(cut(t, pos, o)) + lead + (f'{m}{esc(core)}{m}' if m[0] == '*' else f'[{esc(core)}](<{m}>)') + trail
        pos = o + n
    return (out + esc(cut(t, pos, len(t.encode('utf-16-le')) // 2))).strip()

def from_x(url):
    user, sid = re.search(r'(?:x|twitter)\.com/(\w+)/status/(\d+)', url).groups()
    tw = json.loads(get(f'https://api.fxtwitter.com/{user}/status/{sid}'))['tweet']
    date = datetime.datetime.fromtimestamp(tw['created_timestamp'], datetime.timezone.utc).date()
    meta = dict(author=tw['author']['name'], url=f'https://x.com/{user}/status/{sid}', site='X', date=str(date))
    art = tw.get('article')
    if not art:
        meta['title'] = tw['text'].strip().split('\n')[0][:80]
        out = [('p', esc(p.strip()).replace('\n', '  \n')) for p in tw['text'].split('\n\n') if p.strip()]
        return meta, out + [image(p['url']) for p in (tw.get('media') or {}).get('photos', [])]
    meta['title'] = art['title'].strip()
    em = art['content']['entityMap']
    em = {str(e['key']): e['value'] for e in em} if isinstance(em, list) else em
    links = {k: v['data']['url'] for k, v in em.items() if v['type'] == 'LINK'}
    media = {m['media_id']: m['media_info'].get('original_img_url') for m in art['media_entities']}
    out = []
    for b in art['content']['blocks']:
        ty = b['type']
        if ty == 'atomic':
            for e in b['entityRanges']:
                v = em[str(e['key'])]
                for m in v['data'].get('mediaItems', []):
                    if media.get(m['mediaId']): out.append(image(media[m['mediaId']]))
                    else: print('! media that is not an image, add it by hand:', m, file=sys.stderr)
                if v['type'] != 'MEDIA': print('! embedded item, add it by hand:', json.dumps(v)[:300], file=sys.stderr)
            continue
        text = x_inline(b, links)
        if not text: continue
        if ty.endswith('list-item'):
            kind = 'ol' if ty[0] == 'o' else 'ul'
            if out and out[-1][0] == kind and last == ty: out[-1][1].append(text)
            else: out.append((kind, [text]))
        elif ty.startswith('header'): out.append(('h3' if ty == 'header-three' else 'h2', text))
        elif ty == 'blockquote': out.append(('quote', text))
        else: out.append(('p', text))
        last = ty
    return meta, out

# ---------- Web pages ----------

VOID = {'img', 'br', 'hr', 'meta', 'link', 'input', 'source', 'wbr', 'area', 'base', 'col', 'embed', 'track'}
SKIP = {'script', 'style', 'noscript', 'svg', 'nav', 'header', 'footer', 'form', 'button', 'aside', 'template', 'iframe'}

class Page(HTMLParser):
    def __init__(s, base, where):
        super().__init__(); s.base, s.where = base, where
        s.meta, s.out, s.stack, s.skip, s.buf, s.kind = {}, [], [], 0, '', 'p'
        s.inside = 0; s.lists = []; s.pre = False; s.href = []; s.title = ''
    def flush(s):
        t = s.buf if s.pre else re.sub(r'[ \t\n]+', ' ', s.buf).replace(' \\\\n ', '  \n').strip()
        s.buf = ''
        if not t.strip(): return
        if s.lists:
            if len(s.lists) > 1: t = f'!nested! {t}'; print('! nested list, indent it by hand:', t[:60], file=sys.stderr)
            s.lists[0][1].append(t)
        else: s.out.append((s.kind, t))
    def handle_starttag(s, tag, attrs):
        a = dict(attrs)
        if tag == 'meta': s.meta[a.get('property') or a.get('name')] = a.get('content')
        if tag == 'time' and a.get('datetime'): s.meta.setdefault('time', a['datetime'])
        if tag not in VOID:
            s.stack.append(tag)
            if tag in SKIP: s.skip += 1
            hit = 'article' in (tag, a.get('role')) if not s.where else s.where in (a.get('id'), *(a.get('class') or '').split())
            if not s.inside and hit: s.inside = len(s.stack)
        if s.skip or not s.inside: return
        if tag in ('p', 'div', 'section', 'figure', 'figcaption', 'li', 'blockquote', 'h1', 'h2', 'h3', 'h4', 'ul', 'ol', 'pre', 'hr'): s.flush()
        if tag in ('h1', 'h2', 'h3', 'h4'): s.kind = 'h3' if tag in ('h3', 'h4') else 'h2'
        elif tag == 'blockquote': s.kind = 'quote'
        elif tag == 'pre': s.pre, s.kind = True, 'code'
        elif tag in ('ul', 'ol'): s.lists.append((tag, []))
        elif tag == 'a': s.href.append(urllib.parse.urljoin(s.base, a.get('href') or '')); s.buf += '['
        elif tag in ('em', 'i'): s.buf += '*'
        elif tag in ('strong', 'b'): s.buf += '**'
        elif tag == 'code' and not s.pre: s.buf += '`'
        elif tag == 'br': s.buf += ' \\\\n '
        elif tag == 'hr': s.out.append(('hr', ''))
        elif tag == 'img' and a.get('src'): s.flush(); s.out.append(image(urllib.parse.urljoin(s.base, a['src'])))
    def handle_endtag(s, tag):
        if tag not in s.stack: return
        if s.inside and not s.skip:
            if tag == 'a' and s.href: s.buf += f'](<{s.href.pop()}>)'; s.buf = re.sub(r'\[\s*\]\(<[^>]*>\)$', '', s.buf)
            elif tag in ('em', 'i'): s.buf += '*'
            elif tag in ('strong', 'b'): s.buf += '**'
            elif tag == 'code' and not s.pre: s.buf += '`'
            elif tag in ('p', 'div', 'section', 'li', 'figure', 'figcaption'): s.flush()
            elif tag in ('h1', 'h2', 'h3', 'h4', 'blockquote', 'pre'): s.flush(); s.kind, s.pre = 'p', False
            elif tag in ('ul', 'ol') and s.lists:
                s.flush(); done = s.lists.pop() if len(s.lists) == 1 else s.lists.pop() and None
                if done and done[1]: s.out.append(done)
        while s.stack:
            t = s.stack.pop()
            if t in SKIP: s.skip -= 1
            if t == tag: break
        if s.inside and len(s.stack) < s.inside: s.flush(); s.inside = 0
    def handle_data(s, d):
        if s.stack and s.stack[-1] == 'title': s.title += d
        if s.inside and not s.skip: s.buf += d if s.pre or 'code' in s.stack else esc(d)

def from_web(url, where):
    raw = get(url).decode('utf-8', 'replace'); p = Page(url, where); p.feed(raw)
    if not p.out and not where: sys.exit('no <article> element: look at the HTML and pass --in with the class or id that holds the text')
    if not p.out: sys.exit(f'nothing found in "{where}"')
    m = p.meta; date = m.get('article:published_time') or m.get('time') or ''
    return dict(title=(m.get('og:title') or p.title).strip(), author=m.get('author') or m.get('article:author') or 'TODO',
                url=url, site=urllib.parse.urlparse(url).netloc.removeprefix('www.'), date=date[:10] or 'TODO'), p.out

# ---------- Output ----------

def pair(kind, v):
    en = lambda t: f'<div lang="en">\n\n{t}\n\n</div>'
    if kind == 'img': return f'![TODO alt](../../../assets/{slug}/{v})'
    if kind == 'hr': return '---'
    if kind == 'code': return f'```\n{v.strip(chr(10))}\n```'
    if kind in ('ol', 'ul'):
        mark = lambda i: f'{i + 1}. ' if kind == 'ol' else '- '
        return en('\n'.join(mark(i) + t for i, t in enumerate(v))) + '\n\n' + '\n'.join(mark(i) + 'TODO' for i in range(len(v)))
    pre = {'h2': '## ', 'h3': '### ', 'quote': '> '}.get(kind, '')
    return en(('> ' if kind == 'quote' else '') + v) + f'\n\n{pre}TODO'

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('url'); ap.add_argument('slug'); ap.add_argument('--in', dest='where')
    a = ap.parse_args(); slug = a.slug
    dest = f'src/content/docs/reposts/{slug}.md'
    if os.path.exists(dest): sys.exit(f'{dest} already exists')
    meta, blocks = from_x(a.url) if re.search(r'//(?:www\.|mobile\.)?(?:x|twitter)\.com/', a.url) else from_web(a.url, a.where)
    if blocks and blocks[0][0] in ('h2', 'p') and blocks[0][1].strip() == esc(meta['title']) and len(blocks) > 1: blocks.pop(0)   # the title again
    today = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).date()
    q = lambda t: json.dumps(t, ensure_ascii=False)
    os.makedirs(f'src/assets/{slug}', exist_ok=True)
    images[:] = [(u, save_image(get(u), name)) for u, name in images]
    blocks = [('img', images[int(v.split('.')[0]) - 1][1]) if k == 'img' else (k, v) for k, v in blocks]
    if not images: os.rmdir(f'src/assets/{slug}')
    open(dest, 'w').write(f'''---
title: TODO
date: {today}
cover: ../../../assets/covers/{slug}.webp
bilingual: true
source:
  title: {q(meta['title'])}
  author: {q(meta['author'])}
  url: {meta['url']}
  site: {meta['site']}
  date: {meta['date']}
---

''' + '\n\n'.join(pair(*b) for b in blocks) + '\n')
    print(f'{dest}: {len(blocks)} blocks, {len(images)} images')
