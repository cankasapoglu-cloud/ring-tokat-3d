#!/usr/bin/env python3
"""sonuc.json + kanal sayfaları -> kanal-aboneleri.json, ozet.csv ve ekrana özet. Kullanım: python3 -I ozet.py <kanal sayfaları klasörü>"""
import re, json, sys, os, csv, statistics
D = os.path.dirname(os.path.abspath(__file__)); S = json.load(open(os.path.join(D, "sonuc.json"), encoding="utf8"))
def walk(o, key, out):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == key: out.append(v)
            walk(v, key, out)
    elif isinstance(o, list):
        for v in o: walk(v, key, out)
def abone(u):
    """Kanal sayfasının BAŞLIĞINDAKİ abone yazısı (sayfadaki başka kanalların sayıları alınmaz)."""
    p = os.path.join(sys.argv[1], re.sub(r"\W+", "_", u) + ".html")
    if not os.path.exists(p): return None
    h = open(p, encoding="utf8", errors="ignore").read()
    m = re.search(r'<script[^>]*id="yt-initial-data"[^>]*>(.*?)</script>', h, re.S) or re.search(r"ytInitialData\s*=\s*(\{.*?\})\s*;\s*</script>", h, re.S)
    if not m: return None
    bas = json.loads(m.group(1)).get("header", {}); out = []; walk(bas, "content", out); walk(bas, "accessibilityLabel", out)
    for s_ in out:
        if not isinstance(s_, str): continue
        s_ = re.sub(r"[\u200e\u2068\u2069]", "", s_)
        m = re.search(r"([\d.,]+)[\s\xa0]*(B|Mn|bin|milyon)?[\s\xa0]*abone", s_)
        if m: return int(float(m.group(1).replace(".", "").replace(",", ".")) * {"B": 1e3, "bin": 1e3, "Mn": 1e6, "milyon": 1e6, None: 1}[m.group(2)])
    return None
A = {}
for d in S.values():
    for v in d["video"][:10]:
        if v["kanal_url"] and v["kanal_url"] not in A: A[v["kanal_url"]] = abone(v["kanal_url"])
json.dump(A, open(os.path.join(D, "kanal-aboneleri.json"), "w", encoding="utf8"), ensure_ascii=False, indent=1)
print("abonesi okunan kanal:", sum(1 for v in A.values() if v is not None), "/", len(A))
def kisa(n): return "?" if n is None else (f"{n/1e6:.1f}Mn" if n >= 1e6 else f"{n/1e3:.0f}B" if n >= 1e3 else str(n))
sat = []
for q, d in S.items():
    V = d["video"][:10]; ab = [A.get(v["kanal_url"]) for v in V]
    kucuk = [v for v, a in zip(V, ab) if a is not None and a < 10000]
    yeni = [v for v in V if v["ay"] is not None and v["ay"] <= 12]
    sure = [v["sn"] for v in V if v["sn"]]
    r = {"arama": q, "kucuk_kanal": len(kucuk), "son_1_yil": len(yeni), "sarki_baslik": sum("şarkı" in (v["baslik"] or "").lower() for v in V),
         "3dk_alti": sum(s <= 180 for s in sure), "3_10dk": sum(180 < s <= 600 for s in sure), "10dk_ustu": sum(s > 600 for s in sure),
         "ortanca_izlenme": int(statistics.median([v["izlenme"] or 0 for v in V])) if V else 0,
         "en_iyi_kucuk": max(kucuk, key=lambda v: v["izlenme"] or 0) if kucuk else None, "en_iyi_yeni": max(yeni, key=lambda v: v["izlenme"] or 0) if yeni else None}
    sat.append(r)
    print(f"\n== {q} | küçük kanal {r['kucuk_kanal']}/10 | son 1 yıl {r['son_1_yil']} | şarkı {r['sarki_baslik']} | süre ≤3dk {r['3dk_alti']}, 3-10dk {r['3_10dk']}, >10dk {r['10dk_ustu']} | ortanca {kisa(r['ortanca_izlenme'])}")
    for k_, v in (("küçük", r["en_iyi_kucuk"]), ("yeni", r["en_iyi_yeni"])):
        if v: print(f"   en iyi {k_}: {v['baslik'][:60]} | {v['kanal'][:22]} ({kisa(A.get(v['kanal_url']))}) | {kisa(v['izlenme'])} | {v['ay']} ay | {v['sn']} sn")
    if d["shorts"]: print("   shorts:", "; ".join(f"{(s['baslik'] or '')[:34]} ({kisa(s['izlenme'])})" for s in d["shorts"][:4]))
with open(os.path.join(D, "ozet.csv"), "w", encoding="utf8", newline="") as f:
    w = csv.writer(f); w.writerow(["arama", "ilk10_kucuk_kanal", "ilk10_son_1_yil", "ilk10_basliginda_sarki", "sure_3dk_alti", "sure_3_10dk", "sure_10dk_ustu", "ortanca_izlenme"])
    for r in sat: w.writerow([r["arama"], r["kucuk_kanal"], r["son_1_yil"], r["sarki_baslik"], r["3dk_alti"], r["3_10dk"], r["10dk_ustu"], r["ortanca_izlenme"]])
