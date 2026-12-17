# Hailuo site işi: sonuç

19 klibin 19'u üretildi, filigransız indirildi ve `klip/` klasörüne kondu. Üretilemeyen klip yok.

## Ayarlar

- Model: Hailuo 2.3, görselden videoya (yalnız başlangıç karesi)
- Çözünürlük ve süre: 1080p, 6 sn
- Dosyalar: 1920x1080, 24 fps, 5,88 sn, h264, ses akışı yok
- İstem iyileştirme (Enable Optimization): AÇIK. Tek istisna i_santiye'nin ilk üretimiydi; o üretim kapalıyken yapıldı, bozuk çıktı ve kullanılmadı.

## Kredi

- Klip başına 80 kredi. İş tarifindeki 60 / 1.500 sınırı, kanal sahibinin onayıyla yükseltildi (yeni toplam üst sınır 2.000).
- Toplam 22 üretim, 1.760 kredi (19 klip + 3 yeniden üretim)
- Başlangıç 10.500, kalan 8.740

## Yeniden üretilenler (birer kez)

- **i_santiye:** ilk üretim bozuktu, ikincisi temiz.
- **i_mik_zemin:** ilk üretimde kamyon 4,8. saniyeden sonra biçim değiştiriyordu, ikincisi temiz.
- **i_doz_duz:** ilk üretimde Pıtır şeridin arkasından çıkıp çukura atlıyordu. Kanal sahibinin onayıyla, istem de değiştirilerek yeniden üretildi; ikincisinde çukura girmiyor.
  Kullanılan istem: "The kitten stays in place behind the striped barrier with both feet on the ground; he spreads his arms, turns his head left and right admiring the flat ground, then claps his paws happily; the bulldozer lowers its blade a little." (sonuna ortak ek)

## Denetim

Her klipte dosya bütünlüğü, süre, ilk görüntünün kareyle benzerliği (SSIM) ve saniyede 2 karelik döküm incelendi; şüpheli yerlere yakın planla bakıldı. Klipler baştan sona oynatılarak izlenmedi.

| Klip | SSIM | Sonuç | Not |
|---|---|---|---|
| i_baret | - | geçti | |
| i_santiye | 0,942 | geçti | 2. üretim |
| i_eks_gelis | 0,970 | geçti | |
| i_eks_kaz | 0,967 | geçti, notlu | Makine tam tur dönüyor; 4,5. sn civarında kova kısa süre ters bakıyor ve önde toprak yığını beliriyor |
| i_eks_cukur | 0,936 | geçti | |
| i_kam_gelis | 0,957 | geçti | |
| i_kam_yukle | 0,970 | geçti | |
| i_kam_bosalt | 0,960 | geçti | |
| i_doz_gelis | 0,970 | geçti | |
| i_doz_it | 0,961 | geçti, notlu | Egzozdan duman çıkıyor; sonda dozer kameraya yaklaşıp soldan kadraj dışına taşıyor |
| i_doz_duz | 0,954 | geçti, notlu | 2. üretim; Pıtır şeridin arkasında yürüyor, yaklaşık 4. sn'den sonra şeridin ucunu biraz geçip çukurun kenarına yakın durarak alkışlıyor. Dozer bıçağını çukura indiriyor, sonda toz kalkıyor |
| i_mik_gelis | 0,962 | geçti, notlu | Kamyon dönüp Pıtır'a yaklaşıyor, oluk arkada kalıp görünmez oluyor |
| i_mik_dok | 0,971 | geçti | Tamburun dönüşü belirgin değil |
| i_mik_zemin | 0,970 | geçti | 2. üretim; kamyon kabini solda kalarak geri geri sağa çıkıyor, sonda ön kısmı hâlâ kadrajda |
| i_vinc_gelis | 0,981 | geçti | |
| i_vinc_kaldir | 0,982 | geçti | |
| i_vinc_yerles | 0,979 | geçti | Vincin kolu da kancayla birlikte kalkıyor |
| i_park | 0,968 | geçti | |
| i_hepsi | 0,949 | geçti, notlu | Kepçenin kolu yükselip kovası kameraya dönüyor |

## Karar bekleyen

Yok.
