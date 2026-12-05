# Masal Atölye Pasaportu: kaynak dosyalar

`assets/pasaport/` altındaki üç PDF bu klasördeki betikle üretildi:

| Çıktı | Açıklama |
| --- | --- |
| `pasaport-sirali.pdf` | A5, 8 sayfa, okuma sırası (sitede `masal-atolye-pasaportu.pdf`) |
| `pasaport-baski.pdf` | A4 yatay, 4 yüz; kısa kenardan çevirmeli çift taraflı baskı, ortadan katla ve zımbala (sitede `masal-atolye-pasaportu-ev-yazicisi.pdf`) |
| `cikartma.pdf` | A4 çıkartma sayfası: 8 haftalık (38 mm), 9 özel gün + 3 sürpriz (28 mm), Masal Ustası rozeti (50 mm), 3 ödül yıldızı (sitede `masal-cikartma-sayfasi.pdf`) |

## Yeniden üretmek

```bash
cd pasaport-kaynak
python3 gen.py                 # pasaport.html, cikartma.html, pasaport-baski.html
NODE_PATH=<playwright'in kurulu olduğu node_modules> node render.js
```

- Atölye listesi, renkler ve etiketler `gen.py` içindeki `WEEK` ve `SPEC` listelerinde.
- İkonlar `icons.svg.html` (sitedeki Atölyeler bölümüyle aynı çizimler).
- Yazı tipleri `fonts/static/`: Fredoka ve Nunito Sans, SIL Open Font License 1.1 (Google Fonts değişken yazı tiplerinden `fontTools.varLib.instancer` ile üretilmiş statik ağırlıklar).
- Üretilen `*.html` ve `*.pdf` dosyalarını depoya eklemeye gerek yok; sitede kullanılanlar `assets/pasaport/` içinde.
