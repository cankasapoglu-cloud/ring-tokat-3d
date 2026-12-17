#!/usr/bin/env python3
"""Dışarıda üretilip klasöre konan kliplerin denetimi (ör. Hailuo sitesinde üretilenler). Kullanım: python3 klip_denetle.py <bölüm klasörü> [çıktı.jpg]
Her sahne için: klip var mı, süre, çözünürlük, kare hızı; klibin İLK görüntüsü sahnenin karesiyle (kare/<ad>.png) aynı mı (yanlış adlandırma yakalanır):
iki görüntü 64x36 griye indirilip ortalama mutlak fark ölçülür; ayrıca klibin ilk görüntüsüne EN ÇOK benzeyen kare bulunur (başka bir sahne çıkarsa ad karışmıştır).
Çıktı verilirse her klipten üç görüntülük (baş, orta, son) denetim sayfası yazılır."""
import json, os, subprocess, sys
import numpy as np
from PIL import Image
D = os.path.abspath(sys.argv[1]); S = json.load(open(os.path.join(D, "sahneler.json"), encoding="utf8"))
adlar = [s["ad"] for s in S["sahneler"] if not s["ad"].endswith("__2")]

def gri(im): return np.asarray(im.convert("L").resize((64, 36), Image.LANCZOS), np.float32)
def kare_al(f, t):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", f, "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True)
    import io
    return Image.open(io.BytesIO(r.stdout)).convert("RGB")
def bilgi(f):
    d = json.loads(subprocess.check_output(["ffprobe", "-v", "0", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate,codec_name:format=duration", "-of", "json", f]))
    s = d["streams"][0]; a, b = s["r_frame_rate"].split("/")
    return float(d["format"]["duration"]), s["width"], s["height"], float(a) / float(b), s["codec_name"]

kareler = {a: gri(Image.open(os.path.join(D, "kare", a + ".png"))) for a in adlar if os.path.exists(os.path.join(D, "kare", a + ".png"))}
sorun = 0; sayfa = []
for a in adlar:
    f = os.path.join(D, "klip", a + ".mp4")
    if not os.path.exists(f): print(f"{a:16s} YOK"); sorun += 1; continue
    try:
        sn, w, h, fps, kodek = bilgi(f); ilk = kare_al(f, 0.0); g = gri(ilk)
    except Exception as e:
        print(f"{a:16s} OKUNAMADI: {e}"); sorun += 1; continue
    fark = {k: float(np.abs(g - v).mean()) for k, v in kareler.items()}; en = min(fark, key=fark.get)
    not_ = []
    if en != a: not_.append(f"İLK GÖRÜNTÜ BAŞKA SAHNEYE BENZİYOR: {en} (fark {fark[en]:.1f}; kendi karesiyle {fark.get(a, -1):.1f})")
    elif fark[a] > 12: not_.append(f"ilk görüntü kareden uzak (fark {fark[a]:.1f})")
    if not 5.0 <= sn <= 10.5: not_.append(f"süre {sn:.2f}")
    if h < 700: not_.append(f"çözünürlük düşük {w}x{h}")
    sorun += bool(not_)
    print(f"{a:16s} {sn:5.2f} sn {w}x{h} {fps:.0f} fps {kodek} fark {fark.get(a, -1):4.1f} " + ("SORUN: " + "; ".join(not_) if not_ else "tamam"))
    if len(sys.argv) > 2: sayfa.append([ilk.resize((480, 270)), kare_al(f, sn / 2).resize((480, 270)), kare_al(f, max(0, sn - 0.15)).resize((480, 270))])
print(f"sorunlu ya da eksik: {sorun}/{len(adlar)}")
if len(sys.argv) > 2 and sayfa:
    im = Image.new("RGB", (1440, 270 * len(sayfa)))
    for i, uc in enumerate(sayfa):
        for j, p in enumerate(uc): im.paste(p, (j * 480, i * 270))
    im.save(sys.argv[2], quality=85); print("denetim sayfası:", sys.argv[2])
