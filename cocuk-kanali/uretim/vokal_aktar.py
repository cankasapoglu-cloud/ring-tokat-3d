#!/usr/bin/env python3
"""Vokal aktarımı: kaynak vokalin (ör. Türkçe) hecelerini, hedef vokalin (ör. d1'in İngilizce vokali) hece zamanlarına ve
PERDE EĞRİSİNE oturtur (WORLD / pyworld). Düz nota yerine hedef şarkıcının kendi eğrisi (kayışlar, titreşim) kullanılır; tını yumuşak kalır.
Hece: kaynakta Türkçe sesli harf sayısı; hedefte sozcuk:hece sözlüğü (verilmeyen sözcük = sesli harf grubu sayısı).
Kullanım: python3 vokal_aktar.py <kaynak.wav> <kaynak.json[:i:j]> <kaynak sözler (satır/satır, | ile; yalnız i:j aralığındakiler)> <hedef.wav> <hedef.json> <hedef sözcük aralığı i:j> <çıktı.wav> [perde yumuşatma 0-1]
Kaynak hece sayısı hedeften azsa artan hedef heceleri sessiz kalır (ör. "hey").
Çıktı, hedefin zaman çizelgesindedir (hedefle aynı uzunlukta)."""
import json, re, sys, numpy as np, soundfile as sf, pyworld as pw, librosa
from scipy.signal import medfilt
KV, KJ, KS, HV, HJ, H0, CIK = sys.argv[1:8]; YUM = float(sys.argv[8]) if len(sys.argv) > 8 else 0.0
FP = 5.0; FS = 48000
EN = {"ride": 1, "sleigh": 1, "jingle": 2, "one-horse": 2, "open": 2, "dashing": 2, "laughing": 2, "bobtail": 2, "making": 2, "spirits": 2, "sleighing": 2, "tonight": 2}
def analiz(yol):
    x, _ = librosa.load(yol, sr=FS, mono=True); x = x.astype(np.float64)
    f0, t = pw.harvest(x, FS, f0_floor=120, f0_ceil=1000, frame_period=FP)
    rms = librosa.feature.rms(y=x, frame_length=int(FS * 0.02), hop_length=int(FS * FP / 1000))[0][:len(f0)]
    return x, f0, t, np.convolve(rms, np.ones(7) / 7, "same")
def hecele(W, sayilar, ens):
    h = []
    for w, n in zip(W, sayilar):
        a, b = int(w["start_ms"] / FP), int(w["end_ms"] / FP); s = [a]
        for k in range(1, n):
            m = a + (b - a) * k // n; r = max(3, (b - a) // (2 * n)); lo, hi = max(s[-1] + 4, m - r), min(b - 4, m + r)
            s.append(lo + int(np.argmin(ens[lo:hi])) if hi > lo else m)
        s.append(b); h += [(s[k], s[k + 1]) for k in range(n)]
    return h
SESLI = "aeıioöuüâîûAEIİOÖUÜ"
kx, kf0, kt, kens = analiz(KV); ksp = pw.cheaptrick(kx, kf0, kt, FS); kap = pw.d4c(kx, kf0, kt, FS)
KJ, *KA = KJ.split(":"); KW = json.load(open(KJ))["words_timestamps"]
if KA: KW = KW[int(KA[0]):int(KA[1])]
ksoz = KS.replace("|", " ").split(); assert len(ksoz) == len(KW), (len(ksoz), len(KW))
kh = hecele(KW, [max(1, sum(c in SESLI for c in w)) for w in ksoz], kens)
hx, hf0, ht, hens = analiz(HV)
h0, h1 = (H0.split(":") + [""])[:2]; HW = json.load(open(HJ))["words_timestamps"][int(h0):(int(h1) if h1 else None)]
hs = [EN.get(re.sub(r"[^a-z'-]", "", w["word"].lower()), max(1, len(re.findall(r"[aeiouy]+", w["word"].lower())))) for w in HW]
hh = hecele(HW, hs, hens)
print(f"kaynak hece {len(kh)}, hedef hece {len(hh)}"); assert len(kh) <= len(hh), "kaynak hecesi hedeften fazla"
if len(kh) < len(hh): print(f"  hedefin son {len(hh) - len(kh)} hecesi sessiz kalacak")
# hedef perde eğrisi: sesli karelerde ortanca süzgeçli; sessiz boşluklar iç değerle doldurulur (hece içinde)
hlog = np.where(hf0 > 0, np.log2(np.maximum(hf0, 1)), np.nan)
N = len(hf0); F0 = np.zeros(N); SP = np.tile(ksp.min(0) * 1e-3, (N, 1)); AP = np.ones((N, ksp.shape[1]))
okt_fark = np.median(np.log2(kf0[kf0 > 0])) - np.nanmedian(hlog)
okt = round(okt_fark)                                 # kaynak ses hedeften bir oktav uzaksa hedef eğri oktav kaydırılır
for (ka, kb), (ha, hb) in zip(kh, hh):
    L = hb - ha
    if L < 4: continue
    v = np.where(kf0[ka:kb] > 0)[0]; un = min(int(v[0]) if len(v) else 0, 14, L // 3)
    kay = np.clip(np.concatenate([np.arange(ka, ka + un), np.linspace(ka + un, kb - 1, L - un)]).astype(int), 0, len(kf0) - 1)
    SP[ha:hb] = ksp[kay]; AP[ha:hb] = kap[kay]
    seg = hlog[ha:hb].copy(); ok = ~np.isnan(seg)
    if ok.sum() < 2: seg[:] = np.nanmedian(hlog[max(0, ha - 40):hb + 40])
    else: seg = np.interp(np.arange(L), np.where(ok)[0], seg[ok])
    seg = medfilt(seg, 5) + okt
    kses = kf0[kay] > 0
    if YUM > 0 and kses.any():                          # isteğe bağlı: kaynağın kendi küçük oynamasından pay
        kl = np.log2(np.maximum(kf0[kay], 1)); seg[kses] += YUM * (kl[kses] - np.median(kl[kses]))
    F0[ha:hb] = np.where(kses, 2 ** seg, 0)
    y = min(6, L // 4); SP[hb - y:hb] *= np.linspace(1, 1e-3, y)[:, None]
y = pw.synthesize(F0, np.ascontiguousarray(SP), np.ascontiguousarray(AP), FS, FP)
sf.write(CIK, (y / (np.abs(y).max() + 1e-9) * 0.9).astype(np.float32), FS)
print(f"{CIK}: {len(y) / FS:.1f} sn; hedef eğri {okt:+d} oktav")
