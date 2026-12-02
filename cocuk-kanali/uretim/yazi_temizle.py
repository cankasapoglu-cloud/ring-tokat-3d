#!/usr/bin/env python3
"""Ekran yazısı son işlemi (yazi.mjs'den sonra): 1) harflerin içinde kalan küçük koyu lekeleri siler (çizimde kalan izler; virgülü noktalı
virgül gibi gösteriyordu), 2) söz satırlarının ve kapanış kartının arkasına yarı saydam koyu şerit koyar (açık zeminde okunsun).
Kullanım: python3 yazi_temizle.py <şarkı klasörü>"""
import glob, os, sys, numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
D = sys.argv[1]
for yol in sorted(glob.glob(os.path.join(D, "yazi", "*.png"))):
    ad = os.path.basename(yol)[:-4]; im = np.array(Image.open(yol).convert("RGBA")).astype(np.int16)
    r, g, b, a = im[..., 0], im[..., 1], im[..., 2], im[..., 3]; parlak = (a > 200) & ((r + g + b) > 450)
    koyu = (a > 200) & ((r + g + b) < 380); lab, n = nd.label(koyu); duzelt = 0
    for i, sl in enumerate(nd.find_objects(lab), 1):
        m = lab[sl] == i
        if m.sum() > 40: continue
        y0, y1, x0, x1 = max(0, sl[0].start - 3), sl[0].stop + 3, max(0, sl[1].start - 3), sl[1].stop + 3
        cevre = parlak[y0:y1, x0:x1] & ~(lab[y0:y1, x0:x1] == i)
        if cevre.mean() < 0.6: continue                                        # yalnız dolgunun içinde kalan lekeler
        renk = np.median(im[y0:y1, x0:x1][cevre], axis=0); im[sl][m] = renk; duzelt += 1
    out = Image.fromarray(im.clip(0, 255).astype(np.uint8))
    if ad.startswith(("satir_", "k_")) or ad == "kapanis":
        kutu = out.getbbox(); serit = Image.new("RGBA", out.size, (0, 0, 0, 0)); p = 22
        ImageDraw.Draw(serit).rounded_rectangle((max(0, kutu[0] - p), max(0, kutu[1] - p // 2), min(out.width - 1, kutu[2] + p), min(out.height - 1, kutu[3] + p // 2)), radius=28, fill=(12, 16, 40, 135))
        serit.alpha_composite(out); out = serit
    out.save(yol)
print("yazılar temizlendi:", D)
