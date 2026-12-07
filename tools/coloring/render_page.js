// node render_page.js page.js line.png color.png — render a hand-drawn page (module exporting scene(line)) at 1242px
const { chromium } = require('playwright');
const [page, line, color] = process.argv.slice(2);
const { scene } = require(require('path').resolve(page));
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1242, height: 1242 } });
  for (const [out, l] of [[line, 1], [color, 0]]) {
    await p.setContent('<body style="margin:0">' + scene(l).replace('<svg', '<svg width=1242 height=1242') + '</body>');
    await p.screenshot({ path: out });
  }
  await b.close();
})();
