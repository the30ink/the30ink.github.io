// node preview.cjs <slug> <out folder> [base url]   needs `npm run build` and `npx astro preview --port 4399` running
const { chromium } = require('playwright');
const fs = require('fs');
const [slug, out, base = 'http://localhost:4399'] = process.argv.slice(2);
const art = `/reposts/${slug}/`;
const shots = [
  ['home', '/', 1280, 1500, 'light', 2], ['home-dark', '/', 1280, 1500, 'dark', 2], ['list', '/reposts/', 1280, 1400, 'light', 2],
  ['article', art, 1280, 1800, 'light', 2], ['article-phone', art, 390, 1600, 'dark', 2], ['article-full', art, 1280, 0, 'light', 1],
];
(async () => {
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch(); let bad = 0;
  await Promise.all(shots.map(async ([n, u, width, height, colorScheme, deviceScaleFactor]) => {
    const p = await b.newPage({ viewport: { width, height: height || 900 }, colorScheme, deviceScaleFactor });
    const fail = (m) => { bad++; console.log('FAIL', n, m); };
    p.on('pageerror', (e) => fail(e.message));
    p.on('response', (r) => r.status() >= 400 && fail(`${r.status()} ${r.url()}`));
    await p.goto(base + u);
    await p.evaluate(async () => {
      for (const i of document.images) i.loading = 'eager';
      await Promise.all([...document.images].map((i) => i.decode().catch(() => {})));
      await document.fonts.ready;
    });
    const broken = await p.evaluate(() => [...document.images].filter((i) => !i.naturalWidth).map((i) => i.src));
    if (broken.length) fail('broken images ' + broken);
    const w = await p.evaluate(() => document.documentElement.scrollWidth);
    if (w > width) fail(`scrolls sideways: ${w}px`);
    await p.screenshot({ path: `${out}/${n}.png`, fullPage: !height });
    if (n === 'article-full') for (const [mode, en, zh] of [['zh', false, true], ['en', true, false], ['both', true, true]]) {
      await p.click(`[data-mode=${mode}]`);
      const [e, z] = await p.evaluate(() => {
        const shown = (x) => x.offsetParent !== null, q = '.sl-markdown-content > [lang=en]';
        return [[...document.querySelectorAll(q)].some(shown), [...document.querySelectorAll(q + ' + *')].some(shown)];
      });
      if (e !== en || z !== zh) fail(`reading mode ${mode} shows the wrong language`);
    }
  }));
  await b.close(); console.log(bad ? `${bad} problems` : 'ok', out); process.exit(bad ? 1 : 0);
})();
