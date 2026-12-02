#!/usr/bin/env python3
"""Ezgi ölçümü: şarkıdaki her hecenin perdesini (yaklaşık) ölçer ve beklenen nota dizisiyle karşılaştırır.
Claude sesi duyamadığı için "bu ezgi şu ezgi mi?" sorusuna kaba bir sayısal cevap verir.
Kullanım: python3 ezgi_olc.py <şarkı.mp3> <sözcük zamanları .json> <beklenen.json>
  beklenen.json: [{"satir": "...", "notalar": [yarım ses farkları, hece başına bir sayı]}, ...]  (0 = başlangıç notası)
Yöntem: Praat ile perde izi (150-700 Hz); her sözcük hece sayısına göre eşit parçalara bölünür, her parçanın ortanca perdesi alınır;
her satır kendi içinde en iyi kaydırmayla (transpoze) hizalanır; ±1 yarım ses içinde kalan hecelerin oranı yazılır."""
import json, re, subprocess, sys
import numpy as np, parselmouth
ses, zaman, beklenen = sys.argv[1:4]
ham = subprocess.run(["ffmpeg", "-v", "error", "-i", ses, "-ac", "1", "-ar", "22050", "-f", "f32le", "-"], capture_output=True).stdout
x = np.frombuffer(ham, dtype=np.float32).astype(np.float64); snd = parselmouth.Sound(x, sampling_frequency=22050)
p = snd.to_pitch_ac(time_step=0.01, pitch_floor=150, pitch_ceiling=700); f0 = p.selected_array["frequency"]; t = p.xs()
W = json.load(open(zaman, encoding="utf8"))["words_timestamps"]; B = json.load(open(beklenen, encoding="utf8"))
UNLU = "aeıioöuüâîûAEIİOÖUÜ"
def hece(s): return max(1, sum(1 for c in s if c in UNLU))
def perde(a, b):
    m = (t >= a) & (t < b) & (f0 > 0)
    return float(np.median(12 * np.log2(f0[m] / 440.0) + 69)) if m.sum() >= 3 else None
i = 0; toplam = uyan = 0
for satir in B:
    soz = satir["satir"].split(); olc = []
    for w in soz:
        if i >= len(W): break
        a, b = W[i]["start_ms"] / 1000, W[i]["end_ms"] / 1000; i += 1
        n = hece(re.sub(r"[^\w]", "", w)); n = 2 if w.lower().startswith("jingle") else n     # "jingle" iki hece söylenir
        if w.lower().strip(",.!") == "bells": n = 1
        for k in range(n): olc.append(perde(a + (b - a) * k / n, a + (b - a) * (k + 1) / n))
    bek = satir["notalar"]; n = min(len(olc), len(bek)); cift = [(olc[k], bek[k]) for k in range(n) if olc[k] is not None]
    if len(cift) < 3: print(f"  ? {satir['satir'][:44]:44s} ölçülemedi"); continue
    fark = np.array([o - b for o, b in cift]); kay = np.median(fark); iyi = int((np.abs(fark - kay) <= 1.0).sum())
    toplam += len(cift); uyan += iyi
    print(f"  {iyi:2d}/{len(cift):2d} {satir['satir'][:40]:40s} ölçülen: " + " ".join("--" if o is None else f"{o - kay - 0:+.0f}".replace("+0", " 0").replace("-0", " 0") for o in olc[:n]) + "  | beklenen: " + " ".join(f"{b:+d}".replace("+0", " 0") for b in bek[:n]))
print(f"TOPLAM: {uyan}/{toplam} hece beklenen notaya ±1 yarım ses içinde ({100 * uyan / max(1, toplam):.0f}%)")
