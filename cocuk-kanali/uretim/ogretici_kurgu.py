#!/usr/bin/env python3
"""Öğretici çizgi film kurgusu (anlatıma göre akan zaman çizelgesi). Kullanım: python3 ogretici_kurgu.py <bölüm klasörü> [--yazi] [--bolum=a-b]
Girdiler: senaryo.json (bloklar: kare, satirlar [konuşan, metin, bekleme], yazi [anahtar, metin, renk, 'satir:i'|'kelime:i:k', x, y], bolum_basligi),
  ses/<blok>_<i>.mp3 + .json (sözcük zamanları), klip/<kare>.mp4 (+ <kare>__2.mp4 devam klibi), kare/<kare>.png, muzik/sakin.mp3, muzik/oyun.mp3
senaryo.json "durgun_kareler": klip yerine kareden yavaş yakınlaşma kullanılacak kareler ("hepsi": bütün bloklar; klipsiz ön izleme için).
İsteğe bağlı: "acilis_sure" / "kapanis_sure" (sn; varsayılan 4 / 6), "baslik_y" (açılış başlığının dikey ortası, varsayılan 540), "tek_muzik": bölümün tek fon müziği (klasöre göre yol; sakin/oyun ayrımı yapılmaz),
  blokta "efekt": [[dosya (klasöre göre), blok içi başlangıç sn, dB (isteğe bağlı; 0 = konuşmanın yaklaşık 10 dB altı)], ...] ses efektleri (konuşmayı örtmeyecek düzeyde).
Akış: açılış (başlık) -> her blok (bölüm başlığı varsa önce 3 sn başlık kartı) -> kapanış kartı.
  Blok görüntüsü: karenin klipleri art arda, blok süresine kesilir (kısa kalırsa son kare tutulur); ekran yazıları satırın/sözcüğün başladığı anda belirir, blok sonuna dek kalır.
  Ses: anlatım satırları sırayla; fon müziği konuşma sırasında kısılır (ducking), kartlarda yükselir; bölüme göre sakin/oyun müziği, geçişte çapraz geçiş.
--yazi: ekran yazılarını (yazilar/yazi/*.png) yeniden çizer.  Çıktı: video/<klasör adı>.mp4"""
import json, os, subprocess, sys, numpy as np
from concurrent.futures import ThreadPoolExecutor
D = os.path.abspath(sys.argv[1]); U = os.path.dirname(os.path.abspath(__file__)); AD = os.path.basename(D)
S = json.load(open(os.path.join(D, "senaryo.json"), encoding="utf8")); B = S["bolumler"]
FPS, SR = 30, 44100; ON, ARKA = 0.25, 0.55; KART, ACILIS, KAPANIS = 3.0, float(S.get("acilis_sure", 4.0)), float(S.get("kapanis_sure", 6.0))
OYUN_BOLUM = set(S.get("oyun_muzigi_bolumleri", ["Deney Zamanı", "Kâğıttan Kar Tanesi", "Karda Oynarken", "Oyun Zamanı"]))
GEC = os.path.join(D, "video", "parca"); os.makedirs(GEC, exist_ok=True)

def sure(f): return float(subprocess.check_output(["ffprobe", "-v", "0", "-show_entries", "format=duration", "-of", "csv=p=0", f]))
def calistir(k):
    r = subprocess.run(k, capture_output=True, text=True)
    if r.returncode: print(" ".join(k)[:3000]); print(r.stderr[-3000:]); sys.exit("ffmpeg hatası")

# --- zaman çizelgesi
Z = []; t = 0.0; satirlar = []                                     # Z: parçalar; satirlar: (mutlak başlangıç, mp3)
Z.append({"tur": "acilis", "t0": t, "sure": ACILIS, "muzik": "sakin"}); t += ACILIS; muz = "sakin"
for b in B:
    if b.get("bolum_basligi"):
        muz = "oyun" if b["bolum_basligi"] in OYUN_BOLUM else "sakin"
        Z.append({"tur": "kart", "t0": t, "sure": KART, "baslik": b["bolum_basligi"], "kare": b["kare"], "muzik": muz}); t += KART
    bt = ON; ic = []
    for i, (kim, metin, bekle) in enumerate(b["satirlar"]):
        f = os.path.join(D, "ses", f"{b['ad']}_{i}.mp3"); d = sure(f)
        w = json.load(open(f[:-4] + ".json", encoding="utf8"))["kelimeler"]
        ic.append({"t": bt, "e": bt + d, "w": w}); satirlar.append((t + bt, f)); bt += d + bekle
    bt += ARKA
    Z.append({"tur": "blok", "t0": t, "sure": bt, "b": b, "satir": ic, "muzik": muz}); t += bt
Z.append({"tur": "kapanis", "t0": t, "sure": KAPANIS, "muzik": "sakin"}); t += KAPANIS
TOPLAM = t; print("toplam süre %.1f sn (%d:%02d), parça %d" % (TOPLAM, TOPLAM // 60, TOPLAM % 60, len(Z)))

# --- ekran yazıları (yazi.mjs ile şeffaf PNG)
YD = os.path.join(D, "yazilar"); os.makedirs(YD, exist_ok=True)
yaz = {}
def alt(y): return len(y) <= 4 or y[4] is None                     # konumsuz yazı: alt bant
def yk(y): return "satir_" + y[0] if alt(y) and not y[0].startswith("satir_") else y[0]
for i, z in enumerate(Z):
    if z["tur"] == "kart": z["anahtar"] = f"bb_{i}"; yaz[z["anahtar"]] = [z["baslik"], "renkli", 0, 150]
    if z["tur"] == "blok":
        for y in z["b"].get("yazi", []):
            assert y[0] not in yaz, "yinelenen yazı anahtarı: " + y[0]
            yaz[yk(y)] = [y[1], y[2], 0, 120 if alt(y) else (150 if len(y[1]) <= 6 else 105)]   # alt banttakiler "satir_": arkasına koyu şerit (okunurluk)
yaz["satir_baslik"] = [S.get("baslik_iki", S.get("baslik", AD).replace(": ", ": / ")), "renkli", 0, 140]
yaz["kapanis"] = [S.get("kapanis", "Mutlu Yıllar! / DuDeK Stüdyo"), "renkli", 0, 130]
json.dump({"baslik_yazi": S.get("baslik_yazi", S.get("baslik", AD)), "yazilar": yaz}, open(os.path.join(YD, "sozler.json"), "w", encoding="utf8"), ensure_ascii=False, indent=1)
if "--yazi" in sys.argv or not os.path.exists(os.path.join(YD, "yazi", "kapanis.png")):
    calistir(["node", os.path.join(U, "yazi.mjs"), YD]); calistir(["python3", os.path.join(U, "yazi_temizle.py"), YD])
def ypng(k): return os.path.join(YD, "yazi", k + ".png")

# --- görüntü parçaları
OLC = f"scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080,fps={FPS},setsar=1"
def klipler(kare):
    L = [os.path.join(D, "klip", kare + ".mp4")]; k2 = os.path.join(D, "klip", kare + "__2.mp4")
    if os.path.exists(k2): L.append(k2)
    return [x for x in L if os.path.exists(x)]

def durgun(kare_png, d, zoom=True, karart=False):                 # tek kareden yavaş yakınlaşan görüntü
    z = f"zoompan=z='1+0.06*on/{int(d*FPS)}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={int(d*FPS)+2}:s=1920x1080:fps={FPS}" if zoom else f"scale=1920:1080,fps={FPS}"
    ek = ",gblur=sigma=14,eq=brightness=-0.12:saturation=0.85" if karart else ""
    return ["-loop", "1", "-framerate", str(FPS), "-t", f"{d + 0.2:.3f}", "-i", kare_png], f"[0:v]scale=2400:1350,{z}{ek},trim=duration={d:.3f},setpts=PTS-STARTPTS,format=yuv420p[v0]"

def parca(i):
    z = Z[i]; cikti = os.path.join(GEC, f"{i:03d}.mp4"); d = z["sure"]
    if os.path.exists(cikti) and abs(sure(cikti) - d) < 0.05 and "--yeniden" not in sys.argv: return cikti
    gir, katman = [], []
    if z["tur"] == "blok" and (S.get("durgun_kareler") == "hepsi" or "--durgun" in sys.argv or z["b"]["kare"] in S.get("durgun_kareler", [])):     # klipte kamera çok kayıyorsa (sayma yazıları kaymasın) kareden yavaş yakınlaşma
        g, fg = durgun(os.path.join(D, "kare", z["b"]["kare"] + ".png"), d); gir += g; n = 1
    if z["tur"] == "blok":
        if not gir:
            L = klipler(z["b"]["kare"]); assert L, "klip yok: " + z["b"]["kare"]
            on = z["b"].get("on_klip")                                  # [kare, sn]: bloğun başında başka bir klibin ilk sn'si (ör. eriyen buz ara görüntüsü)
            for f in L: gir += ["-i", f]
            topl = sum(sure(f) for f in L)
            fg = "".join(f"[{k}:v]{OLC},setpts=PTS-STARTPTS[c{k}];" for k in range(len(L))) + "".join(f"[c{k}]" for k in range(len(L))) + f"concat=n={len(L)}:v=1:a=0[cc0];"
            atla = z["b"].get("klip_atla", [])                           # [[a, b], ...]: klipten çıkarılacak aralıklar (sn)
            if atla:
                fg += f"[cc0]select='not(" + "+".join(f"between(t,{a},{b})" for a, b in atla) + f")',setpts=N/{FPS}/TB[cc];"; topl -= sum(b - a for a, b in atla)
            else: fg += "[cc0]null[cc];"
            dd = d - (on[1] if on else 0)
            yav = min(max(1.0, (dd + 0.1) / topl), 1.6)               # klip kısa kalırsa en çok 1,6 kat ağır çekim (devam klibi yoksa), kalanı son kare
            fg += f"[cc]setpts={yav:.4f}*(PTS-STARTPTS),fps={FPS},tpad=stop_mode=clone:stop_duration={max(0, dd - topl * yav) + 0.5:.3f},trim=duration={dd:.3f},setpts=PTS-STARTPTS,format=yuv420p[ana]"
            n = len(L)
            if on:
                gir += ["-i", os.path.join(D, "klip", on[0] + ".mp4")]
                fg += f";[{n}:v]{OLC},trim=duration={on[1]:.3f},setpts=PTS-STARTPTS,format=yuv420p[onk];[onk][ana]concat=n=2:v=1:a=0[v0]"; n += 1
            else: fg += ";[ana]null[v0]"
        def an(k):                                                   # 'satir:i' ya da 'kelime:i:k' -> blok içi saniye
            konum = k.split(":"); s = z["satir"][int(konum[1])]
            return s["t"] + (s["w"][int(konum[2])]["s"] if konum[0] == "kelime" else 0)
        for y in z["b"].get("yazi", []):
            t0 = an(y[3]); t1 = an(y[6]) if len(y) > 6 and y[6] else d     # 7. öğe: yazının kalktığı an (zincir yazılar için)
            x, yy = (0, 900 - 190) if alt(y) else (y[4] - 960, y[5] - 190)
            katman.append((ypng(yk(y)), t0, t1, x, yy))
    else:
        png = {"acilis": os.path.join(D, "kare", S.get("acilis_kare", "o_kristal") + ".png"), "kapanis": os.path.join(D, "kare", S.get("kapanis_kare", "o_veda") + ".png")}.get(z["tur"]) or os.path.join(D, "kare", z["kare"] + ".png")
        g, fg = durgun(png, d, karart=z["tur"] != "acilis"); gir += g; n = 1
        if z["tur"] == "acilis": katman.append((ypng("satir_baslik"), 0.0, d, 0, int(S.get("baslik_y", 540)) - 190))
        if z["tur"] == "kart": katman.append((ypng(z["anahtar"]), 0.25, d, 0, 540 - 190))
        if z["tur"] == "kapanis": katman.append((ypng("kapanis"), 0.4, d, 0, 540 - 190))
    son = "v0"
    for j, (png, t0, t1, x, yy) in enumerate(katman):
        gir += ["-loop", "1", "-framerate", str(FPS), "-t", f"{d + 0.2:.3f}", "-i", png]
        fg += f";[{n + j}:v]format=rgba" + (f",fade=in:st={t0:.3f}:d=0.25:alpha=1" if t0 > 0 else "") + f"[y{j}];[{son}][y{j}]overlay=x={x}:y={yy}:enable='between(t,{t0:.3f},{t1:.3f})':eof_action=pass[k{j}]"; son = f"k{j}"
    if z["tur"] in ("kart", "kapanis", "acilis"):
        fg += (f";[{son}]fade=in:st=0:d=0.35,fade=out:st={d - 0.35:.3f}:d=0.35[son]" if z["tur"] == "kart" else f";[{son}]fade=out:st={d - 0.35:.3f}:d=0.35[son]") if z["tur"] != "kapanis" else f";[{son}]fade=in:st=0:d=0.35,fade=out:st={d - 1.2:.3f}:d=1.2[son]"
        son = "son"
    if z["tur"] == "blok":                                          # yumuşak geçiş (ör. gündüzden geceye): bu blok kararmadan açılır, önceki kararır
        sonraki = Z[i + 1] if i + 1 < len(Z) else None
        f_in = z["b"].get("yumusak_giris"); f_out = sonraki and sonraki["tur"] == "blok" and sonraki["b"].get("yumusak_giris")
        if f_in or f_out:
            fg += f";[{son}]" + ",".join(([f"fade=in:st=0:d=0.45"] if f_in else []) + ([f"fade=out:st={d - 0.45:.3f}:d=0.45"] if f_out else [])) + "[yg]"; son = "yg"
    calistir(["ffmpeg", "-y", "-v", "error", *gir, "-filter_complex", fg, "-map", f"[{son}]", "-t", f"{d:.3f}", "-r", str(FPS), "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", cikti])
    return cikti

ARALIK = next((a.split("=")[1] for a in sys.argv if a.startswith("--bolum=")), None)
sec = range(len(Z)) if not ARALIK else range(int(ARALIK.split("-")[0]), int(ARALIK.split("-")[1]) + 1)
with ThreadPoolExecutor(4) as ex: dosyalar = list(ex.map(parca, sec))
print("görüntü parçaları hazır:", len(dosyalar))
if ARALIK: sys.exit(0)

# --- ses: anlatım + fon müziği (ducking)
def oku(f, kanal=1):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-f", "f32le", "-ac", str(kanal), "-ar", str(SR), "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).reshape(-1, kanal)
N = int(TOPLAM * SR) + SR; anlat = np.zeros((N, 1), np.float32); konus = np.zeros(N, np.float32)
for t0, f in satirlar:
    a = oku(f); i = int(t0 * SR); anlat[i:i + len(a)] += a; konus[i:i + len(a)] = 1
def db(x): return 10 ** (x / 20)
anlat *= db(-1.0)
# konuşma zarfı: 0,3 sn önce kısılır, 0,6 sn sonra açılır
k = 0.3; pen = int(0.6 * SR); bas = np.convolve(konus, np.ones(pen), "full")[:N] > 0
bas = np.concatenate([bas[int(k * SR):], np.zeros(int(k * SR), bool)]) | bas
zarf = np.where(bas, db(-17), db(-7)).astype(np.float32)
for z in Z:                                                         # kartlarda, açılışta ve kapanışta müzik tam
    if z["tur"] != "blok": zarf[int(z["t0"] * SR):int((z["t0"] + z["sure"]) * SR)] = 1.0
yum = int(0.25 * SR); zarf = np.convolve(zarf, np.ones(yum) / yum, "same").astype(np.float32)
M = {}
for ad in ("sakin", "oyun"):
    m = oku(os.path.join(D, S["tek_muzik"]) if S.get("tek_muzik") else os.path.join(D, "muzik", ad + ".mp3"), 2); m = m / (np.sqrt(np.mean(m ** 2)) + 1e-9) * db(-26); M[ad] = m
muzik = np.zeros((N, 2), np.float32); bas_konum = {"sakin": 0, "oyun": 0}; XF = int(1.5 * SR)
# müzik bölümleri: aynı müzikli ardışık parçalar birleşir; her parçanın çalma konumu kendi müziğinde kaldığı yerden sürer
grup = []
for z in Z:
    if grup and grup[-1][0] == z["muzik"]: grup[-1][2] = z["t0"] + z["sure"]
    else: grup.append([z["muzik"], z["t0"], z["t0"] + z["sure"]])
for gi, (ad, a0, a1) in enumerate(grup):
    i0 = max(0, int(a0 * SR) - (XF if gi else 0)); i1 = min(N, int(a1 * SR) + (XF if gi < len(grup) - 1 else 0)); L = i1 - i0
    m = M[ad]; p = bas_konum[ad]; idx = (np.arange(L) + p) % len(m); parca_m = m[idx].copy(); bas_konum[ad] = (p + L) % len(m)
    egri = np.ones(L, np.float32)
    if gi: egri[:2 * XF] = np.linspace(0, 1, 2 * XF)
    if gi < len(grup) - 1: egri[-2 * XF:] = np.minimum(egri[-2 * XF:], np.linspace(1, 0, 2 * XF))
    muzik[i0:i1] += parca_m * egri[:, None]
son_i = int(TOPLAM * SR); kis = int(2.5 * SR); muzik[son_i - kis:son_i] *= np.linspace(1, 0, kis)[:, None]; muzik[son_i:] = 0
efekt = np.zeros((N, 2), np.float32)                              # ses efektleri: her dosya -30 dB RMS'e getirilir (+ istenen dB), 0,15 sn giriş / 0,4 sn çıkış
for z in Z:
    for e in (z["b"].get("efekt", []) if z["tur"] == "blok" else []):
        a = oku(os.path.join(D, e[0]), 2); a = a / (np.sqrt(np.mean(a ** 2)) + 1e-9) * db(-30 + (e[2] if len(e) > 2 else 0))
        a = np.tanh(a / db(-12)) * db(-12)                             # ani tepeler konuşmayı delmesin (yumuşak sınır -12 dB)
        a = a[:int(max(0.5, z["sure"] - e[1]) * SR)].copy(); g, c = min(len(a), int(0.15 * SR)), min(len(a), int(0.4 * SR))
        a[:g] *= np.linspace(0, 1, g)[:, None]; a[-c:] *= np.linspace(1, 0, c)[:, None]
        i = int((z["t0"] + e[1]) * SR); efekt[i:i + len(a)] += a[:max(0, N - i)]
karisim = anlat + muzik * zarf[:, None] + efekt
karisim = karisim[:son_i]
wav = os.path.join(GEC, "karisim.f32"); karisim.astype(np.float32).tofile(wav)

# --- birleştir
lst = os.path.join(GEC, "liste.txt"); open(lst, "w").write("".join(f"file '{f}'\n" for f in dosyalar))
gor = os.path.join(GEC, "goruntu.mp4"); calistir(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", gor])
os.makedirs(os.path.join(D, "video"), exist_ok=True); cikti = os.path.join(D, "video", AD + ".mp4")
calistir(["ffmpeg", "-y", "-v", "error", "-i", gor, "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", wav, "-map", "0:v", "-map", "1:a",
          "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", str(SR), "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", cikti])
json.dump([{k: v for k, v in z.items() if k not in ("b", "satir")} | ({"blok": z["b"]["ad"], "kare": z["b"]["kare"]} if z["tur"] == "blok" else {}) for z in Z],
          open(os.path.join(D, "video", "zaman.json"), "w", encoding="utf8"), ensure_ascii=False, indent=1)
print("tamam:", cikti, "%.1f sn" % sure(cikti))
