const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const jobs = {
    'pasaport.html': 'pasaport-sirali.pdf',                 // A5, 8 sayfa, okuma sırası
    'cikartma.html': 'cikartma.pdf',                        // A4 çıkartma sayfası
    'pasaport-baski.html': 'pasaport-baski.pdf',            // A4 yatay, çift taraflı dikiş baskısı
    'ilkgun-hikaye.html': 'ilkgun-hikaye.pdf',              // İlk Gün hikâyesi, A5, 8 sayfa
    'ilkgun-hikaye-baski.html': 'ilkgun-hikaye-baski.pdf',  // İlk Gün hikâyesi, A4 yatay baskı düzeni
    'ilkgun-program.html': 'ilkgun-program.pdf',            // Program şeridi (A4 yatay) + kartlar (A4 dikey)
  };
  const only = process.argv.slice(2);
  const b = await chromium.launch();
  for (const [src, out] of Object.entries(jobs)) {
    if (only.length && !only.some(k => src.startsWith(k))) continue;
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
