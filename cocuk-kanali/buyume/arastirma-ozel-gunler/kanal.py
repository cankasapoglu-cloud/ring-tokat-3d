import re, json, sys, os, subprocess, time
ham, kdir = sys.argv[1], sys.argv[2]
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
HEDEF = {14: 8, 15: 8, 16: 3, 21: 3, 23: 8, 24: 6}   # sorgu no: ilk kaç sonuç
def walk(o, key, out):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == key: out.append(v)
            walk(v, key, out)
    elif isinstance(o, list):
        for v in o: walk(v, key, out)
K = {}
for no, n in HEDEF.items():
    h = open(os.path.join(ham, f"{no:02d}.html"), encoding="utf8", errors="ignore").read()
    m = re.search(r"ytInitialData\s*=\s*(\{.*?\})\s*;\s*</script>", h, re.S) or re.search(r'<script[^>]*id="yt-initial-data"[^>]*>(.*?)</script>', h, re.S)
    out = []; walk(json.loads(m.group(1)), "videoRenderer", out)
    for v in out[:n]:
        r = v.get("ownerText", {}).get("runs", [{}])[0]
        url = r.get("navigationEndpoint", {}).get("browseEndpoint", {}).get("canonicalBaseUrl") or ""
        if url: K[r.get("text")] = url
for ad, url in K.items():
    f = os.path.join(kdir, re.sub(r"\W+", "_", url) + ".html")
    if not os.path.exists(f) or os.path.getsize(f) < 50000:
        subprocess.run(["curl", "-s", "--max-time", "40", "https://www.youtube.com" + url + "?hl=tr&gl=TR", "-H", "Accept-Language: tr", "-A", UA, "-o", f]); time.sleep(1.2)
    h = open(f, encoding="utf8", errors="ignore").read()
    m = re.search(r'"metadataParts":\[\{"text":\{"content":"([^"]+ abone)"', h) or re.search(r'"content":"([\d.,]+(?:\s|\\u00a0)?(?:B|Mn)? abone)"', h)
    print(f"{ad[:34]:34s} | {m.group(1) if m else '?'}")   # kanal sayfasının başlığındaki abone yazısı
