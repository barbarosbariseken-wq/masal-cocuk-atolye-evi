/* Ekranda olmayan geçiş sahnelerinin animasyonlarını durdurur (pil ve işlemci tasarrufu).
   Dosya araclar/gecis_uret/uret.py ile üretilir. Betik yüklenmezse animasyonlar durmadan çalışır; sorun olmaz. */
(function () {
  var l = document.querySelectorAll('.gc');
  if (!l.length || !('IntersectionObserver' in window)) return;
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) { e.target.classList.toggle('gc-off', !e.isIntersecting); });
  }, { rootMargin: '120px 0px' });
  [].forEach.call(l, function (n) { io.observe(n); });
})();
