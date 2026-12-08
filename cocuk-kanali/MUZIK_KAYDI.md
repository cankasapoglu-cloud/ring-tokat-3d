# Müzik kaydı (tekrar yasağı için)

Makine okunur hâli: `muzik_kaydi.json` (sarki_uret.py okur). Kural: yeni şarkı **son 5 şarkıyla aynı tür + solist** birleşimini kullanamaz; **tempo farkı ≥ 15 BPM**.

Yayındaki şarkılar 29.11.2026'da geriye dönük dolduruldu. Tempo ve ton ölçüldü (`uretim/benzerlik_denetle.py`); tür ve çalgı üretim dosyalarından alındı.

| # | Şarkı | Tür | Tempo | Ton | Solist | İmza çalgı (stil satırı) |
|---|---|---|---|---|---|---|
| 01 | El Yıkama Şarkısı | coşkulu pop (eski üretim; tür kaydı yok) | 117 | Re majör | kadın | kayıt yok |
| 02 | Kedi Ailesi Şarkısı | coşkulu pop (eski üretim; tür kaydı yok) | 80 | Do majör | kadın | kayıt yok |
| 03 | Ali Baba'nın Çiftliği | coşkulu pop (eski üretim; tür kaydı yok) | 105 | Sol majör | kadın | kayıt yok |
| 04 | Otobüs Şarkısı | coşkulu pop (sabit stil) | 129 | Re majör | kadın | ukulele, alkış, tef (sabit stil) |
| 05 | Beş Küçük Maymun Yatakta Zıplıyor | coşkulu pop (eski üretim; tür kaydı yok) | 110 | Do majör | kadın | kayıt yok |
| 06 | Renkler Şarkısı | coşkulu pop (eski üretim; tür kaydı yok) | 110 | Do majör | kadın | kayıt yok |
| 07 | Parmak Ailesi Şarkısı | coşkulu pop (eski üretim; tür kaydı yok) | 112 | Mi minör | kadın | kayıt yok |
| 08 | Banyo Şarkısı | coşkulu pop (sabit stil) | 129 | Sol majör | kadın | bubbly marimba, playful water-drop percussion |
| 09 | Meyve ve Sebzeler Şarkısı | coşkulu pop (sabit stil) | 129 | Sol majör | kadın | happy whistling melody, bright acoustic guitar strumming |
| 10 | 1'den 10'a Kadar Sayılar Şarkısı | coşkulu pop (sabit stil) | 129 | Do majör | kadın | marching snare drum, playful counting chant feel |
| 11 | Gezegenler Şarkısı | coşkulu pop (sabit stil) | 129 | Do majör | kadın | sparkly space synth arpeggio, twinkling bells |
| 13 | İtfaiye Şarkısı | coşkulu pop (sabit stil) | 129 | Re majör | kadın | driving rock drums, playful siren-like synth lead |
| 14 | Diş Fırçalama Şarkısı | coşkulu pop (sabit stil) | 129 | Do majör | kadın | bouncy xylophone, playful shaker percussion |
| 15 | Tren Şarkısı | coşkulu pop (sabit stil) | 129 | Do majör | kadın | chugging train rhythm on brushed snare, happy harmonica |
| 16 | Günaydın Şarkısı | coşkulu pop (sabit stil) | 129 | Mi majör | kadın | bright morning glockenspiel, sunny whistling melody |
| 17 | Orman Hayvanları Şarkısı | coşkulu pop (sabit stil) | 129 | Sol majör | kadın | playful woodblock and marimba, cheerful flute melody |
| 18 | Oyuncakları Toplama Şarkısı | coşkulu pop (sabit stil) | 129 | Re majör | kadın | bouncy ukulele and claps, playful toy piano |
| 19 | Jingle Bells (New Tune) [İngilizce] | coşkulu pop (d1 ElevenLabs denemesi) | 141 | Re majör civarı | kadın | ukulele, alkış, kızak çanı |
| 20 | Yeni Yıl Dileği | kalipso | 108 | Do majör | çocuk (+ koro) | steel drum, ukulele |
| 22 | Mutlu Yıllar! (Hop Hop Yeni Yıl, bando sürümü) [Suno] | bando | 132 (ölçülen 136) | Si♭ majör | erkek + çocuk korosu | trompet, trombon, tuba |

Gözlem: 17 şarkının 11'i ölçümde aynı tempoda (129 BPM), hepsi kadın solistli ve aynı "coşkulu pop" stilinde. Son 5 şarkı 129 BPM olduğu için
bir sonraki şarkı 114-144 BPM aralığının dışında olmalı ve sabit stili kullanmamalı.

Jingle Bells ve We Wish You a Merry Christmas bilinen ezgiyle üretilemedi (bkz. jingle-bells/DURUM.md); yerine 19 (yeni ezgili İngilizce Jingle Bells) ve 20 (özgün Hop Hop Yeni Yıl!) geldi.

22 (8 Aralık 2026): Suno Pro hesabıyla üretilen, kanal sahibinin seçtiği bando kaydı (ticari kullanım hakkı var); sözler Hop Hop Yeni Yıl ile aynı. Tür + solist birleşimi son 5 şarkıda yok. Tempo ise 16-19 numaralı şarkılara (129 ve 141 BPM) 15 BPM'den yakın; tempo kuralı bu şarkıda sağlanmıyor, sıradaki şarkı 117-147 BPM aralığının dışında seçilmeli. 21 numara şarkı değil (öğretici çizgi film), bu yüzden tabloda yok.
