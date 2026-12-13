#!/usr/bin/env python3
"""YouTube arama sayfalarını (ham HTML) ayıklar: videolar ve Shorts rafı. Kullanım: python3 -I ayikla.py <ham klasörü> <çıktı.json>"""
import re, json, sys, os
ham, cikti = sys.argv[1], sys.argv[2]
SORGU = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sorgular.json"), encoding="utf8"))
def walk(o, key, out):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == key: out.append(v)
            walk(v, key, out)
    elif isinstance(o, list):
        for v in o: walk(v, key, out)
def sayi(t):
    if not t: return None
    t = t.replace("\xa0", " "); m = re.search(r"([\d.,]+)\s*(B|Mn|Mr)?", t)
    if not m: return None
    x = m.group(1)
    if m.group(2): return int(float(x.replace(".", "").replace(",", ".")) * {"B": 1e3, "Mn": 1e6, "Mr": 1e9}[m.group(2)])
    return int(x.replace(".", "").replace(",", ""))
def sn(t):
    if not t: return None
    p = [int(x) for x in t.split(":")]; return sum(v * 60 ** k for k, v in enumerate(reversed(p)))
def ay(t):
    m = re.search(r"(\d+)\s*(saniye|dakika|saat|gün|hf|hafta|ay|yıl)", t or "")
    if not m: return None
    return round(int(m.group(1)) * {"saniye": 0, "dakika": 0, "saat": 0.001, "gün": 1 / 30, "hf": 0.25, "hafta": 0.25, "ay": 1, "yıl": 12}[m.group(2)], 2)
S = {}
for i, q in enumerate(SORGU):
    h = open(os.path.join(ham, f"{i:02d}.html"), encoding="utf8", errors="ignore").read()
    m = re.search(r"ytInitialData\s*=\s*(\{.*?\})\s*;\s*</script>", h, re.S) or re.search(r'<script[^>]*id="yt-initial-data"[^>]*>(.*?)</script>', h, re.S)
    if not m: S[q] = None; continue
    j = json.loads(m.group(1)); out = []; walk(j, "videoRenderer", out); V = []
    for v in out:
        r = (v.get("ownerText", {}).get("runs") or [{}])[0]
        V.append({"id": v.get("videoId"), "baslik": "".join(x.get("text", "") for x in v.get("title", {}).get("runs", [])), "kanal": r.get("text"),
                  "kanal_url": r.get("navigationEndpoint", {}).get("browseEndpoint", {}).get("canonicalBaseUrl"),
                  "izlenme": sayi(v.get("viewCountText", {}).get("simpleText")), "ay": ay(v.get("publishedTimeText", {}).get("simpleText")),
                  "sn": sn(v.get("lengthText", {}).get("simpleText"))})
    out = []; walk(j, "shortsLockupViewModel", out); K = []
    for s_ in out:
        om = s_.get("overlayMetadata", {})
        K.append({"id": s_.get("onTap", {}).get("innertubeCommand", {}).get("reelWatchEndpoint", {}).get("videoId"),
                  "baslik": om.get("primaryText", {}).get("content"), "izlenme": sayi(om.get("secondaryText", {}).get("content"))})
    S[q] = {"video": V, "shorts": K}
json.dump(S, open(cikti, "w", encoding="utf8"), ensure_ascii=False, indent=1)
print(sum(1 for v in S.values() if v), "sorgu;", sum(len(v["video"]) for v in S.values() if v), "video;", sum(len(v["shorts"]) for v in S.values() if v), "shorts")
