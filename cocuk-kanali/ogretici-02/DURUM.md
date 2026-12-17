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
  Kanal sahibine üç yol soruldu (ElevenLabs Veo / Hailuo site kredisi / API'ye bakiye). Cevabı (17 Aralık, aynen): "Hailuo nun 10500 kredisini kullanma iznin var gerekli girişleri yap".
  Site kredisi API'den kullanılamıyor (ayrı cüzdan); üretim oturumu siteye giremiyor. Bu yüzden iş, sahibinin bilgisayarındaki Claude oturumuna verildi:
  `HAILUO-SITE-ISI.md` (19 sahne, ayarlar, kredi sınırı 1.500, yapılmayacaklar, teslim). Bilgisayar oturumu: "DuDeK – Hailuo klip üretimi (İş Makineleri)"
  (session_015utHQ6QG9GoA8UTcM1nvwt; ortam "Yapay Zeka Motoru" köprüsü). Sahibi orada da onayladı; oturum kareleri `D:\GelistirmeAraclari\gecici\hailuo-ogretici-02` klasörüne çekti.
  17 Aralık 16:49 UTC: Chrome'da hailuoai.video site izni zamanında onaylanmadığı için durdu; sahibinin bilgisayar başında o oturuma "buradayım" yazıp izni onaylaması bekleniyor.
  Klipler gelince: `python3 uretim/klip_denetle.py ogretici-02 <sayfa.jpg>` (ad karışıklığı ve süre denetimi) → `python3 uretim/ogretici_kurgu.py ogretici-02 --yazi --yeniden` → paket 23.
  Site bedeli (Hailuo'nun kendi sayfası): Hailuo 2.3 768p 6 sn 25 kredi, 1080p 6 sn 50 kredi; üyelik kredisi aylık, devretmiyor (üçüncü taraf kaynak; sitede doğrulanmalı).
- Harcanan (17 Aralık, klipler hariç): yaklaşık 15.000 ElevenLabs kredisi (20 kare + kapak karesi, sesler, müzik, efektler, denetimler).
