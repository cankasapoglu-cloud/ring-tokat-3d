#!/usr/bin/env python3
"""Bir şarkının taslak.json dosyasından sozler.json, sozler.txt ve sahneler.json dosyalarını yazar.
Kullanım: python3 dosya_yaz.py <şarkı klasörü>

taslak.json:
  baslik, baslik_yazi, ek_stil [..], yazilar {anahtar: [metin, renk(, dx, boy)]}, not
  nakarat / bitis: {satirlar [..], sahneler [..], yazi [..], efekt [..]?}      kitalar: [aynı biçimde dört kıta]
  sira (isteğe bağlı): bölüm sırası, örn. ["N","K1","K2","N","K3","K4","N","B"] (varsayılan budur)
  sureler_ms (isteğe bağlı): {"N": 7400, "K": 14800, "B": 8000}; giris_ms, bitis_ms; stil_poz / stil_neg (şarkıya özel müzik stili)
  kiyafet: karakterin bu şarkıdaki kıyafeti ve ikinci referansın ne olduğu (stil cümlesinin devamı)
  sahneler: [[ad, resim tarifi, hareket tarifi(, [referanslar])], ...]   ilk sahne ana karedir (öbür karelerin ikinci referansı)."""
import json, os, sys
D = os.path.abspath(sys.argv[1]); KLASOR = os.path.basename(D); T = json.load(open(os.path.join(D, "taslak.json"), encoding="utf8"))
NAK_EN = ["kids choir shouting along", "hand claps"]; NAK_TR = ["çocuk korosu hep birlikte bağırarak söyler", "alkışlı"]
KEDI = ("The orange kitten is exactly the same character as in reference image 1 (fluffy orange fur, cream belly, cream paws, cream tail tip, "
        "big round brown eyes, small pink nose)")
ORTAK = (" High-quality 3D CGI render in the style of modern 3D preschool nursery-rhyme cartoons, soft rounded toy-like shapes, smooth plush toy materials, "
         "vivid saturated colors, bright cheerful lighting, wide 16:9 composition, no text, no letters, no numbers, no logos, no watermark.")
SON = " Smooth, lively 3D cartoon animation. Static camera. No new characters or objects appear, no text."
SURE = dict({"N": 7400, "K": 14800, "B": 8000}, **T.get("sureler_ms", {}))
def bolum(ad, etiket, v, sure, nak=False):
    b = {"ad": ad, "etiket": etiket, "satirlar": v["satirlar"], "sure_ms": sure, "sahneler": v["sahneler"], "yazi": v.get("yazi") or [None] * len(v["satirlar"])}
    if v.get("efekt"): b["efekt"] = v["efekt"]
    if nak: b["stiller_tr"] = NAK_TR; b["stiller_en"] = NAK_EN
    assert len(b["satirlar"]) == len(b["sahneler"]) == len(b["yazi"]), (ad, len(b["satirlar"]), len(b["sahneler"]), len(b["yazi"]))
    return b
bolumler = []
for s in T.get("sira", ["N", "K1", "K2", "N", "K3", "K4", "N", "B"]):
    if s == "N": bolumler.append(bolum("Nakarat", "Chorus", T["nakarat"], SURE["N"], True))
    elif s == "B": bolumler.append(bolum("Bitiş", "Outro Verse", T["bitis"], SURE["B"]))
    else: i = int(s[1:]); bolumler.append(bolum(f"Kıta {i}", f"Verse {i}", T["kitalar"][i - 1], SURE["K"]))
adlar = {s[0] for s in T["sahneler"]}
for b in bolumler:
    for s in b["sahneler"]: assert s in adlar, ("sahne yok", s)
    for y in b["yazi"]:
        for anahtar in ([y] if isinstance(y, str) else [q[1] for q in (y or [])]): assert anahtar in T["yazilar"], ("yazı yok", anahtar)
soz = {"baslik": T["baslik"], "baslik_yazi": T["baslik_yazi"], "baslik_karesi": T["sahneler"][0][0], "baslik_y": T.get("baslik_y", 660), "model": "music_v2_5",
       "tempo_bpm": T.get("tempo_bpm", 130), "giris_ms": T.get("giris_ms", 3000), "bitis_ms": T.get("bitis_ms", 3000), "ek_stil": T.get("ek_stil", []),
       "yazilar": T["yazilar"], "bolumler": bolumler, "not": T.get("not", "")}
for k in ("stil_poz", "stil_neg", "son_klip_sn"):
    if k in T: soz[k] = T[k]
json.dump(soz, open(os.path.join(D, "sozler.json"), "w", encoding="utf8"), ensure_ascii=False, indent=1)
open(os.path.join(D, "sozler.txt"), "w", encoding="utf8").write("\n\n".join("\n".join(b["satirlar"]) for b in bolumler) + "\n")
ilk = T["sahneler"][0][0]; PITIR = "el-yikama/kare/01_giris.png"; sahneler = []
for s in T["sahneler"]:
    k = {"ad": s[0], "prompt": s[1], "video": s[2] + ("" if s[2].endswith("no text.") else SON)}
    if len(s) > 3: k["ref"] = s[3]
    elif s[0] == ilk: k["ref"] = [PITIR]
    sahneler.append(k)
json.dump({"not": "Kareler 16:9. 'ref' yoksa ortak referanslar kullanılır: 1 = Pıtır (El Yıkama karesi), 2 = bu şarkının ilk karesi. 'video' alanı klip için hareket tarifidir.",
           "kalite": "high", "ref": [PITIR, f"{KLASOR}/kare/{ilk}.png"], "stil": KEDI + T["kiyafet"] + ORTAK, "sahneler": sahneler},
          open(os.path.join(D, "sahneler.json"), "w", encoding="utf8"), ensure_ascii=False, indent=1)
print(KLASOR, len(sahneler), "sahne;", sum(len(b["satirlar"]) for b in bolumler), "satır;", len(bolumler), "bölüm")
