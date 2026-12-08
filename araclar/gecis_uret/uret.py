"""Bölüm geçişlerini (index.html, hikaye.html ve randevu.html içindeki <!--gc:...--> blokları) ve assets/css/gecis.css dosyasını yeniden üretir.
Kullanım (site klasöründe):  python3 araclar/gecis_uret/uret.py
Betik tekrar çalıştırılabilir: eski blokları silip yenilerini aynı yerlere koyar. Sahneler scenes1.py, scenes2.py, scenes3.py (ana sayfa) ve scenes_diger.py (hikaye, randevu) içinde.
Sayfalardaki gecis.css ve gecis.js bağlantılarına içerik özetinden bir sürüm numarası (?v=...) eklenir; dosya değişince numara da değişir, ziyaretçide eski önbellek kalmaz."""
import re, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import scenes1, scenes2, scenes3
ALL=scenes3.ALL
ROOT=str(HERE.parents[1])+'/'
NAMES=['film','sato','ucurtma','tirtil','kalem','elizi','polaroid','balon','deniz','tren','gunes','piknik','blok','cayir','mahalle']
CSS='''/* Bölüm geçişleri: her sınır kendi küçük sahnesini taşır (film şeridi, şato, uçurtma, tırtıl, boya kalemi, el izi,
   polaroid ipi, konuşma balonu, deniz, tren, uyuyan güneş, piknik, alfabe blokları, çayır, mahalle).
   Sahneler araclar/gecis_uret/uret.py ile üretilir; renkler tema değişkenlerinden gelir, karanlık temada da uyar.
   Kırpma: çizim bandın üstüne taşabilir (popcorn, bayrak, el parmakları kesilmez); yanlardan ve alttan bant kutusunda kesilir (zemine oturan çizimler için).
   Alt kenara taşması gereken, havada duran çizimler (balon, blok, bulut) için satır içi --cb (px) değeri alttan da pay açar. */
.gc{--H:max(calc(var(--h)*.74px),calc(100vw*var(--r)));position:relative;z-index:2;display:block;width:100%;height:var(--H);margin-top:calc(min(var(--H),var(--h)*1px)*var(--mt,0));margin-bottom:calc(min(var(--H),var(--h)*1px)*var(--mb,0));overflow:hidden;overflow-x:clip;overflow-y:visible;clip-path:inset(-200px 0 calc(var(--cb,0)*-1px) 0);pointer-events:none;background:var(--lo,transparent)}
.gc>svg{position:absolute;inset:0;width:100%;height:100%;display:block;overflow:visible}
.a-fl,.a-tw,.a-sw,.a-bob,.a-flap,.a-dr,.a-fx,.a-sm,.a-cr,.a-roll,.a-wv,.a-pop,.a-spin,.a-jump,.a-flag,.a-chug{transform-box:fill-box}
.gc .zm{fill:var(--bg-f3f7f6)}.gc .wh,.gc .cw{fill:var(--bg-ffffff)}.gc .sea1{fill:#9CC4E8}.gc .sea2{fill:#BFE2D3}.gc .gr1{fill:#C6E5D6}.gc .gr2{fill:#A9D6BF}
:root[data-tema="koyu"] .gc .sea1{fill:#27476B}:root[data-tema="koyu"] .gc .sea2{fill:#24473F}:root[data-tema="koyu"] .gc .gr1{fill:#1F3B35}:root[data-tema="koyu"] .gc .gr2{fill:#17302A}
.a-fl{animation:gc-fl var(--t,6s) ease-in-out var(--d,0s) infinite alternate}
.a-tw{transform-origin:center;animation:gc-tw var(--t,3.6s) ease-in-out var(--d,0s) infinite alternate}
.a-sw{transform-origin:50% 0;animation:gc-sw var(--t,5s) ease-in-out var(--d,0s) infinite alternate}
.a-bob{transform-origin:50% 100%;animation:gc-bob var(--t,4.6s) ease-in-out var(--d,0s) infinite alternate}
.a-flap{animation:gc-flap .5s ease-in-out infinite alternate}
.a-dr{animation:gc-dr var(--t,12s) ease-in-out var(--d,0s) infinite alternate}
.a-fx{animation:gc-fx var(--t,5s) ease-in-out var(--d,0s) infinite}
.a-sm{transform-origin:center;animation:gc-sm 4.6s ease-out var(--d,0s) infinite}
.a-cr{animation:gc-cr var(--t,9s) ease-in-out var(--d,0s) infinite alternate}
.a-roll{animation:gc-roll 26s linear infinite}
.a-wv{animation:gc-wv var(--t,18s) linear infinite}
.a-pop{transform-origin:center;animation:gc-pop 3.4s ease-in-out var(--d,0s) infinite alternate}
.a-spin{transform-origin:center;animation:gc-spin 3s linear infinite}
.a-jump{animation:gc-jump 2.8s ease-in-out var(--d,0s) infinite alternate}
.a-flag{transform-origin:0 50%;animation:gc-flag 1.8s ease-in-out var(--d,0s) infinite alternate}
.a-chug{animation:gc-chug .5s ease-in-out infinite alternate}
@keyframes gc-fl{from{translate:0 0}to{translate:0 -8px}}
@keyframes gc-tw{from{opacity:.25;scale:.8}to{opacity:1;scale:1.12}}
@keyframes gc-sw{from{rotate:-5deg}to{rotate:5deg}}
@keyframes gc-bob{from{translate:0 2px;rotate:-4deg}to{translate:0 -4px;rotate:4deg}}
@keyframes gc-flap{from{scale:1 1}to{scale:.5 1}}
@keyframes gc-dr{from{translate:-14px 0}to{translate:18px 0}}
@keyframes gc-fx{0%,100%{opacity:1}42%{opacity:1}50%{opacity:.3}58%{opacity:1}}
@keyframes gc-sm{0%{translate:0 0;scale:.5;opacity:0}15%{opacity:.9}100%{translate:16px -46px;scale:1.7;opacity:0}}
@keyframes gc-cr{from{translate:-22px 0}to{translate:22px 0}}
@keyframes gc-roll{to{translate:-420px 0}}
@keyframes gc-wv{to{translate:var(--w,-240px) 0}}
@keyframes gc-pop{from{scale:.94}to{scale:1.07}}
@keyframes gc-spin{to{rotate:360deg}}
@keyframes gc-jump{from{translate:0 0;rotate:-4deg}to{translate:8px -12px;rotate:6deg}}
@keyframes gc-flag{from{rotate:-8deg}to{rotate:8deg}}
@keyframes gc-chug{from{translate:0 0}to{translate:0 -1.6px}}
@media (prefers-reduced-motion:reduce){.gc *{animation:none!important}}
.gc-h-damla::before{content:"";position:absolute;left:0;right:0;top:0;height:26px;z-index:1;background:linear-gradient(90deg,#8DB580 0 41.7%,#7BA86F 41.7% 100%)}
.gc.gc-off *{animation-play-state:paused!important}
'''
open(ROOT+'assets/css/gecis.css','w',encoding='utf-8').write(CSS)
JS='''/* Ekranda olmayan geçiş sahnelerinin animasyonlarını durdurur (pil ve işlemci tasarrufu).
   Dosya araclar/gecis_uret/uret.py ile üretilir. Betik yüklenmezse animasyonlar durmadan çalışır; sorun olmaz. */
(function () {
  var l = document.querySelectorAll('.gc');
  if (!l.length || !('IntersectionObserver' in window)) return;
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) { e.target.classList.toggle('gc-off', !e.isIntersecting); });
  }, { rootMargin: '120px 0px' });
  [].forEach.call(l, function (n) { io.observe(n); });
})();
'''
open(ROOT+'assets/js/gecis.js','w',encoding='utf-8').write(JS)
import hashlib
V_CSS=hashlib.md5(CSS.encode('utf-8')).hexdigest()[:8]
V_JS=hashlib.md5(JS.encode('utf-8')).hexdigest()[:8]
def surum(h):
    h=re.sub(r'assets/css/gecis\.css(\?v=[0-9a-f]+)?"',f'assets/css/gecis.css?v={V_CSS}"',h)
    return re.sub(r'assets/js/gecis\.js(\?v=[0-9a-f]+)?"',f'assets/js/gecis.js?v={V_JS}"',h)

def bant_html(name,d):
    """Bir sahnenin <div class="gc"> HTML'ini üretir (satır içi stil: yükseklik, oran, kenar boşlukları, zemin, alt pay)."""
    st=f"--h:{d['H']};--r:{d['H']/1440:.4f};--mt:{d.get('mt',0)};--mb:{d.get('mb',0)}"
    if d.get('cb'): st+=f";--cb:{d['cb']}"
    if d.get('lo'): st+=f";--lo:{d['lo']}"
    svg=f'<svg viewBox="0 0 1440 {d["H"]}" preserveAspectRatio="{d["par"]}" aria-hidden="true" focusable="false"><defs>{d.get("defs","")}</defs>{d["body"]}</svg>'
    return f'<!--gc:{name}--><div class="gc gc-{name}" style="{st}" aria-hidden="true">{svg}</div><!--/gc-->\n'
ANCH=['<!-- TANITIM FİLMİ -->','<!-- HAKKIMIZDA -->','<section id="ekip"','<section style="max-width: 1200px; margin: 0 auto; padding: 0 24px 96px">','<!-- ATÖLYELER -->','<section id="ani-defteri"','<!-- GALERİ -->','<!-- NEDEN SEANS?','<!-- HİZMETLER -->','<!-- DÜZENLİ SEANS -->','<section id="gun"','<section id="ozel"','<!-- SSS -->','<!-- İLETİŞİM -->','<footer style="background: #17302A']
p=ROOT+'index.html'
s=open(p,encoding='utf-8').read()
s=re.sub(r'<!--gc:[^>]*-->.*?<!--/gc-->\n?','',s,flags=re.S)
s=re.sub(r'<!--gc-sprite-->.*?<!--/gc-sprite-->\n?','',s,flags=re.S)
if 'gecis.css' not in s:
    s=s.replace('<link rel="stylesheet" href="assets/css/tema.css">','<link rel="stylesheet" href="assets/css/tema.css">\n<link rel="stylesheet" href="assets/css/gecis.css">',1)
if 'assets/js/gecis.js' not in s:
    s=s.replace('<link rel="stylesheet" href="assets/css/gecis.css">','<link rel="stylesheet" href="assets/css/gecis.css">\n<script src="assets/js/gecis.js" defer></script>',1)
for fn,name,anchor in zip(ALL,NAMES,ANCH):
    html=bant_html(name,fn())
    assert s.count(anchor)==1,(name,s.count(anchor))
    s=s.replace(anchor,html+anchor,1)
s=surum(s)
open(p,'w',encoding='utf-8').write(s)
print('index.html',len(s)//1024,'KB')

# ---- ek sayfalar: hikaye.html (8 bant) ve randevu.html (2 sahne) ----
import scenes_diger as D
EKSAYFA={
 'hikaye.html':[('h-gokkusagi',D.h1,'<!-- 2 · BİR GÜN -->','before'),('h-damla',D.h2,'<!-- 3 · ATÖLYELER -->','before'),
  ('h-kule',D.h3,'<!-- 4 · KONUŞAN KULE -->','before'),('h-ucak',D.h4,'<!-- 5 · FARKIMIZ -->','before'),
  ('h-toplar',D.h5,'<!-- 6 · SÜRPRİZ ÇARKI -->','before'),('h-ayi',D.h6,'<!-- 7 · TERAPİ -->','before'),
  ('h-bebek',D.h7,'<!-- 8 · EKİP -->','before'),('h-perde',D.h8,'<!-- 9 · FİLM + RANDEVU -->','before')],
 'randevu.html':[('r-bayrak',D.r1,'<main class="wrap"','before'),('r-balon',D.r2,'</main>\n','after')],
}
for sayfa,liste in EKSAYFA.items():
    p=ROOT+sayfa
    s=open(p,encoding='utf-8').read()
    s=re.sub(r'<!--gc:[^>]*-->.*?<!--/gc-->\n?','',s,flags=re.S)
    if 'assets/css/gecis.css' not in s:
        s=s.replace('</head>','<link rel="stylesheet" href="assets/css/gecis.css">\n<script src="assets/js/gecis.js" defer></script>\n</head>',1)
    for name,fn,anchor,where in liste:
        html=bant_html(name,fn())
        assert s.count(anchor)==1,(sayfa,name,s.count(anchor))
        s=s.replace(anchor,(html+anchor) if where=='before' else (anchor+html),1)
    s=surum(s)
    open(p,'w',encoding='utf-8').write(s)
    print(sayfa,len(s)//1024,'KB')
