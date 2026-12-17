# Şarkı klibi üretim betikleri

Bir şarkı klibi için bir klasör açılır (örnek: `banyo-sarkisi/`) ve içine iki dosya yazılır:

- `sozler.json`: başlık, bölümler (satırlar, süre, her satırın sahnesi ve ekran yazısı), ekran yazılarının metin ve renkleri.
- `sahneler.json`: her sahnenin resim tarifi (`prompt`) ve hareket tarifi (`video`), ortak stil ve referans resimler.

Sıra (komutlar `cocuk-kanali/` içinden):

```bash
python3 uretim/sarki_uret.py <klasör> deneme_1 en+     # şarkı (en+ = sozler.json'daki ek_stil eklenir, en = yalnız ortak stil)
python3 uretim/soz_denetle.py <klasör> deneme_1        # sözleri yazıya döküp söz dosyasıyla karşılaştırır
python3 uretim/kare_uret.py <klasör> <ilk sahne>       # önce ana kare (öbür karelerin referansı olur)
python3 uretim/kare_uret.py <klasör> hepsi             # kalan kareler
python3 uretim/klip_uret.py <klasör> hepsi             # karelerden 6 saniyelik klipler
node uretim/yazi.mjs <klasör>                          # ekran yazıları (şeffaf PNG)
python3 uretim/kurgu.py <klasör> deneme_1 <çıktı adı>  # video (1080p); kesimler sözcük zamanlarından çıkar
python3 uretim/kontrol.py <video> <çıktı.jpg> [saniyeler]   # kontrol sayfası
```

Kurgu için isteğe bağlı alanlar (8 Aralık 2026, `hop-hop-yeni-yil/video_bando/hazirla.py` örnek): bölümde `kesim: [sn | null, ...]` satırın sahne geçişini elle verir
(ör. geri sayımdan konfetiye tam "MUTLU" anında); `aralar` satırında `klip_bas`; `en_az_hiz` (varsayılan 0,85) uzun sahnede sonda donma olmasın diye düşürülebilir;
`baslik_boy` başlık puntosu (yazi.mjs, varsayılan 170). Sahne geçişleri kare ızgarasına yuvarlanır; `zamanli` yazılar aynı kareye verilirse sahneyle birlikte değişir.
Dikey Shorts (8 Aralık 2026): `python3 uretim/shorts.py buyume/yukleme-paketi/shorts/shorts.json [ad ya da no]`. Uzun videonun kurgusundan bir satır aralığını
1080x1920 kurar (önceki Shorts düzeni: bulanık zemin + ortada 1080x1150 net alan); sözler alt bantta karaoke, `zamanli` yazılar (rakamlar) üst bantta.
Gövde `kurgu.py --yazisiz` ile çıkar (yazısız 16:9 + `<çıktı>.kurgu.json`). Sahne sahne çerçeve (kaydırma ya da geniş plan) tarif dosyasındaki `cerceve` alanında. Kredi harcamaz.
Hazır görüntüyle başka bir kayda klip kurmak için: Scribe dökümü → `hazirla.py` benzeri bir betik (`sarki.mp3`, `sarki.json`, `sozler.json` üretir) → yazi.mjs → yazi_temizle.py → kurgu.py.

Bilinen sınırlar:

- ElevenLabs hesabı aynı anda en çok 2 şarkı isteğine izin veriyor.
- MiniMax dakikalık istek sınırı var; `klip_uret.py` sınıra takılınca bekleyip yeniden dener. Aynı anda birden çok klasör çalıştırılabilir.
- Var olan kare ve klipler yeniden üretilmez; yenilemek için dosya silinir (klipte `klip/gorevler.json` içindeki kayıt da).
- Nesnelerin üstüne etiket (rakam, ad) konacaksa o satırda `efekt` "kare" ya da "duz" olmalı; konumlar 1920x1080 üzerinden verilir.

Klip sağlayıcısı (`klip_uret.py --saglayici=oto|minimax|eleven`):

- `oto` (varsayılan): önce MiniMax Hailuo (klip başına yaklaşık 0,19 dolar); bakiye bitince kendiliğinden ElevenLabs video modeline geçer.
- `eleven`: ElevenLabs video (varsayılan model Veo 3.1 Fast, 6 sn, 720p, sessiz). 23 Kasım 2026 ölçümü: klip başına yaklaşık 3.600 kredi. 16 klipli bir video yaklaşık 58.000 kredi tutar; Hailuo'ya göre çok pahalıdır.
- Hesapta ByteDance (Seedance) modelleri kapalı: "model_access_denied"; açtırmak için ElevenLabs desteğine yazmak gerekiyor.
- Kredi tasarrufu: sozler.json içinde satırın `efekt` değeri "kare+" yapılırsa o satır klip üretmeden, yavaş yakınlaşan duran kareyle kurulur.
- Video modeli bazen sahneye kendiliğinden yazılı ambalaj ya da marka benzeri nesne ekliyor; kliplerin kenarlarına bakılmalı (bkz. Diş Fırçalama: üç klip yeniden üretildi).
- Model klibin sonunda hareketi bitirip durabiliyor; kurgu son sahnede klibin yalnız ilk 4,4 saniyesini kullanır (`son_klip_sn` ile değişir).
- Ölçülen örnek (23 Kasım, Orman Hayvanları): 16 kare, 7 klip ve yeniden üretilen 1 klip, 2 şarkı denemesi = toplam 42.600 kredi. Bu videonun gönderim notundaki "yaklaşık 28.000" tahmini yanlıştı; doğrusu budur.
- Aynı video sahibinin isteğiyle tümü hareketli hâle getirildi (9 klip daha): toplam yaklaşık 75.000 kredi. ElevenLabs kredisi aylık 610.000; 21 Aralık 2026'da yenileniyor.
- Ölçülen örnek (23 Kasım, Oyuncakları Toplama; klipler Hailuo ile): 17 kare ve 4 şarkı denemesi = 17.100 kredi; 16 klip = yaklaşık 3 dolar. Bütün sahneler hareketli.

## Müzik çeşitliliği (29.11.2026'dan itibaren KALICI KURAL)

İzleyici eleştirisi: "Birkaç videoya girdim, aynı melodi." Nedeni: bütün şarkılar aynı sabit stille (coşkulu, 130 BPM, kadın vokal) üretildi.

1. **Müzik kimliği zorunlu.** Her yeni şarkının `sozler.json` dosyasına `muzik` alanı yazılır:
   `{"tur": "vals", "tempo": 96, "ton": "majör", "olcu": "3/4", "solist": "erkek", "imza_calgi": "accordion", "kanca": "soru-cevap"}`
   - tur: marş, vals, 6/8 salınım, kalipso, country, rock'n'roll, ninni, türk halk-pop, denizci, disko, bossa, bando, a cappella koro
   - tempo 80-150; ton majör/minör; olcu 2/4, 3/4, 4/4, 6/8; solist kadın, erkek, çocuk, düet, koro; imza çalgı serbest (İngilizce yazılır, modele gider)
   - `sarki_uret.py` tür, tempo, solist ve çalgıyı bu alandan kurar; sabit stil kümesi yalnız dil, telaffuz ve kalite satırlarını taşır.
   - Bölüm süreleri (`sure_ms`) seçilen tempoya göre hesaplanır: bir ölçü = vuruş sayısı × 60000 / tempo ms.
   - `python3 uretim/sarki_uret.py <klasör> deneme_1 en+ --kuru` yalnız planı yazar (kredi harcamaz); önce buna bakılır.
2. **Tekrar yasağı.** `cocuk-kanali/muzik_kaydi.json` (okunur hâli `MUZIK_KAYDI.md`): yeni şarkı son 5 şarkıyla aynı tür+solist birleşimini kullanamaz,
   tempo farkı en az 15 BPM olmalı. `sarki_uret.py` bunu kendisi denetler ve durur (`--zorla` yalnız bilinçli istisna için).
   Şarkı seçildikten sonra kayda eklenir.
3. **Benzerlik denetimi.** Seçilen şarkı: `python3 uretim/benzerlik_denetle.py yeni <klasör>/deneme_N.mp3` (yerel, kredisiz).
   Yayınlanmış şarkılarla ezgi uzaklığı ölçülür; en yakın şarkı eşiğin altındaysa (çıkış kodu 2) yeni tohum ya da yeni kimlikle yeniden üretilir.
   Yayınlanan her şarkıdan sonra `python3 uretim/benzerlik_denetle.py paket` yeniden çalıştırılır (eşik ve rapor güncellenir).
4. **Melodi kancası.** Sözlerde her şarkıda farklı bir kalıp: soru-cevap, sayma, el çırpma bölümü, yankı ("tekrar et"), hızlanan son nakarat… `muzik.kanca` alanına yazılır.

## Görsel istem kuralı (8 Aralık 2026, yükleme oturumu kararı)
Yeni bölümlerin kare istemlerine şunlar eklenir: "no wreaths, no ribbons, no bows, no string lights, no fairy lights". Pıtır'ın kıyafeti tek ana kareye sabitlenir
(kırmızı bere + kırmızı atkı; ek giysi yalnız senaryo isterse). Gündüz sahneleri için stil satırındaki "winter evening / night-blue sky" ifadesi gündüz sürümüyle değiştirilir.

## Kapanış yazısı (10 Aralık 2026)
Yeni videolarda `hazirla.py` içinde kapanış yazısı tanımlanır: `yazilar["kapanis"] = ["<Şarkı adı> / Abone olun: DuDeK Stüdyo", "altin"]`.
Yazı anne babaya dönüktür; Pıtır'a ya da şarkıya "abone ol" dedirtilmez. Gerekçe ve sınırlar: `buyume/BUYUME-PLANI.md` 7. bölüm. Yayınlanmış videolar bunun için yeniden kurulmaz.

## Soru Shorts'u (13 Aralık 2026, deneme)
`soru_shorts.py`: eldeki şarkı kliplerinden tek soruluk dikey Shorts kurar (Pıtır sorar, anlatıcı yanıtlar; üstte soru kartı, altta etiket).
Yeni görüntü üretmez; yalnız seslendirme kredi harcar (harf başına yaklaşık 1). Tarif ve çıktılar: `buyume/yukleme-paketi/shorts/soru/` (`soru.json`, `SORU-SHORTS.txt`).
- `python3 uretim/soru_shorts.py ses <tarif.json> [ad]`: seslendirir ve her satırı yazıya döküp metinle karşılaştırır. "SORUN" çıkan satırda farkın yalnız yazım mı (sayı, kesme işareti) yoksa yanlış okuma mı olduğuna bakılır.
- `python3 uretim/soru_shorts.py kur <tarif.json> [ad]`: videoyu kurar (ses -14 LUFS, müzik konuşmanın 17 LU altında).
- Pıtır sesi "c" harfini bir kez "k" okudu ("canına" -> "kanına"); Pıtır'ın satırları kısa tutulur ve denetimde bu tür sözcüklere bakılır.
- Etiket bir sahnede yüzü örtüyorsa o sahneye beşinci öğe olarak etiket y'si verilir (örnek: `["k2b", 0.52, null, 1.0, 905]`).
- Soru kartını `soru_kart.mjs` çizer (sarı zemin, lacivert, çerçevesiz yazı). `yazi.mjs`'nin "beyaz" rengi kullanılmaz: beyaz dolgu ile beyaz iç çerçeve birleşip harflerin içini dolduruyor, telefonda bulanık görünüyor (sahibinin 13 Aralık uyarısı).
- ElevenLabs'in hizalama zamanı (eleven_v3, duygu etiketiyle) ilk sözcükte 0,1-0,5 sn geç kalabiliyor. Ses bu zamana göre kırpılırsa sözcüğün başı kesilir ("Mars!" hiç duyulmadı). `soru_shorts.py` sözün başını ve sonunu sesin kendisinden ölçer (`ses_sinir`); hizalamayı yalnız satır içi sözcük sırası için kullanır. Sesi hizalamaya göre kırpan başka bir araç yazılırsa aynı ölçüm kullanılmalı.
- Bitmiş videonun sesi de yazıya dökülüp metinle karşılaştırılır (satır tek başına doğru çıksa bile kurguda başı kesilmiş olabilir).

## Şarkısız kısa bölüm (17 Aralık 2026, `ogretici-02` İş Makineleri)
- Seslendirme: `python3 uretim/ogretici_ses.py <klasör>` (üretir, Scribe ile denetler; `senaryo.json` içinde `tts_metni` ile satıra özel etiketli metin). Anlatıcı sesi cümle sonundaki
  "dozer"i, Pıtır sesi cümle başındaki "Baretimi"yi bozdu; tek sözcüklük ünlemler ("Taşı, taşı, taşı!") da bozulabiliyor: satır yeniden yazılır ya da doğru çıkana dek yeniden üretilir.
- Kurgu: `ogretici_kurgu.py` yeni seçenekler: `acilis_sure`, `baslik_y`, `tek_muzik`, blokta `efekt` (ses efekti), `--durgun` (klipsiz kareli ön izleme; sahibine taslak olarak gönderilir).
  Aynı klip başka blokta yeniden kullanılabilir (özet blokları r1-r5).
- Kare sırası: karakterin kıyafetli ana karesi → her nesnenin (makinenin) ana karesi → kalan kareler bu ikisine referansla. Model boş sahneye kendiliğinden nesne ekleyebiliyor; istemde "no vehicles…" denir.
- Klip kaynağı kararı kanal sahibinindir (Hailuo API bakiyesi boşsa sorulur). Hailuo SİTE kredisi API'den kullanılamaz; sitede üretim sahibinin bilgisayarındaki Claude oturumuna
  iş tarifiyle verilir (örnek: `ogretici-02/HAILUO-SITE-ISI.md`), gelen klipler `python3 uretim/klip_denetle.py <klasör> <sayfa.jpg>` ile denetlenir (ilk görüntü kareyle eşleşiyor mu).
