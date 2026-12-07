// Renderiza un HTML o un SVG a PNG con Chromium (playwright). Tiempo libre, 7/12/2026.
// Uso: node 2026-12-07_render.js entrada.html|entrada.svg salida.png [ancho] [alto]
// Un SVG suelto se envuelve en un HTML mínimo (Chromium tarda en sacar captura de página
// entera de un documento SVG).
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
(async () => {
  const [entrada, salida, ancho] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: parseInt(ancho || '1260', 10), height: parseInt(process.argv[5] || '900', 10) }, deviceScaleFactor: 2 });
  if (entrada.endsWith('.svg')) {
    const svg = fs.readFileSync(entrada, 'utf8');
    await page.setContent('<!doctype html><html><body style="margin:0;background:#05070f">' + svg + '</body></html>');
  } else {
    await page.goto('file://' + path.resolve(entrada));
  }
  await page.waitForTimeout(300);
  await page.screenshot({ path: salida, fullPage: true });
  await browser.close();
  console.log('Escrito ' + salida);
})();
