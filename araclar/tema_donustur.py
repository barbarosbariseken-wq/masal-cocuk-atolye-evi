#!/usr/bin/env python3
"""Masal sitesi: koyu tema dönüştürücüsü.

Sayfalardaki sabit renk kodlarını (#1B2B3A gibi) tema değişkenlerine çevirir; aydınlık görünüm
birebir aynı kalır, koyu tema için karşılık gelen koyu renkler assets/css/tema.css'e yazılır.

Kullanım (site klasöründen):   python3 araclar/tema_donustur.py
Birden çok kez çalıştırmak güvenlidir; yalnızca henüz dönüştürülmemiş renkleri çevirir.
Yeni bir bölüm eklediğinizde koyu temada bozuk görünürse bu betiği çalıştırmanız yeterlidir.
Dönüştürülmeyenler: "Masal gecesi" bandı ve etkinlik takvimi (zaten tema değişkenleriyle yazıldı),
atölye kartları (renkli kâğıt kart olarak kalır), kahraman/çizim SVG'leri, betikler.
"""
import re, sys, pathlib

KOK = pathlib.Path(__file__).resolve().parent.parent
SAYFALAR = ['index.html', 'randevu.html']

# ── aydınlık renk → koyu karşılık ─────────────────────────────────────────────
BG = {  # zeminler
    'FFFFFF': '16242F', 'F3F7F6': '0E1923',
    'E5F2EE': '1A302D', 'E9F2EF': '1A302D', 'E3F2EC': '1A302D', 'CFE6DE': '1F3C37',
    'FFDFA3': '4A3B1B', 'FFF3DA': '3A2F19', 'FFF3E3': '2B2A22', 'FFF7E8': '2B2A22', 'FFFBF4': '2B2A22',
    'E6EEF8': '1B2D42', 'CCDCF1': '22374F', 'F3CDD6': '4A2A34', 'FBE1D8': '3D2A27', 'FBE3DB': '3D2A27',
    'EDEBEB': '25313A', 'C5D3CF': '35495A',
    # randevu sayfası
    'E4E8E7': '1F2F3A', 'F1F3F2': '1B2A35', 'FFF1C9': '3A2F19', 'C9D3D0': '2A3F4E', 'DDF0E9': '1F3C37',
}
FG = {  # yazı ve çizgi renkleri
    '1B2B3A': 'EAF1F4', '0F223B': 'EAF1F4', '3D4F5C': 'C9D6DE', '2D3F4C': 'C9D6DE',
    '4A5D6B': 'A9BBC7', '5C6B75': 'A9BBC7', '6B7B86': '8497A4',
    '2F6F62': '7FD1BC', '24584D': '8EDCC8', '24544A': '8EDCC8', '1F3A5F': 'A9C6EE',
    '7A4F00': 'F2C46E', '8A5A00': 'F2C46E', '5A4300': 'F2C46E', '6B4800': 'F2C46E', '5B3D00': 'F2C46E',
    'C94A2E': 'FF9F88', 'B4492E': 'FF9F88', 'B4532F': 'FF9F88', '8E3721': 'FF9F88', 'A53A22': 'FF9F88',
    '7A2A3D': 'F4A9BA', '8C2F45': 'F4A9BA', '6E2437': 'F4A9BA',
    # randevu sayfası
    '9A3B24': 'FF9F88', '7A5A00': 'F2C46E', 'A12A2A': 'FF9A9A', '8A979F': '6A7C89',
}
BD = {  # kenarlıklar
    'B8C9C4': '35495A', 'DCE6E3': '2A3F4E', 'F3F7F6': '0E1923', '2F6F62': '5CB8A3',
    '1F3A5F': '5E86BD', '3A5F8F': '5E86BD', '1B2B3A': 'C9D6DE', '7A4F00': 'C99A3E',
}
TABLOLAR = {'bg': BG, 'fg': FG, 'bd': BD}

# kart içlerini ve ışık kutusunu olduğu gibi bırak
ATLA_SECICI = re.compile(r'\.at-front|\.at-back|\.at-in\b|\.at-day|\.at-flip|\.at-watch|\.at-turn|is-today|\.at-cat|\.at-chips|\.at-ill|\.at-mini|\.at-conf|\.at-st\b|\.at-t(?![a-z-])|\.at-s(?![a-z-])|\.th-|\.lb\b')
HEX = re.compile(r'#([0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3})(?![0-9a-fA-F])')

def sinif(prop):
    p = prop.strip().lower()
    if p in ('background', 'background-color'): return 'bg'
    if p in ('color', 'fill', 'stroke', '-webkit-text-fill-color'): return 'fg'
    if p.startswith('border') or (p.startswith('outline') and p != 'outline-offset'): return 'bd'
    return None

def duz(h):
    h = h.upper()
    return ''.join(c * 2 for c in h) if len(h) == 3 else h

def bol(s, ayrac=';'):
    """Parantez ve tırnak içindeki ayraçları saymadan böler."""
    out, cur, d, q = [], '', 0, None
    for ch in s:
        if q:
            cur += ch
            if ch == q: q = None
            continue
        if ch in '"\'': q = ch; cur += ch; continue
        if ch == '(': d += 1
        elif ch == ')': d = max(0, d - 1)
        if ch == ayrac and d == 0: out.append(cur); cur = ''
        else: cur += ch
    out.append(cur)
    return out

def degisken(sn, h6, kullanilan):
    kullanilan.add((sn, h6))
    return f'var(--{sn}-{h6.lower()})'

def bildirim_donustur(govde, kullanilan):
    """Bir bildirim blokunu (style özniteliği ya da kural gövdesi) çevirir."""
    parcalar = bol(govde)
    # arka plan türü: tabloda olmayan opak renk → "sabit yüzey": yazı ve kenarlık renkleri korunur
    sabit = False
    for pr in parcalar:
        if ':' not in pr: continue
        k, v = pr.split(':', 1)
        if sinif(k) != 'bg': continue
        for m in HEX.finditer(v):
            h = duz(m.group(1))
            if len(h) == 6 and h not in BG: sabit = True
    yeni = []
    for pr in parcalar:
        if ':' not in pr: yeni.append(pr); continue
        k, v = pr.split(':', 1)
        sn = sinif(k)
        if not sn or (sabit and sn != 'bg'): yeni.append(pr); continue
        tablo = TABLOLAR[sn]
        def yer(m):
            h = duz(m.group(1))
            if len(h) == 6 and h in tablo: return degisken(sn, h, kullanilan)
            return m.group(0)
        yeni.append(k + ':' + HEX.sub(yer, v))
    return ';'.join(yeni)

def css_donustur(css, kullanilan):
    """<style> içeriğini çevirir: @media gibi sarmalayıcıların içine girer, @keyframes ve atlanacak seçicileri bırakır."""
    out, i, n = [], 0, len(css)
    def blok(i):
        # i: '{' sonrası; eşleşen '}' konumunu döndürür
        d = 1; j = i
        while j < n and d:
            if css[j] == '{': d += 1
            elif css[j] == '}': d -= 1
            j += 1
        return j  # '}' sonrası
    def isle(metin):
        res, p, m = [], 0, len(metin)
        while p < m:
            a = metin.find('{', p)
            if a < 0: res.append(metin[p:]); break
            onsoz = metin[p:a]
            # eşleşen kapanış
            d = 1; q = a + 1
            while q < m and d:
                if metin[q] == '{': d += 1
                elif metin[q] == '}': d -= 1
                q += 1
            ic = metin[a + 1:q - 1]
            on = onsoz.strip()
            if on.startswith('@keyframes') or on.startswith('@font-face') or on.startswith('@-webkit-keyframes'):
                res.append(onsoz + '{' + ic + '}')
            elif on.startswith('@'):
                res.append(onsoz + '{' + isle(ic) + '}')
            elif ATLA_SECICI.search(on):
                res.append(onsoz + '{' + ic + '}')
            else:
                res.append(onsoz + '{' + bildirim_donustur(ic, kullanilan) + '}')
            p = q
        return ''.join(res)
    return isle(css)

def svg_ozellik(etiket, kullanilan):
    """stroke="#2F6F62" gibi sunum özniteliklerini, değişkenli style içine taşır (yalnızca yazı/çizgi renkleri)."""
    ekle = []
    def yer(m):
        h = duz(m.group(2)[1:])
        if h in FG:
            ekle.append(f'{m.group(1)}:{degisken("fg", h, kullanilan)}')
            return ''
        return m.group(0)
    yeni = re.sub(r'\s(stroke|fill)="(#[0-9a-fA-F]{3,8})"', yer, etiket)
    if not ekle: return etiket
    if re.search(r'\sstyle="', yeni):
        return re.sub(r'\sstyle="([^"]*)"', lambda m: ' style="' + ';'.join(ekle) + (';' + m.group(1) if m.group(1).strip() else '') + '"', yeni, count=1)
    return re.sub(r'(\s*/?>)$', lambda m: ' style="' + ';'.join(ekle) + '"' + m.group(1), yeni, count=1)

def bolge(s, bas, son, dahil=True):
    a = s.find(bas)
    if a < 0: return None
    b = s.find(son, a)
    if b < 0: return None
    return (a, b + len(son)) if dahil else (a, b)

def bolgeler(metin):
    """Dokunulmayacak bölgeler: (tam atla, svg atla, kart içi, betikler, stiller)."""
    tam = []
    for bas, son in [("<!-- SADECE MASAL'DA", "<!-- /SADECE MASAL'DA -->"), ('<!-- ETKİNLİKLER', '<!-- /ETKİNLİKLER -->')]:
        r = bolge(metin, bas, son)
        if r: tam.append(r)
    svg = list(tam)
    for bas, son in [('<section id="top"', '</section>'), ('<section id="atolyeler"', '</section>')]:
        r = bolge(metin, bas, son)
        if r: svg.append(r)
    k = metin.find('<!-- KONUŞAN KULE')
    if k >= 0: svg.append((k, len(metin)))
    kart = [(m.start(), m.end()) for m in re.finditer(r'<article class="at[ "].*?</article>', metin, re.S)]
    scr = [(m.start(), m.end()) for m in re.finditer(r'<script\b.*?</script>', metin, re.S)]
    stl = [(m.start(), m.end()) for m in re.finditer(r'<style\b.*?</style>', metin, re.S)]
    return tam, svg, kart, scr, stl

def icinde(poz, liste):
    return any(a <= poz < b for a, b in liste)

def donustur(metin, kullanilan):
    # 1) <style> blokları
    tam = bolgeler(metin)[0]
    def stil_blok(m):
        if icinde(m.start(), tam): return m.group(0)
        return m.group(1) + css_donustur(m.group(2), kullanilan) + m.group(3)
    metin = re.sub(r'(<style[^>]*>)(.*?)(</style>)', stil_blok, metin, flags=re.S)
    # 2) satır içi style öznitelikleri (kart içleri, betikler ve stil blokları hariç)
    tam, svg, kart, scr, stl = bolgeler(metin)
    def oz(m):
        if any(icinde(m.start(), L) for L in (tam, kart, scr, stl)): return m.group(0)
        return m.group(1) + bildirim_donustur(m.group(2), kullanilan) + m.group(3)
    metin = re.sub(r'(\sstyle=")([^"]*)(")', oz, metin)
    # 3) SVG çizgi/dolgu öznitelikleri
    tam, svg, kart, scr, stl = bolgeler(metin)
    def svg_et(m):
        if icinde(m.start(), svg) or icinde(m.start(), scr): return m.group(0)
        et = m.group(0)
        if re.match(r'<svg\b[^>]*\bwidth="0"', et): return et
        return svg_ozellik(et, kullanilan)
    return re.sub(r'<(?:svg|path|circle|rect|line|polyline|polygon|ellipse|g)\b[^>]*>', svg_et, metin)

def css_uret(kullanilan):
    acik, koyu, sabit = [], [], []
    for sn, h in sorted(kullanilan):
        ad = f'--{sn}-{h.lower()}'
        acik.append(f'{ad}:#{h}')
        koyu.append(f'{ad}:#{TABLOLAR[sn][h]}')
    return ('/* OTOMATİK:BAŞLA — araclar/tema_donustur.py üretir; elle değiştirmeyin */\n'
            ':root{' + ';'.join(acik) + '}\n'
            ':root[data-tema="koyu"]{' + ';'.join(koyu) + '}\n'
            '/* sabit açık yüzey: bu sınıfı verdiğiniz kutu ve içindekiler koyu temada da aydınlık renklerle kalır */\n'
            ':root[data-tema="koyu"] .tema-sabit{' + ';'.join(acik) + '}\n'
            '/* OTOMATİK:BİTİŞ */')

def main():
    deneme = '--deneme' in sys.argv
    kullanilan = set()
    for ad in SAYFALAR:
        yol = KOK / ad
        if not yol.exists(): continue
        eski = yol.read_text(encoding='utf-8')
        yeni = donustur(eski, kullanilan)
        if yeni != eski and not deneme:
            yol.write_text(yeni, encoding='utf-8')
        print(f'{ad}: {"güncellenecek" if yeni != eski and deneme else "güncellendi" if yeni != eski else "değişiklik yok"}')
    # tema.css içine yaz — önceki çalıştırmalardan kalan değişkenleri de koru
    css_yol = KOK / 'assets/css/tema.css'
    css = css_yol.read_text(encoding='utf-8')
    for m in re.finditer(r'--(bg|fg|bd)-([0-9a-f]{6}):#', css):
        kullanilan.add((m.group(1), m.group(2).upper()))
    blok = css_uret(kullanilan)
    if '/* OTOMATİK:BAŞLA' in css:
        css = re.sub(r'/\* OTOMATİK:BAŞLA.*?/\* OTOMATİK:BİTİŞ \*/', lambda m: blok, css, flags=re.S)
    else:
        css = css.rstrip('\n') + '\n' + blok + '\n'
    if not deneme:
        css_yol.write_text(css, encoding='utf-8')
    print(f'{len(kullanilan)} renk değişkeni tema.css içinde' + (' (deneme: yazılmadı)' if deneme else ''))

if __name__ == '__main__':
    main()
