#!/usr/bin/env python3
"""Öne çıkan küçük kanalların Videolar ve Shorts sekmelerini okur (ilk sayfa). Kullanım: python3 -I ornek_kanal.py <indirme klasörü> [--indir]"""
import re, json, sys, os, subprocess, time
D = os.path.dirname(os.path.abspath(__file__)); H = sys.argv[1]
S = json.load(open(os.path.join(D, "sonuc.json"), encoding="utf8")); A = json.load(open(os.path.join(D, "kanal-aboneleri.json"), encoding="utf8"))
AD = ["Dodo Çocuk Kulübü", "Çizgistan TV", "Çınar Land TV", "Kısa Çizgi Fİlm", "Öznur’la Okul Öncesi", "KOKO TV", "Pomçik ve Bombik", "Kokonat Çocuk Şarkıları", "Çocuklar İçin Büyük İnsanlar", "Öğretmenimin Sesi"]
URL = {}
for d in S.values():
    for v in d["video"]:
        for a in AD:
            if v["kanal"] and v["kanal"].strip().startswith(a[:14]) and v["kanal_url"]: URL[a] = v["kanal_url"]
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
def walk(o, key, out):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == key: out.append(v)
            walk(v, key, out)
    elif isinstance(o, list):
        for v in o: walk(v, key, out)
def veri(p):
    h = open(p, encoding="utf8", errors="ignore").read()
    m = re.search(r'<script[^>]*id="yt-initial-data"[^>]*>(.*?)</script>', h, re.S) or re.search(r"ytInitialData\s*=\s*(\{.*?\})\s*;\s*</script>", h, re.S)
    return json.loads(m.group(1)) if m else {}
R = {}
for a, u in URL.items():
    R[a] = {"url": u, "abone": A.get(u)}
    for sekme in ("videos", "shorts"):
        p = os.path.join(H, re.sub(r"\W+", "_", u) + "_" + sekme + ".html")
        if "--indir" in sys.argv and not (os.path.exists(p) and os.path.getsize(p) > 50000):
            subprocess.run(["curl", "-s", "--max-time", "40", f"https://www.youtube.com{u}/{sekme}?hl=tr&gl=TR", "-H", "Accept-Language: tr", "-A", UA, "-o", p]); time.sleep(1.0)
        if not os.path.exists(p): continue
        j = veri(p)
        if sekme == "videos":
            out = []; walk(j, "lockupViewModel", out); L = []
            for l in out:
                c = []; walk(l, "content", c); c = [x for x in c if isinstance(x, str)]
                b = []; walk(l, "thumbnailBadgeViewModel", b)
                L.append({"baslik": c[0] if c else None, "izlenme": c[1] if len(c) > 1 else None, "yas": c[2] if len(c) > 2 else None, "sure": b[0].get("text") if b else None})
            R[a]["videolar"] = L
        else:
            out = []; walk(j, "shortsLockupViewModel", out)
            R[a]["shorts"] = [{"baslik": s_.get("overlayMetadata", {}).get("primaryText", {}).get("content"), "izlenme": s_.get("overlayMetadata", {}).get("secondaryText", {}).get("content")} for s_ in out]
json.dump(R, open(os.path.join(D, "ornek-kanallar.json"), "w", encoding="utf8"), ensure_ascii=False, indent=1)
for a, r in R.items():
    V = r.get("videolar", []); K = r.get("shorts", [])
    print(f"\n== {a} | abone {r['abone']} | ilk sayfada {len(V)} video, {len(K)} shorts")
    for v in V[:14]: print(f"   {str(v['sure']):>8} | {str(v['izlenme'])[:22]:22s} | {str(v['yas'])[:12]:12s} | {str(v['baslik'])[:70]}")
    if V: print("   en eski görünen:", V[-1]["yas"], "|", V[-1]["izlenme"])
    if K: print("   shorts:", "; ".join(f"{str(s_['baslik'])[:30]} [{s_['izlenme']}]" for s_ in K[:10]))
