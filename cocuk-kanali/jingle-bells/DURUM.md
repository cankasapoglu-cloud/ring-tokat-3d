# Jingle Bells: ezgi denemesi (29.11.2026) — DURDURULDU

- İngilizce (ezgi-deneme/d1.mp3, kıta + nakarat, 65 sn): ElevenLabs Music isteği kabul etti. `uretim/ezgi_denetle.py` ile hece perdeleri
  bilinen ezgiyle karşılaştırıldı: ortalama ±1 yarım ses isabeti %67 (nakarat 2. satır %91, 1. satırın sonu "E G C D E" tutuyor;
  nakarat 3. satır %30, büyük olasılıkla sözcük zamanı kayması). Gemini "kıta ve nakarat geleneksel ezgi" dedi (yönlendirici soruyla; tek başına güvenilmez).
  Vokal ayrılmadan karışımdan ölçüldü; kesin karar için kulakla dinlenmeli.
- Türkçe (ezgi-deneme-tr): iki istek de reddedildi: `bad_composition_plan / copyrighted_material_detected`
  (1. Türkçe stil satırlarında şarkı adı, 2. İngilizce denemedeki stil satırlarının aynısı + Türkçe sözler). Ses üretilmedi.
- Brifteki durma kuralı gereği şarkı adı çıkarılarak (uydurma ezgiye yol açacak şekilde) yeniden denenmedi; kare ve klip üretilmedi.
- Harcanan: 979 ElevenLabs kredisi (483.024 → 482.045 kalan).
- Söz düzeltmesi uygulandı: 1. kıta "Çanlar çınlıyor" → "Çanlar çalıyor".

## Teşhis (29.11.2026, kullanıcının onayıyla)
- A: yalnız nakarat, stilde şarkı adı → REDDEDİLDİ (copyrighted_material_detected)
- B: yalnız kıta, stilde şarkı adı → REDDEDİLDİ
- C: kıta + nakarat, stilde şarkı adı YOK → kabul edildi (teshis/C_tam_adsiz/t1.mp3)
- Sonuç: ret, "Jingle Bells" adının Türkçe sözlerle birlikte geçmesinden; sözlerin kendisi tek başına takılmıyor.
- C'nin ezgisi: Gemini (yönlendirmesiz soru) "Jingle Bells" dedi (güvenilmez). Ayrılmış vokalde hece perdesi ölçümü:
  TR adsız %48, EN adlı %56 isabet; sözcük zamanı kaymaları yüzünden ikisi de kesin değil. `uretim/ezgi_ara.py` (zamansız arama)
  tekrar eden notaları birleştirdiği için ayırt edici çıkmadı. Karar için kulakla dinlenmeli.
- Toplam harcanan: 1.958 kredi (483.024 → 481.066).
