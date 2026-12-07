// Convierte el SVG del cuaderno en PNG con Chromium (playwright). Uso: node 2026-12-06_render.js entrada.svg salida.png
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const [svgPath, pngPath] = process.argv.slice(2);
  const svg = fs.readFileSync(svgPath, 'utf8');
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1400, height: 980 }, deviceScaleFactor: 1.5 });
  await page.setContent(`<html><body style="margin:0">${svg}</body></html>`);
  await page.screenshot({ path: pngPath, fullPage: true });
  await browser.close();
  console.log('PNG:', pngPath);
})();
