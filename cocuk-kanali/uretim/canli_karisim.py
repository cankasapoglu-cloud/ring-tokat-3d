#!/usr/bin/env python3
"""İngilizce Jingle Bells (d1) "canlı" karışım: ayrılmış kanallardan kurgu + vuruşa oturan sentez ritim katmanı + parlak EQ, sıkıştırma, -14 LUFS,
sonra perde değişmeden %9 hızlandırma (rubberband). Kredi harcamaz.
Katmanların hepsi bu betikte sentezlenir (dış örnek yok): el çırpma (süzgeçli gürültü patlamaları), kızak çanı (yüksek kısmi sesler + gürültü),
çocuk "hey!" sesi (d1'in kendi "hey!" hecesinin +5/+8/+12 yarım ses kopyaları, küçük zaman kaymalarıyla).
Kullanım: AYRIM=<ayrılmış kanallar klasörü> [SUSTUR="29.65-37.35"] python3 canli_karisim.py <çıktı.mp3> [tempo=1.09] [yarım ses=0]
Yan çıktı: <çıktı>.json = sözcük zamanları (kurgu.py biçimi, çıktının zaman çizelgesinde)."""
import json, os, re, subprocess, sys, numpy as np, soundfile as sf, librosa
from scipy.signal import butter, sosfilt
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/jingle-bells"; AY = os.environ["AYRIM"]; FS = 48000
CIK = sys.argv[1]; TEMPO = float(sys.argv[2]) if len(sys.argv) > 2 else 1.09; YS = float(sys.argv[3]) if len(sys.argv) > 3 else 0
def oku(p):
    y, _ = librosa.load(p, sr=FS, mono=False); y = np.atleast_2d(y).T; return np.repeat(y, 2, 1) if y.shape[1] == 1 else y
ins = oku(AY + "/d1_(Instrumental)_UVR-MDX-NET-Voc_FT.wav"); vok = oku(AY + "/d1_(Vocals)_UVR-MDX-NET-Voc_FT.wav"); n = min(len(ins), len(vok)); ins, vok = ins[:n], vok[:n]
SUS = [tuple(map(float, a.split("-"))) for a in os.environ.get("SUSTUR", "").split(",") if a]   # kaynak saniye aralıkları: vokal susturulur (ör. yanlış söz)
for a, b in SUS:
    i, j = int(a * FS), int(b * FS); k = int(0.08 * FS); vok[i:j] = 0; vok[i - k:i] *= np.linspace(1, 0, k)[:, None]
B = json.load(open(K + "/ezgi-deneme/d1_vurus.json"))["vurus"]; c = lambda i: B[i] - 0.05; SON = n / FS
# (başlangıç vuruşu, bitiş vuruşu, vokal var mı); None = dosya sonu
PARCA = [(12, 80, 1), (80, 112, 1), (80, 112, 1), (16, 48, 0), (80, 112, 1), (80, 112, 1), (136, None, 0)]
XF = int(0.03 * FS); I_, V_, vurus, t = [], [], [], 0.0; nakarat_bas = []; KELIME = []
for j, (a, b, v) in enumerate(PARCA):
    ta, tb = c(a), (c(b) if b else SON); s0, s1 = int(ta * FS), int(tb * FS)
    I_.append(ins[s0:s1]); V_.append(vok[s0:s1] * v)
    for i in range(a, b if b else len(B)):
        if B[i] < tb: vurus.append((t + B[i] - ta, i % 4))
    if a == 80 and (j == 0 or PARCA[j - 1][0] != 80): nakarat_bas.append(t)
    if v:                                                    # ekran yazısı için sözcük zamanları (çıktı zaman çizelgesinde, tempo sonrası)
        for w in json.load(open(K + "/ezgi-deneme/d1.json"))["words_timestamps"]:
            ws, we = w["start_ms"] / 1000, w["end_ms"] / 1000
            if ta - 0.08 <= ws < tb - 0.08 and not any(x <= ws < y for x, y in SUS) and we > ws:
                KELIME.append({"word": w["word"], "start_ms": round((t + max(ws, ta) - ta) / TEMPO * 1000), "end_ms": round((t + min(we, tb) - ta) / TEMPO * 1000)})
    t += tb - ta - XF / FS
def ekle(ps):
    out = ps[0].copy(); r = np.linspace(0, 1, XF)[:, None]
    for p in ps[1:]: out[-XF:] = out[-XF:] * (1 - r) + p[:XF] * r; out = np.concatenate([out, p[XF:]])
    return out
ins_k, vok_k = ekle(I_), ekle(V_); L = len(ins_k); rng = np.random.default_rng(7)
bp = lambda lo, hi: butter(4, [lo, hi], "bandpass", fs=FS, output="sos")
def alkis():
    s = np.zeros(int(0.18 * FS))
    for k, g in enumerate([0.6, 0.8, 1.0]):
        i = int(k * 0.011 * FS); m = int(0.15 * FS); s[i:i + m] += g * rng.standard_normal(m) * np.exp(-np.arange(m) / FS / (0.012 if k < 2 else 0.045))
    return sosfilt(bp(900, 4500), s)
def can(vur=1.0):
    m = int(0.22 * FS); tt = np.arange(m) / FS; s = np.zeros(m)
    for f in rng.uniform(5200, 11000, 7): s += np.sin(2 * np.pi * f * tt + rng.uniform(0, 6)) * np.exp(-tt / rng.uniform(0.03, 0.08))
    s += 0.5 * sosfilt(bp(6000, 14000), rng.standard_normal(m)) * np.exp(-tt / 0.02)
    return s * vur / 7
katman = np.zeros(L)
def koy(s, t, g):
    i = int(t * FS); j = min(L, i + len(s))
    if 0 <= i < L: katman[i:j] += g * s[:j - i]
for tv, k in vurus:
    if k in (1, 3): koy(alkis(), tv, 0.55)
    koy(can(1.0 if k in (0, 2) else 0.7), tv, 0.30); koy(can(0.55), tv + (B[1] - B[0]) / 2, 0.30)
# çocuk "hey!" sesi: d1'in "hey!" hecesi (51,66-52,20 sn), +5/+8/+12 yarım ses kopyaları
hey = librosa.to_mono(vok[int(51.66 * FS):int(52.20 * FS)].T)
kopya = [librosa.effects.pitch_shift(hey, sr=FS, n_steps=s) for s in (5, 8, 12)]
cocuk = np.zeros(len(hey) + int(0.05 * FS))
for k, h in enumerate(kopya): d = int(rng.uniform(0, 0.04) * FS); cocuk[d:d + len(h)] += h * (0.8 if k else 1.0)
cocuk /= np.abs(cocuk).max() + 1e-9; vs = B[1] - B[0]
for tn in nakarat_bas: koy(cocuk, tn - vs, 0.55)                         # nakarat girişinden bir vuruş önce "hey!"
A_len = c(112) - c(80) - XF / FS
for tn in nakarat_bas:
    for r in (0, 1): koy(cocuk, tn + r * A_len + (51.70 - c(80)), 0.35)   # d1'in kendi "hey!"lerine çocuk katmanı
mix = ins_k + np.repeat(katman[:, None], 2, 1) + vok_k * 10 ** (1.5 / 20)
mix *= np.linspace(0, 1, int(0.12 * FS)).tolist() + [1] * (L - int(0.12 * FS)) if False else 1
g = CIK + ".ham.wav"; sf.write(g, np.clip(mix / (np.abs(mix).max() + 1e-9) * 0.9, -1, 1), FS)
rb = f"rubberband=tempo={TEMPO}:pitch={2 ** (YS / 12):.6f}:transients=mixed:detector=compound:phase=laminar:window=standard:smoothing=on:formant=preserved:pitchq=quality:channels=together"
zin = f"{rb},equalizer=f=9000:t=h:w=1.2:g=3,equalizer=f=3200:t=q:w=1.0:g=1.5,highpass=f=35,acompressor=threshold=-18dB:ratio=2.5:attack=12:release=140:makeup=1"
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", g, "-af", zin, g + ".2.wav"], check=True)
olc = subprocess.run(["ffmpeg", "-v", "info", "-i", g + ".2.wav", "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
I = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", olc)[-1]); sure = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", g + ".2.wav"], capture_output=True, text=True).stdout)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", g + ".2.wav", "-af", f"volume={-14 - I:.2f}dB,alimiter=limit=0.89:level=disabled,afade=in:d=0.1,afade=out:st={sure - 0.6:.2f}:d=0.6",
                "-c:a", "libmp3lame", "-b:a", "192k", CIK], check=True)
os.unlink(g); os.unlink(g + ".2.wav")
json.dump({"words_timestamps": KELIME}, open(CIK[:-4] + ".json", "w", encoding="utf8"), ensure_ascii=False, indent=0)
ilk = (7.82 - c(12)) / TEMPO
print(f"{CIK}: {sure:.1f} sn, ilk söz {ilk:.2f} sn, nakarat girişleri {[round(x / TEMPO, 1) for x in nakarat_bas]}, vuruş {len(vurus)}")
