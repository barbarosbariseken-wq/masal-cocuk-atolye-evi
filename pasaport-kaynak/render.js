const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const jobs = [
    ['pasaport.html', 'pasaport-sirali.pdf'],       // A5, 8 sayfa, okuma sırası
    ['cikartma.html', 'cikartma.pdf'],               // A4 çıkartma sayfası
    ['pasaport-baski.html', 'pasaport-baski.pdf'],   // A4 yatay, çift taraflı dikiş baskısı
  ];
  for (const [src, out] of jobs) {
    const p = await b.newPage();
    p.on('pageerror', e => console.log('HATA', e.message));
    p.on('requestfailed', r => console.log('İSTEK BAŞARISIZ', r.url()));
    await p.goto('file://' + path.join(__dirname, src), { waitUntil: 'load' });
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(400);
    await p.pdf({ path: path.join(__dirname, out), preferCSSPageSize: true, printBackground: true });
    console.log('yazıldı', out);
    await p.close();
  }
  await b.close();
})();
