#!/usr/bin/env python3
"""Devam klipleri: klip_plan.json'da iki klip isteyen kareler için ana klibin son karesinden '<kare>__2' sahnesi ekler (sahneler.json).
Kullanım: python3 devam_klip.py <bölüm klasörü>   (sonra: klip_uret.py <klasör> hepsi)"""
import json, os, subprocess, sys
D = os.path.abspath(sys.argv[1]); P = json.load(open(os.path.join(D, "klip_plan.json")))["plan"]
S = json.load(open(os.path.join(D, "sahneler.json"), encoding="utf8")); ada = {s["ad"]: s for s in S["sahneler"]}; ekle = 0
for kare, plan in P.items():
    if len(plan) < 2 or kare + "__2" in ada: continue
    k = os.path.join(D, "klip", kare + ".mp4")
    if not os.path.exists(k): print("ana klip yok:", kare); continue
    png = os.path.join(D, "kare", kare + "__2.png")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-sseof", "-0.1", "-i", k, "-frames:v", "1", "-update", "1", png], check=True)
    v = ada[kare]["video"].replace("Smooth, gentle", "The scene continues calmly with small natural movements, the camera drifts slowly. Smooth, gentle")
    S["sahneler"].append({"ad": kare + "__2", "prompt": ada[kare]["prompt"], "video": v, "ilk_kare": "kare/" + kare + "__2.png", "sure": plan[1]}); ekle += 1
json.dump(S, open(os.path.join(D, "sahneler.json"), "w", encoding="utf8"), ensure_ascii=False, indent=1); print("eklenen devam sahnesi:", ekle)
