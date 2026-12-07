// node check.js page.json out.png — render the traced page the way the game does (1024px), for check.py
const { chromium } = require('playwright'), fs = require('fs');
const [src, out] = process.argv.slice(2), { d } = JSON.parse(fs.readFileSync(src, 'utf8'));
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1024, height: 1024 } });
  await p.setContent(`<body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="1024" height="1024"><rect width="100" height="100" fill="#fff"/><path fill="#3a2e4a" fill-rule="evenodd" d="${d}"/></svg></body>`);
  await p.screenshot({ path: out }); await b.close();
})();
