#!/usr/bin/env python3
# Masal Atölye Pasaportu: 8 sayfa A5 + A4 çıkartma sayfası (HTML -> PDF, Playwright ile)
import html, math, os, re

BASE = os.path.dirname(os.path.abspath(__file__))

ICONS = open(os.path.join(BASE, 'icons.svg.html'), encoding='utf-8').read()
e = html.escape

INK, NAVY, GREEN, CORAL, YEL, CREAM = '#1B2B3A', '#1F3A5F', '#2F6F62', '#C94A2E', '#FFD27A', '#FFFBF4'

# ---------- atölyeler ----------
WEEK = [
    dict(t='3D Figür Boyama', s='3D Figür', day='Pazartesi', bg='#CFE6DE', icon='fig'),
    dict(t='Sulu Boya', s='Sulu Boya', day='Salı', bg='#CCDCF1', icon='sulu'),
    dict(t='Sağlıklı Atıştırmalık', s='Atıştırmalık', day='Çarşamba', bg='#FFD27A', icon='atis'),
    dict(t='Kozalak Boyama', s='Kozalak', day='Perşembe', bg='#FBE3DB', icon='koza'),
    dict(t='Uçurtma Yapımı', s='Uçurtma', day='Perşembe', bg='#F3CDD6', icon='ucu'),
    dict(t='Masal Saati', s='Masal Saati', day='Cuma', bg='#A9BEDC', icon='masal'),
    dict(t='Açık Hava Spor', s='Açık Hava', day='Cumartesi', bg='#BFE0D2', icon='spor'),
    dict(t='Film Gecesi', s='Film Gecesi', day='Belirli günler', bg='#F4B7A6', icon='film'),
]
SPEC = [
    dict(t='Kurabiye Atölyesi', s='Kurabiye', bg='#F5D3B0', icon='kur'),
    dict(t='Yüz Boyama', s='Yüz Boyama', bg='#F4B7A6', icon='yuz'),
    dict(t='Mutlu Yıllar Kartı', s='Yeni Yıl Kartı', bg='#A9BEDC', icon='kart'),
    dict(t='Pamuktan Yılbaşı Ağacı', s='Yılbaşı Ağacı', bg='#CFE6DE', icon='agac'),
    dict(t='Hediye Paketleme', s='Hediye', bg='#FFD27A', icon='hed'),
    dict(t='Kitap Ayracı', s='Kitap Ayracı', bg='#BFE0D2', icon='ayr'),
    dict(t='Çelenk Yapımı', s='Çelenk', bg='#FBE3DB', icon='cel'),
    dict(t='Ren Geyiği Çantası', s='Ren Geyiği', bg='#F3CDD6', icon='ren'),
    dict(t='Sahne ve Oyun', s='Sahne', bg='#CCDCF1', icon='sahne'),
]


def star_pts(cx, cy, R, r, n=5, rot=-90):
    pts = []
    for i in range(n * 2):
        ang = math.radians(rot + i * 180 / n)
        rad = R if i % 2 == 0 else r
        pts.append(f'{cx + rad * math.cos(ang):.2f},{cy + rad * math.sin(ang):.2f}')
    return ' '.join(pts)


EXTRA_SYMBOLS = f'''<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs>
<pattern id="dots" width="5" height="5" patternUnits="userSpaceOnUse"><circle cx="2.5" cy="2.5" r=".75" fill="#fff" fill-opacity=".55"/></pattern>
<pattern id="dotsd" width="5" height="5" patternUnits="userSpaceOnUse"><circle cx="2.5" cy="2.5" r=".6" fill="#fff" fill-opacity=".16"/></pattern>
<symbol id="i-star" viewBox="0 0 100 100"><polygon points="{star_pts(50, 53, 44, 19)}" fill="#FFD27A" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/></symbol>
<symbol id="i-medal" viewBox="0 0 120 120"><g stroke="{INK}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round">
<path d="M36 70 L22 112 L42 103 L52 116 L64 74Z" fill="{CORAL}"/><path d="M84 70 L98 112 L78 103 L68 116 L56 74Z" fill="#E8735F"/>
<circle cx="60" cy="46" r="36" fill="{YEL}"/><circle cx="60" cy="46" r="27" fill="none" stroke="#fff" stroke-width="4"/>
<polygon points="{star_pts(60, 47, 19, 8)}" fill="#fff"/></g></symbol>
</defs></svg>'''


def sticker(s, mm, label=None, cut=False, rot=0):
    """Yuvarlak çıkartma (38 mm / 28 mm): pastel zemin, noktalı doku, ikon, beyaz hap üzerinde ad."""
    lab = e(label or s['s'])
    ring = f'<circle cx="50" cy="50" r="50.8" fill="none" stroke="#8FA39D" stroke-width=".6"/>' if cut else ''
    return (f'<svg class="stk" style="transform:rotate({rot}deg);--bg:{s["bg"]}" width="{mm}mm" height="{mm}mm" viewBox="-2 -2 104 104">'
            f'<circle cx="50" cy="50" r="50" fill="{s["bg"]}"/><circle cx="50" cy="50" r="50" fill="url(#dots)"/>'
            f'<circle cx="50" cy="50" r="45" fill="none" stroke="#fff" stroke-opacity=".85" stroke-width="1.7"/>'
            f'<use href="#i-{s["icon"]}" x="22" y="7" width="56" height="56"/>'
            f'<rect x="15" y="65" width="70" height="18" rx="9" fill="#fff"/>'
            f'<text x="50" y="77.6" text-anchor="middle" font-family="FredokaP" font-weight="600" font-size="9.3" fill="{INK}">{lab}</text>'
            f'{ring}</svg>')


def ring_slot(mm, icon=None, label=None, wm=.22):
    """Çıkartma yapıştırılacak kesikli daire (içinde silik ikon)."""
    ic = f'<use href="#i-{icon}" x="20" y="14" width="60" height="60" opacity="{wm}"/>' if icon else ''
    tx = f'<text x="50" y="84" text-anchor="middle" font-family="NunitoP" font-weight="800" font-size="6.2" fill="{INK}" fill-opacity=".38" letter-spacing=".4">{e(label)}</text>' if label else ''
    return (f'<svg class="ring" width="{mm}mm" height="{mm}mm" viewBox="-2 -2 104 104">'
            f'<circle cx="50" cy="50" r="49" fill="#fff" stroke="{INK}" stroke-opacity=".42" stroke-width="1.5" stroke-dasharray="4.2 3.2"/>'
            f'{ic}{tx}</svg>')


CSS = '''
@font-face{font-family:'FredokaP';src:url('fonts/static/Fredoka-Medium.ttf');font-weight:500}
@font-face{font-family:'FredokaP';src:url('fonts/static/Fredoka-SemiBold.ttf');font-weight:600}
@font-face{font-family:'FredokaP';src:url('fonts/static/Fredoka-Bold.ttf');font-weight:700}
@font-face{font-family:'NunitoP';src:url('fonts/static/NunitoSans-Regular.ttf');font-weight:400}
@font-face{font-family:'NunitoP';src:url('fonts/static/NunitoSans-SemiBold.ttf');font-weight:600}
@font-face{font-family:'NunitoP';src:url('fonts/static/NunitoSans-Bold.ttf');font-weight:700}
@font-face{font-family:'NunitoP';src:url('fonts/static/NunitoSans-ExtraBold.ttf');font-weight:800}
*{box-sizing:border-box}
html,body{margin:0;padding:0;background:#fff}
body{font-family:'NunitoP',sans-serif;color:#1B2B3A;font-size:9pt;line-height:1.35;-webkit-print-color-adjust:exact;print-color-adjust:exact}
h1,h2,h3,.f{font-family:'FredokaP',sans-serif;margin:0;font-weight:600}
p{margin:0}
.pg{position:relative;width:148mm;height:210mm;overflow:hidden;background:#FFFBF4;break-after:page;page-break-after:always}
.pg:last-child{break-after:auto;page-break-after:auto}
.pn{position:absolute;left:6mm;top:6mm;right:6mm;bottom:6mm;border-radius:7mm;overflow:hidden;background:#fff;border:.4mm solid #1B2B3A24}
.pn.dark{border:0}
.bgp{position:absolute;left:0;top:0;width:100%;height:100%}
svg{display:block}
.eb{font-size:7pt;font-weight:800;letter-spacing:.22em;text-transform:uppercase}
/* bant */
.band{position:relative;height:36mm;padding:8.5mm 9mm 0;overflow:hidden}
.band .eb{opacity:.78}
.band h2{font-size:21pt;line-height:1.04;margin-top:1.6mm;font-weight:600}
.band .deco{position:absolute;right:5mm;top:4.5mm;width:29mm;height:29mm;transform:rotate(7deg)}
.band .tag{position:absolute;right:8mm;bottom:3.5mm;font-weight:800;font-size:7.5pt;letter-spacing:.12em;background:#fff;color:#1B2B3A;border-radius:99px;padding:.8mm 3mm}
.bd{padding:6mm 8mm 0}
.hh{font-size:13pt;margin:0 0 2.6mm}
/* kapak */
.cover{background:#1F3A5F;color:#fff}
.cover .top{position:absolute;left:0;right:0;top:11mm;text-align:center;font-size:7.4pt;font-weight:800;letter-spacing:.3em;text-transform:uppercase;color:#CCDCF1}
.logo-badge{position:absolute;left:50%;top:21mm;width:64mm;height:61mm;margin-left:-32mm;transform:rotate(-2deg);isolation:isolate}
.logo-badge::before{content:'';position:absolute;inset:0;background:#FFD27A;border-radius:9mm;transform:translate(2.4mm,2.4mm);z-index:-1}
.logo-badge .in{position:absolute;inset:0;background:#fff;border-radius:9mm;display:flex;align-items:center;justify-content:center;overflow:hidden}
.logo-badge img{width:57mm;display:block}
.ttl{position:absolute;left:0;right:0;top:91mm;text-align:center;font-family:'FredokaP';font-weight:700;line-height:.96;font-size:37pt;letter-spacing:.01em}
.ttl span{display:block}.ttl .y{color:#FFD27A}
.sub{position:absolute;left:0;right:0;top:127mm;text-align:center;font-size:11.5pt;font-weight:700;color:#E6EEF8;line-height:1.35}
.sub b{color:#FFD27A;font-family:'FredokaP';font-weight:600;font-size:13pt}
.rowc{position:absolute;left:8mm;right:8mm;top:152mm;display:flex;justify-content:space-between}
.rowc .c{width:21mm;height:21mm;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center}
.rowc .c svg{width:16mm;height:16mm}
.cover .addr{position:absolute;left:0;right:0;bottom:9mm;text-align:center;font-size:7.4pt;letter-spacing:.2em;text-transform:uppercase;font-weight:800;color:#CCDCF1}
.cover .conf{position:absolute;left:0;top:0;width:100%;height:100%}
/* hoş geldin */
.wl{height:161mm;display:flex;flex-direction:column;justify-content:space-between;padding-bottom:7mm}
.who{display:flex;gap:5mm;align-items:center}
.fields{flex:1;display:flex;flex-direction:column;gap:3.4mm}
.selfie{flex:0 0 auto;width:34mm;height:34mm;border-radius:50%;border:.5mm dashed #1B2B3A99;background:#FFFEFB;display:flex;align-items:center;justify-content:center;text-align:center}
.selfie span{font-family:'FredokaP';font-weight:600;font-size:10.5pt;color:#1B2B3A55;line-height:1.1}
.fld{display:flex;align-items:flex-end;gap:2mm}
.frow{display:flex;gap:5mm}.frow .fld{flex:1;min-width:0}
.fld b{font-size:8.6pt;font-weight:800;white-space:nowrap;color:#4A5D6B}
.fld i{flex:1;border-bottom:.35mm solid #1B2B3A66;height:6.5mm}
.steps{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:2.6mm}
.steps li{display:flex;align-items:center;gap:3.2mm;background:#F3F7F6;border-radius:4.2mm;padding:2.8mm 3.6mm}
.steps .n{flex:0 0 auto;width:7mm;height:7mm;border-radius:50%;background:#1F3A5F;color:#fff;font-family:'FredokaP';font-weight:600;font-size:10pt;display:flex;align-items:center;justify-content:center}
.steps .ic{flex:0 0 auto;width:15mm;height:15mm;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center}
.steps .ic svg{width:12mm;height:12mm}
.steps b{display:block;font-family:'FredokaP';font-weight:600;font-size:11.5pt;line-height:1.1}
.steps span{display:block;font-size:9pt;color:#3D4F5C;margin-top:.6mm;line-height:1.3}
.goal{display:flex;align-items:center;gap:3.8mm;background:#FFF1D0;border:.5mm dashed #E0A93C;border-radius:4.8mm;padding:3.2mm 4mm}
.goal svg{flex:0 0 auto;width:19mm;height:19mm}
.goal b{font-family:'FredokaP';font-weight:600;font-size:12pt;line-height:1.15;color:#5B3D00;display:block}
.goal span{font-size:9pt;color:#5B3D00;display:block;margin-top:.8mm}
.fine{margin:0;font-size:7.8pt;color:#4A5D6B;line-height:1.35}
/* atölye sayfaları */
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:3.6mm;padding:5mm 7mm 0}
.slot{border:.4mm solid #1B2B3A24;border-radius:5mm;padding:2.6mm 2.4mm 3mm;display:flex;flex-direction:column;align-items:center;text-align:center;background:#fff;height:68.5mm}
.slot .ring{flex:0 0 auto}
.slot .t{font-family:'FredokaP';font-weight:600;font-size:10pt;line-height:1.08;margin-top:1.8mm}
.slot .d{display:inline-block;margin-top:1.1mm;font-size:6.6pt;font-weight:800;letter-spacing:.08em;text-transform:uppercase;padding:.55mm 2.4mm;border-radius:99px;background:var(--bg);color:#1B2B3A}
.slot .dt{margin-top:auto;width:100%;display:flex;align-items:flex-end;gap:1.5mm;font-size:7.3pt;font-weight:800;color:#4A5D6B}
.slot .dt i{flex:1;border-bottom:.3mm solid #1B2B3A55;height:3.6mm}
.foot{position:absolute;left:8mm;right:8mm;bottom:5.5mm;display:flex;justify-content:space-between;align-items:center;font-size:7.6pt;font-weight:800;color:#4A5D6B}
.dots{display:flex;gap:1.6mm}.dots i{width:4.2mm;height:4.2mm;border-radius:50%;border:.35mm solid #1B2B3A66}
/* şenlik */
.grid4{display:grid;grid-template-columns:repeat(4,1fr);gap:3.2mm 1.2mm;padding:5.5mm 3.4mm 0}
.sp{display:flex;flex-direction:column;align-items:center;text-align:center;padding:1.6mm 0 0}
.sp .t{font-family:'FredokaP';font-weight:600;font-size:8pt;line-height:1.08;margin-top:1.2mm;min-height:7mm;max-width:28mm;display:flex;align-items:flex-start;justify-content:center}
.note{margin:5mm 7mm 0;background:#FFF1D0;border-radius:4mm;padding:2.4mm 3.6mm;font-size:8.2pt;color:#5B3D00;line-height:1.35}
/* anılar */
.lines{display:flex;flex-direction:column;gap:1.6mm}
.lab{font-family:'FredokaP';font-weight:600;font-size:10.2pt;margin-bottom:.6mm}
.ln{border-bottom:.35mm solid #1B2B3A55;height:6.3mm}
.draw{position:relative;height:72mm;border:.5mm dashed #1B2B3A66;border-radius:5mm;background:#FFFEFB;display:flex;align-items:center;justify-content:center}
.draw span{font-family:'FredokaP';font-weight:600;font-size:12pt;color:#1B2B3A33;letter-spacing:.02em}
.mood{display:flex;justify-content:space-between;margin-top:1mm}
.mood div{display:flex;flex-direction:column;align-items:center;gap:.8mm;font-size:6.6pt;font-weight:800;color:#4A5D6B}
.mood svg{width:12.5mm;height:12.5mm}
/* belge */
.cert{background:#FFFBF4}
.cert .fr1{position:absolute;inset:3.2mm;border:.8mm solid #1F3A5F;border-radius:5mm}
.cert .fr2{position:absolute;inset:5.4mm;border:.45mm dashed #E0A93C;border-radius:3.6mm}
.cert .ct{position:absolute;left:0;right:0;top:12mm;text-align:center}
.cert .eb{color:#2F6F62}
.cert h2{font-size:30pt;line-height:1;color:#1F3A5F;margin-top:2.6mm;font-weight:700}
.cert .bl{font-family:'FredokaP';font-weight:600;font-size:12pt;letter-spacing:.3em;color:#C94A2E;margin-top:1.6mm}
.cert .medal{position:absolute;left:50%;top:50mm;margin-left:-27mm}
.cert .tx{position:absolute;left:12mm;right:12mm;top:113mm;text-align:center}
.cert .tx .nm{border-bottom:.4mm solid #1B2B3A66;height:9mm;margin:1.4mm 6mm 3mm}
.cert .tx p{font-size:9pt;color:#2D3F4C;line-height:1.4}
.cert .tx b.f{font-size:11pt;color:#1F3A5F}
.cert .sg{position:absolute;left:14mm;right:14mm;bottom:15mm;display:flex;justify-content:space-between;gap:10mm}
.cert .sg div{flex:1;text-align:center;font-size:7.6pt;font-weight:800;color:#4A5D6B;border-top:.35mm solid #1B2B3A66;padding-top:1.2mm}
/* arka kapak */
.back{background:#2F6F62;color:#fff}
.back h2{position:absolute;left:11mm;right:11mm;top:22mm;font-size:27pt;line-height:1.06;font-weight:600}
.back h2 span{color:#FFD27A}
.back .bt{position:absolute;left:11mm;right:11mm;top:52mm;font-size:10.2pt;line-height:1.45;color:#E3F2EC}
.back .ct{position:absolute;left:11mm;right:11mm;top:80mm;display:flex;flex-direction:column;gap:3mm}
.back .ct div{display:flex;align-items:center;gap:3.6mm;background:#ffffff22;border-radius:4.4mm;padding:2mm 3.6mm;font-weight:800;font-size:10.5pt}
.back .ct i{flex:0 0 auto;width:9.4mm;height:9.4mm;border-radius:50%;background:#ffffff26;display:flex;align-items:center;justify-content:center}
.back .ct small{display:block;font-size:7.2pt;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:#BFE0D2}
.back .lg{position:absolute;left:50%;bottom:11mm;width:40mm;margin-left:-20mm;height:38mm;background:#fff;border-radius:7mm;display:flex;align-items:center;justify-content:center;transform:rotate(2deg);overflow:hidden}
.back .lg img{width:36mm;display:block}
.back .tip{position:absolute;left:0;right:0;top:134mm;text-align:center;font-family:'FredokaP';font-weight:500;font-size:11pt;color:#FFD27A}
'''


COVER_SPOTS = [(14, 12), (122, 10), (12, 34), (126, 42), (16, 70), (122, 76), (11, 100), (126, 108), (12, 134), (126, 132), (34, 178), (68, 179), (102, 178)]
BACK_SPOTS = [(10, 9), (124, 12), (120, 30), (14, 150), (124, 150), (28, 166), (110, 168), (14, 186), (124, 186)]


def conf(spots, w=136, h=198, seed=1):
    """Kapak/arka kapak için, yazı alanlarından uzak serpiştirilmiş konfeti."""
    import random
    rnd = random.Random(seed)
    cols = ['#FFD27A', '#E8735F', '#CFE6DE', '#CCDCF1', '#F3CDD6', '#FFFFFF']
    out = []
    for i, (x, y) in enumerate(spots):
        c = cols[(i + seed) % len(cols)]
        k = (i + seed) % 3
        r = rnd.randint(-40, 40)
        if k == 0:
            out.append(f'<circle cx="{x}" cy="{y}" r="{rnd.choice([1.4, 1.9, 2.4])}" fill="{c}"/>')
        elif k == 1:
            out.append(f'<rect x="{x - 1.6}" y="{y - 3}" width="3.2" height="6" rx="1.2" fill="{c}" transform="rotate({r} {x} {y})"/>')
        else:
            out.append(f'<polygon points="{star_pts(x, y, 3.6, 1.6)}" fill="{c}" transform="rotate({r} {x} {y})"/>')
    return f'<svg class="conf" viewBox="0 0 {w} {h}" preserveAspectRatio="none">{"".join(out)}</svg>'


def deco_badge(icon, bg='#fff'):
    return (f'<svg class="deco" viewBox="0 0 100 100"><circle cx="50" cy="50" r="48" fill="{bg}"/>'
            f'<use href="#i-{icon}" x="14" y="14" width="72" height="72"/></svg>')


def face(kind):
    """Basit duygu yüzleri (5 tür)."""
    eyes = {'mutlu2': '<path d="M30 42q5 -7 10 0M60 42q5 -7 10 0" fill="none"/>', 'mutlu': '<circle cx="35" cy="42" r="3.4" fill="#1B2B3A"/><circle cx="65" cy="42" r="3.4" fill="#1B2B3A"/>',
            'sakin': '<path d="M29 43h12M59 43h12" fill="none"/>', 'uzgun': '<circle cx="35" cy="44" r="3.4" fill="#1B2B3A"/><circle cx="65" cy="44" r="3.4" fill="#1B2B3A"/>',
            'yorgun': '<path d="M29 44q6 5 12 0M59 44q6 5 12 0" fill="none"/>'}[kind]
    mouth = {'mutlu2': '<path d="M30 58q20 22 40 0z" fill="#fff"/>', 'mutlu': '<path d="M33 60q17 15 34 0" fill="none"/>', 'sakin': '<path d="M36 64h28" fill="none"/>',
             'uzgun': '<path d="M35 68q15 -12 30 0" fill="none"/>', 'yorgun': '<ellipse cx="50" cy="66" rx="5" ry="6" fill="#fff"/>'}[kind]
    bg = {'mutlu2': '#FFD27A', 'mutlu': '#FFE29A', 'sakin': '#CFE6DE', 'uzgun': '#CCDCF1', 'yorgun': '#F3CDD6'}[kind]
    return (f'<svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="46" fill="{bg}" stroke="{INK}" stroke-width="3"/>'
            f'<g stroke="{INK}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round">{eyes}{mouth}</g></svg>')


def page_cover():
    five = ['sulu', 'kur', 'ucu', 'atis', 'film']
    circles = ''.join(f'<div class="c" style="transform:rotate({r}deg)"><svg viewBox="0 0 120 120"><use href="#i-{i}"/></svg></div>'
                      for i, r in zip(five, [-7, 5, -3, 6, -6]))
    return f'''<section class="pg"><div class="pn dark cover">
<svg class="bgp" viewBox="0 0 136 198" preserveAspectRatio="none"><rect width="136" height="198" fill="url(#dotsd)"/></svg>{conf(COVER_SPOTS, seed=1)}
<div class="top">Masal Çocuk Atölye Evi</div>
<div class="logo-badge"><div class="in"><img src="logo.jpg" alt=""></div></div>
<div class="ttl"><span class="y">ATÖLYE</span><span>PASAPORTU</span></div>
<p class="sub">Her dönem yeni bir pasaport!<br>Her atölyeden bir çıkartma; hepsi dolunca<br><b>Masal Ustası</b> ve bir hediye</p>
<div class="rowc">{circles}</div>
<div class="addr">Bornova · Evka 3 · İzmir</div>
</div></section>'''


def page_welcome():
    return f'''<section class="pg"><div class="pn">
<div class="band" style="background:#FFD27A"><div class="eb">Pasaport sahibi</div><h2>Merhaba,<br>Masal Kaşifi!</h2>{deco_badge('star')}</div>
<div class="bd wl">
<div class="who">
<div class="fields">
<div class="fld"><b>Adım</b><i></i></div>
<div class="frow"><div class="fld"><b>Yaşım</b><i></i></div><div class="fld"><b>Dönem</b><i></i></div></div>
<div class="fld"><b>Pasaportu aldığım gün</b><i></i></div>
</div>
<div class="selfie"><span>Kendini çiz!</span></div>
</div>
<div>
<h3 class="hh">Nasıl çalışır?</h3>
<ol class="steps">
<li><span class="n">1</span><span class="ic"><svg viewBox="0 0 120 120"><use href="#i-sulu"/></svg></span><div><b>Atölyeye katıl</b><span>Boya, hamur, kozalak… Keşfetmeye hazır ol!</span></div></li>
<li><span class="n">2</span><span class="ic"><svg viewBox="0 0 100 100"><use href="#i-star"/></svg></span><div><b>Çıkartmanı al</b><span>Atölye bitince öğretmenin sana o günün çıkartmasını verir.</span></div></li>
<li><span class="n">3</span><span class="ic"><svg viewBox="0 0 120 120"><use href="#i-ayr"/></svg></span><div><b>Pasaportuna yapıştır</b><span>Doğru sayfadaki boş daireye yapıştır, tarihi yaz.</span></div></li>
</ol>
</div>
<div class="goal"><svg viewBox="0 0 120 120"><use href="#i-medal"/></svg><div><b>Dönemin tüm çıkartmalarını topla,<br>Masal Ustası ol!</b><span>Belgeni, altın rozetini ve hediyeni sana veririz.</span></div></div>
<p class="fine">Çıkartmalar bir karne değil, bir anı koleksiyonudur: katıldığın her atölye için verilir. Acele yok, kendi hızında topla. Şenlik günlerinde sürpriz çıkartmalar da var!</p>
</div></div></section>'''


def slot_card(w):
    return (f'<div class="slot" style="--bg:{w["bg"]}">{ring_slot(41, w["icon"])}'
            f'<div class="t">{e(w["t"])}</div><span class="d">{e(w["day"])}</span>'
            f'<div class="dt">Tarih<i></i>/<i></i>/<i></i></div></div>')


def page_week(part):
    items = WEEK[:4] if part == 1 else WEEK[4:]
    band_bg, icon = ('#CFE6DE', 'koza') if part == 1 else ('#CCDCF1', 'masal')
    ttl = 'Her gün başka bir keşif' if part == 1 else 'Masal, film ve oyun'
    dots = ''.join('<i></i>' for _ in range(4))
    return f'''<section class="pg"><div class="pn">
<div class="band" style="background:{band_bg}"><div class="eb">Haftalık atölyeler</div><h2>{ttl}</h2>{deco_badge(icon)}<span class="tag">{part} / 2</span></div>
<div class="grid2">{''.join(slot_card(w) for w in items)}</div>
<div class="foot"><span>Bu sayfada {4 if part == 1 else 4} çıkartma var</span><span class="dots">{dots}</span></div>
</div></section>'''


def page_special():
    cells = ''
    for sp in SPEC:
        cells += f'<div class="sp">{ring_slot(30, sp["icon"], wm=.26)}<div class="t">{e(sp["t"])}</div></div>'
    for _ in range(3):
        cells += f'<div class="sp">{ring_slot(30, "star", wm=.34)}<div class="t">Sürpriz<br>çıkartma</div></div>'
    return f'''<section class="pg"><div class="pn">
<div class="band" style="background:#F3CDD6"><div class="eb">Şenlik köşesi</div><h2>Yeni Yıl 2027<br>Şenliği</h2>{deco_badge('agac')}<span class="tag">5 Aralık 2026</span></div>
<div class="grid4">{cells}</div>
<p class="note"><b>Şenlikte bizimle miydin?</b> O gün yaptığın her atölyenin çıkartmasını buraya yapıştır. Yeni özel günlerde sürpriz çıkartmalar verilecek!</p>
</div></section>'''


def page_memories():
    faces = ''.join(f'<div>{face(k)}{lab}</div>' for k, lab in [('mutlu2', 'Çok mutlu'), ('mutlu', 'Mutlu'), ('sakin', 'Sakin'), ('uzgun', 'Biraz üzgün'), ('yorgun', 'Yorgun')])
    return f'''<section class="pg"><div class="pn">
<div class="band" style="background:#CCDCF1"><div class="eb">Anı sayfası</div><h2>Benim Masal<br>Anılarım</h2>{deco_badge('sulu')}</div>
<div class="bd" style="display:flex;flex-direction:column;gap:4.4mm;padding-top:5.5mm">
<div class="lines"><div class="lab">En çok sevdiğim atölye</div><div class="ln"></div></div>
<div><div class="lab">Orada yaptığım şeyi çiz</div><div class="draw"><span>Buraya çiz!</span></div></div>
<div class="lines"><div class="lab">Bugün yeni bir şey öğrendim</div><div class="ln"></div><div class="ln"></div></div>
<div><div class="lab">Bugün kendimi şöyle hissettim</div><div class="mood">{faces}</div></div>
</div></div></section>'''


def page_cert():
    return f'''<section class="pg"><div class="pn cert">
<div class="fr1"></div><div class="fr2"></div>
<div class="ct"><div class="eb">Masal Çocuk Atölye Evi</div><h2>MASAL<br>USTASI</h2><div class="bl">BELGESİ</div></div>
<div class="medal">{ring_slot(54, 'medal', 'ROZET BURAYA', wm=.3)}</div>
<div class="tx"><p>Masal Kaşifi</p><div class="nm"></div><p>Bu dönemin tüm atölye çıkartmalarını tamamlayarak<br><b class="f">Masal Ustası</b> oldu. Tebrikler!</p>
<p style="margin-top:3mm;font-size:8pt;color:#4A5D6B">Dönem: ______________ &nbsp;&nbsp;&nbsp; Tarih: ____ / ____ / ________</p></div>
<div class="sg"><div>Masal Çocuk Atölye Evi</div><div>Kaşe / imza</div></div>
</div></section>'''


IC_PIN = '<svg viewBox="0 0 24 24" width="6.4mm" height="6.4mm"><path d="M12 2C8 2 5 5 5 9c0 5 7 13 7 13s7-8 7-13c0-4-3-7-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z" fill="#fff"/></svg>'
IC_CHAT = '<svg viewBox="0 0 24 24" width="6.4mm" height="6.4mm"><path d="M4 3h16a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H10l-5 4v-4H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2z" fill="#fff"/><g fill="#2F6F62"><circle cx="8" cy="10" r="1.4"/><circle cx="12" cy="10" r="1.4"/><circle cx="16" cy="10" r="1.4"/></g></svg>'
IC_CAM = '<svg viewBox="0 0 24 24" width="6.4mm" height="6.4mm"><rect x="3" y="3" width="18" height="18" rx="5.4" fill="none" stroke="#fff" stroke-width="2.2"/><circle cx="12" cy="12" r="4.2" fill="none" stroke="#fff" stroke-width="2.2"/><circle cx="17.3" cy="6.7" r="1.3" fill="#fff"/></svg>'


def page_back():
    return f'''<section class="pg"><div class="pn dark back">
<svg class="bgp" viewBox="0 0 136 198" preserveAspectRatio="none"><rect width="136" height="198" fill="url(#dotsd)"/></svg>{conf(BACK_SPOTS, seed=3)}
<h2>Her çocuğun<br>kendi <span>masalı</span> var.</h2>
<p class="bt">Atölyelerimizde gözler ekrana değil, ellere bakar: boya, pamuk, kozalak, kurabiye hamuru… Her gün başka bir malzeme, başka bir keşif.</p>
<div class="ct">
<div><i>{IC_PIN}</i><span><small>Adres</small>Bornova · Evka 3 · İzmir</span></div>
<div><i>{IC_CHAT}</i><span><small>WhatsApp</small>0553 341 29 12</span></div>
<div><i>{IC_CAM}</i><span><small>Instagram</small>@masalcocukatolye</span></div>
</div>
<div class="tip">Pasaportunu her atölyeye getir!</div>
<div class="lg"><img src="logo.jpg" alt=""></div>
</div></section>'''


def passport_html():
    pages = [page_cover(), page_welcome(), page_week(1), page_week(2), page_special(), page_memories(), page_cert(), page_back()]
    return f'''<!doctype html><html lang="tr"><head><meta charset="utf-8"><title>Masal Atölye Pasaportu</title>
<style>@page{{size:148mm 210mm;margin:0}}{CSS}</style></head><body>{ICONS}{EXTRA_SYMBOLS}{''.join(pages)}</body></html>'''


# ---------- çıkartma sayfası (A4) ----------
def medal_sticker(mm):
    return (f'<svg class="stk" width="{mm}mm" height="{mm}mm" viewBox="-2 -2 104 104">'
            f'<circle cx="50" cy="50" r="50" fill="#FFD27A"/><circle cx="50" cy="50" r="50" fill="url(#dots)"/>'
            f'<circle cx="50" cy="50" r="44.5" fill="none" stroke="#fff" stroke-width="2.4"/><circle cx="50" cy="50" r="39" fill="none" stroke="#C94A2E" stroke-width="1.2" stroke-dasharray="2.2 2.2"/>'
            f'<polygon points="{star_pts(50, 41, 24, 10)}" fill="#fff" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"/>'
            f'<rect x="12" y="66" width="76" height="19" rx="9.5" fill="#C94A2E"/>'
            f'<text x="50" y="79.4" text-anchor="middle" font-family="FredokaP" font-weight="600" font-size="10.6" fill="#fff">MASAL USTASI</text>'
            f'<circle cx="50" cy="50" r="50.8" fill="none" stroke="#8FA39D" stroke-width=".6"/></svg>')


def star_sticker(mm, label):
    return (f'<svg class="stk" width="{mm}mm" height="{mm}mm" viewBox="-2 -2 104 104">'
            f'<circle cx="50" cy="50" r="50" fill="#FFE29A"/><circle cx="50" cy="50" r="50" fill="url(#dots)"/>'
            f'<circle cx="50" cy="50" r="45" fill="none" stroke="#fff" stroke-width="1.7"/>'
            f'<use href="#i-star" x="20" y="6" width="60" height="60"/>'
            f'<rect x="15" y="65" width="70" height="18" rx="9" fill="#fff"/>'
            f'<text x="50" y="77.6" text-anchor="middle" font-family="FredokaP" font-weight="600" font-size="9.3" fill="{INK}">{e(label)}</text>'
            f'<circle cx="50" cy="50" r="50.8" fill="none" stroke="#8FA39D" stroke-width=".6"/></svg>')


def sheet_html():
    items = []  # (html, x_mm, y_mm)  sol-üst köşe
    # A: haftalık 8 adet, 38 mm  (4 x 2)
    px, py, d = 47.5, 49, 38
    x0, y0 = (210 - (3 * px + d)) / 2, 27
    for i, w in enumerate(WEEK):
        items.append((sticker(w, d, cut=True), x0 + (i % 4) * px, y0 + (i // 4) * py))
    # B: özel gün 9 + 3 sürpriz, 28 mm (6 x 2)
    d2, px2, py2 = 28, 31.6, 35
    x1, y1 = (210 - (5 * px2 + d2)) / 2, 133
    for i, s in enumerate(SPEC):
        items.append((sticker(s, d2, cut=True), x1 + (i % 6) * px2, y1 + (i // 6) * py2))
    for j in range(3):
        i = 9 + j
        items.append((star_sticker(d2, 'Sürpriz'), x1 + (i % 6) * px2, y1 + (i // 6) * py2))
    # C: Masal Ustası (50 mm) + 3 yıldız (38 mm)
    items.append((medal_sticker(50), x0 - 2, 214))
    for k in range(3):
        items.append((star_sticker(d, 'Harika!'), x0 + 58 + k * px - 2 + 0, 220))
    body = ''.join(f'<div class="at" style="left:{x:.2f}mm;top:{y:.2f}mm">{h}</div>' for h, x, y in items)
    labels = (f'<div class="lbl" style="left:{x0:.2f}mm;top:20mm">Haftalık atölyeler · 38 mm</div>'
              f'<div class="lbl" style="left:{x1:.2f}mm;top:126mm">Özel gün atölyeleri · 28 mm</div>'
              f'<div class="lbl" style="left:{x0:.2f}mm;top:207mm">Masal Ustası rozeti · 50 mm</div>'
              f'<div class="lbl" style="left:{x0 + 56:.2f}mm;top:207mm">Ödül yıldızları · 38 mm</div>')
    return f'''<!doctype html><html lang="tr"><head><meta charset="utf-8"><title>Masal Çıkartma Sayfası</title>
<style>@page{{size:210mm 297mm;margin:0}}{CSS}
.sheet{{position:relative;width:210mm;height:297mm;background:#fff;overflow:hidden}}
.at{{position:absolute}} .stk{{display:block}}
.lbl{{position:absolute;font-size:6.8pt;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:#4A5D6B}}
.hd{{position:absolute;left:0;right:0;top:8mm;text-align:center}}
.hd b{{font-family:'FredokaP';font-weight:600;font-size:13pt;color:#1F3A5F}}
.hd span{{display:block;font-size:7.2pt;color:#4A5D6B;margin-top:.6mm}}
.ft{{position:absolute;left:12mm;right:12mm;bottom:9mm;font-size:7.2pt;color:#4A5D6B;line-height:1.4;text-align:center;border-top:.3mm solid #1B2B3A22;padding-top:2mm}}
</style></head><body>{ICONS}{EXTRA_SYMBOLS}
<div class="sheet">
<div class="hd"><b>Masal Atölye Pasaportu · Çıkartma Sayfası</b><span>Masal Çocuk Atölye Evi</span></div>
{labels}{body}
<div class="ft">Yapışkanlı etiket kâğıdına (A4) %100 ölçekte yazdırın. Gri çizgilerin üzerinden makasla ya da daire zımbasıyla kesin. Her çocuk için her atölyeden bir çıkartma yeterlidir; sayfayı gerektiği kadar çoğaltın.</div>
</div></body></html>'''


def imposed_html():
    pages = [page_cover(), page_welcome(), page_week(1), page_week(2), page_special(), page_memories(), page_cert(), page_back()]
    sides = [(8, 1), (2, 7), (6, 3), (4, 5)]   # kısa kenardan çevirmeli çift taraflı: ön [8|1] arka [2|7]; ön [6|3] arka [4|5]
    sheets = ''.join(f'<div class="sheetx">{pages[l - 1]}{pages[r - 1]}</div>' for l, r in sides)
    return f'''<!doctype html><html lang="tr"><head><meta charset="utf-8"><title>Masal Atölye Pasaportu - ev yazıcısı</title>
<style>@page{{size:297mm 210mm;margin:0}}{CSS}
.sheetx{{width:297mm;height:210mm;display:flex;justify-content:center;background:#FFFBF4;break-after:page;page-break-after:always;overflow:hidden}}
.sheetx:last-child{{break-after:auto;page-break-after:auto}}
.sheetx .pg{{flex:0 0 148mm;break-after:auto;page-break-after:auto}}
</style></head><body>{ICONS}{EXTRA_SYMBOLS}{sheets}</body></html>'''


if __name__ == '__main__':
    open(os.path.join(BASE, 'pasaport-baski.html'), 'w', encoding='utf-8').write(imposed_html())
    open(os.path.join(BASE, 'pasaport.html'), 'w', encoding='utf-8').write(passport_html())
    open(os.path.join(BASE, 'cikartma.html'), 'w', encoding='utf-8').write(sheet_html())
    print('ok')
