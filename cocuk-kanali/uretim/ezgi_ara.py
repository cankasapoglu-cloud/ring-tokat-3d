#!/usr/bin/env python3
"""Sözcük zamanına dayanmayan ezgi araması: ayrılmış vokalden nota dizisi çıkarır, beklenen ezgiyi (aralık dizisi) içinde
en az düzenleme uzaklığıyla arar. Karşılaştırma için aynı nota dizisi karıştırılarak (100 kez) taban puan da hesaplanır.
Kullanım: python3 ezgi_ara.py <vokal.wav> <ezgi adı>   (ezgiler aşağıda; yarım ses)"""
import sys, numpy as np, librosa
EZGI = {"jb_nakarat": [4,4,4,4,4,4,4,7,0,2,4,5,5,5,5,5,4,4,4,4,2,2,4,2,7],
        "jb_kita": [7,4,2,0,-5,-5,4,2,0,-3,-3,5,4,2,-1,7,7,5,2,4]}
y, sr = librosa.load(sys.argv[1], sr=22050); f0, v, _ = librosa.pyin(y, fmin=150, fmax=900, sr=sr, hop_length=256)
m = librosa.hz_to_midi(f0); dt = 256 / sr
notalar, bas = [], 0
for i in range(1, len(m) + 1):                      # kararlı bölütler: komşu kareler ±0,7 yarım ses içinde
    if i == len(m) or np.isnan(m[i]) or np.isnan(m[i-1]) or abs(m[i] - np.nanmedian(m[bas:i])) > 0.7:
        if i - bas >= int(0.07 / dt) and not np.isnan(m[bas:i]).all(): notalar.append(round(float(np.nanmedian(m[bas:i]))))
        bas = i
# aynı perdede ardışık ve arada sessizlik olmayan bölütler zaten ayrı; tekrar eden notaları koruyoruz
iv = np.diff(notalar)
def uzak(q, s):                                     # yerel (alt dizi) düzenleme uzaklığı, aralıklar ±1 eşleşir
    n = len(q); D = np.zeros((n + 1, len(s) + 1)); D[1:, 0] = np.arange(1, n + 1)
    for i in range(1, n + 1):
        for j in range(1, len(s) + 1):
            D[i, j] = min(D[i-1, j-1] + (0 if abs(q[i-1] - s[j-1]) <= 1 else 1), D[i-1, j] + 1, D[i, j-1] + 1)
    return D[n, 1:].min() / n
q = np.diff(EZGI[sys.argv[2]]); d = uzak(q, iv)
rng = np.random.default_rng(0); taban = [uzak(q, rng.permutation(iv)) for _ in range(100)]
print(f"{sys.argv[2]}: nota {len(notalar)}, en iyi uzaklık {d:.2f} (0 = birebir), karışık dizide {np.mean(taban):.2f} ± {np.std(taban):.2f}, en iyi karışık {min(taban):.2f}")
