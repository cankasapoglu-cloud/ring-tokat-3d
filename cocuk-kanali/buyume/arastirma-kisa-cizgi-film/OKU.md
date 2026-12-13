# Kısa çizgi film ve Shorts araştırması (13 Aralık 2026)

Soru (kanal sahibi): şarkı olmayan 2 dakikalık çizgi filmler (astronot ve gezegenler, iş makineleri, meslekler), dikkat çekici Shorts'lar ve ana sayfa önerilerine girmek için ne yapılabilir?

Yöntem: 38 Türkçe aramanın YouTube ilk sayfası (`sorgular.json`, `sonuc.json`, `ozet.csv`), ilk 10'lardaki 169 kanalın abone sayısı (`kanal-aboneleri.json`),
öne çıkan 10 küçük kanalın Videolar ve Shorts sekmeleri (`ornek-kanallar.json`, `ornek-shorts.json`). Oturum açmadan, tek gün, Türkiye ayarıyla.
Arama hacmi ve izlenmenin kaynağı (arama mı, öneri mi, reklam mı) dışarıdan görülemez. Araçlar: `ayikla.py`, `ozet.py`, `ornek_kanal.py`.

## Ne görüldü

**Konular (ilk 10 sonuç).**
| Konu | İlk 10'un ortanca izlenmesi | 10 binden az aboneli kanal |
|---|---|---|
| iş makineleri, kepçe, ekskavatör, inşaat araçları | 1,7-8,3 milyon | 1-3 |
| traktör çizgi film | 375 bin | 5 |
| gezegenler çizgi film / uzay çizgi film | 2,4-3,0 milyon | 0-1 |
| gezegenleri tanıyalım / güneş sistemi çocuklar için | 300-355 bin | 3-4 |
| meslekler çizgi film / çocuklar için | 0,5-1,7 milyon (çoğu şarkı) | 1-3 |
| meslekleri tanıyalım okul öncesi | 138 bin | 4 |
| doktor / pilot / astronot ne iş yapar | 700-1.000 | 8-9 |

**Küçük kanal örnekleri.**
- Dodo Çocuk Kulübü (5.730 abone, 55 video): araç ve iş makinesi videoları. 2:23'lük "İş Makineleri Futbol Sahasında" 2 ayda 3,9 milyon; 3:16'lık "Kepçe Şarkısı" 6 ayda 7,5 milyon; 1:28'lik "Kepçe Kaz Kaz Kaz" 3 ayda 764 bin. Son videoları 6-10 bin. Çoğu şarkılı.
- Çizgistan TV (1.710 abone): tek büyük videosu iş makineleri (8:39, 3 ayda 545 bin); öbürleri 200 ile 15 bin arası.
- Pomçik ve Bombik (113 abone): iş makineleri videoları 35 bin ve 11 bin; öbür videoları 500'ün altında.
- Çınar Land TV (1.500 abone, yaklaşık 3 aylık): şarkısız, 4-8 dakikalık hayvan kurtarma öyküleri; bir ayda 361 bin, 215 bin, 88 bin, 66 bin; son videoları 1,6-13 bin.
- Öğretmenimin Sesi (2.640 abone): "neden / nasıl" anlatımları; uzun videoları onlarca ile 4 bin arası ("Kar Nasıl Oluşur?" 4 haftada 4,1 bin).
- Öznur'la Okul Öncesi (3.830 abone): öğretmene dönük 10 dakikalık dersler, belirli gün ve haftalar; birkaç günde 1-25 bin.

**Shorts (kanalın Shorts sekmesinin ilk sayfası).**
| Kanal (abone) | Ortanca | En çok izlenen |
|---|---|---|
| DuDeK Stüdyo (29) | 5 | 15 |
| Pomçik ve Bombik (113) | 136 | 1.000 |
| Kısa Çizgi Film (231) | 938 | 162 bin: "Minik Kedi Oyuncaklarını Topluyor"; 13 bin: "Doktor Ne Yapar?" |
| Öğretmenimin Sesi (2.640) | 571 | 156 bin: "Astronotlar Ne Yer?"; 44 bin: "Astronotlar Nasıl Uyur?" |
| Kokonat Çocuk Şarkıları (2.970) | 5.200 | 607 bin: "İnşaat Taşıtları"; 265 bin: "Dinozor Macerası" |
| Dodo Çocuk Kulübü (5.730) | 1.000 | 12 bin: "Yıkanma Zamanı, İş Makineleri" |

## Çıkarımlar (kanıt değil)
- Abone sayısı izlenmeyi belirlemiyor: 5.730 aboneli kanalın 7,5 milyon izlenen videosu var. Bu türde izleyen çok, abone olan az.
- Üç fikirden talebi en yüksek olan iş makineleri; küçük kanalları yukarı taşıyan konu da bu. İzleyicisi daha çok 2-5 yaş.
- Uzay ve mesleklerde uzun videoya talep sınırlı; ama tek soruluk Shorts'lar ("Astronotlar ne yer?", "Doktor ne yapar?") küçük kanallarda on binleri, yüz binleri görmüş.
- Bizim Shorts'larımız 113 aboneli kanalın bile çok altında; fark kanalın küçüklüğü değil. Bizimkiler şarkının ortasından kesit ve başlıkları şarkı adı; öne çıkanlar tek soruyu ya da tek konuyu baştan söyleyen, kendi başına anlaşılır videolar.
- Ana sayfa önerisi için ayar yok: YouTube'a göre ana sayfa izleyicinin geçmişine ve videoyu görenlerin tepkisine (tıklama, izleme süresi, memnuniyet) dayanıyor [kurallar-3]. Bizim elimizdeki kollar: konu, kapak ve başlık, ilk saniyeler, seri düzeni.

## Bilinmeyenler
- Öne çıkan Shorts'ların "çocuklara özel" işaretli olup olmadığı dışarıdan görünmüyor.
- YouTube bizim Shorts'ları akışta gösteriyor mu: Studio'daki "Shorts akışında gösterildi" rakamı gerekir (10 Aralık'ta yükleme oturumundan istendi, cevap gelmedi).
- Örnek kanalların izlenmesinde reklamın payı bilinmiyor.
- YouTube'un çocuk Shorts'ları rehberi (PDF) açılamadı; yalnız arama özeti okundu: sağlam başlangıç, kendi başına anlaşılır kısa bilgi, anlatımı görüntünün taşıması, tutarlılık; ağır ticari ve yanıltıcı içerikten kaçınma.

## Öneri (karar sahibinin)
1. Önce ucuz deneme: eldeki İtfaiye, Gezegenler ve Tren görüntülerinden tek soruluk üç Shorts (yeni görüntü yok, yalnız seslendirme). İki hafta sonra izlenmelere bakılır.
2. Tutarsa: bölüm başına üç soruluk, yaklaşık 2 dakikalık çizgi film; her soru ayrıca Shorts olur, beş bölüm 10 dakikalık derlemeye girer. İlk konu iş makineleri.
3. Başka kanalların karakterleri, adları ve senaryoları kopyalanmaz; konu ortak, anlatım bizim.
