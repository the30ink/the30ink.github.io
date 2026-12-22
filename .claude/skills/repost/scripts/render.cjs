// node render.cjs in.svg out.webp look.png
const { chromium } = require('playwright');
const fs = require('fs');
const [svg, webp, look] = process.argv.slice(2);
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1600, height: 1000 } });
  await p.setContent('<body style="margin:0">' + fs.readFileSync(svg, 'utf8'));
  const src = 'data:image/png;base64,' + (await p.screenshot()).toString('base64');
  const data = await p.evaluate(async (src) => {
    const i = new Image(); i.src = src; await i.decode();
    const c = document.createElement('canvas'); c.width = 1600; c.height = 1000;
    c.getContext('2d').drawImage(i, 0, 0);
    return c.toDataURL('image/webp', 0.62);
  }, src);
  fs.writeFileSync(webp, Buffer.from(data.split(',')[1], 'base64'));
  await p.setViewportSize({ width: 1600, height: 760 });
  await p.setContent(`<body style="margin:0;background:#fcfcfb;display:grid;grid-template-columns:1100px 440px;gap:30px"><img src="${src}" style="width:1100px"><div><img src="${src}" style="width:440px;aspect-ratio:21/9;object-fit:cover"><img src="${src}" style="width:104px;margin-top:30px"></div>`);
  await p.screenshot({ path: look });
  await b.close();
})();
