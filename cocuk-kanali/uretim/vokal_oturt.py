#!/usr/bin/env python3
"""Söylenmiş vokali notalara oturtma (karaoke altyapısıyla montaj için).
Girdi: vokal wav (çalgısız ya da ayrılmış), sözcük zamanları (ElevenLabs Music .json), altyapının .zaman.json'u (her notanın saniyesi),
sözler (satırlar; her hece bir notaya). Türkçe hece = sesli harf sayısı.
Her hece: sözcük aralığı içinde enerji çukurlarından bölünür; ünsüz başı (en çok 70 ms) olduğu gibi kalır, sesli kısmı notanın süresine esnetilir;
perde notaya oturtulur (WORLD / pyworld), özgün perdenin küçük oynaması (%30) korunur, notalar arası 25 ms kayış.
Kullanım: python3 vokal_oturt.py <vokal.wav> <sozcuk.json> <altyapi.zaman.json> <sozler.json (bolumler[].satirlar)> <çıktı.wav> [oktav kaydırma]"""
import json, re, sys, numpy as np, soundfile as sf, pyworld as pw, librosa
V, WJ, ZJ, SJ, CIK = sys.argv[1:6]
x, fs = librosa.load(V, sr=48000, mono=True); x = x.astype(np.float64)
FP = 5.0; f0, t = pw.harvest(x, fs, f0_floor=120, f0_ceil=1000, frame_period=FP); sp = pw.cheaptrick(x, f0, t, fs); ap = pw.d4c(x, f0, t, fs)
rms = np.array([np.sqrt(np.mean(x[int(i * fs * FP / 1000):int((i + 1) * fs * FP / 1000)] ** 2) + 1e-12) for i in range(len(t))])
ens = np.convolve(rms, np.ones(7) / 7, "same")
W = json.load(open(WJ))["words_timestamps"]; Z = [n for n in json.load(open(ZJ))["notalar"] if n["nota"]]
S = json.load(open(SJ, encoding="utf8")); sozcukler = [w for b in S["bolumler"] for s in b["satirlar"] for w in s.split()]
assert len(sozcukler) == len(W), (len(sozcukler), len(W))
SESLI = "aeıioöuüâîûAEIİOÖUÜ"
heceler = []                                         # (başlangıç karesi, bitiş karesi, metin)
for w, soz in zip(W, sozcukler):
    n = max(1, sum(c in SESLI for c in soz)); a, b = int(w["start_ms"] / FP), int(w["end_ms"] / FP)
    sinir = [a]
    if n > 1:                                        # n-1 en derin enerji çukuru, eşit bölüşüm noktalarının yakınında
        for k in range(1, n):
            m = a + (b - a) * k // n; r = max(3, (b - a) // (2 * n)); lo, hi = max(sinir[-1] + 4, m - r), min(b - 4, m + r)
            sinir.append(lo + int(np.argmin(ens[lo:hi])) if hi > lo else m)
    sinir.append(b)
    for k in range(n): heceler.append((sinir[k], sinir[k + 1], soz))
assert len(heceler) == len(Z), f"hece {len(heceler)} / nota {len(Z)}"
gecerli = f0[f0 > 0]; med = np.median(gecerli); hedef_med = np.median([440 * 2 ** ((n["nota"] - 69) / 12) for n in Z])
okt = int(sys.argv[6]) if len(sys.argv) > 6 else int(round(np.log2(hedef_med / med)))     # özgün sese en yakın oktav
print(f"özgün perde ortancası {med:.0f} Hz, melodi ortancası {hedef_med:.0f} Hz -> melodi {okt:+d} oktav DEĞİL, melodi notaları {(-okt):+d} oktav kaydırılarak söyletilir")
son_t = Z[-1]["bas"] + Z[-1]["sure"] + 0.5; N = int(son_t * 1000 / FP) + 1
F0 = np.zeros(N); SP = np.tile(sp.min(0) * 1e-3, (N, 1)); AP = np.ones((N, sp.shape[1]))
for (a, b, soz), n in zip(heceler, Z):
    hz = 440 * 2 ** ((n["nota"] - 12 * okt - 69) / 12)
    o0 = int(n["bas"] * 1000 / FP); o1 = o0 + max(4, int(n["sure"] * 0.94 * 1000 / FP)); L = o1 - o0
    v = np.where(f0[a:b] > 0)[0]; bas_unsuz = min(int(v[0]) if len(v) else 0, 14, L // 3)   # ünsüz başı (≤70 ms) olduğu gibi
    kaynak = np.concatenate([np.arange(a, a + bas_unsuz), np.linspace(a + bas_unsuz, b - 1, L - bas_unsuz)]).astype(int)
    kaynak = np.clip(kaynak, 0, len(f0) - 1)
    SP[o0:o1] = sp[kaynak]; AP[o0:o1] = ap[kaynak]
    oz = f0[kaynak]; ses = oz > 0
    if ses.any():
        sapma = np.log2(oz[ses] / np.median(oz[ses])) * 0.3          # özgün küçük oynamanın %30'u
        F0[o0:o1][ses] = hz * 2 ** sapma
    yumusak = min(6, L // 4)                                       # hece sonu sönümü (tıkırtı olmasın)
    SP[o1 - yumusak:o1] *= np.linspace(1, 1e-3, yumusak)[:, None]
for i in range(1, N - 5):                                          # 25 ms kayış: notaya yumuşak giriş
    if F0[i] > 0 and F0[i - 1] > 0 and abs(np.log2(F0[i] / F0[i - 1])) > 0.04:
        a0, a1 = F0[i - 1], F0[i + 4] if F0[i + 4] > 0 else F0[i]
        F0[i:i + 5] = np.geomspace(a0, a1, 5)
y = pw.synthesize(F0, np.ascontiguousarray(SP), np.ascontiguousarray(AP), fs, FP)
y = y / (np.max(np.abs(y)) + 1e-9) * 0.9; sf.write(CIK, y.astype(np.float32), fs)
print(f"{CIK}: {len(y) / fs:.1f} sn, {len(heceler)} hece -> {len(Z)} nota")
