// Saca una captura de un HTML o un SVG con Chromium (playwright). Uso: node render.js entrada.(html|svg) salida.png [ancho]
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [entrada, salida, ancho] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: parseInt(ancho || '1548'), height: 1000 }, deviceScaleFactor: 2 });
  await page.goto('file://' + path.resolve(entrada));
  await page.waitForTimeout(500);
  await page.screenshot({ path: salida, fullPage: true });
  await browser.close();
  console.log('escrito', salida);
})();
