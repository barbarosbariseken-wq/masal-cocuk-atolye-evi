/* Tema (aydınlık/karanlık) — sayfa çizilmeden önce çalışır; yanıp sönmeyi önler.
   Öncelik: ziyaretçinin düğmeyle yaptığı seçim → cihazın tercihi → aydınlık. */
(function () {
  var K = 'masal-tema', r = document.documentElement, mq = window.matchMedia ? window.matchMedia('(prefers-color-scheme: dark)') : null, kayit = null;
  try { kayit = localStorage.getItem(K); } catch (e) {}
  var ilk = (kayit === 'koyu' || kayit === 'acik') ? kayit : (mq && mq.matches ? 'koyu' : 'acik');
  r.setAttribute('data-tema', ilk);
  var meta = null;
  var uygula = function (t, sakla) {
    r.setAttribute('data-tema', t);
    if (sakla) { try { localStorage.setItem(K, t); } catch (e) {} }
    meta = meta || document.querySelector('meta[name="theme-color"]:not([media])');
    if (meta) meta.setAttribute('content', t === 'koyu' ? '#0E1923' : '#2F6F62');
    var b = document.querySelectorAll('[data-tema-dugme]');
    for (var i = 0; i < b.length; i++) {
      b[i].setAttribute('aria-pressed', t === 'koyu' ? 'true' : 'false');
      b[i].setAttribute('aria-label', t === 'koyu' ? 'Aydınlık temaya geç' : 'Karanlık temaya geç');
      b[i].setAttribute('title', t === 'koyu' ? 'Aydınlık temaya geç' : 'Karanlık temaya geç');
    }
  };
  window.MASAL_TEMA = { al: function () { return r.getAttribute('data-tema'); }, ayarla: function (t) { uygula(t, true); } };
  document.addEventListener('DOMContentLoaded', function () {
    uygula(r.getAttribute('data-tema'), false);
    var b = document.querySelectorAll('[data-tema-dugme]');
    for (var i = 0; i < b.length; i++) b[i].addEventListener('click', function () { uygula(r.getAttribute('data-tema') === 'koyu' ? 'acik' : 'koyu', true); });
  });
  // Yazdırırken her zaman aydınlık: karanlık temada açık renkli yazı, arka plan basılmadığı için kâğıtta görünmez olurdu.
  var yazdirTema = null;
  var yazdirAc = function () { if (yazdirTema === null) { yazdirTema = r.getAttribute('data-tema'); if (yazdirTema === 'koyu') r.setAttribute('data-tema', 'acik'); } };
  var yazdirKapat = function () { if (yazdirTema === 'koyu') r.setAttribute('data-tema', 'koyu'); yazdirTema = null; };
  window.addEventListener('beforeprint', yazdirAc);
  window.addEventListener('afterprint', yazdirKapat);
  if (window.matchMedia) { var pm = window.matchMedia('print'); var pf = function (e) { if (e.matches) yazdirAc(); else yazdirKapat(); }; if (pm.addEventListener) pm.addEventListener('change', pf); else if (pm.addListener) pm.addListener(pf); }
  if (mq && mq.addEventListener) mq.addEventListener('change', function (e) {
    var s = null; try { s = localStorage.getItem(K); } catch (x) {}
    if (s !== 'koyu' && s !== 'acik') uygula(e.matches ? 'koyu' : 'acik', false);   // seçim yapılmadıysa cihazı izle
  });
})();
