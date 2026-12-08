# Masal Çocuk Atölye Evi — Web Sitesi

Bornova, İzmir'deki Masal Çocuk Atölye Evi'nin web sitesi.

## Dosyalar
- `index.html` — ana sayfa
- `randevu.html` — online randevu sayfası (talepler şimdilik WhatsApp'a iletilir)
- `assets/img/` — fotoğraflar
- `assets/video/` — videolar
- `assets/css/tema.css` — renk değişkenleri (aydınlık ve karanlık tema)
- `assets/js/tema.js` — tema seçimi (cihaz tercihi + üst menüdeki ay/güneş düğmesi)
- `araclar/tema_donustur.py` — sabit renkleri tema değişkenlerine çeviren yardımcı betik
- `assets/css/gecis.css` — bölümler arasındaki küçük sahnelerin (geçişlerin) stili ve animasyonları; dosya `araclar/gecis_uret/uret.py` ile üretilir, elle düzenlemeyin
- `araclar/gecis_uret/` — geçiş sahnelerinin kaynağı (`scenes1-3.py`) ve üretici betik (`uret.py`)
- `hikaye.html` — "Masal'da Bir Gün" kaydırmalı hikâye sayfası; ana sayfadan bağlantısı yok, tema desteği de yok (karanlık temada da aydınlık görünür)
- `favicon.png`, `apple-touch-icon.png` — sekme simgesi

## Sık yapılan değişiklikler
- **Seans ücreti, süreleri, saatler, tatil günleri:** `randevu.html` içindeki `Ayarlar` bölümü.
- **Etkinlik takvimi ("Bu ay Masal'da neler var?"):** `index.html` içinde `<!-- ETKİNLİKLER … -->` bloğu; elle düzenlenen yalnızca betiğin başındaki iki liste var (açıklamaları orada). `MASAL_ETKINLIK`: Masal'ın kendi etkinlikleri (film gecesi, spor buluşması…); duyurdukça satır ekleyin, geçmiş tarihleri silmeniz gerekmez. Şu an boş, bu yüzden takvim ve kayan bant yalnızca özel günleri gösteriyor. `OZEL`: her yıl kendiliğinden tekrar eden 30 özel gün (bayramlar, farkındalık günleri); tarih `a` (ay) + `g` (gün) ile ya da `n` + `w` ("ayın n. haftasının w. günü", Anneler Günü gibi) yazılır, `b` aralık bitişidir (12–18 Aralık). Hafta sonuna denk gelen günler otomatik olarak önceki Cuma'ya alınır ve kartta "Pazar'a denk geliyor · Cuma günü kutluyoruz" notu çıkar (`sabit: 1` yazılırsa kaymaz, hafta sonuna denk gelen yıl listede olmaz). Bir günü kaldırmak için satırı silin. Kart cümleleri birer **öneridir**; yayından önce Psk. Gülşah gözden geçirmeli. Üstteki kayan bant ve "Takvime ekle" aynı verilerden beslenir.
- **"Masal gecesi" bandı (Farkımız):** `id="farkimiz"`, `<!-- SADECE MASAL'DA … -->` bloğu: "Ekibinde psikolog olan bir atölye evinin farkı" başlıklı 6 kart (masaüstünde ızgara, ≤1180 px'te yana kaydırmalı) ve üst panodaki "Ekibimizde psikolog var" şeridi. Kartlardaki iddialar sitenin diğer bölümleriyle (Ekibimiz, SSS) tutarlı kalmalı; metni değiştirirseniz Psk. Gülşah'a gösterin. Bölümlerin sırası: üst pano → fark bandı → takvim → tanıtım filmi.
- **Renkler ve karanlık tema:** renkler `assets/css/tema.css` içindeki değişkenlerden gelir. Ziyaretçi üst menüdeki ay/güneş düğmesiyle tema seçer (seçim tarayıcıda hatırlanır); seçim yoksa cihazın tercihi izlenir; yazdırırken her zaman aydınlık temaya dönülür. Yeni bir bölüme `#1B2B3A` gibi sabit renk yazdıysanız site klasöründe `python3 araclar/tema_donustur.py` çalıştırın (önce `--deneme` ile ne değişeceğine bakabilirsiniz): sabit renkleri değişkenlere çevirir, karanlık karşılıklarını `tema.css` içine yazar; aydınlık görünüm değişmez. Her zaman açık kalması gereken alanlara (kâğıt görünümlü kartlar, çizimler) `class="tema-sabit"` ekleyin. Atölye kartları, "Masal gecesi" kartları ve çizimler karanlıkta da bilerek aydınlık "kâğıt" görünümünde kalır.
- **Yeni fotoğraf:** `assets/img/` klasörüne ekleyip ilgili `<img src="...">` yolunu güncelleyin.
- **Bu haftanın menüsü (üst pano, sağ):** `index.html` içinde `var HAFTALAR = [ ... ]` listesi. Her hafta sonuna yeni bir kayıt ekleyin: `bas` haftanın pazartesisi (YYYY-AA-GG), `gunler` pazartesiden cumaya 5 gün (`k` kahvaltı, `o` öğle yemeği, `i` ikindi; `ozel: true` o güne "Sağlıklı atıştırmalık günü" etiketi koyar). Gösterilen hafta kendiliğinden seçilir (hafta sonu gelecek hafta); o hafta listede yoksa en son menü "Son paylaşılan menü" etiketiyle kalır. Kayan bant da aynı veriden beslenir.
- **Günün akışı sayacı (üst pano, sol):** adımlar, saatler ve metinler aynı betikteki `ADIM`, `AD`, `ALT`, `HEDEF` sabitlerinde (10:00 ve 13:30 sınırları yaklaşıktır). Açılış tarihi belliyse `window.MASAL_ACILIS = "YYYY-AA-GG";` yazın: sayaç açılışa geri sayar ve "Takvime ekle" kutusu açılır (açılıştan önce sayaç "kapılarımız açılıyor" der).
- **Konuşan Kule köşe teaser'ı:** `<!-- KONUŞAN KULE · sol alt köşede ... -->` bloğu (CSS, işaretleme ve betik bir arada). Ürün çıkınca metni/bağlantıyı güncelleyin ya da bloğu silin.
- **Neden seans? bölümü:** `id="neden-seans"`. Genel bilgilendirme metnidir; tanı koyma ya da sonuç vaadi içermemesine dikkat edin.
- **Atölye fotoğrafları:** `assets/img/atolyeler/<atölye-kodu>.webp` (kart oranı 720×870). Şu an dört kart (3D Figür Boyama, Çelenk, Yüz Boyama, Ren Geyiği çantası) `assets/img/yeniyil-2027/` içindeki gerçek etkinlik fotoğraflarını kullanıyor; eski ürün görselleri `atolyeler/` içinde duruyor, geri dönmek için kartın `<img src>` yolunu değiştirmeniz yeter. Aynı fotoğraflar "Evimizden kareler" duvarında da var (`STORIES` listesi).
- **Bölüm geçişleri (küçük sahneler):** her bölümün arasında farklı bir çizim var (film şeridi, şato, uçurtmalar, tırtıl, boya kalemleri, el izleri, polaroid ipi, konuşma balonları, deniz, tren, uyuyan güneş, piknik, alfabe blokları, çayır, mahalle). `index.html` içinde `<!--gc:ad-->…<!--/gc-->` işaretleriyle sarılıdır. Bir sahneyi değiştirmek için `araclar/gecis_uret/scenes*.py` içindeki ilgili `sN()` fonksiyonunu düzenleyip site klasöründe `python3 araclar/gecis_uret/uret.py` çalıştırın (eski blokları silip yenilerini yazar, tekrar çalıştırmak güvenlidir). Bir sahneyi kaldırmak için ilgili `<!--gc:ad-->…<!--/gc-->` bloğunu silmeniz yeter (betiği sonradan çalıştırırsanız geri gelir). Renkler tema değişkenlerinden geldiği için karanlık temada da uyar; hareketi azaltma tercihi olan ziyaretçilerde animasyonlar durur.
- **Atölye Pasaportu ve İlk Gün Seti PDF'leri:** kaynak ve üretim adımları `baski-kaynak/README.md` içinde.

## Yayın
`main` dalına gönderilen her değişiklik GitHub Pages ile birkaç dakika içinde yayına girer.
