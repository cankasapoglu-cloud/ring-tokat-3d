#!/usr/bin/env python3
"""Mutlu Yıllar! kapağı (1280x720): hazır kare + yazi/kapak.png (yazi.mjs'in ürettiği renkli başlık). Yeni görüntü üretmez.
Kullanım: python3 kapak.py [kare adı=t_konfeti] [çıktı=../../buyume/yukleme-paketi/22-mutlu-yillar-hop-hop-kapak.jpg] [yazı genişliği=1080] [üst boşluk=8]"""
import os, sys
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); os.chdir(D)
kare = sys.argv[1] if len(sys.argv) > 1 else "t_konfeti"
cikti = sys.argv[2] if len(sys.argv) > 2 else os.path.join("..", "..", "buyume", "yukleme-paketi", "22-mutlu-yillar-hop-hop-kapak.jpg")
gen = int(sys.argv[3]) if len(sys.argv) > 3 else 1080; ust = int(sys.argv[4]) if len(sys.argv) > 4 else 8
im = Image.open(os.path.join("kare", kare + ".png")).convert("RGB").resize((1280, 720), Image.LANCZOS)
y = Image.open(os.path.join("yazi", "kapak.png")); y = y.crop(y.getbbox()); y = y.resize((gen, round(y.height * gen / y.width)), Image.LANCZOS)
im.paste(y, ((1280 - gen) // 2, ust), y)
im.save(cikti, quality=92); print(cikti, im.size, f"{os.path.getsize(cikti) / 1e3:.0f} KB")
