#!/usr/bin/env python3
"""Dikey Shorts (1080x1920): uzun videonun kurgusundan bir bölümü, yeni görüntü ya da şarkı üretmeden dikey kurar (kredi harcamaz).

Düzen önceki Shorts'larla aynı: üstte ve altta bulanık zemin, ortada 1080x1150 net alan (y 384-1534).
  - Gövde: kurgu.py --yazisiz ile yazısız 16:9 kurgu (aynı sahneler, aynı kesimler, aynı ses düzeyi); buradan istenen satır aralığı kesilir.
  - Net alan 16:9 karenin %53'ünü gösterir. Sahne sahne çerçeve verilebilir:  "cerceve": {"<sahne>": [0.36, 0.64]}  = kırpma merkezi karenin
    yatayda neresinde başlar ve biter (kaydırma; tek sayı = sabit).  {"<sahne>": {"genis": 0.8}} = karenin %80'i gösterilir (net alan kısalır),
    {"genis": 0.8, "merkez": 0.45} ile yeri de verilir.
  - Sözler alt bantta, kelime kelime yanar (karaoke). Uzun satırlar en çok 18 harflik sıralara bölünür, iki sıra bir "sayfa"dır; sayfa, sözcükleri
    söylenirken ekranda kalır. Bütün sayfalar aynı puntodadır. Yazı, YouTube'un sağdaki düğmelerine ve alttaki başlık alanına girmez.
  - sozler.json'daki "zamanli" yazılar (geri sayım rakamları, "MUTLU YILLAR!") üst bantta, ortada gösterilir (yüzlerin üstüne binmez).
    "ust_y": {"<anahtar>": 500} ile bir yazının düşey yeri değiştirilebilir (ör. geniş sahnede resmin hemen üstü).

Tarif dosyası (json): {"shorts": [{"ad": "22-mutlu-yillar-shorts", "no": "22", "baslik": "...", "klasor": "hop-hop-yeni-yil/video_bando", "sarki": "sarki",
                                   "ilk_satir": 16, "son_satir": 21, "ek_sn": 0.3, "cerceve": {...}}]}
  ilk_satir / son_satir: şarkı satırlarının sırası (0'dan). Kesit, ilk satırın sahne geçişinde başlar; son satırdan sonraki geçişte (+ek_sn) biter.
  "bit_sn" verilirse bitiş o saniyedir (gövdenin zamanında).
Kullanım: python3 uretim/shorts.py <tarif.json> [ad ...] [--govde=<gövdelerin duracağı klasör>]     (çıktılar tarif dosyasının klasörüne yazılır)"""
import json, os, shutil, subprocess, sys, tempfile
from PIL import Image
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); BETIK = os.path.dirname(os.path.abspath(__file__))
TARIF = os.path.abspath(sys.argv[1]); CIKTI_KL = os.path.dirname(TARIF)
istenen = [a for a in sys.argv[2:] if not a.startswith("--")]
GOVDE = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--govde=")), os.path.join(tempfile.gettempdir(), "shorts_govde")); os.makedirs(GOVDE, exist_ok=True)
FPS = 24; G, Y = 1080, 1920; NET_Y, NET_H = 384, 1150; NET_G = 2 * round(NET_H * 16 / 9 / 2)          # net alan: 16:9 kare 1150 yüksekliğe ölçeklenir (2044 px), 1080'i görünür
SOZ_X, SOZ_Y, SOZ_EN = 530, 1430, 800                 # söz bloğunun merkezi ve en çok genişliği (sağdaki düğmelere girmesin)
UST_X, UST_Y, UST_EN, UST_BOY = 540, 208, 980, 290    # üst banttaki yazılar (rakamlar, "MUTLU YILLAR!")
NOKTA = ",;:!?…"

def siralar(sozcukler, enc=18):
    """Sözcükleri en çok `enc` harflik sıralara böler; virgülden sonra bölmeyi yeğler. Dönen: [[sözcük sırası, ...], ...]"""
    sira, bu = [], []
    for i, w in enumerate(sozcukler):
        aday = " ".join(sozcukler[j] for j in bu + [i])
        onceki = " ".join(sozcukler[j] for j in bu)
        if bu and (len(aday) > enc or (onceki[-1] in NOKTA and len(onceki) >= 8)): sira.append(bu); bu = []
        bu.append(i)
    if bu: sira.append(bu)
    return sira

def sayfalar(sozcukler):
    """Sıraları ikişer ikişer sayfalar; iki sıralı sayfada sıraları dengeler. Dönen: [(ilk sözcük, son sözcük+1, "sıra 1 / sıra 2"), ...]"""
    s = siralar(sozcukler); out = []
    for p in range(0, len(s), 2):
        a = s[p]; b = s[p + 1] if p + 1 < len(s) else []
        uz = lambda r: len(" ".join(sozcukler[j] for j in r))
        while b and len(a) > 1 and sozcukler[a[-1]][-1] not in NOKTA and max(uz(a[:-1]), uz([a[-1]] + b)) < max(uz(a), uz(b)): b = [a[-1]] + b; a = a[:-1]
        metin = " ".join(sozcukler[j] for j in a) + (" / " + " ".join(sozcukler[j] for j in b) if b else "")
        out.append((a[0], (b or a)[-1] + 1, metin))
    return out

def kirp(yol, hedef, olcek=None, en=None, boy=None):
    """PNG'yi dolu kısmına kırpar, ölçekler (ya da en/boy sınırına sığdırır); (yol, genişlik, yükseklik) döner."""
    im = Image.open(yol).convert("RGBA"); im = im.crop(im.getbbox())
    if olcek is None: olcek = min(en / im.width, boy / im.height, 1.0)
    im = im.resize((max(2, round(im.width * olcek)), max(2, round(im.height * olcek))), Image.LANCZOS); im.save(hedef); return hedef, im.width, im.height

def kur(T):
    D = os.path.join(KOK, T["klasor"]); govde = os.path.join(GOVDE, T.get("no", T["ad"])); cikti = os.path.join(CIKTI_KL, T["ad"] + ".mp4")
    if not (os.path.exists(govde + ".mp4") and os.path.exists(govde + ".kurgu.json")):
        subprocess.run([sys.executable, os.path.join(BETIK, "kurgu.py"), D, T["sarki"], govde, "--yazisiz"], check=True, stdout=subprocess.DEVNULL)
    K = json.load(open(govde + ".kurgu.json", encoding="utf8")); kes, L = K["kes"], K["satirlar"]
    i0 = next(i for i, s in enumerate(L) if not s.get("ara") and s["sira"] == T["ilk_satir"]); i1 = next(i for i, s in enumerate(L) if not s.get("ara") and s["sira"] == T["son_satir"])
    T0 = kes[i0]; T1 = min(K["son"], T["bit_sn"] if "bit_sn" in T else kes[i1 + 1] + T.get("ek_sn", 0.0)); T1 = T0 + round((T1 - T0) * FPS) / FPS; SURE = T1 - T0
    GEC = tempfile.mkdtemp()
    # ---- söz sayfaları (karaoke) -------------------------------------------------------------------------------------
    yazilar, soz = {}, []                                    # soz: (anahtar, başla, bitir)
    for i in range(i0, len(L)):
        s = L[i]
        if s.get("ara") or s["yazi"] == [] or s["bas"] >= T1: continue          # yazi: [] = satır yazısı yok (rakamlar "zamanli" ile gelir)
        W = s["metin"].split(); bitis = min(kes[i + 1] - 0.05, s["bit"] + 0.8, T1); an = [s["bas"] - 0.12] + [t - 0.03 for t in s["soz"]] + [bitis]
        for p, (a, b, metin) in enumerate(sayfalar(W)):
            for n in range(a + (1 if p else 0), b + 1):       # n = şimdiye dek söylenen sözcük sayısı; söylenmekte olan sözcüğün sayfası gösterilir
                ad = f"k_{s['sira']}_{p}_{n - a}"; yazilar[ad] = [metin, f"karaoke:{n - a}", 0, 120]
                if an[n + 1] > an[n] and an[n] < T1: soz.append((ad, an[n], min(an[n + 1], T1)))
    json.dump({"yazilar": yazilar, "baslik_yazi": "-"}, open(os.path.join(GEC, "sozler.json"), "w", encoding="utf8"), ensure_ascii=False)
    subprocess.run(["node", os.path.join(BETIK, "yazi.mjs"), GEC], check=True, stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable, os.path.join(BETIK, "yazi_temizle.py"), GEC], check=True, stdout=subprocess.DEVNULL)
    enler = {ad: Image.open(os.path.join(GEC, "yazi", ad + ".png")).getbbox() for ad in yazilar}
    olcek = min(0.85, SOZ_EN / max(k[2] - k[0] for k in enler.values())) if enler else 1.0          # tek ölçek: bütün sayfalar aynı puntoda
    # ---- kaplamalar: (resim yolu, x, y, başla, bitir, solma) ----------------------------------------------------------------
    kap = []
    for ad, t0, t1 in soz:
        yol, w, h = kirp(os.path.join(GEC, "yazi", ad + ".png"), os.path.join(GEC, ad + ".png"), olcek=olcek); kap.append((yol, SOZ_X - w // 2, SOZ_Y - h // 2, t0 - T0, t1 - T0, 0.0))
    for z in K["zamanli"]:
        if z[2] <= T0 or z[1] >= T1: continue
        yol, w, h = kirp(os.path.join(D, "yazi", z[0] + ".png"), os.path.join(GEC, "z_" + z[0] + ".png"), en=UST_EN, boy=UST_BOY); kap.append((yol, UST_X - w // 2, T.get("ust_y", {}).get(z[0], UST_Y) - h // 2, z[1] - T0, min(z[2], T1) - T0, 0.08))
    # ---- sahneler ve çerçeve -----------------------------------------------------------------------------------------------
    C = T.get("cerceve", {}); w0 = G / NET_G; dar, genis = [], []          # dar: (ta, tb, x0, x1) net alan kaydırması; genis: (ta, tb, oran, merkez)
    for ad, t0, t1, *_ in K["sahne"]:
        ta, tb = max(t0, T0) - T0, min(t1, T1) - T0
        if tb - ta < 0.02: continue
        c = C.get(ad[5:] if ad.startswith("kare:") else ad, 0.5)
        if isinstance(c, dict): genis.append((ta, tb, c["genis"], c.get("merkez", 0.5))); continue
        c0, c1 = (c, c) if isinstance(c, (int, float)) else c
        # kaydırma sahnenin bütününe göre verilir; kesit sahnenin ortasında başlıyor ya da bitiyorsa o andaki yerinden sürer
        f = lambda t: c0 + (c1 - c0) * (t + T0 - t0) / (t1 - t0); px = lambda c_: min(NET_G - G, max(0, round((c_ - w0 / 2) * NET_G)))
        dar.append((ta, tb, px(f(ta)), px(f(tb)), ad))
    xexp = "+".join(f"between(t,{ta:.4f},{tb - 0.0001:.4f})*({x0}+({x1 - x0})*(t-{ta:.4f})/{tb - ta:.4f})" for ta, tb, x0, x1, _ in dar) or "0"
    filtre = [f"[0:v]fps={FPS},setpts=PTS-STARTPTS,split={2 + len(genis)}[a][b]" + "".join(f"[g{i}]" for i in range(len(genis))),
              "[a]crop=ih*9/16:ih,scale=270:480,gblur=sigma=7,scale=1080:1920:flags=bicubic,eq=brightness=-0.05:saturation=1.05,setsar=1[zemin]",
              f"[b]scale={NET_G}:{NET_H}:flags=lanczos,crop={G}:{NET_H}:x='{xexp}':y=0,setsar=1[net]"]
    dar_acik = "+".join(f"between(t,{ta:.4f},{tb - 0.0001:.4f})" for ta, tb, *_ in dar) or "0"
    filtre.append(f"[zemin][net]overlay=0:{NET_Y}:enable='{dar_acik}'[v0]"); son = "v0"
    for i, (ta, tb, oran, merkez) in enumerate(genis):         # geniş sahne: karenin `oran` kadarı, tam genişlikte, dikeyde net alanın ortasında
        kw = 2 * round(1920 * oran / 2); kx = min(1920 - kw, max(0, round(merkez * 1920 - kw / 2))); h = 2 * round(G * 1080 / kw / 2)
        filtre.append(f"[g{i}]crop={kw}:1080:{kx}:0,scale={G}:{h}:flags=lanczos,setsar=1[gg{i}]")
        filtre.append(f"[{son}][gg{i}]overlay=0:{NET_Y + (NET_H - h) // 2}:enable='between(t,{ta:.4f},{tb - 0.0001:.4f})'[w{i}]"); son = f"w{i}"
    girdi = ["-ss", f"{T0:.4f}", "-t", f"{SURE + 0.5:.4f}", "-i", govde + ".mp4"]
    for k, (yol, x, y, t0, t1, solma) in enumerate(kap):
        t0 = max(0.0, t0); sure = max(0.05, t1 - t0)
        girdi += ["-loop", "1", "-framerate", str(FPS), "-t", f"{sure + 0.2:.3f}", "-i", yol]
        sol = (f",fade=in:st=0:d={solma}:alpha=1,fade=out:st={max(0, sure - solma):.3f}:d={solma}:alpha=1" if solma else "")
        filtre.append(f"[{k + 1}:v]format=rgba{sol},setpts=PTS-STARTPTS+{t0:.3f}/TB[y{k}]")
        filtre.append(f"[{son}][y{k}]overlay={x}:{y}:eof_action=pass:enable='between(t,{t0:.3f},{t1:.3f})'[o{k}]"); son = f"o{k}"
    filtre.append(f"[{son}]trim=0:{SURE:.4f},setpts=PTS-STARTPTS[v]")
    betik = os.path.join(GEC, "filtre.txt"); open(betik, "w").write(";\n".join(filtre))
    subprocess.run(["ffmpeg", "-y", "-v", "error", *girdi, "-filter_complex_script", betik, "-map", "[v]", "-map", "0:a",
                    "-af", f"afade=in:d=0.06,afade=out:st={SURE - 0.35:.3f}:d=0.35", "-t", f"{SURE:.4f}",
                    "-c:v", "libx264", "-profile:v", "high", "-level", "4.2", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-r", str(FPS),
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", cikti], check=True)
    shutil.rmtree(GEC, ignore_errors=True)
    ilk = L[i0]["metin"]; print(f"{T['ad']}.mp4  {SURE:.1f} sn  {os.path.getsize(cikti) / 1e6:.1f} MB  gövde {T0:.2f}-{T1:.2f} sn  ilk satır: {ilk}  | yazı ölçeği {olcek:.2f}, {len(kap)} kaplama")
    return {"ad": T["ad"], "sure_sn": round(SURE, 1), "bas_sn": round(T0, 2), "bit_sn": round(T1, 2), "sahneler": [(ad, round(ta, 2), round(tb, 2)) for ta, tb, _, _, ad in dar] + [("genis", round(ta, 2), round(tb, 2)) for ta, tb, *_ in genis]}

if __name__ == "__main__":
    for T in json.load(open(TARIF, encoding="utf8"))["shorts"]:
        if istenen and T["ad"] not in istenen and T.get("no") not in istenen: continue
        ozet = kur(T); print("   sahneler:", " ".join(f"{a}@{t0}-{t1}" for a, t0, t1 in sorted(ozet["sahneler"], key=lambda x: x[1])))
