# Masal baskı dosyaları: kaynak

Sitede indirilebilen PDF'ler bu klasördeki betiklerle üretildi. Üretilen `*.html` ve `*.pdf` dosyalarını depoya eklemeye gerek yok (`.gitignore` bunları dışarıda tutar); sitede kullanılanlar `assets/pasaport/` ve `assets/ilk-gun/` içinde.

## 1. Atölye Pasaportu (`gen.py`)

| Çıktı | Açıklama |
| --- | --- |
| `pasaport-sirali.pdf` | A5, 8 sayfa, okuma sırası (sitede `assets/pasaport/masal-atolye-pasaportu.pdf`) |
| `pasaport-baski.pdf` | A4 yatay, 4 yüz; kısa kenardan çevirmeli çift taraflı baskı, ortadan katla ve zımbala (`masal-atolye-pasaportu-ev-yazicisi.pdf`) |
| `cikartma.pdf` | A4 çıkartma sayfası: 8 haftalık (38 mm), 9 özel gün + 3 sürpriz (28 mm), Masal Ustası rozeti (50 mm), 3 ödül yıldızı (`masal-cikartma-sayfasi.pdf`) |

- Pasaport **dönemliktir**: her dönem yeni bir pasaport verilir; dönemin tüm atölye çıkartmalarını tamamlayan çocuk Masal Ustası olur ve bir hediye alır (hediye ve dönem uzunluğu yazılmaz; "Dönem" alanı boş bırakılır).

- Atölye listesi, renkler ve etiketler `gen.py` içindeki `WEEK` ve `SPEC` listelerinde.

## 2. Masal'a İlk Gün Seti (`ilk_gun.py`)

| Çıktı | Açıklama |
| --- | --- |
| `ilkgun-hikaye.pdf` | "Masal'da İlk Günüm": A5, 8 sayfa resimli hikâye (kapak, 6 hikâye sayfası, "Büyükler için" arka kapak) (`assets/ilk-gun/masal-da-ilk-gunum.pdf`) |
| `ilkgun-hikaye-baski.pdf` | Aynısının A4 yatay, kısa kenardan çevirmeli çift taraflı baskı düzeni (`masal-da-ilk-gunum-ev-yazicisi.pdf`) |
| `ilkgun-program.pdf` | "Masal'da Günüm": 1. sayfa A4 yatay program şeridi, 2. sayfa A4 dikey 20 kart (7 gün akışı, 8 haftalık atölye, 3 özel, 2 boş) (`masal-da-gunum-program-kartlari.pdf`) |

- Hikâye metinleri `ilk_gun.py` içindeki `STORY` listesinde, büyükler için notlar `story_back()` içinde. **Metinleri değiştirdikten sonra yeniden üretin ve `assets/ilk-gun/` altına kopyalayın.**
- Program kartları `CARD_ROUTINE` ve `CARD_SPECIAL` listelerinden gelir; atölye kartları `gen.py`'deki `WEEK` ile aynıdır.
- Önizleme görselleri (`assets/ilk-gun/*.webp`): PDF sayfasından `pdftoppm -r 120 -f N -l N -png` ile alınır, PIL `LANCZOS` ile dosyanın mevcut boyutuna küçültülür, `WEBP` kalite 84, yöntem 6 ile kaydedilir (eski PDF'lerle denendi: dört görsel de bayt bayt aynı çıktı). Sayfalar ve boyutlar: `hikaye-kapak.webp` ← `masal-da-ilk-gunum.pdf` sayfa 1 (520×737); `hikaye-ic.webp` ← aynı PDF sayfa 5 (520×737); `program-serit.webp` ← `masal-da-gunum-program-kartlari.pdf` sayfa 1 (640×452); `program-kartlar.webp` ← aynı PDF sayfa 2 (520×736). `assets/pasaport/kapak.webp` pasaport PDF'sinin 1. sayfasına karşılık gelir; bu sayfada Fredoka'nın ş/ğ/İ harfleri geçmediği için yazı tipi düzeltmesinde yeniden üretilmedi.

## Yeniden üretmek

```bash
cd baski-kaynak
python3 gen.py                 # pasaport.html, cikartma.html, pasaport-baski.html
python3 ilk_gun.py             # ilkgun-hikaye.html, ilkgun-hikaye-baski.html, ilkgun-program.html
NODE_PATH=<playwright'in kurulu olduğu node_modules> node render.js           # hepsini PDF'e çevirir
NODE_PATH=<...> node render.js ilkgun                                       # yalnızca İlk Gün dosyaları (ad öneki verilebilir)
```

- İkonlar: pasaport için `icons.svg.html` (sitedeki Atölyeler bölümüyle aynı çizimler), İlk Gün için `ilk_gun.py` içindeki `IG_SYMBOLS`.
- Yazı tipleri `fonts/static/`: Fredoka ve Nunito Sans, SIL Open Font License 1.1 (Google Fonts değişken yazı tiplerinden `fontTools.varLib.instancer` ile üretilmiş statik ağırlıklar).
- **Fredoka'ya ş Ş ğ Ğ İ eklendi:** Google'ın Fredoka'sında bu harflerin hazır glifi yok; PDF'te "harf + ayrı işaret" olarak çıkıp çengel kayıyordu. `fonts/static/Fredoka-*.ttf` dosyaları `python3 araclar/fredoka_tr.py` ile yamalıdır (tekrar çalıştırmak güvenlidir). Statik yazı tiplerini Google'dan yeniden üretirseniz yamayı yeniden uygulayın, sonra PDF'leri ve önizlemeleri yeniden üretin.
- Marka logosu `logo.jpg`.
