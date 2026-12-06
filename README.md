# Masal Çocuk Atölye Evi — Web Sitesi

Bornova, İzmir'deki Masal Çocuk Atölye Evi'nin web sitesi.

## Dosyalar
- `index.html` — ana sayfa
- `randevu.html` — online randevu sayfası (talepler şimdilik WhatsApp'a iletilir)
- `assets/img/` — fotoğraflar
- `assets/video/` — videolar
- `favicon.svg` — logo / sekme simgesi

## Sık yapılan değişiklikler
- **Seans ücreti, süreleri, saatler, tatil günleri:** `randevu.html` içindeki `Ayarlar` bölümü.
- **Etkinlik takvimi:** `index.html` içinde `<!-- ETKİNLİKLER -->` bölümü.
- **Yeni fotoğraf:** `assets/img/` klasörüne ekleyip ilgili `<img src="...">` yolunu güncelleyin.
- **Bu haftanın menüsü (üst pano, sağ):** `index.html` içinde `var HAFTALAR = [ ... ]` listesi. Her hafta sonuna yeni bir kayıt ekleyin: `bas` haftanın pazartesisi (YYYY-AA-GG), `gunler` pazartesiden cumaya 5 gün (`k` kahvaltı, `o` öğle yemeği, `i` ikindi; `ozel: true` o güne "Sağlıklı atıştırmalık günü" etiketi koyar). Gösterilen hafta kendiliğinden seçilir (hafta sonu gelecek hafta); o hafta listede yoksa en son menü "Son paylaşılan menü" etiketiyle kalır. Kayan bant da aynı veriden beslenir.
- **Günün akışı sayacı (üst pano, sol):** adımlar, saatler ve metinler aynı betikteki `ADIM`, `AD`, `ALT`, `HEDEF` sabitlerinde (10:00 ve 13:30 sınırları yaklaşıktır). Açılış tarihi belliyse `window.MASAL_ACILIS = "YYYY-AA-GG";` yazın: sayaç açılışa geri sayar ve "Takvime ekle" kutusu açılır (açılıştan önce sayaç "kapılarımız açılıyor" der).
- **Konuşan Kule köşe teaser'ı:** `<!-- KONUŞAN KULE · sol alt köşede ... -->` bloğu (CSS, işaretleme ve betik bir arada). Ürün çıkınca metni/bağlantıyı güncelleyin ya da bloğu silin.
- **Neden seans? bölümü:** `id="neden-seans"`. Genel bilgilendirme metnidir; tanı koyma ya da sonuç vaadi içermemesine dikkat edin.
- **Atölye fotoğrafları:** `assets/img/atolyeler/<atölye-kodu>.webp` (kart oranı 720×870).
- **Atölye Pasaportu ve İlk Gün Seti PDF'leri:** kaynak ve üretim adımları `baski-kaynak/README.md` içinde.

## Yayın
`main` dalına gönderilen her değişiklik GitHub Pages ile birkaç dakika içinde yayına girer.
