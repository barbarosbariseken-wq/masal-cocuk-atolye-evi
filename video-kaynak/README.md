# Tanıtım videosu kaynakları

- `masal-tanitim-v1.mp4` — İlk tanıtım filmi (v1). 1080×1920, 59 sn, Suno şarkısıyla ("Masal Çocuk Atölye Evi"). Sitedeki `assets/video/masal-tanitim.mp4` bunun küçültülmüş hâli.
- `masal-tanitim-v1-sessiz.mp4` — Aynı video, sessiz (yeni ses/anlatım eklemek için).
- `video-uret.py` — Videoyu üreten betik (Python + Pillow + ffmpeg). Sahne süreleri: açılış 0:00, fotoğraflar 0:05, logo 0:10, bir günümüz 0:13, atölyeler 0:23, ekip 0:30, Konuşan Kule 0:37, terapi 0:45, kapanış 0:51.
- `muzik-uret.py` — Sözsüz arka plan müziğini üreten betik.

- `masal-instagram-anlatimli-v1.mp4` — Instagram/reklam videosu: ElevenLabs kadın anlatımı, altta kısık şarkı, alt yazılı, 54 sn. Önemli yazılar ve alt yazılar Reels reklam güvenli alanında (üst %14 ve alt %35 boş).
- `instagram-video-uret.py`, `instagram-yardimci.py`, `instagram-ses-altyazi.py` — Bu videonun görüntü, ses ve alt yazı betikleri.
- `masal-instagram-anlatimli-altyazisiz.mp4` — Aynı Instagram videosu, alt yazısız (paylaşılacak sürüm).

- `masal-film/` — 2027 tanıtım filmi (2 dk 6 sn, "Bir varmış, bir yokmuş"). Sitedeki `assets/video/masal-film.mp4`. `metin.json` anlatım metni, `anlatim-zuhal.mp3` ElevenLabs sesi, `sure.json` cümle zamanları; `lib.js` + `sahne.js` + `kurgu.js` sahneleri çizer, `cek.js` kareleri çeker, `muzik.py` + `ses.py` jingle, efekt ve sesi karıştırır. Eski film: `masal-tanitim-v1.mp4`.
