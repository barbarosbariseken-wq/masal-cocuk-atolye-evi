#!/usr/bin/env python3
# Masal'a İlk Gün seti
#   - "Masal'da İlk Günüm": resimli ilk gün hikâyesi (A5, 8 sayfa) + A4 yatay çift taraflı baskı düzeni
#   - "Masal'da Günüm": görsel program şeridi (A4 yatay) + kesilebilir kartlar (A4 dikey)
# Kullanım: python3 ilk_gun.py  ->  ilkgun-hikaye.html, ilkgun-hikaye-baski.html, ilkgun-program.html
import math
import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE)
import gen  # noqa: E402  (aynı klasördeki pasaport üreticisi: ortak CSS, ikonlar, yardımcılar)

e, star_pts, INK, CSS, ICONS, EXTRA_SYMBOLS = gen.e, gen.star_pts, gen.INK, gen.CSS, gen.ICONS, gen.EXTRA_SYMBOLS
WEEK = gen.WEEK

# ---------------------------------------------------------------- yeni ikonlar (sitedeki sprite ile aynı çizim dili)


def sym(id_, body):
    return (f'<symbol id="{id_}" viewBox="0 0 120 120"><g stroke="{INK}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round">'
            f'{body}</g></symbol>')


def _wheel():
    cx, cy, r = 60, 66, 42
    cols = ['#E86F4F', '#FFD27A', '#5BAE8C', '#4F8FD6', '#F3A6C0', '#F5922F']
    n = len(cols)
    out = ''
    for i, c in enumerate(cols):
        a0, a1 = math.radians(-90 + i * 360 / n), math.radians(-90 + (i + 1) * 360 / n)
        x0, y0, x1, y1 = cx + r * math.cos(a0), cy + r * math.sin(a0), cx + r * math.cos(a1), cy + r * math.sin(a1)
        out += f'<path d="M{cx} {cy}L{x0:.1f} {y0:.1f}A{r} {r} 0 0 1 {x1:.1f} {y1:.1f}Z" fill="{c}"/>'
    for i in range(n):
        a = math.radians(-90 + (i + .5) * 360 / n)
        out += f'<circle cx="{cx + 29 * math.cos(a):.1f}" cy="{cy + 29 * math.sin(a):.1f}" r="2.8" fill="#fff" stroke="none" opacity=".85"/>'
    out += f'<circle cx="{cx}" cy="{cy}" r="9" fill="#fff"/><polygon points="49,8 71,8 60,29" fill="{INK}"/>'
    return out


def _sparkle(cx, cy, R=8, fill='#FFD27A'):
    return f'<polygon points="{star_pts(cx, cy, R, R * .42)}" fill="{fill}" stroke-width="2.4"/>'


def _cloud():
    shapes = '<circle cx="36" cy="96" r="12"/><circle cx="56" cy="90" r="16"/><circle cx="78" cy="97" r="12"/><rect x="34" y="96" width="46" height="13" rx="6.5"/>'
    return (f'<g fill="{INK}" stroke="{INK}" stroke-width="6">{shapes}</g>'
            f'<g fill="#fff" stroke="none">{shapes}</g>')


IG_SYMBOLS = '<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs>' + ''.join([
    # Masal evi
    sym('i-ev', '<rect x="78" y="22" width="12" height="24" rx="2" fill="#C94A2E"/>'
        '<rect x="22" y="54" width="76" height="52" rx="4" fill="#FFF1D0"/>'
        '<path d="M12 60L60 16L108 60Z" fill="#E86F4F"/>'
        '<path d="M60 52c-12-8-14-14-9-18 4-3 8-1 9 3 1-4 5-6 9-3 5 4 3 10-9 18z" fill="#fff" stroke-width="2.4"/>'
        '<path d="M50 106V84a10 10 0 0 1 20 0v22z" fill="#4F8FD6"/><circle cx="65" cy="94" r="1.9" fill="#FFD27A" stroke="none"/>'
        '<rect x="28" y="68" width="16" height="16" rx="3" fill="#CCDCF1"/><path d="M36 68v16M28 76h16" stroke-width="2"/>'
        '<rect x="76" y="68" width="16" height="16" rx="3" fill="#CCDCF1"/><path d="M84 68v16M76 76h16" stroke-width="2"/>'),
    # gülen güneş
    sym('i-gunes', '<g fill="none" stroke-width="4"><path d="M60 8v14M60 98v14M8 60h14M98 60h14M23 23l10 10M87 87l10 10M97 23L87 33M33 87L23 97"/></g>'
        '<circle cx="60" cy="60" r="27" fill="#FFD27A"/>'
        '<path d="M43 51q4-7 11-8" stroke="#fff" stroke-width="4" opacity=".7" fill="none"/>'
        f'<circle cx="51" cy="60" r="2.8" fill="{INK}" stroke="none"/><circle cx="69" cy="60" r="2.8" fill="{INK}" stroke="none"/>'
        '<path d="M51 70q9 8 18 0" fill="none" stroke-width="2.8"/>'),
    # kahvaltı
    sym('i-kah', '<ellipse cx="50" cy="95" rx="42" ry="14" fill="#fff"/><ellipse cx="50" cy="94" rx="30" ry="9" fill="none" opacity=".28"/>'
        '<rect x="26" y="48" width="48" height="42" rx="15" fill="#DDA063"/><rect x="33" y="55" width="34" height="28" rx="10" fill="#F6D9A8" stroke="none"/>'
        '<circle cx="50" cy="69" r="8.5" fill="#E86F4F" stroke="none"/><circle cx="46" cy="65.5" r="2.2" fill="#fff" stroke="none" opacity=".75"/>'
        '<path d="M86 44h22l-3 50H89z" fill="#fff"/><path d="M87.5 63h19l-2.2 29H90z" fill="#CCDCF1" stroke="none"/>'
        '<path d="M99 26L94 62" stroke="#E86F4F" stroke-width="5" fill="none"/>' + _sparkle(20, 28, 9)),
    # öğle yemeği
    sym('i-yem', '<circle cx="60" cy="62" r="36" fill="#fff"/><circle cx="60" cy="62" r="26" fill="none" opacity=".28"/>'
        '<circle cx="50" cy="58" r="10" fill="#5BAE8C"/><circle cx="70" cy="56" r="9" fill="#F5922F"/><circle cx="59" cy="73" r="8" fill="#E86F4F"/>'
        '<g fill="#fff" stroke="none" opacity=".75"><circle cx="47" cy="55" r="2"/><circle cx="67" cy="53" r="2"/><circle cx="56" cy="70" r="2"/></g>'
        '<path d="M8 22v22a6 6 0 0 0 12 0V22M14 22v20M14 50v56" fill="none" stroke-width="3.4"/>'
        '<path d="M116 36c0 9-4 15-8 15s-8-6-8-15 4-14 8-14 8 5 8 14zM108 51v55" fill="#CCDCF1"/>'),
    # sakin mola: ay + bulut + yıldız
    sym('i-mola', '<path d="M84 12a42 42 0 1 0 28 68A33 33 0 0 1 84 12z" fill="#FFD27A"/>'
        '<path d="M62 30q6-9 17-12" stroke="#fff" stroke-width="4" opacity=".7" fill="none"/>'
        f'<polygon points="{star_pts(24, 36, 9, 3.6, n=4)}" fill="#fff" stroke-width="2.4"/>'
        f'<polygon points="{star_pts(96, 24, 7, 2.9, n=4)}" fill="#fff" stroke-width="2.4"/>' + _cloud()),
    # oyun: top + bloklar
    sym('i-oyun', '<clipPath id="cp-oyun"><circle cx="46" cy="62" r="34"/></clipPath>'
        '<g clip-path="url(#cp-oyun)" stroke="none"><rect x="8" y="24" width="22" height="76" fill="#E86F4F"/><rect x="30" y="24" width="22" height="76" fill="#FFD27A"/>'
        '<rect x="52" y="24" width="22" height="76" fill="#4F8FD6"/><rect x="74" y="24" width="14" height="76" fill="#fff"/></g>'
        '<circle cx="46" cy="62" r="34" fill="none"/><path d="M24 42c5-8 12-12 20-13" stroke="#fff" stroke-width="4" opacity=".65" fill="none"/>'
        '<rect x="82" y="80" width="30" height="30" rx="5" fill="#5BAE8C"/>'
        f'<polygon points="{star_pts(97, 95, 9, 4)}" fill="#fff" stroke="none"/>'
        '<rect x="87" y="48" width="26" height="26" rx="5" fill="#F3A6C0" transform="rotate(8 100 61)"/><circle cx="100" cy="61" r="5.5" fill="#fff" stroke="none"/>'),
    # balon nefesi
    sym('i-nef', '<ellipse cx="70" cy="46" rx="27" ry="33" fill="#E86F4F"/><path d="M54 30q6-10 16-11" stroke="#fff" stroke-width="4" opacity=".65" fill="none"/>'
        '<path d="M63 79h14l-7-10z" fill="#C94A2E"/><path d="M70 79c-8 6 8 12 0 18s8 10 0 17" fill="none"/>'
        '<path d="M8 44q9-7 18 0M5 60q12-8 21 0M8 76q9-7 18 0" fill="none" stroke-width="3.4"/>'),
    # sürpriz çarkı
    sym('i-cark', _wheel()),
    # bitti
    sym('i-bitti', '<circle cx="60" cy="62" r="44" fill="#5BAE8C"/>'
        f'<path d="M38 64L54 80L84 46" fill="none" stroke="{INK}" stroke-width="17"/><path d="M38 64L54 80L84 46" fill="none" stroke="#fff" stroke-width="10"/>'
        + _sparkle(98, 18, 10)),
    # sürpriz kutusu
    sym('i-surp', '<rect x="24" y="58" width="72" height="48" rx="6" fill="#4F8FD6"/><rect x="17" y="44" width="86" height="20" rx="6" fill="#2F6FB5"/>'
        '<ellipse cx="45" cy="31" rx="16" ry="9" transform="rotate(-20 45 31)" fill="#FFD27A"/><ellipse cx="75" cy="31" rx="16" ry="9" transform="rotate(20 75 31)" fill="#FFD27A"/>'
        '<circle cx="60" cy="37" r="6.5" fill="#FFD27A"/><circle cx="60" cy="84" r="15" fill="#fff"/>'
        f'<path d="M53 79c0-5 4-8 8-8s8 3 8 7c0 5-7 5-7 10" fill="none" stroke-width="4"/><circle cx="62" cy="95" r="2.4" fill="{INK}" stroke="none"/>'),
    # genel atölye: fırça + boya damlaları
    sym('i-atl', f'<path d="M24 98L66 46" stroke="{INK}" stroke-width="18" fill="none"/><path d="M24 98L66 46" stroke="#DDA063" stroke-width="12" fill="none"/>'
        f'<path d="M66 46L78 31" stroke="{INK}" stroke-width="20" fill="none"/><path d="M66 46L78 31" stroke="#C9D3DC" stroke-width="14" fill="none"/>'
        f'<path d="M78 31L92 14" stroke="{INK}" stroke-width="18" fill="none"/><path d="M78 31L92 14" stroke="#E86F4F" stroke-width="12" fill="none"/>'
        '<circle cx="90" cy="88" r="12" fill="#4F8FD6"/><circle cx="62" cy="102" r="9" fill="#FFD27A"/><circle cx="106" cy="62" r="8" fill="#5BAE8C"/>'),
    # kalp
    sym('i-kalp', '<path d="M60 100C26 76 16 56 26 40c8-12 26-10 34 4 8-14 26-16 34-4 10 16 0 36-34 60z" fill="#E86F4F"/>'
        '<path d="M34 46q4-8 12-8" stroke="#fff" stroke-width="4" opacity=".65" fill="none"/>'),
]) + '</defs></svg>'

# ---------------------------------------------------------------- CSS
IG_CSS = '''
/* ---- hikâye sayfaları ---- */
.st .disc{position:absolute;left:50%;top:10mm;width:96mm;height:96mm;margin-left:-48mm;border-radius:50%;overflow:hidden}
.st .disc svg{position:absolute;left:0;top:0;width:100%;height:100%}
.st .stt{position:absolute;left:9mm;right:9mm;top:112mm;text-align:center;font-family:'FredokaP';font-weight:600;font-size:22pt;line-height:1.1;color:#1F3A5F}
.st .stx{position:absolute;left:11mm;right:11mm;top:135mm;text-align:center;font-size:16.2pt;line-height:1.42;font-weight:600;color:#2D3F4C}
.st .stf{position:absolute;left:0;right:0;bottom:8.5mm;display:flex;justify-content:center;gap:2.6mm}
.st .stf i{width:3.2mm;height:3.2mm;border-radius:50%;background:#1B2B3A22}
.st .stf i.on{background:#E86F4F}
/* kapak */
.cv2{background:#FFD27A}
.cv2 .bgp{opacity:.55}
.cv2 .top{position:absolute;left:0;right:0;top:11mm;text-align:center;font-size:7.4pt;font-weight:800;letter-spacing:.3em;text-transform:uppercase;color:#1F3A5F}
.cv2 .discw{position:absolute;left:50%;top:21mm;width:80mm;height:80mm;margin-left:-40mm;isolation:isolate}
.cv2 .discw::before{content:'';position:absolute;inset:0;border-radius:50%;background:#E0A93C;transform:translate(2.4mm,2.4mm);z-index:-1}
.cv2 .discw .in{position:absolute;inset:0;border-radius:50%;background:#fff;overflow:hidden}
.cv2 .discw svg{position:absolute;left:0;top:0;width:100%;height:100%}
.cv2 .ttl2{position:absolute;left:0;right:0;top:108mm;text-align:center;font-family:'FredokaP';font-weight:700;font-size:35pt;line-height:1;color:#1F3A5F}
.cv2 .ttl2 span{display:block}
.cv2 .pill{position:absolute;left:50%;top:139mm;transform:translateX(-50%);background:#1F3A5F;color:#fff;border-radius:99px;padding:2.2mm 7mm;font-family:'FredokaP';font-weight:600;font-size:13pt;white-space:nowrap}
.cv2 .lg2{position:absolute;left:50%;bottom:9mm;width:32mm;height:29mm;margin-left:-16mm;background:#fff;border-radius:6mm;display:flex;align-items:center;justify-content:center;overflow:hidden;transform:rotate(-2deg)}
.cv2 .lg2 img{width:28mm;display:block}
.cv2 .conf{position:absolute;left:0;top:0;width:100%;height:100%}
/* arka kapak: büyükler için */
.bk{background:#2F6F62;color:#fff}
.bk .bgp{opacity:1}
.bk h2{position:absolute;left:11mm;right:11mm;top:18mm;font-size:25pt;line-height:1.05;font-weight:600}
.bk h2 span{color:#FFD27A}
.bk .lead{position:absolute;left:11mm;right:11mm;top:40mm;font-size:10pt;line-height:1.4;color:#D5ECE3}
.bk ol{position:absolute;left:11mm;right:11mm;top:60mm;margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:3.4mm}
.bk li{display:flex;gap:3.4mm;align-items:flex-start;background:#ffffff22;border-radius:4.4mm;padding:3mm 3.6mm;font-size:10.2pt;line-height:1.38;font-weight:700}
.bk li b{flex:0 0 auto;width:7.4mm;height:7.4mm;border-radius:50%;background:#FFD27A;color:#1B2B3A;font-family:'FredokaP';font-weight:600;font-size:11pt;display:flex;align-items:center;justify-content:center;margin-top:.3mm}
.bk .ct{position:absolute;left:11mm;right:11mm;bottom:53mm;font-size:9.4pt;line-height:1.5;color:#E3F2EC;font-weight:700}
.bk .ct small{display:block;font-size:7pt;letter-spacing:.14em;text-transform:uppercase;color:#BFE0D2;margin-bottom:.6mm}
.bk .lg{position:absolute;left:50%;bottom:11mm;width:40mm;margin-left:-20mm;height:36mm;background:#fff;border-radius:7mm;display:flex;align-items:center;justify-content:center;transform:rotate(2deg);overflow:hidden}
.bk .lg img{width:35mm;display:block}
.bk .conf{position:absolute;left:0;top:0;width:100%;height:100%}
/* ---- program: ortak ---- */
.cd{display:block}
.pgL{position:relative;width:297mm;height:210mm;overflow:hidden;background:#FFFBF4;break-after:page;page-break-after:always;page:serit}
.pgP{position:relative;width:210mm;height:297mm;overflow:hidden;background:#FFFBF4;page:kartlar}
.pgL:last-child,.pgP:last-child{break-after:auto;page-break-after:auto}
.pnx{position:absolute;left:7mm;top:7mm;right:7mm;bottom:7mm;border-radius:7mm;background:#fff;border:.4mm solid #1B2B3A24;overflow:hidden}
.abs{position:absolute}
.eb2{font-size:7.4pt;font-weight:800;letter-spacing:.24em;text-transform:uppercase;color:#2F6F62}
.h1x{font-family:'FredokaP';font-weight:700;font-size:31pt;line-height:1;color:#1F3A5F;margin-top:1.6mm}
.fldx{display:flex;align-items:flex-end;gap:2mm;font-size:9pt;font-weight:800;color:#4A5D6B}
.fldx i{flex:1;border-bottom:.35mm solid #1B2B3A66;height:6mm}
.numx{display:flex;align-items:center;gap:2.2mm;font-family:'FredokaP';font-weight:600;color:#1F3A5F;font-size:12pt}
.numx b{width:8mm;height:8mm;border-radius:50%;background:#1F3A5F;color:#fff;display:flex;align-items:center;justify-content:center;font-size:11pt}
.donex{display:flex;align-items:center;gap:2mm;font-size:8.6pt;font-weight:800;color:#4A5D6B}
.donex i{width:7.5mm;height:7.5mm;border-radius:50%;border:.45mm solid #1B2B3A77;background:#fff}
.how{background:#F3F7F6;border-radius:5mm;padding:4.4mm 5mm}
.how h3{font-family:'FredokaP';font-weight:600;font-size:13pt;color:#1F3A5F;margin:0 0 2.6mm}
.how ol{margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:2.2mm}
.how li{display:flex;gap:3mm;align-items:flex-start;font-size:9.6pt;line-height:1.36;font-weight:600;color:#2D3F4C}
.how li b{flex:0 0 auto;width:6.2mm;height:6.2mm;border-radius:50%;background:#FFD27A;color:#1B2B3A;font-family:'FredokaP';font-weight:600;font-size:9.6pt;display:flex;align-items:center;justify-content:center}
.tipx{display:flex;flex-direction:column;gap:1.8mm;font-size:8.6pt;line-height:1.35;color:#4A5D6B;font-weight:600}
.tipx div{display:flex;gap:2.4mm}
.tipx b{color:#C94A2E}
'''

# ---------------------------------------------------------------- hikâye
STORY = [
    dict(t='Yakında Masal\'a gideceğim', bg='#CCDCF1',
         x='Masal, çocuklar için bir atölye evi. Orada boyalar, oyunlar ve yeni arkadaşlar var. Beni büyüklerim götürecek.',
         sc=[('gunes', 4, 6, 28), ('ev', 18, 22, 64), ('kalp', 72, 56, 16)], st=[(80, 18), (16, 70)]),
    dict(t='Önce günaydın, sonra kahvaltı', bg='#FBE3DB',
         x='Masal\'a gidince günaydınlaşırız. Sonra herkes aynı sofrada birlikte kahvaltı yapar.',
         sc=[('gunes', 64, 4, 30), ('kah', 10, 20, 76)], st=[(14, 14), (84, 74)]),
    dict(t='Sonra günün atölyesi', bg='#CFE6DE',
         x='Her gün başka bir atölye var: boya yapmak, kozalak süslemek, uçurtma uçurmak… Ellerimle bir şey yaparım. Bitirince de gurur duyarım.',
         sc=[('sulu', 6, 36, 46), ('koza', 50, 8, 38), ('ucu', 48, 50, 42)], st=[(18, 18), (86, 52)]),
    dict(t='Yemek, mola ve oyun', bg='#FFE9B0',
         x='Öğlen sıcak bir yemek yeriz, sonra sakin bir mola veririz. Öğleden sonra arkadaşlarımla oynarım. Sıramı beklemeyi ve paylaşmayı birlikte öğreniriz.',
         sc=[('yem', 4, 14, 42), ('mola', 52, 8, 42), ('oyun', 26, 50, 46)], st=[(88, 58), (12, 62)]),
    dict(t='Heyecanlanırsam ne yaparım?', bg='#F3CDD6',
         x='Yeni bir yerde heyecanlanmak ya da çekinmek çok normaldir. Balon gibi nefes alırım: burnumdan al, ağzımdan yavaşça ver. İstersem öğretmenime “Yardım eder misin?” derim.',
         sc=[('nef', 18, 8, 64), ('kalp', 66, 62, 18)], st=[(16, 24), (84, 24)]),
    dict(t='Eve dönme vakti', bg='#F4B7A6',
         x='Akşam, 17.00 ile 18.00 arasında büyüklerim beni almaya gelir. Gün sonunda sürpriz çarkını çevirebilirim. Eve gidince günümü onlara anlatırım.',
         sc=[('cark', 6, 22, 54), ('ev', 50, 40, 46), ('kalp', 24, 4, 14)], st=[(84, 14), (14, 78)]),
]


def scene(items, stars, bg):
    uses = ''.join(f'<use href="#i-{i}" x="{x}" y="{y}" width="{s}" height="{s}"/>' for i, x, y, s in items)
    st = ''.join(f'<polygon points="{star_pts(x, y, 4.6, 2)}" fill="#fff" fill-opacity=".9" transform="rotate({(x * 7) % 40 - 20} {x} {y})"/>' for x, y in stars)
    return (f'<svg viewBox="0 0 100 100" preserveAspectRatio="xMidYMid slice"><rect width="100" height="100" fill="{bg}"/>'
            f'<rect width="100" height="100" fill="url(#dots)" opacity=".7"/>{st}{uses}</svg>')


def story_page(i, d):
    dots = ''.join(f'<i class="{"on" if k == i else ""}"></i>' for k in range(len(STORY)))
    return (f'<section class="pg"><div class="pn st"><div class="disc">{scene(d["sc"], d["st"], d["bg"])}</div>'
            f'<h2 class="stt">{e(d["t"])}</h2><p class="stx">{e(d["x"])}</p><div class="stf">{dots}</div></div></section>')


def story_cover():
    sc = scene([('gunes', 2, 2, 30), ('ev', 14, 20, 72), ('kalp', 72, 66, 16)], [(84, 16), (14, 78), (88, 50)], '#CCDCF1')
    cf = gen.conf([(14, 12), (122, 10), (12, 40), (126, 46), (14, 84), (124, 86), (12, 130), (126, 134), (30, 180), (106, 182), (66, 178)], seed=2)
    return f'''<section class="pg"><div class="pn dark cv2">
<svg class="bgp" viewBox="0 0 136 198" preserveAspectRatio="none"><rect width="136" height="198" fill="url(#dots)"/></svg>{cf.replace('class="conf"', 'class="conf"')}
<div class="top">Masal Çocuk Atölye Evi</div>
<div class="discw"><div class="in">{sc}</div></div>
<div class="ttl2"><span>Masal'da</span><span>İlk Günüm</span></div>
<div class="pill">Birlikte okuyalım</div>
<div class="lg2"><img src="logo.jpg" alt=""></div>
</div></section>'''


def story_back():
    cf = gen.conf([(10, 9), (124, 12), (122, 30), (124, 150), (120, 168), (14, 186), (124, 186)], seed=3)
    tips = [
        'Hikâyeyi ilk günden birkaç gün önce, sakin bir anda birlikte okuyun. İsterseniz sonra yine okuyun.',
        'Çocuğunuzun sorularını dinleyin. Hikâyeyi onun diline ve ilgisine göre değiştirebilirsiniz.',
        'Program kartlarıyla birlikte kullanın: günü sabah kartlarla dizmek, ne olacağını bilmeyi kolaylaştırır.',
    ]
    lis = ''.join(f'<li><b>{n}</b><span>{e(t)}</span></li>' for n, t in enumerate(tips, 1))
    return f'''<section class="pg"><div class="pn dark bk">
<svg class="bgp" viewBox="0 0 136 198" preserveAspectRatio="none"><rect width="136" height="198" fill="url(#dotsd)"/></svg>{cf}
<h2>Büyükler<br>için <span>küçük notlar</span></h2>
<p class="lead">Yeni bir yere gitmeden önce ne olacağını bilmek çocukları rahatlatır.</p>
<ol>{lis}</ol>
<div class="ct"><small>Sorularınız için</small>WhatsApp: 0553 341 29 12<br>Instagram: @masalcocukatolye<br>Bornova · Evka 3 · İzmir</div>
<div class="lg"><img src="logo.jpg" alt=""></div>
</div></section>'''


def story_pages():
    return [story_cover()] + [story_page(i, d) for i, d in enumerate(STORY)] + [story_back()]


# ---------------------------------------------------------------- program kartları
CARD_ROUTINE = [  # (anahtar, ikon, etiket, zemin)
    ('gelis', 'ev', 'Geliş', '#FFE29A'),
    ('kah', 'kah', 'Kahvaltı', '#FBE3DB'),
    ('atl', 'atl', 'Atölye', '#CCDCF1'),
    ('yem', 'yem', 'Öğle Yemeği', '#CFE6DE'),
    ('mola', 'mola', 'Sakin Mola', '#A9BEDC'),
    ('oyun', 'oyun', 'Oyun', '#F4B7A6'),
    ('veda', 'cark', 'Veda', '#F3CDD6'),
]
CARD_SPECIAL = [('surp', 'surp', 'Sürpriz', '#FFD27A'), ('bitti', 'bitti', 'Bitti', '#BFE0D2'), ('nef', 'nef', 'Nefes Al', '#CCDCF1')]


def card(mm, bg, icon, label):
    return (f'<svg class="cd" width="{mm}mm" height="{mm}mm" viewBox="0 0 100 100" style="--bg:{bg}">'
            f'<rect x=".6" y=".6" width="98.8" height="98.8" rx="11" fill="{bg}"/><rect x=".6" y=".6" width="98.8" height="98.8" rx="11" fill="url(#dots)"/>'
            f'<rect x="5" y="5" width="90" height="90" rx="8" fill="none" stroke="#fff" stroke-opacity=".9" stroke-width="1.6"/>'
            f'<use href="#i-{icon}" x="17" y="6" width="66" height="66"/>'
            f'<rect x="10" y="72" width="80" height="19" rx="9.5" fill="#fff"/>'
            f'<text x="50" y="85.2" text-anchor="middle" font-family="FredokaP" font-weight="600" font-size="9.8" fill="{INK}">{e(label)}</text>'
            f'<rect x=".6" y=".6" width="98.8" height="98.8" rx="11" fill="none" stroke="#8FA39D" stroke-width=".7"/></svg>')


def blank_card(mm):
    return (f'<svg class="cd" width="{mm}mm" height="{mm}mm" viewBox="0 0 100 100">'
            f'<rect x=".6" y=".6" width="98.8" height="98.8" rx="11" fill="#fff" stroke="#8FA39D" stroke-width=".7"/>'
            f'<rect x="7" y="7" width="86" height="86" rx="8" fill="none" stroke="{INK}" stroke-opacity=".3" stroke-width="1.4" stroke-dasharray="3.4 3"/>'
            f'<text x="50" y="52" text-anchor="middle" font-family="FredokaP" font-weight="600" font-size="10" fill="{INK}" fill-opacity=".35">Kendi kartım</text>'
            f'<text x="50" y="64" text-anchor="middle" font-family="NunitoP" font-weight="700" font-size="7" fill="{INK}" fill-opacity=".35">Çiz ve boya!</text></svg>')


def slot(mm):
    return (f'<svg width="{mm}mm" height="{mm}mm" viewBox="0 0 100 100" style="display:block"><rect x="1.2" y="1.2" width="97.6" height="97.6" rx="11" fill="#FFFEFB" stroke="{INK}" '
            f'stroke-opacity=".5" stroke-width="1.5" stroke-dasharray="4.4 3.4"/></svg>')


def chevron(w=7, h=10):
    return (f'<svg width="{w}mm" height="{h}mm" viewBox="0 0 24 34" style="display:block"><path d="M5 4l14 13L5 30" fill="none" stroke="{INK}" stroke-opacity=".55" '
            f'stroke-width="4.4" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def now_marker(w=40):
    return (f'<svg width="{w}mm" height="{w * .62:.1f}mm" viewBox="0 0 100 62" style="display:block">'
            f'<path d="M6 2h88a6 6 0 0 1 6 6v26a6 6 0 0 1-6 6H64L50 58 36 40H6a6 6 0 0 1-6-6V8a6 6 0 0 1 6-6z" fill="#E86F4F" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>'
            f'<text x="50" y="27" text-anchor="middle" font-family="FredokaP" font-weight="700" font-size="17" fill="#fff" letter-spacing="1">ŞİMDİ</text></svg>')


def page_strip():
    CW, GAP, X0, Y0 = 38, 9, 5, 56
    words = ['Önce', 'Sonra', 'Sonra', 'Sonra', 'Sonra', 'En son']
    cols = ''
    for i in range(6):
        x = X0 + i * (CW + GAP)
        cols += f'<div class="abs numx" style="left:{x}mm;top:{Y0 - 11}mm"><b>{i + 1}</b>{words[i]}</div>'
        cols += f'<div class="abs" style="left:{x}mm;top:{Y0}mm">{slot(CW)}</div>'
        cols += f'<div class="abs donex" style="left:{x}mm;top:{Y0 + CW + 4}mm"><i></i>Bitti</div>'
        if i < 5:
            cols += f'<div class="abs" style="left:{x + CW + 1}mm;top:{Y0 + CW / 2 - 5}mm">{chevron()}</div>'
    how = ('<div class="how abs" style="left:5mm;top:118mm;width:170mm"><h3>Nasıl kullanılır?</h3><ol>'
           '<li><b>1</b><span>Kartları kesin (dayanıklı olması için lamine edebilirsiniz).</span></li>'
           '<li><b>2</b><span>Sabah çocuğunuzla birlikte günün kartlarını sırayla şeride dizin. Atölye kartını günün atölyesiyle değiştirin.</span></li>'
           '<li><b>3</b><span>Her adım bitince ŞİMDİ okunu bir sonrakine taşıyın, biteni “Bitti” kutusuyla işaretleyin. Plan değişirse Sürpriz kartını kullanın.</span></li>'
           '</ol></div>')
    marks = (f'<div class="abs" style="left:186mm;top:118mm">{now_marker(40)}</div><div class="abs" style="left:232mm;top:118mm">{now_marker(40)}</div>'
             '<div class="abs tipx" style="left:186mm;top:151mm;width:88mm"><div><b>✂</b><span>ŞİMDİ oklarını kesip kâğıt kıskaçla ya da mandalla şu anki adıma takın.</span></div>'
             '<div><b>★</b><span>Kartların arkasına küçük bir Velcro ya da bant ekleyebilirsiniz.</span></div></div>')
    return f'''<section class="pgL"><div class="pnx">
<div class="abs" style="left:5mm;top:7mm"><div class="eb2">Masal Çocuk Atölye Evi</div><div class="h1x">Masal'da Günüm</div></div>
<div class="abs" style="right:6mm;top:8mm;width:84mm;display:flex;flex-direction:column;gap:3mm"><div class="fldx">Adım<i></i></div><div class="fldx">Tarih<i></i></div></div>
<div class="abs" style="left:152mm;top:7mm;width:22mm;height:22mm"><svg width="22mm" height="22mm" viewBox="0 0 120 120"><use href="#i-gunes"/></svg></div>
{cols}{how}{marks}
</div></section>'''


def page_cards():
    CW, GAP = 38, 5
    cards = [card(CW, bg, ic, lb) for _, ic, lb, bg in CARD_ROUTINE]
    cards += [card(CW, w['bg'], w['icon'], w['s']) for w in WEEK]
    cards += [card(CW, bg, ic, lb) for _, ic, lb, bg in CARD_SPECIAL]
    cards += [blank_card(CW), blank_card(CW)]
    assert len(cards) == 20, len(cards)
    gx = (196 - (4 * CW + 3 * GAP)) / 2
    cells = ''.join(f'<div class="abs" style="left:{gx + (i % 4) * (CW + GAP):.1f}mm;top:{31 + (i // 4) * (CW + GAP)}mm">{c}</div>' for i, c in enumerate(cards))
    tips = ('<div class="abs tipx" style="left:14mm;right:14mm;top:250mm">'
            '<div><b>1</b><span>Kartları kesin. Dayanıklı olması için kalın kâğıda basabilir ya da lamine edebilirsiniz.</span></div>'
            '<div><b>2</b><span>Gün şeridini (bir önceki sayfa) A4 yatay yazdırıp kartları sırayla üzerine dizin.</span></div>'
            '<div><b>3</b><span>Boş kartlara çocuğunuzla birlikte kendi kartlarınızı çizin: park, dede-nine, doktor, yüzme… Günün akışı ne olursa olsun kart yapabilirsiniz.</span></div>'
            '</div>')
    return f'''<section class="pgP"><div class="pnx">
<div class="abs" style="left:14mm;top:9mm"><div class="eb2">Masal Çocuk Atölye Evi</div><div class="h1x" style="font-size:25pt">Masal'da Günüm · Kartlar</div></div>
<div class="abs" style="right:12mm;top:10mm;width:20mm;height:20mm"><svg width="20mm" height="20mm" viewBox="0 0 120 120"><use href="#i-ev"/></svg></div>
{cells}{tips}
</div></section>'''


# ---------------------------------------------------------------- HTML belgeleri
def _doc(title, page_css, body):
    return (f'<!doctype html><html lang="tr"><head><meta charset="utf-8"><title>{title}</title>'
            f'<style>{page_css}{CSS}{IG_CSS}</style></head><body>{ICONS}{EXTRA_SYMBOLS}{IG_SYMBOLS}{body}</body></html>')


def story_html():
    return _doc("Masal'da İlk Günüm", '@page{size:148mm 210mm;margin:0}', ''.join(story_pages()))


def story_imposed_html():
    pages = story_pages()
    n = len(pages)
    sides = []
    for s in range(n // 4):  # kısa kenardan çevirmeli çift taraflı dikiş baskısı
        sides += [(n - 2 * s, 1 + 2 * s), (2 + 2 * s, n - 1 - 2 * s)]
    sheets = ''.join(f'<div class="sheetx">{pages[l - 1]}{pages[r - 1]}</div>' for l, r in sides)
    css = ('@page{size:297mm 210mm;margin:0}'
           '.sheetx{width:297mm;height:210mm;display:flex;justify-content:center;background:#FFFBF4;break-after:page;page-break-after:always;overflow:hidden}'
           '.sheetx:last-child{break-after:auto;page-break-after:auto}.sheetx .pg{flex:0 0 148mm;break-after:auto;page-break-after:auto}')
    return _doc("Masal'da İlk Günüm - ev yazıcısı", css, sheets)


def program_html():
    css = '@page serit{size:297mm 210mm;margin:0}@page kartlar{size:210mm 297mm;margin:0}'
    return _doc("Masal'da Günüm - program şeridi ve kartlar", css, page_strip() + page_cards())


if __name__ == '__main__':
    for name, fn in (('ilkgun-hikaye.html', story_html), ('ilkgun-hikaye-baski.html', story_imposed_html), ('ilkgun-program.html', program_html)):
        with open(os.path.join(BASE, name), 'w', encoding='utf-8') as f:
            f.write(fn())
    print('ok')
