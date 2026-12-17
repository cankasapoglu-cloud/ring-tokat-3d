# Pıtır Soruyor: İş Makineleri Ne İş Yapar? — üretim durumu

Kanal sahibinin 13 Aralık fikri (2 dakikalık, şarkısız çizgi film; iş makineleri). 17 Aralık 2026'da başlandı.

- Senaryo: `senaryo.json` (24 blok; beş makine × üç blok + özet + son). Sesler: anlatıcı Derya, Pıtır Michael Mouse (eleven_v3). Araç: `uretim/ogretici_ses.py ogretici-02`.
  Bozuk okunup yeniden yazılan satırlar: "Baretimi taktım" ("Paritimi" duyuldu) → "Sarı baretim başımda!"; "Taşı, taşı, taşı!" ("Taşşş") → "Haydi kamyon, taşı, taşı!";
  "Vinç kaldırdı!" (baştaki V düşüyordu) → "Ve vinç kaldırdı!"; "Pıtır'ın yeni sorusunda…" ("Peter'ın") → "Pıtır yeni bir soruyla geri gelecek. Görüşmek üzere!".
  Anlatıcı "dozer" sözcüğünü cümle sonunda bozabiliyor ("dozaj"); b09_1 ve r3_0 doğru çıkana dek yeniden üretildi. Her satır Scribe ile doğrulandı.
- Kareler: `kare/` 19 kare (`sahneler.json`). Sıra: `i_baret` (Pıtır'ın baret + yelek ana karesi) → beş `*_gelis` karesi (makinelerin ana kareleri) → kalanlar bu karelere referansla.
  Yeniden üretilen: `i_baret` (ilkinde arkaya kendiliğinden sarı kamyon ve ekskavatör eklendi), `i_vinc_kaldir` (kaydırak öbür karelerdekinden farklıydı).
  Makine renkleri: ekskavatör sarı, damperli kamyon kırmızı, dozer turuncu, beton mikseri mavi-beyaz, vinç yeşil. Makinelerde yüz yok, kabinde kimse görünmüyor.
- Müzik: `muzik/santiye.mp3` (ElevenLabs Music, 140 sn, sözsüz; Scribe ile doğrulandı). Ses efektleri: `efekt/` (yedi kısa efekt; tarifleri `efekt/tarifler.json`).
- Kurgu: `python3 uretim/ogretici_kurgu.py ogretici-02 --yazi` → `video/ogretici-02.mp4` (2:13). `--durgun`: klipsiz, kareli ön izleme.
- Kapak: `kapak/` (ayrı kare + yazı) → `buyume/yukleme-paketi/23-is-makineleri-kapak.jpg`.
- Klipler: 19 klip gerekiyor (6 sn). 17 Aralık'ta Hailuo API bakiyesi boş ("insufficient balance"; deneme para harcamadı).
  Kural (ogretici-01'den): ElevenLabs Veo'ya kendiliğinden geçilmez; kanal sahibine soruldu (Veo / Hailuo site kredisi / API'ye bakiye), cevabı bekleniyor.
- Harcanan (17 Aralık, klipler hariç): yaklaşık 15.000 ElevenLabs kredisi (20 kare + kapak karesi, sesler, müzik, efektler, denetimler).
