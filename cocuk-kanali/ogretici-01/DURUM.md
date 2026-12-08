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

## Seslendirme yenilendi (3 Aralık 2026) — kanal sahibi onayladı
- Eski sesler (multilingual_v2: Deniz / Zuu / Aras) beğenilmedi: Pıtır tekdüze ve yavaş (tonlama 2,7 yarım ton, 3,5 hece/sn).
- Yeni: model eleven_v3 + duygu etiketleri; anlatıcı Derya (NNn9dv8zq2kUo7d3JSGG), Pıtır Michael Mouse (dfZGXKiIzjizWtJ0NgPy), Bilge Baykuş Emin (j9K9HnBcmgA6xNWqjlX0).
- Denenip elenenler ve nedenleri: Emma Kids Educator (Derya'yla aynı perde, benzerlik 0,89), kedi tasarımları (33 satır testinde doğruluk %71-79), Gigi/Gözde/Nihat vb. (kulak testi).
- Kural: yeni karakter sesi seçerken diğer seslerle perde farkı ve benzerlik (resemblyzer) ölçülür; tüm satırlarla doğruluk testi yapılır (`ses_denetle.py`).
- Süre 9:13; paket 21 yenilendi (92 MB). Oyundaki "Kar!" cevabı "Kar yağar!" oldu.

## Kalite taraması düzeltmeleri (8 Aralık 2026, yükleme oturumunun 48 bulgusu) — paket 21 yenilendi, 9:33
A) Bilgi: kar tanesi "yıldız gibi olanların altı kolu vardır" (b20, q4, b30); kâğıt "ikiye, sonra üçe" katlanıyor (e1) → 6 kol ile tutarlı; çorba buharı
   "Çok yakın! … beyaz duman, havada soğuyup minicik damlacık olan buhardır. Asıl su buharını göremeyiz." (b09); "su da soğukta donar" (b25), "Buluttaki su soğukta donar" (b16);
   "çok yukarılara" (b10). Değişen 13 satır aynı seslerle (Derya, Michael Mouse, Emin) yeniden üretildi; anlatım doğruluğu %98,3.
B) Görüntü-söz: o_yagmur gri bulut ve görünür yağmur; o_kardanadam_gunes ve o_bulut_soru gündüz-güneşli (gece/yıldız yok); b24 başına 2,5 sn eriyen buz ara görüntüsü (o_eriyor, `on_klip`);
   q5 yeni kare o_kar_eriyor (tabakta eriyen kar), "ERİR, SU OLUR" üstte, tabağa binmiyor.
C) Yazılar: "MASADAKİ mi, / BUZLUKTAKİ mi?" tek yazı, iki satır, sol altta; su döngüsü zinciri "GÜNEŞ → BUHAR → BULUT → KAR" alt bantta söylenen sözcükle büyüyor
   (önceki sözcük-dizin kayması düzeldi); GÜNEŞ / SU BUHARI / KAR boş gökyüzünde, Pıtır'ın başına binmiyor; "6 KOL" kar tanelerinin üstünde. Sayma 1-6 doğru (3 yerinde 5 görülmedi).
D) Karakter: ikinci kedi = Pıtır'ın annesi; b22'de adıyla tanıtılıyor ("Pıtır'ın annesi…"); o_buz, o_buzluk, o_kagit_kes kâğıt katlama sahnesindeki anne tasarımıyla (anne_ref.png) yeniden üretildi.
   o_kus'ta anne yok, kardinal yerine kızılgerdan ve büyük baştankara. g2'de elde beliren nesne aralığı kesildi (`klip_atla`). o_kardan_adam_yap baykuş esas tasarımla yeniden.
   o_buz yeniden üretildiği için bere kaybolması da gitti.
E) Güvenlik: b25 başına "Buzluğu her zaman bir büyüğümüzle birlikte açıyoruz."; e2 "Bir büyüğümüzle birlikte, çocuk makasıyla keselim."; makas sahnesi mavi çocuk makası, el masada.
F) Gündüzden geceye geçiş (b20a → b20b) yumuşak kararmayla. Diğer tempo önerileri uygulanmadı (süre 9:33).
G) o_giyin'deki bot ve eldiven bırakıldı: anlatım "bere, atkı, eldiven ve bot" diyor; kareler arasında tutarlı (6:18-6:22 karşılığı tarandı, bozulma görülmedi).
Klip: 15 yeni klip ElevenLabs Veo 3.1 Fast ile (MiniMax bakiyesi hâlâ boş); o_kar_eriyor__2 karın geri gelmesi yüzünden atıldı. Kare: 10 yeni.
