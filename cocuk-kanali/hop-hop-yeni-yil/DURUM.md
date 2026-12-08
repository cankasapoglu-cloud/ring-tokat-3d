# Hop Hop Yeni Yıl! — ElevenLabs sürümleri (29.11.2026)

Yapı (kanal sahibinin düzeltmesiyle): kısa çalgı girişi → nakarat → 1. kıta → nakarat → 2. kıta → nakarat → geri sayım köprüsü → nakarat → final.
Konuşmalı giriş yok. Sonradan hızlandırma / perde kaydırma / sıkıştırma YOK; B ve C'de yalnız uzun çalgı girişi bir vuruş başından kesildi.
Her kimlikte `"dogal": true` (canlı kayıt satırı; robotik/autotune/aşırı sıkıştırma olumsuz stillerde).

| Dosya | Kimlik | Seçilen deneme | Süre | İlk söz | Söz denetimi (Scribe) |
|---|---|---|---|---|---|
| `ses/A.mp3` | Türk pop parti: darbuka, el çırpma, klarnet; **108 BPM** (istenen 120 tekrar yasağına takıldı: son 5 şarkı 129 BPM); kadın solist + çocuk korosu | A/deneme_2 | 2:19 | 3,4 sn | 2/128 sapma ("Haaydi", "ikiii" uzatılmış; anlam tam) |
| `ses/B.mp3` | Funk-disko: slap bas, bakır nefesli, synth; 114 BPM; çocuk-erkek düet | B/deneme_2 | 2:08 | 4,2 sn (giriş 4,8 sn kesildi) | 0/128 |
| `ses/C.mp3` | Swing / big band: walking bas, saksofon, trompet, parmak şaklatma; 150 BPM; erkek solist + çocuk korosu | C/deneme_3 | 2:36 | 4,0 sn (giriş 4,45 sn kesildi) | 1. kıtada "Lapa lapa" duyulmadı; geri sayımda "7" iki kez söylenmiş olabilir; final tam |

- Geri sayım ("Haydi sayıyoruz! On, dokuz … bir… MUTLU YILLAR!") üç seçilen sürümde de baştan sona Scribe'da duyuluyor.
- Elenen denemeler: A/deneme_1 (söz 0 hata ama ilk söz 8,9 sn), B/deneme_1 (5 sözcük kaçtı), C/deneme_1-2 (final satırları süreye sığmadı).
- "Hop hop hop" / "Çırp çırp çırp" vuruşa oturuyor mu: ölçülmedi, kulakla dinlenmeli.
- Kredi: 13.068 (7 şarkı + Scribe) / 25.000 sınır. Oturum toplamı: 22.585 (483.024 → 460.439).
- Şarkı seçilince `muzik_kaydi.json` / `MUZIK_KAYDI.md` kaydına eklenecek; sonra kare ve klip üretimi.

## Seçilen: C (swing) — video hazır (29.11.2026)
- Yükleme paketi 20: `buyume/yukleme-paketi/20-hop-hop-yeni-yil.mp4` (2:38, 90 MB; kurgu çıktısı 151 MB, crf 24 ile sıkıştırıldı), `-kapak.jpg`, `.txt`, `paket.json`.
- Ses: C/deneme_3 aynen; konuşmalı giriş yoktu; çalgı girişi bir vuruş başından kesildi → ilk söz 2,77 sn. Sonda 2,5 sn kapanış kartı payı.
- Söz denetimi (soz_denetle.py): 1. kıtada "Lapa lapa" Scribe'da duyulmadı; geri sayım rakamla döküldü (10…1 sırası doğru, "7" iki kez söylenmiş olabilir); final tam. Sözler değiştirilmedi.
- Kurgu: nakaratta "hop hop hop" → Pıtır zıplıyor, "çırp çırp çırp" → el çırpıyor, "sağa dön, sola dön" → dönüyor; sahne geçişleri şarkının vuruşuna hizalı;
  ekranda Türkçe sözler kelime kelime yanıyor (karaoke: söylenen sözcük altın, kalanı beyaz); geri sayımda büyük altın sayılar; kapanış "Mutlu Yıllar! DuDeK Stüdyo".
- Kalite denetimi: 15 kare + 15 klip denetlendi (1 kare mum feneri nedeniyle yeniden üretildi); Noel Baba/geyik/dinî öğe yok; havai fişek yalnız camın ardında.
  Bilinen küçük kusur: finalde konfeti sahnesi 2,8 sn uzatılıyor (yavaş yakınlaşma sürüyor).
- MUZIK_KAYDI.md'ye eklendi: 20, swing, 150 BPM, erkek solist + çocuk korosu.

## Kare kare tarama düzeltmeleri (29.11.2026, ana oturumun bulguları) — paket 19 ve 20 yeniden kuruldu
Paket 20 (Hop Hop Yeni Yıl):
1. Geri sayım: her sayı tek, büyük (380 px), ekranın ortasında; sesteki sayıyla aynı anda belirir, bir sonraki gelince silinir. Zamanlar ayrılmış vokalin
   Scribe dökümünden: 10 98,76 · 9 99,56 · 8 100,36 · 7 101,98 (şarkıcı "yedi"yi iki kez söylüyor; 7 ikisinde de ekranda) · 6 103,66 · 5 105,92 · 4 106,74 ·
   3 107,66 · 2 108,40 · 1 109,16 → "MUTLU YILLAR!" 110,82 (ortada, büyük) + konfeti sahnesi. Köprünün sayı satırlarında alt yazı yok (çift yazı olmasın).
2. Yazım: "Sağa" tam boyda ğ ile çiziliyor; ğ/ı/ş/ç/ö/ü Fredoka latin-ext ile basılıyor. Harflerin içindeki küçük koyu lekeler (`uretim/yazi_temizle.py`) silindi.
3. Okunurluk: bütün söz satırları aynı puntoda (120 px), uzun satırlar iki satıra bölünür; arkalarında yarı saydam koyu şerit.
4. 00:46-00:47 köpeğin tutarsız göründüğü klip başı atlandı (`klip_bas` 2,0 sn).
5. Son kare simsiyah değil: 1,6 sn kararma, son kare yarı karanlık.
Ayrıca: karaoke kelime geçişlerinde bir karelik boşluk (titreme) giderildi.
Paket 19 (Jingle Bells EN): 00:22-00:28 çalgı arası ikiye bölündü (Pıtır arka planı + çan/kızak yakın plan); başlık ilk kareden tam görünür
(solarak gelmez); "bells; jingle" görünümü leke temizliğiyle düzeldi (metin zaten virgüllü); kapanış kartı koyu şeritli ve ~3,5 sn tam görünür;
finalde son sahne donması giderildi (son satır dans planı, kart el sallama planında).
Kredi: bu düzeltmelerde yalnız Scribe (birkaç kredi).

## Mutlu Yıllar! (Suno bando sürümü) — paket 22 (8 Aralık 2026)
İş metni: `MUTLU_YILLAR_KLIP_IS_METNI.md` (kanal sahibi, 8 Aralık). Yeni görüntü üretilmedi; bu klasörün 15 karesi ve 15 klibi `ses/suno_bando.mp3` ile yeniden kurgulandı.
- Klasör: `video_bando/`. Sıra: `python3 hazirla.py` → `node ../../uretim/yazi.mjs .` → `python3 ../../uretim/yazi_temizle.py .` → `python3 ../../uretim/kurgu.py . sarki mutlu-yillar-hop-hop` → `python3 kapak.py`.
- Ses: özgün dosya 2:05,6; çalgı girişi 16,5 sn sürüyordu, ölçü başından kesildi (12,89. sn; ilk söz artık 3,57. sn'de, iki ölçü giriş kaldı). Sona 2 sn kapanış kartı payı.
  Hız, perde, sıkıştırma yok. Ölçülen tempo 136 BPM (iş metninde 132), ton Si♭ majör. Yükseklik: -14,3 LUFS, tepe -1,7 dBTP.
- Sözcük zamanları: Scribe (özgün dosya, `ham.scribe.json`): 126 sözcük, sözlerle birebir (0 sapma). Zamanlar kesime göre kaydırılıp `sarki.json`a yazıldı.
- Kurgu: sahne geçişleri şarkının vuruşunda (librosa) ve kare ızgarasında; sözler alt bantta, hepsi 120 px, koyu şeritli, kelime kelime yanıyor (uzun satırlar iki satır).
  Başlık "Mutlu Yıllar!" da alt bantta, aynı puntoda (Pıtır'ın üstüne binmiyor).
- Geri sayım: her sayı tek, 380 px, ekranın ortasında (960, 430); sesteki sayının başlangıcında belirir (vuruşa 0,12 sn'den yakınsa vuruşa oturtuldu), bir sonraki gelince silinir.
  10 75,25 · 9 75,87 · 8 76,75 · 7 77,66 · 6 78,79 · 5 79,66 · 4 80,12 · 3 80,54 · 2 81,00 · 1 81,45 → "MUTLU YILLAR!" 82,33 (kesilmiş dosyanın saniyeleri).
  Pencere sahnesi "On" ile, konfeti sahnesi "MUTLU" ile aynı karede açılır; konfeti klibi 4. nakaratın ilk satırında kaldığı yerden sürer.
  "MUTLU YILLAR!" yazısı alt bantta (ortada annenin, Pıtır'ın ve babanın yüzünü kapatıyordu). Sayılar iş metni gereği ortada; pencere sahnesinde annenin yüzünün üstüne geliyor (paket 20'deki gibi).
- Yüz kapatan iki yer değiştirildi: finalde "mutlu yıllar babama," satırı pencere sahnesi yerine sofra sahnesinde; kapanış kartı konfeti yerine üç arkadaşın dans sahnesinde (klibin 2. saniyesinden).
- Bitiş: 1,6 sn yumuşak kararma, son kare yarı karanlık (simsiyah değil).
- Denetim: 29 satırın her biri + başlık + geri sayımın 10 sayısı + sahne sınırları + bitiş kontak sayfasında bakıldı (`uretim/kontrol.py`); 15 klip ayrıca altışar karede tarandı.
- Paket: `buyume/yukleme-paketi/22-mutlu-yillar-hop-hop.mp4` (1:55, 72 MB; kurgu çıktısı 110 MB, crf 23,5 ile sıkıştırıldı), `-kapak.jpg` (konfeti karesi + başlık), `.txt`, `paket.json` (sıra 22).
  Önerilen yayın iş metninde 6 Aralık 18:00'di; video 8 Aralık'ta hazırlandığı için 8 Aralık 18:00 yazıldı, kesin gün kanal sahibinin kararı.
- Kredi: bu oturumda yalnız Scribe (bir döküm). Görüntü ve müzik üretimi yapılmadı.
- `uretim/kurgu.py`ye eklenenler (eski videoları etkilemez, isteğe bağlı alanlar): satır başına `kesim` (sahne geçişini elle verme), `aralar` satırında `klip_bas`, `en_az_hiz`;
  ayrıca sahne geçişleri artık kare ızgarasına yuvarlanıyor (yazı ile sahne aynı karede değişsin). `uretim/yazi.mjs`: `baslik_boy` (başlık puntosu, varsayılan 170).

