#!/usr/bin/env python3
"""d1 (ElevenLabs İngilizce Jingle Bells denemesi) bölümlerinden ses kurgusu. Kesimler ölçü başında (vuruş − 50 ms), birleşimlerde 30 ms çapraz geçiş.
Kullanım: python3 d1_kurgu.py tr <çıktı.mp3>   -> Türkçe nakarat örneği (d1 çalgısı + Türkçe vokal A1, A2)
          python3 d1_kurgu.py en <çıktı.mp3>   -> İngilizce tam sürüm: giriş+kıta, nakarat×2, çalgı arası (kıtanın çalgısı, 8 ölçü), nakarat×2, bitiş"""
import json, os, subprocess, sys, numpy as np, soundfile as sf, librosa
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/jingle-bells"
AY = os.environ.get("AYRIM", "")                      # ayrılmış kanalların klasörü (audio-separator çıktısı)
FS = 48000; oku = lambda p: librosa.load(p, sr=FS, mono=False)[0].T if True else None
def oku2(p):
    y, _ = librosa.load(p, sr=FS, mono=False); y = np.atleast_2d(y).T
    return np.repeat(y, 2, 1) if y.shape[1] == 1 else y
B = json.load(open(K + "/ezgi-deneme/d1_vurus.json"))["vurus"]; c = lambda i: B[i] - 0.05
mix = oku2(K + "/ezgi-deneme/d1.mp3"); ins = oku2(AY + "/d1_(Instrumental)_UVR-MDX-NET-Voc_FT.wav"); dvok = oku2(AY + "/d1_(Vocals)_UVR-MDX-NET-Voc_FT.wav")
n = min(len(mix), len(ins)); mix, ins = mix[:n], ins[:n]
kes = lambda y, a, b: y[int(a * FS):int(b * FS) if b else None]
def ekle(parcalar, xf=0.03):
    k = int(xf * FS); out = parcalar[0].copy()
    for p in parcalar[1:]:
        r = np.linspace(0, 1, k)[:, None]; out[-k:] = out[-k:] * (1 - r) + p[:k] * r; out = np.concatenate([out, p[k:]])
    return out
def reverb(v, wet=0.12):
    t = np.arange(int(0.7 * FS)) / FS; ir = np.random.default_rng(1).standard_normal(len(t)) * np.exp(-t / 0.18); ir /= np.abs(ir).sum() / 3
    from scipy.signal import fftconvolve
    return v * (1 - wet) + fftconvolve(v, ir[:, None], axes=0)[:len(v)] * wet
A0, A1 = c(80), c(112)
if sys.argv[1] == "tr":
    D = K + "/d1-turkce"; parca = []
    hedef_rms = np.sqrt(np.mean(kes(dvok, A0, A1) ** 2))
    EK = os.environ.get("VOKAL_EK", "")          # ör. "_klon": vokal_A1_klon.wav
    for ad in ("vokal_A1" + EK + ".wav", "vokal_A2" + EK + ".wav"):
        v = oku2(D + "/" + ad)[:n]; seg = kes(v, A0, A1); seg = seg * hedef_rms / (np.sqrt(np.mean(seg ** 2)) + 1e-9)
        parca.append(kes(ins, A0, A1) + reverb(seg))
    y = ekle([kes(ins, c(72), A0)] + parca + [kes(ins, c(136), None)])
else:
    y = ekle([kes(mix, 0, A0), kes(mix, A0, A1), kes(mix, A0, A1), kes(ins, c(16), c(48)), kes(mix, A0, A1), kes(mix, A0, A1), kes(ins, c(136), None)])
gecici = sys.argv[2] + ".wav"; sf.write(gecici, np.clip(y, -1, 1), FS)
olc = subprocess.run(["ffmpeg", "-v", "info", "-i", gecici, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
import re; I = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", olc)[-1])
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", gecici, "-af", f"volume={-14 - I:.2f}dB,alimiter=limit=0.89:level=disabled,afade=out:st={len(y) / FS - 0.6:.2f}:d=0.6",
                "-c:a", "libmp3lame", "-b:a", "192k", sys.argv[2]], check=True); os.unlink(gecici)
print(sys.argv[2], f"{len(y) / FS:.1f} sn")
