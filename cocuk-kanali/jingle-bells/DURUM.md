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

## Ek teşhis (ana oturumun kararıyla, 29.11.2026)
| Deneme | Sonuç |
|---|---|
| D: "Çan çan çan" yerine "Din dan don", stilde şarkı adı | REDDEDİLDİ |
| E: stilde ezgi tarifi "the traditional 1857 sleigh-ride melody known as Jingle Bells, public domain" | REDDEDİLDİ |
| F: adsız tarif "traditional 1857 American sleigh-ride melody by James Lord Pierpont" | REDDEDİLDİ |
| G: composition plan yerine düz istem (`/v1/music`, prompt içinde ad + Türkçe sözler) | kabul edildi → `teshis/G_duz_istem/t1.mp3` |
- G: sözler Scribe dökümünde birebir doğru. Ezgi ölçümü (ayrılmış vokal, Scribe zamanları) %43; nakaratta "çan çan çan" hecelerinde
  bilinen ezginin tek perdeli tekrarı yerine 0 / −4 gidip gelmesi ölçüldü → büyük olasılıkla bilinen ezgi DEĞİL. Kulakla dinlenmeli.
- Sonuç: bilinen ezgiye her türlü gönderme (ad, besteci, tarif) + Türkçe sözler composition plan'da reddediliyor. Kabul edilen iki Türkçe şarkı (C, G)
  ölçümde bilinen ezgiyi tutturmuş görünmüyor.

## İngilizce yeniden denemeler
- d1'in birebir aynı planı tohum 11, tohum 23 ve tohumsuz olarak 3 kez gönderildi: üçü de REDDEDİLDİ (copyrighted_material_detected).
- Düz istem (`/v1/music`) ile 2 deneme: ikisi de REDDEDİLDİ (bad_prompt / copyrighted_material_detected).
- Süzgeç ilk kabul ettiği isteği artık geri çeviriyor. Elde tek İngilizce kayıt var: `cocuk-kanali/jingle-bells/ezgi-deneme/d1.mp3`.
- Toplam harcanan (bütün oturum): 2.936 kredi (483.024 → 480.088). Retler kredi harcamadı.

## Kulak kararı (kanal sahibi, 29.11.2026)
- `teshis/G_duz_istem/t1.mp3` (Türkçe, düz istem): "Sözler tamam, ana müzik ezgisi ritmi alakasız." → KULLANILMAZ.
- Ölçüm aracı (%43) ile kulak aynı yönde; ölçümün %50 dolayı ve altı "bilinen ezgi değil" diye okunmalı.
- `ezgi-deneme/d1.mp3` (İngilizce): "Daha güzel ama yine orijinal melodiden uzak." → KULLANILMAZ.
- Sonuç: ElevenLabs Music ile bilinen ezgi tutturulamadı (ölçümde %56 bile "uzak" çıktı). Brifteki durma kuralı gereği üretim durdu; yol seçimi kanal sahibinde.

## d1 tabanlı yol (kanal sahibinin kararı, 29.11.2026)
- Notadan çalınan altyapı (karaoke/nakarat_ornek.mp3, FluidSynth) REDDEDİLDİ: "eski polifonik telefon zil sesi gibi". d1 beğenildi.
- d1 ayrıştırıldı (UVR-MDX-NET-Voc_FT). Çalgı kanalında İngilizce söz kalıntısı yok (Scribe: yalnız müzik).
- d1'in kusurları: (1) son nakarat satırı yarım ("Oh what fun it is to ride" ile bitiyor, 62,9 sn); (2) son satırların sözcük zamanları bozuk;
  (3) kıtanın 7-8. satırı Scribe'a iki ayrı dökümde "ride and sideboard / ride and sigh in a one-horse open sleigh" diye geliyor → model büyük olasılıkla
  "and sing / A sleighing song tonight" yerine yanlış söz söylemiş. KULAKLA KONTROL EDİLMELİ.
- Çözüm: nakaratın ilk yarısı (vuruş 80-112, 8 ölçü, "Jingle bells … hey!") iki kez kullanılıyor; kesimler ölçü başında.

### Dosyalar
- Türkçe 30 sn örnek: `cocuk-kanali/jingle-bells/d1-turkce/nakarat_tr_30sn.mp3` (34,9 sn: 2 ölçü giriş + Türkçe nakarat 4 satır + bitiş)
  - Türkçe vokal (v1, çalgısız ElevenLabs kaydı) `uretim/vokal_aktar.py` ile hece hece d1'in hece zamanlarına ve d1 şarkıcısının KENDİ perde eğrisine
    aktarıldı (düz nota yerine; titreşim ve kayışlar korunur). Söz uyarlaması gerekmedi: satır hece sayıları birebir tutuyor (11/15/11/14);
    4. satırda d1'in "hey" hecesi sessiz.
  - Scribe dökümü: "Çan çan çan … çalsın her yerde. Kar yağıyor. Lap lap lap lap. Sakla gidelim. Hey! … Yeni bir yıla hep beraber neşeyle girelim."
    → "lapa lapa" ve "kızakla" makineye bulanık geliyor; kulakla bakılmalı.
- İngilizce tam sürüm: `cocuk-kanali/jingle-bells/en/jingle-bells-en-tam.mp3` (1 dk 53 sn): giriş + kıta, nakarat ×2, çalgı arası (kıtanın çalgısı, 8 ölçü),
  nakarat ×2, bitiş. Scribe sırası doğru; yalnız kıta 7-8. satır kusuru (yukarıda) d1'den geliyor.
- Kurgu betiği: `uretim/d1_kurgu.py` (tr | en).
- Harcanan (bu adım): 63 kredi (Scribe). Oturum toplamı: 4.135 kredi (483.024 → 478.889).

## Türkçe nakarat 2. sürüm (kulak geri bildirimi: "kekeme biri titreye titreye söylüyor gibi")
- `uretim/vokal_aktar.py` 2. sürüm: hece hece ayrı esnetme yerine sürekli zaman bükme (kesirli kare, spektrumda doğrusal ara değer);
  her hece sonunda ses kesme kaldırıldı (yalnız hedefte ≥40 ms gerçek boşlukta); perde eğrisinde oktav/ölçüm sıçramaları ayıklandı,
  eğri yumuşatıldı, d1 şarkıcısının titreşim derinliği %50'ye indirildi.
- Yeni dosya: `cocuk-kanali/jingle-bells/d1-turkce/nakarat_tr_30sn_v2.mp3`. (1. sürüm: `nakarat_tr_30sn.mp3`)
- Scribe: "…Kar yağıyor, lap lap lap lap, kızakla gidelim. Hey! … Yeni bir yıla hep beraber neşeyle girelim." ("kızakla" artık doğru; "lapa lapa" hâlâ bulanık)
- Ses kesilmesi ölçüsü: 1,0/sn (özgün Türkçe kayıt 0,3/sn, d1 0,1/sn) → "ç" ünsüzlerinin doğal sessizliği dahil, hâlâ d1'den kesik. Titreme ölçüm aracıyla güvenilir ölçülemedi.

## Türkçe nakarat 3. sürüm: "aynı ses" (ana oturumun ek kuralı, 29.11.2026)
- ElevenLabs Instant Voice Clone oluşturuldu: "d1-sarkici" (voice_id E034Ddp6fGEnm4jeYMYz), d1'in ayrılmış vokalinden 56 sn.
- Voice Changer (eleven_multilingual_sts_v2) iki yarıya uygulandı. Tını değişti ama PERDE KORUNMADI (−3,6 ve −1,8 yarım ses kayma, dalgalı) →
  klon çıktısının tınısı (WORLD spektrumu) tutulup perde yeniden d1 ezgisine oturtuldu (A1: %78, A2: %50 kare ±0,5 yarım ses içinde).
- Sözler: Voice Changer Türkçe telaffuzu bozdu. Klon çıktısı tek başına Scribe'da: "…çalsın. Aaayyyaklııı kayıyor lapala bak bakla gibiliim. Hey!" /
  "…Yeni yıl vakit beraber şeyle girelim." Karışımda Scribe döküm yapamadı (döngüye girdi). → 2. sürüme göre söz anlaşılırlığı DÜŞTÜ.
- Sözler değiştirilmedi (hece sayıları zaten tutuyor; nota bölme/birleştirme gerekmedi).
- Dosya: `cocuk-kanali/jingle-bells/d1-turkce/nakarat_tr_30sn_v3_klon.mp3`
- Bu adımda: 436 kredi. Oturum toplamı: 4.571 kredi (483.024 → 478.453).

## İngilizce "canlı" sürüm (geri bildirim: "daha canlı olsun", 29.11.2026; kredi harcanmadı)
- `cocuk-kanali/jingle-bells/en/jingle-bells-en-tam_canli.mp3`   (1 dk 38 sn, perde özgünle aynı)
- `cocuk-kanali/jingle-bells/en/jingle-bells-en-tam_canli_b.mp3` (aynısı, +1 yarım ses)
- Betik: `uretim/canli_karisim.py`. Ayrılmış kanallardan kurgu: giriş+kıta (1 ölçü öncesinden), nakarat×2, çalgı arası (8 ölçü), nakarat×2, bitiş.
- Tempo ×1,09 (rubberband, formant korumalı, perde değişmez; ölçülen 129 → ~141-144 BPM). İlk söz 1,66. saniyede (önce 7,8).
- Ritim katmanı (hepsi betikte sentez, dış örnek/lisans yok): el çırpma 2. ve 4. vuruşta; kızak çanı sekizlik (vuruşlarda vurgulu);
  çocuk "hey!" sesi = d1'in kendi "hey!" hecesinin +5/+8/+12 yarım ses kopyaları; nakarat girişinden bir vuruş önce ve d1'in "hey!"lerinin üstünde.
- Karışım: vokal +1,5 dB önde; 9 kHz rafta +3 dB, 3,2 kHz'te +1,5 dB; sıkıştırma 2,5:1 (-18 dB); -14,2 LUFS.
- d1'den gelen kıta 7-8. satır söz kusuru bu sürümde de var.
