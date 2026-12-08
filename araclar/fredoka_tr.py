#!/usr/bin/env python3
"""Fredoka'ya eksik Türkçe harfleri (ş Ş ğ Ğ İ) hazır glif olarak ekler.

Sorun: Google Fonts'un Fredoka'sında (v2.001) ş, Ş, ğ, Ğ ve İ için hazır glif yok.
Tarayıcı bu harfleri "s + ayrı çengel" biçiminde kendisi birleştiriyor; yazı tipinde
s/S için çengel bağlantı noktası tanımlı olmadığından çengel sola kayıyor ve fazla
aşağı iniyor ("Görüşme şekli" başlığındaki hata). Fredoka'nın kendi ç/Ç harfi ise
doğru çiziliyor çünkü hazır glifi var.

Çözüm: ş ve Ş'yi ç/Ç'nin çengel yerleşimi örnek alınarak, ğ Ğ İ'yi ö/Ö/Ï'nin üst
işaret yerleşimi örnek alınarak hazır glif olarak üretmek. Bu betik iki iş yapar:

  1. baski-kaynak/fonts/static/Fredoka-{Medium,SemiBold,Bold}.ttf dosyalarına
     glifleri ekler (PDF üretimi bu dosyaları kullanır). Betik tekrar çalıştırılabilir.
  2. Sadece bu 5 harfi içeren çok küçük WOFF alt kümeleri üretip
     assets/css/fredoka-tr.css içine gömer. Bu dosya, sayfalardaki Google Fonts
     bağlantısından SONRA yüklenir; aynı aile adı + dar unicode-range sayesinde
     yalnızca bu 5 harfin üzerine biner, geri kalan her şey Google'ın Fredoka'sından gelir.

Kullanım:  python3 araclar/fredoka_tr.py            (depodaki dosyaları günceller)
           python3 araclar/fredoka_tr.py --statik DIR --css DOSYA   (başka yere yazar)
Gereksinim: fontTools.
"""
import argparse, base64, io, os, sys
from fontTools.ttLib import TTFont
from fontTools.ttLib.tables._g_l_y_f import Glyph, GlyphComponent
from fontTools import subset

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AGIRLIKLAR = [(500, 'Medium'), (600, 'SemiBold'), (700, 'Bold')]
# (Unicode, glif adı) — adlar Adobe Glyph List ile aynı
HARFLER = [(0x15F, 'scedilla'), (0x15E, 'Scedilla'), (0x11F, 'gbreve'), (0x11E, 'Gbreve'), (0x130, 'Idotaccent')]
ARALIK = 'U+011E-011F,U+0130,U+015E-015F'


def olcu(font, ad):
    """Glifin sınırları, genişliği ve alt ucunun (en alçak noktaların) x konumu."""
    glyf = font['glyf']
    koor = glyf[ad].getCoordinates(glyf)[0]
    xs = [p[0] for p in koor]; ys = [p[1] for p in koor]
    alt = [p[0] for p in koor if p[1] <= min(ys) + 4]
    return dict(adv=font['hmtx'][ad][0], x0=min(xs), x1=max(xs), y0=min(ys), y1=max(ys),
                cx=(min(xs) + max(xs)) / 2, apex=sum(alt) / len(alt))


def bilesen(font, birlesik, ad):
    for c in font['glyf'][birlesik].components:
        if c.glyphName == ad:
            return c
    raise KeyError((birlesik, ad))


def tarif(font):
    """Her yeni glif için [(bileşen, dx, dy), ...] listesini tasarımcının kendi ç/Ç/ö/Ö/Ï
    yerleşiminden türeterek hesaplar."""
    M = lambda n: olcu(font, n)
    s, S, c, C, g, G, I, o, O = (M(n) for n in ('s', 'S', 'c', 'C', 'g', 'G', 'I', 'o', 'O'))
    ced = bilesen(font, 'ccedilla', 'uni0327'); Ced = bilesen(font, 'Ccedilla', 'uni0327')
    # ş: çengel, ç'deki gibi alt ucun aynı göreli konumuna; dikey olarak da aynı örtüşme
    dx_s = ced.x + (s['apex'] - c['apex']); dy_s = ced.y + (s['y0'] - c['y0'])
    dx_S = Ced.x + (S['apex'] - C['apex']); dy_S = Ced.y + (S['y0'] - C['y0'])
    # üst işaretler: tasarımcının o→ö ve O→Ö, I→Ï boşluğunu koru
    breve, nokta = M('uni0306'), M('uni0307.case')
    od = bilesen(font, 'odieresis', 'uni0308'); Od = bilesen(font, 'Odieresis', 'uni0308')
    Id = bilesen(font, 'Idieresis', 'uni0308')
    d_kucuk = M('uni0308')['y0'] + od.y - o['y1']            # küçük harf boşluğu
    d_buyuk = M('uni0308.case')['y0'] + Od.y - O['y1']       # büyük harf boşluğu
    d_I = M('uni0308.case')['y0'] + Id.y - I['y1']
    dx_g = g['cx'] - breve['cx']; dy_g = g['y1'] + d_kucuk - breve['y0']
    dx_G = G['cx'] - breve['cx']; dy_G = G['y1'] + d_buyuk - breve['y0']
    dx_I = I['cx'] - nokta['cx']; dy_I = I['y1'] + d_I - nokta['y0']
    r = lambda v: int(round(v))
    return {
        'scedilla': [('s', 0, 0), ('uni0327', r(dx_s), r(dy_s))],
        'Scedilla': [('S', 0, 0), ('uni0327', r(dx_S), r(dy_S))],
        'gbreve': [('g', 0, 0), ('uni0306', r(dx_g), r(dy_g))],
        'Gbreve': [('G', 0, 0), ('uni0306', r(dx_G), r(dy_G))],
        'Idotaccent': [('I', 0, 0), ('uni0307.case', r(dx_I), r(dy_I))],
    }


def yama(font):
    """Glifleri ekler; zaten varsa bileşenlerini yeniden hesaplayıp günceller (tekrar çalıştırılabilir)."""
    glyf, hmtx = font['glyf'], font['hmtx']
    uyg = tarif(font)
    sira = list(font.getGlyphOrder())
    for kod, ad in HARFLER:
        taban = uyg[ad][0][0]
        g = Glyph(); g.numberOfContours = -1; g.components = []
        for k, (bad, dx, dy) in enumerate(uyg[ad]):
            c = GlyphComponent(); c.glyphName = bad; c.x = dx; c.y = dy
            c.flags = 0x404 if k == 0 else 0x4        # ccedilla ile aynı bayraklar
            g.components.append(c)
        if ad not in glyf.glyphs:
            sira.append(ad)
        glyf.glyphs[ad] = g
        g.recalcBounds(glyf)
        hmtx.metrics[ad] = (hmtx[taban][0], g.xMin)
        for tablo in font['cmap'].tables:
            if tablo.isUnicode():
                tablo.cmap[kod] = ad
    font.setGlyphOrder(sira)
    glyf.glyphOrder = sira
    return uyg


def altkume_woff(font, agirlik):
    """Sadece yeni 5 harfi (ve bileşen glifleri) içeren, yerleşim özelliksiz küçük WOFF."""
    gecici = io.BytesIO(); font.save(gecici); gecici.seek(0)
    f = TTFont(gecici, recalcTimestamp=False)
    opt = subset.Options()
    opt.layout_features = []; opt.hinting = False; opt.notdef_outline = True
    opt.glyph_names = False; opt.name_IDs = [1, 2, 3, 4, 6]; opt.drop_tables += ['GDEF', 'GPOS', 'GSUB', 'STAT', 'gasp', 'prep']
    opt.flavor = 'woff'
    s = subset.Subsetter(opt); s.populate(unicodes=[k for k, _ in HARFLER]); s.subset(f)
    # iç adlar: Google'ın Fredoka'sından ayırt edilebilsin (hata ayıklarken "hangi yazı tipi çizdi?" sorusu için)
    yeni_ad = {1: 'Fredoka TR', 3: f'FredokaTR-{agirlik};fredoka_tr.py', 4: f'Fredoka TR {agirlik}', 6: f'FredokaTR-{agirlik}'}
    for kayit in f['name'].names:
        if kayit.nameID in yeni_ad:
            kayit.string = yeni_ad[kayit.nameID]
    f.flavor = 'woff'
    cikti = io.BytesIO(); f.save(cikti)
    return cikti.getvalue()


def ana(statik, css_yolu):
    parcalar = []
    for agirlik, ad in AGIRLIKLAR:
        yol = os.path.join(statik, f'Fredoka-{ad}.ttf')
        font = TTFont(yol, recalcTimestamp=False)   # saat damgası değişmesin: çıktı her çalıştırmada aynı olsun
        uyg = yama(font)
        font.save(yol)
        font = TTFont(yol, recalcTimestamp=False)
        veri = altkume_woff(font, agirlik)
        print(f'{ad:9s} ({agirlik}) ->', {a: [(b, x, y) for b, x, y in v[1:]] for a, v in uyg.items()}, f'| WOFF {len(veri)} bayt')
        b64 = base64.b64encode(veri).decode()
        parcalar.append(
            f"@font-face{{font-family:'Fredoka';font-style:normal;font-weight:{agirlik};font-display:swap;"
            f"src:url(data:font/woff;base64,{b64}) format('woff');unicode-range:{ARALIK}}}")
    baslik = (
        "/* Fredoka'da ş Ş ğ Ğ İ glifleri yok; tarayıcı bunları \"harf + ayrı işaret\" diye kendi birleştirip\n"
        "   çengeli kayık çiziyordu (örn. \"Görüşme şekli\"). Aşağıdaki küçük yazı tipleri yalnızca bu 5 harfi\n"
        "   içerir ve Google Fonts'tan gelen Fredoka'nın üstüne biner (aynı aile adı, dar unicode-range).\n"
        "   Sayfalarda Google Fonts bağlantısından SONRA yüklenmelidir.\n"
        "   Üretici: araclar/fredoka_tr.py — elle düzenlemeyin. */\n")
    with open(css_yolu, 'w', encoding='utf-8') as f:
        f.write(baslik + '\n'.join(parcalar) + '\n')
    print('yazıldı:', css_yolu, os.path.getsize(css_yolu), 'bayt')


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--statik', default=os.path.join(KOK, 'baski-kaynak', 'fonts', 'static'))
    ap.add_argument('--css', default=os.path.join(KOK, 'assets', 'css', 'fredoka-tr.css'))
    a = ap.parse_args()
    ana(a.statik, a.css)
