# Pıtır Soruyor: Kar Nereden Gelir? — üretim durumu

- Senaryo: `senaryo.json` (44 blok, 8 bölüm başlığı, 5 soruluk oyun). Sesler: Deniz (anlatıcı), Zuu (Pıtır), Aras (Bilge Baykuş).
- Konuşma: `ses/` (Scribe denetimi %98,7; 3 satır yeniden üretildi).
- Kareler: `kare/` 42 kare, gözden geçirildi; `o_yagmur` karesine yanlışlıkla Pıtır girmişti, karaktersiz yeniden üretildi (sahneye özel `stil`).
- Klipler: Hailuo 2.3 Fast; `klip_plan.json` (6 / 10 sn; 10,4 sn'den uzun bloklara ana klibin son karesinden devam klibi `__2`, `uretim/devam_klip.py`).
  Hailuo bakiyesi biterse ElevenLabs Veo'ya kendiliğinden geçilmez (`--saglayici=minimax`); önce kanal sahibine sorulur.
- Müzik: `muzik/sakin.mp3`, `muzik/oyun.mp3` (ElevenLabs Music, enstrümantal, Scribe ile vokalsiz doğrulandı).
- Kurgu: `python3 uretim/ogretici_kurgu.py ogretici-01` → `video/ogretici-01.mp4` (hesaplanan süre 8:31).
