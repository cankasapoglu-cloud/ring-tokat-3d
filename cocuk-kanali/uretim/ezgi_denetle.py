#!/usr/bin/env python3
"""Bilinen ezgi denetimi: şarkının sözcük zamanlarından (ElevenLabs Music yanıtı) her hecenin perdesini ölçer ve
beklenen ezgiyle (yarım ses cinsinden, ilk heceye göre) karşılaştırır. Kulak yerine geçmez; kaba bir eşleşme ölçüsüdür.
Kullanım: python3 ezgi_denetle.py <şarkı.mp3> <şarkı.json> <ezgi.json> [vokal.wav]
ezgi.json: [{"ad": "...", "ilk_soz": "Jingle", "kacinci": 0, "heceler": [[sözcük, hece sayısı], ...], "nota": [yarım ses, ...]}]"""
import json, sys, numpy as np, librosa
mp3, js, ez = sys.argv[1:4]; vokal = sys.argv[4] if len(sys.argv) > 4 else mp3
y, sr = librosa.load(vokal, sr=22050, mono=True)
f0, vf, _ = librosa.pyin(y, fmin=150, fmax=900, sr=sr, frame_length=2048, hop_length=256)
t = librosa.times_like(f0, sr=sr, hop_length=256); midi = librosa.hz_to_midi(f0)
W = json.load(open(js))["words_timestamps"]
def perde(a, b):
    m = midi[(t >= a) & (t < b)]; m = m[~np.isnan(m)]
    return float(np.median(m)) if len(m) >= 3 else np.nan
toplam = []
for e in json.load(open(ez)):
    adaylar = [i for i, w in enumerate(W) if w["word"].strip(",.!?").lower() == e["ilk_soz"].lower()]
    i0 = adaylar[e.get("kacinci", 0)]; olc = []
    k = i0
    for soz, n in e["heceler"]:
        w = W[k]; k += 1; a, b = w["start_ms"] / 1000, w["end_ms"] / 1000; d = (b - a) / n
        for h in range(n): olc.append(perde(a + h * d + d * 0.15, a + (h + 1) * d - d * 0.15))
    olc = np.array(olc); bek = np.array(e["nota"], float)
    gec = ~np.isnan(olc); fark = (olc - olc[gec][0]) - (bek - bek[0])
    kay = np.nanmedian(fark); fark = fark - kay          # ton kaymasını sil
    isabet = np.mean(np.abs(fark[gec]) <= 1.0)
    # ezgi yönü: ardışık hecelerin iniş/çıkış uyumu
    do, db = np.diff(olc), np.diff(bek); ok = ~np.isnan(do)
    yon = np.mean(np.sign(np.round(do[ok])) == np.sign(db[ok]))
    print(f"{e['ad']}: hece {len(bek)}, ölçülen {gec.sum()}, ±1 yarım ses isabet %{isabet*100:.0f}, iniş/çıkış uyumu %{yon*100:.0f}")
    print("   beklenen:", " ".join(f"{x - bek[0]:+.0f}" for x in bek))
    print("   ölçülen :", " ".join("  ?" if np.isnan(x) else f"{x - olc[gec][0] - kay:+.0f}" for x in olc))
    toplam.append(isabet)
print(f"ORTALAMA isabet %{np.mean(toplam)*100:.0f}")
