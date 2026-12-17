# Hailuo sitesinde klip üretimi (İş Makineleri bölümü, 19 klip)

Bu dosya, kanal sahibinin bilgisayarındaki Claude oturumu içindir. Üretim oturumu (bulut) Hailuo sitesine giremez; site kredisi yalnız oturum açık tarayıcıdan kullanılabilir.

**Kanal sahibinin sözü (17 Aralık 2026, üretim oturumuna yazdı, aynen):** "Hailuo nun 10500 kredisini kullanma iznin var gerekli girişleri yap"

## İş
`cocuk-kanali/ogretici-02/kare/` içindeki 19 karenin her birinden, hailuoai.video sitesinde (kanal sahibinin Chrome'unda oturum açık hesap) **görselden videoya** 6 saniyelik bir klip üretmek, indirmek, aşağıdaki adla kaydetmek ve dala göndermek.

## Ayarlar (hepsinde aynı)
- Video → Görselden videoya (Image to Video); ilk kare olarak ilgili PNG yüklenir.
- Model: **Hailuo 2.3** (yoksa Hailuo 2.3-Fast). Süre: **6 sn**. Çözünürlük: **1080p** (seçilemiyorsa 768p). Hepsinde aynı model ve çözünürlük kullanılır.
- İstem: aşağıdaki İngilizce metin aynen yapıştırılır (çevrilmez, kısaltılmaz). Ses/müzik seçeneği varsa kapalı.
- Filigransız indirilir.

## Kredi sınırı
- İlk üretimden ÖNCE düğmede yazan kredi bedeli okunur. Beklenen: 1080p 6 sn için klip başına yaklaşık 50 (768p için 25) kredi; 19 klip yaklaşık 950 kredi.
- Klip başına bedel 60 krediyi geçiyorsa ya da bu işin toplamı **1.500 krediyi** geçecekse üretim yapılmaz; durulur ve kanal sahibine sorulur.
- Bozuk çıkan klip en çok bir kez yeniden üretilir.

## Yapılmayacaklar
- Abonelik, ödeme, kredi satın alma, hesap ayarları: dokunulmaz. Sitede başka araç kullanılmaz.
- Site oturumu kapanmışsa şifre yazılmaz; kanal sahibinden oturumu kendisinin açması istenir.
- YouTube'a, kanala ve başka hesaplara dokunulmaz. Bu iş yalnız klip üretmektir.

## Her klipten sonra denetim
- Klip açılıyor, 5-6 sn, ilk görüntüsü yüklenen kareyle aynı.
- Görüntüde sonradan beliren yazı, logo, yeni karakter ya da nesne yok; Pıtır'ın yüzü ve kıyafeti (sarı baret, turuncu yelek) bozulmuyor; makine başka bir şeye dönüşmüyor.
- Dosya adı sahne adıyla aynı (yanlış adlandırma sahneleri karıştırır; indirir indirmez adlandırın).

## Teslim
1. Klipler `cocuk-kanali/ogretici-02/klip/<ad>.mp4` olarak kaydedilir.
2. `cocuk-kanali/ogretici-02/HAILUO-SITE-SONUC.md` yazılır: kullanılan model ve çözünürlük, klip başına kredi, harcanan toplam, kalan kredi, yeniden üretilenler, üretilemeyenler.
3. `git add cocuk-kanali/ogretici-02/klip cocuk-kanali/ogretici-02/HAILUO-SITE-SONUC.md`, commit, `git push origin claude/fervent-ride-j3josu` (önce `git pull`). Zorla gönderme (force) yapılmaz.
   Gönderilemiyorsa klipler yerinde bırakılır ve kanal sahibine klasörün yolu söylenir.
Üretim oturumu dalı izler; klipler gelince kurguyu yapar. Hepsi bitmeden de ara gönderim yapılabilir.

## Sahneler

### 1. `i_baret`
- Kare: `cocuk-kanali/ogretici-02/kare/i_baret.png`
- Çıktı: `cocuk-kanali/ogretici-02/klip/i_baret.mp4`
- İstem (aynen yapıştırılır):

```
The kitten taps the brim of his hard hat with both paws, nods proudly with a big smile, then swings one paw forward as if saying let's go. Smooth, lively 3D cartoon animation. Static camera. No new characters or objects appear, no text.
```

### 2. `i_santiye`
- Kare: `cocuk-kanali/ogretici-02/kare/i_santiye.png`
- Çıktı: `cocuk-kanali/ogretici-02/klip/i_santiye.mp4`
- İstem (aynen yapıştırılır):

```
The kitten bounces lightly with excitement and looks across the empty lot; the clouds drift slowly and the leaves of the trees move gently. Smooth, lively 3D cartoon animation. Static camera. No new characters or objects appear, no text.
```

### 3. `i_eks_gelis`
- Kare: `cocuk-kanali/ogretici-02/kare/i_eks_gelis.png`
- Çıktı: `cocuk-kanali/ogretici-02/klip/i_eks_gelis.mp4`
- İstem (aynen yapıştırılır):

```
The yellow excavator rolls slowly forward on its tracks and moves its arm a little; the kitten points at it and bounces with amazement. Smooth, lively 3D cartoon animation. Static camera. No new characters or objects appear, no text.
```

### 4. `i_eks_kaz`
- Kare: `cocuk-kanali/ogretici-02/kare/i_eks_kaz.png`
- Çıktı: `cocuk-kanali/ogretici-02/klip/i_eks_kaz.mp4`
- İstem (aynen yapıştırılır):

```
The excavator's bucket digs into the earth, scoops up soil, lifts it and swings it aside, then comes back down to dig again; crumbs of earth fall from the bucket. Smooth, lively 3D cartoon animation. Static camera. No new characters or objects appear, no text.
```

### 5. `i_eks_cukur`
- Kare: `cocuk-kanali/ogretici-02/kare/i_eks_cukur.png`
- Çıktı: `cocuk-kanali/ogretici-02/klip/i_eks_cukur.mp4`
- İstem (aynen yapıştırılır):

```
The kitten jumps up and down with joy with both paws in the air; the excavator's arm moves gently up and down as if nodding. Smooth, lively 3D cartoon animation. Static camera. No new characters or objects appear, no text.
```

### 6. `i_kam_gelis`
- Kare: `cocuk-kanali/ogretici-02/kare/i_kam_gelis.png`
- Çıktı: `cocuk-kanali/ogretici-02/klip/i_kam_gelis.mp4`
- İstem (aynen yapıştırılır):

```
The red dump truck rolls slowly forward and stops; the kitten tilts his head and taps his chin curiously. Smooth, lively 3D cartoon animation. Static camera. No new characters or objects appear, no text.
```

### 7. `i_kam_yukle`
- Kare: `cocuk-kanali/ogretici-02/kare/i_kam_yukle.png`
- Çıktı: `cocuk-kanali/ogretici-02/klip/i_kam_yukle.mp4`
- İstem (aynen yapıştırılır):

```
The excavator tips its bucket and brown soil pours into the truck's bed; then the arm swings back for more. Smooth, lively 3D cartoon animation. Static camera. No new characters or objects appear, no text.
```

### 8. `i_kam_bosalt`
- Kare: `cocuk-kanali/ogretici-02/kare/i_kam_bosalt.png`
- Çıktı: `cocuk-kanali/ogretici-02/klip/i_kam_bosalt.mp4`
- İstem (aynen yapıştırılır):

```
The truck's red bed tilts up and brown soil slides out onto the pile; the kitten waves both paws cheerfully. Smooth, lively 3D cartoon animation. Static camera. No new characters or objects appear, no text.
```

### 9. `i_doz_gelis`
- Kare: `cocuk-kanali/ogretici-02/kare/i_doz_gelis.png`
- Çıktı: `cocuk-kanali/ogretici-02/klip/i_doz_gelis.mp4`
- İstem (aynen yapıştırılır):

```
The orange bulldozer rolls slowly forward on its tracks, raising and lowering its blade a little; the kitten points at it excitedly. Smooth, lively 3D cartoon animation. Static camera. No new characters or objects appear, no text.
```

### 10. `i_doz_it`
- Kare: `cocuk-kanali/ogretici-02/kare/i_doz_it.png`
- Çıktı: `cocuk-kanali/ogretici-02/klip/i_doz_it.mp4`
- İstem (aynen yapıştırılır):

```
The bulldozer drives steadily forward, pushing the rolling heap of soil with its blade and leaving flat smooth ground behind it. Smooth, lively 3D cartoon animation. Static camera. No new characters or objects appear, no text.
```

### 11. `i_doz_duz`
- Kare: `cocuk-kanali/ogretici-02/kare/i_doz_duz.png`
- Çıktı: `cocuk-kanali/ogretici-02/klip/i_doz_duz.mp4`
- İstem (aynen yapıştırılır):

```
The kitten spreads his arms, turns his head left and right admiring the flat ground, then hops happily; the bulldozer lowers its blade a little. Smooth, lively 3D cartoon animation. Static camera. No new characters or objects appear, no text.
```

### 12. `i_mik_gelis`
- Kare: `cocuk-kanali/ogretici-02/kare/i_mik_gelis.png`
- Çıktı: `cocuk-kanali/ogretici-02/klip/i_mik_gelis.mp4`
- İstem (aynen yapıştırılır):

```
The mixer truck's white drum rotates steadily while the truck backs up slowly toward the pit; the kitten points at the turning drum, surprised. Smooth, lively 3D cartoon animation. Static camera. No new characters or objects appear, no text.
```

### 13. `i_mik_dok`
- Kare: `cocuk-kanali/ogretici-02/kare/i_mik_dok.png`
- Çıktı: `cocuk-kanali/ogretici-02/klip/i_mik_dok.mp4`
- İstem (aynen yapıştırılır):

```
Wet grey concrete flows steadily down the chute into the pit and the concrete level slowly rises; the white drum rotates. Smooth, lively 3D cartoon animation. Static camera. No new characters or objects appear, no text.
```

### 14. `i_mik_zemin`
- Kare: `cocuk-kanali/ogretici-02/kare/i_mik_zemin.png`
- Çıktı: `cocuk-kanali/ogretici-02/klip/i_mik_zemin.mp4`
- İstem (aynen yapıştırılır):

```
The kitten cheers with one paw raised and bounces; the mixer truck drives slowly away to the right with its drum rotating. Smooth, lively 3D cartoon animation. Static camera. No new characters or objects appear, no text.
```

### 15. `i_vinc_gelis`
- Kare: `cocuk-kanali/ogretici-02/kare/i_vinc_gelis.png`
- Çıktı: `cocuk-kanali/ogretici-02/klip/i_vinc_gelis.mp4`
- İstem (aynen yapıştırılır):

```
The crane's long boom rises slowly a little higher and the hook sways gently; the kitten leans his head back to follow it, amazed. Smooth, lively 3D cartoon animation. Static camera. No new characters or objects appear, no text.
```

### 16. `i_vinc_kaldir`
- Kare: `cocuk-kanali/ogretici-02/kare/i_vinc_kaldir.png`
- Çıktı: `cocuk-kanali/ogretici-02/klip/i_vinc_kaldir.mp4`
- İstem (aynen yapıştırılır):

```
The crane slowly lowers the hanging slide straight down toward the grey concrete platform; the slide sways very slightly. Smooth, lively 3D cartoon animation. Static camera. No new characters or objects appear, no text.
```

### 17. `i_vinc_yerles`
- Kare: `cocuk-kanali/ogretici-02/kare/i_vinc_yerles.png`
- Çıktı: `cocuk-kanali/ogretici-02/klip/i_vinc_yerles.mp4`
- İstem (aynen yapıştırılır):

```
The yellow hook rises up and away; the kitten claps his paws and hops with joy. Smooth, lively 3D cartoon animation. Static camera. No new characters or objects appear, no text.
```

### 18. `i_park`
- Kare: `cocuk-kanali/ogretici-02/kare/i_park.png`
- Çıktı: `cocuk-kanali/ogretici-02/klip/i_park.mp4`
- İstem (aynen yapıştırılır):

```
The kitten slides down the red slide with both paws up, laughing, and lands softly at the bottom; the flowers sway gently. Smooth, lively 3D cartoon animation. Static camera. No new characters or objects appear, no text.
```

### 19. `i_hepsi`
- Kare: `cocuk-kanali/ogretici-02/kare/i_hepsi.png`
- Çıktı: `cocuk-kanali/ogretici-02/klip/i_hepsi.mp4`
- İstem (aynen yapıştırılır):

```
The kitten waves happily at the camera with one paw and bounces; the excavator lifts its arm a little, the dump truck tilts its bed a little and the crane's hook sways, as if the machines wave goodbye. Smooth, lively 3D cartoon animation. Static camera. No new characters or objects appear, no text.
```
