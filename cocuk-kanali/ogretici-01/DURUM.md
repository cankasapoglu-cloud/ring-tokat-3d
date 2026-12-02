# Pıtır Soruyor: Kar Nereden Gelir? — üretim durumu

- Senaryo: `senaryo.json` (44 blok, 8 bölüm başlığı, 5 soruluk oyun). Sesler: Deniz (anlatıcı), Zuu (Pıtır), Aras (Bilge Baykuş).
- Konuşma: `ses/` (Scribe denetimi %98,7; 3 satır yeniden üretildi).
- Kareler: `kare/` 42 kare, gözden geçirildi; `o_yagmur` karesine yanlışlıkla Pıtır girmişti, karaktersiz yeniden üretildi (sahneye özel `stil`).
- Klipler: Hailuo 2.3 Fast; `klip_plan.json` (6 / 10 sn; 10,4 sn'den uzun bloklara ana klibin son karesinden devam klibi `__2`, `uretim/devam_klip.py`).
  Hailuo bakiyesi biterse ElevenLabs Veo'ya kendiliğinden geçilmez (`--saglayici=minimax`); önce kanal sahibine sorulur.
- Müzik: `muzik/sakin.mp3`, `muzik/oyun.mp3` (ElevenLabs Music, enstrümantal, Scribe ile vokalsiz doğrulandı).
- Kurgu: `python3 uretim/ogretici_kurgu.py ogretici-01` → `video/ogretici-01.mp4` (hesaplanan süre 8:31).

## Sonuç (2 Aralık 2026)
- Video: `video/ogretici-01.mp4` (8:31, -15 LUFS); paket: `buyume/yukleme-paketi/21-kar-nereden-gelir.*` (iki geçişli 1,3 Mbit/sn, 92 MB; GitHub 100 MB sınırı).
- Son karışımda Scribe ile anlatım denetimi: %97,1 uyum (müzik konuşmayı örtmüyor).
- Hailuo bakiyesi 21 devam klibinin 10'unda bitti; kanal sahibinin onayıyla kalan 18 klip ElevenLabs Veo 3.1 Fast ile üretildi.
- Hatalı bulunup yeniden üretilen klipler: o_sincap (kuyruk sincap kuyruğuna dönüşüyordu), o_kar_yagar, o_eve, o_bahar (yüz kayboluyordu), o_kagit_katla (yüz bozuluyordu), o_kar_yeme (kartopu pembeleşiyordu), o_kagit_kes (makas yüze yakın).
- o_kartanesi ve o_kristal kareden yavaş yakınlaşma (klipte kamera kayıyordu; sayma rakamları kolların üstünde kalsın diye).
