import re, json, sys, os, subprocess, time, urllib.parse
ham = sys.argv[1]; cikti = sys.argv[2]
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
SORGU = ["el yıkama şarkısı", "itfaiye şarkısı", "diş fırçalama şarkısı", "oyuncakları toplama şarkısı", "günaydın şarkısı çocuk", "tren şarkısı çocuk",
 "orman hayvanları şarkısı", "banyo şarkısı", "kedi ailesi şarkısı", "yılbaşı şarkısı çocuk", "yeni yıl şarkısı çocuklar için", "mutlu yıllar şarkısı çocuk",
 "El Yıkama Şarkısı DuDeK Stüdyo", "Pıtır çocuk şarkıları",
 "yerli malı haftası şarkısı", "enerji tasarrufu haftası şarkısı", "kardan adam şarkısı", "kış şarkısı okul öncesi", "karne şarkısı", "23 nisan şarkısı okul öncesi",
 "orman haftası şarkısı", "anneler günü şarkısı okul öncesi", "trafik haftası şarkısı", "kütüphane haftası şarkısı", "yaşlılar haftası şarkısı", "sivil savunma günü şarkısı okul öncesi"]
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
S = {}
for i, q in enumerate(SORGU):
    f = os.path.join(ham, f"{i:02d}.html")
    if not os.path.exists(f) or os.path.getsize(f) < 100000:
        subprocess.run(["curl", "-s", "--max-time", "40", "https://www.youtube.com/results?hl=tr&gl=TR&search_query=" + urllib.parse.quote(q), "-H", "Accept-Language: tr", "-A", UA, "-o", f])
        time.sleep(1.5)
    h = open(f, encoding="utf8", errors="ignore").read()
    m = re.search(r"ytInitialData\s*=\s*(\{.*?\})\s*;\s*</script>", h, re.S) or re.search(r'<script[^>]*id="yt-initial-data"[^>]*>(.*?)</script>', h, re.S)
    if not m: S[q] = None; print("VERİ YOK", q, len(h)); continue
    j = json.loads(m.group(1)); out = []; walk(j, "videoRenderer", out); R = []
    for v in out:
        R.append({"id": v.get("videoId"), "baslik": "".join(r.get("text", "") for r in v.get("title", {}).get("runs", [])),
                  "kanal": "".join(r.get("text", "") for r in v.get("ownerText", {}).get("runs", [])),
                  "izlenme": sayi(v.get("viewCountText", {}).get("simpleText")), "yas": v.get("publishedTimeText", {}).get("simpleText"),
                  "sure": v.get("lengthText", {}).get("simpleText")})
    S[q] = R
json.dump(S, open(cikti, "w", encoding="utf8"), ensure_ascii=False, indent=1)
for q, R in S.items():
    if R is None: continue
    biz = [k + 1 for k, r in enumerate(R) if "DuDeK" in r["kanal"]]
    print(f"\n== {q}  ({len(R)} sonuç)  bizim sıra: {biz or 'yok'}")
    for k, r in enumerate(R[:8]): print(f"  {k+1}. {r['baslik'][:58]} | {r['kanal'][:22]} | {r['izlenme']} | {r['yas']} | {r['sure']}")
