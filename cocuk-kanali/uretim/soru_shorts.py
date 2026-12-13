#!/usr/bin/env python3
"""Soru Shorts'u (1080x1920): tek soruluk, kendi başına anlaşılır kısa video. Eldeki şarkı kliplerinden kurulur; yeni görüntü üretilmez.
Pıtır soruyu sorar, anlatıcı kısa cümlelerle yanıtlar. Üstte soru yazısı, altta her adımın tek sözcüklük etiketi durur.

Tarif dosyası (json):
  {"sesler_kaynak": "ogretici-01/senaryo.json",          # ses kimlikleri ve ses modeli buradan okunur (P = Pıtır, A = anlatıcı)
   "muzik": "ogretici-01/muzik/oyun.mp3",                # alttaki çalgı müziği (kanalın kendi kaydı)
   "shorts": [{"ad": "s01-...", "klasor": "itfaiye-sarkisi", "soru": "İtfaiye aracında / neler var?",
               "satirlar": [{"k": "P", "metin": "...", "sahne": [["h1", 0.49]], "etiket": "Siren", "sonra": 0.3}]}]}
  sahne: [klip adı, çerçeve, klipte başlangıç sn, pay, etiket y] (son üçü isteğe bağlı; boş geçmek için null). Çerçeve: sayı = kırpma merkezi (0-1, yatay),
         [c0, c1] = kaydırma, {"genis": 0.9, "merkez": 0.5} = karenin o kadarı tam genişlikte gösterilir.
  Bir satırda birden çok klip varsa satırın süresi paylara göre bölünür. "sonra": satırdan sonraki sessizlik (sn).
  Etiket bir sahnede yüzün üstüne geliyorsa o sahneye "etiket y" verilir (yazının orta noktası, 1920'lik karede).
Kullanım:
  python3 uretim/soru_shorts.py ses <tarif.json> [ad ...]     # seslendirir (var olan ve metni değişmemiş satır yeniden üretilmez) ve yazıya dökerek denetler
  python3 uretim/soru_shorts.py kur <tarif.json> [ad ...]     # videoları kurar; çıktılar tarif dosyasının klasörüne yazılır
Seslendirme ElevenLabs kredisi harcar (yaklaşık harf başına 1 kredi); kurgu yereldir. API anahtarı ağ geçidinde eklenir."""
import base64, difflib, json, os, re, shutil, subprocess, sys, tempfile
from PIL import Image
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); BETIK = os.path.dirname(os.path.abspath(__file__))
KOMUT, TARIF = sys.argv[1], os.path.abspath(sys.argv[2]); KL = os.path.dirname(TARIF); istenen = sys.argv[3:]
R = json.load(open(TARIF, encoding="utf8")); SK = json.load(open(os.path.join(KOK, R["sesler_kaynak"]), encoding="utf8"))
SESLER, MODEL = SK["sesler"], SK.get("ses_modeli", "eleven_v3"); SES_KL = os.path.join(KL, "ses"); os.makedirs(SES_KL, exist_ok=True)
FPS = 24; G, Y = 1080, 1920; NET_Y, NET_H = 330, 1300; NET_G = 2 * round(NET_H * 16 / 9 / 2)   # net alan: klibin %47'si, y 330-1630
UST_X, UST_Y, UST_EN, UST_BOY = 540, 205, 900, 215          # soru yazısı (üst bant)
ET_X, ET_Y, ET_EN, ET_BOY = 510, 1490, 800, 150             # etiket (resmin alt kısmı; sağdaki düğmelere ve alttaki başlık alanına girmez)
BOSLUK, KUYRUK, ONCE = 0.28, 0.9, 0.12                      # satır arası sessizlik, son satırdan sonra, sahne geçişinin sözden önceliği
norm = lambda s: re.findall(r"\w+", s.lower().replace("â", "a"))

def sure(yol):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", yol], capture_output=True, text=True).stdout)

def etiketle(k, metin):                                     # eleven_v3 duygu etiketi (okunmaz)
    if MODEL != "eleven_v3": return metin
    if k == "P": t = "[curious]" if "?" in metin else "[excited]"
    else: t = "[excited]" if "!" in metin else "[warmly]"
    return t + " " + metin

def seslendir(ad, i, s):
    yol = os.path.join(SES_KL, f"{ad}_{i}")
    if os.path.exists(yol + ".mp3") and os.path.exists(yol + ".json") and json.load(open(yol + ".json", encoding="utf8")).get("metin") == s["metin"]: return 0
    for f in (yol + ".mp3", yol + ".json", yol + ".stt.json"):
        if os.path.exists(f): os.remove(f)
    govde = json.dumps({"text": etiketle(s["k"], s["metin"]), "model_id": MODEL, "language_code": "tr", "voice_settings": {"stability": 0.5, "similarity_boost": 0.8}})
    r = subprocess.run(["curl", "-sS", "-m", "180", "-X", "POST", f"https://api.elevenlabs.io/v1/text-to-speech/{SESLER[s['k']]}/with-timestamps?output_format=mp3_44100_128",
                        "-H", "xi-api-key: proxy-injected", "-H", "Content-Type: application/json", "-d", govde], capture_output=True, text=True)
    try: d = json.loads(r.stdout); ses = base64.b64decode(d["audio_base64"]); al = d["alignment"]
    except Exception: raise SystemExit(f"SES HATASI {ad}_{i}: {r.stdout[:300]} {r.stderr[:200]}")
    open(yol + ".mp3", "wb").write(ses)
    c, ts, te = al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]; kel, bas = [], None
    for j, ch in enumerate(c + [" "]):
        if ch.strip() and bas is None: bas = j
        if not ch.strip() and bas is not None:
            w = "".join(c[bas:j])
            if not (w.startswith("[") or w.endswith("]")): kel.append({"w": w, "s": ts[bas], "e": te[j - 1]})
            bas = None
    json.dump({"metin": s["metin"], "kelimeler": kel}, open(yol + ".json", "w", encoding="utf8"), ensure_ascii=False)
    return len(s["metin"])

def denetle(ad, i, s):
    yol = os.path.join(SES_KL, f"{ad}_{i}")
    if not os.path.exists(yol + ".stt.json"):
        open(yol + ".stt.json", "w").write(subprocess.run(["curl", "-sS", "-m", "120", "-X", "POST", "https://api.elevenlabs.io/v1/speech-to-text", "-H", "xi-api-key: proxy-injected",
                                                          "-F", "model_id=scribe_v1", "-F", "language_code=tur", "-F", "file=@" + yol + ".mp3"], capture_output=True, text=True).stdout)
    t = json.load(open(yol + ".stt.json", encoding="utf8")).get("text", "")
    oran = difflib.SequenceMatcher(None, norm(s["metin"]), norm(t)).ratio(); ing = bool(re.search(r"excited|curious|warmly|cheerful", t, re.I))
    kel = json.load(open(yol + ".json", encoding="utf8"))["kelimeler"]
    return round(oran, 3), ing, t, round(kel[-1]["e"] - kel[0]["s"], 2), round(sure(yol + ".mp3"), 2)

def kirp(yol, hedef, en, boy):
    im = Image.open(yol).convert("RGBA"); im = im.crop(im.getbbox()); o = min(en / im.width, boy / im.height, 1.0)
    im = im.resize((max(2, round(im.width * o)), max(2, round(im.height * o))), Image.LANCZOS); im.save(hedef); return hedef, im.width, im.height

def lufs(yol):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", yol, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1]), float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r)[-1])

def kur(T):
    ad = T["ad"]; D = os.path.join(KOK, T["klasor"]); L = T["satirlar"]; GEC = tempfile.mkdtemp(); cikti = os.path.join(KL, ad + ".mp4")
    # ---- zaman çizgisi: her satırın sözü t[i]'de başlar; sesin başındaki sessizlik atlanır ---------------------------------
    t, bas_k, zaman = 0.10, [], []
    for i, s in enumerate(L):
        kel = json.load(open(os.path.join(SES_KL, f"{ad}_{i}.json"), encoding="utf8"))["kelimeler"]; s0, e1 = kel[0]["s"], kel[-1]["e"]
        zaman.append((t, t + e1 - s0, s0)); bas_k.append(t); t += e1 - s0 + s.get("sonra", BOSLUK)
    kare = lambda x: round(x * FPS) / FPS
    SURE = kare(zaman[-1][1] + T.get("kuyruk", KUYRUK)); sinir = [0.0] + [kare(b - ONCE) for b in bas_k[1:]] + [SURE]
    # ---- sahneler: (klip, çerçeve, klipte başlangıç, ta, tb, satır) ----------------------------------------------------------
    sahne = []
    for i, s in enumerate(L):
        a, b = sinir[i], sinir[i + 1]; pay = [(x[3] if len(x) > 3 else 1.0) for x in s["sahne"]]; top = sum(pay); x0 = a
        for j, x in enumerate(s["sahne"]):
            x1 = b if j == len(pay) - 1 else kare(x0 + (b - a) * pay[j] / top)
            sahne.append((x[0], x[1], x[2] if len(x) > 2 and x[2] is not None else 0.25, x0, x1, i, x[4] if len(x) > 4 and x[4] else ET_Y)); x0 = x1
    parcalar = []
    for n, (klip, c, kb, ta, tb, _, _) in enumerate(sahne):
        d = tb - ta; yol = os.path.join(D, "klip", klip + ".mp4"); var = sure(yol) - kb - 0.08; hiz = min(1.0, var / d)
        if hiz < 0.8: raise SystemExit(f"{ad}: {klip} sahnesi {d:.2f} sn istiyor, klipte {var:.2f} sn var; satıra bir klip daha ekleyin")
        if hiz < 1.0: print(f"   uyarı: {klip} {d:.2f} sn için %{round(hiz * 100)} hıza yavaşlatıldı")
        on = f"[0:v]fps={FPS},setpts=(PTS-STARTPTS)/{hiz:.5f},split[a][b];[a]crop=ih*9/16:ih,scale=270:480,gblur=sigma=7,scale={G}:{Y}:flags=bicubic,eq=brightness=-0.06:saturation=1.05,setsar=1[zemin];"
        if isinstance(c, dict):
            kw = 2 * round(1280 * c["genis"] / 2); kx = min(1280 - kw, max(0, round(c.get("merkez", 0.5) * 1280 - kw / 2))); h = 2 * round(G * 720 / kw / 2)
            f = on + f"[b]scale=1280:720,crop={kw}:720:{kx}:0,scale={G}:{h}:flags=lanczos,setsar=1[net];[zemin][net]overlay=0:{NET_Y + (NET_H - h) // 2}"
        else:
            c0, c1 = (c, c) if isinstance(c, (int, float)) else c; w0 = G / NET_G; px = lambda c_: min(NET_G - G, max(0, round((c_ - w0 / 2) * NET_G)))
            f = on + f"[b]scale={NET_G}:{NET_H}:flags=lanczos,crop={G}:{NET_H}:x='{px(c0)}+({px(c1) - px(c0)})*t/{d:.4f}':y=0,setsar=1[net];[zemin][net]overlay=0:{NET_Y}"
        p = os.path.join(GEC, f"p{n:02d}.mp4"); parcalar.append(p)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{kb:.3f}", "-i", yol, "-filter_complex", f + f",trim=0:{d:.4f},setpts=PTS-STARTPTS[v]", "-map", "[v]", "-frames:v", str(round(d * FPS)),
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "12", "-pix_fmt", "yuv420p", "-r", str(FPS), p], check=True)
    open(os.path.join(GEC, "liste.txt"), "w").write("".join(f"file '{p}'\n" for p in parcalar))
    govde = os.path.join(GEC, "govde.mp4"); subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", os.path.join(GEC, "liste.txt"), "-c", "copy", govde], check=True)
    # ---- yazılar ------------------------------------------------------------------------------------------------------------
    yazilar = {"satir_soru": [T["soru"], "beyaz", 0, 128]}
    for i, s in enumerate(L):
        if s.get("etiket"): yazilar[f"et_{i}"] = [s["etiket"], "renkli", 0, 150]
    json.dump({"yazilar": yazilar, "baslik_yazi": "-"}, open(os.path.join(GEC, "sozler.json"), "w", encoding="utf8"), ensure_ascii=False)
    subprocess.run(["node", os.path.join(BETIK, "yazi.mjs"), GEC], check=True, stdout=subprocess.DEVNULL)
    kap = []                                                    # (resim, x, y, başla, bitir, açılma, kapanma)
    yol, w, h = kirp(os.path.join(GEC, "yazi", "satir_soru.png"), os.path.join(GEC, "soru.png"), UST_EN, UST_BOY); kap.append((yol, UST_X - w // 2, UST_Y - h // 2, 0.0, SURE, 0.0, 0.0))
    for i, s in enumerate(L):
        if not s.get("etiket"): continue
        yol, w, h = kirp(os.path.join(GEC, "yazi", f"et_{i}.png"), os.path.join(GEC, f"et_{i}.png"), ET_EN, ET_BOY)
        e0, e1 = zaman[i][0] + s.get("etiket_gecikme", 0.15), sinir[i + 1] - 0.06; dilim = []      # etiket y'si aynı olan ardışık sahneler tek dilim
        for _, _, _, ta, tb, si, ey in sahne:
            if si != i or min(tb, e1) - max(ta, e0) < 0.2: continue
            if dilim and dilim[-1][2] == ey: dilim[-1][1] = min(tb, e1)
            else: dilim.append([max(ta, e0), min(tb, e1), ey])
        for n, (a, b, ey) in enumerate(dilim): kap.append((yol, ET_X - w // 2, ey - h // 2, a, b, 0.1 if n == 0 else 0.0, 0.1 if n == len(dilim) - 1 else 0.0))
    girdi, filtre, son = ["-i", govde], [f"[0:v]drawbox=x=0:y={UST_Y - 135}:w={G}:h=270:color=black@0.30:t=fill[v0]"], "v0"
    for k, (yol, x, y, t0, t1, ac, kapa) in enumerate(kap):
        d = max(0.1, t1 - t0); girdi += ["-loop", "1", "-framerate", str(FPS), "-t", f"{d + 0.2:.3f}", "-i", yol]
        sol = (f",fade=in:st=0:d={ac}:alpha=1" if ac else "") + (f",fade=out:st={max(0, d - kapa):.3f}:d={kapa}:alpha=1" if kapa else "")
        filtre.append(f"[{k + 1}:v]format=rgba{sol},setpts=PTS-STARTPTS+{t0:.3f}/TB[y{k}]")
        filtre.append(f"[{son}][y{k}]overlay={x}:{y}:eof_action=pass:enable='between(t,{t0:.3f},{t1:.3f})'[o{k}]"); son = f"o{k}"
    # ---- ses: konuşma + müzik; sonra -14 LUFS'e getirilir ----------------------------------------------------------------------
    sgirdi, sfiltre = [], []
    for i, s in enumerate(L):
        t0, _, s0 = zaman[i]; sgirdi += ["-i", os.path.join(SES_KL, f"{ad}_{i}.mp3")]; kes = max(0.0, s0 - 0.04)
        sfiltre.append(f"[{i}:a]atrim=start={kes:.3f},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,adelay={round((t0 - (s0 - kes)) * 1000)}:all=1[s{i}]")
    konusma = os.path.join(GEC, "konusma.wav")
    subprocess.run(["ffmpeg", "-y", "-v", "error", *sgirdi, "-filter_complex", ";".join(sfiltre) + ";" + "".join(f"[s{i}]" for i in range(len(L))) + f"amix=inputs={len(L)}:normalize=0,apad,atrim=0:{SURE:.4f}[a]",
                    "-map", "[a]", "-ar", "48000", "-ac", "2", konusma], check=True)
    muzik = os.path.join(KOK, T.get("muzik", R["muzik"])); mb = T.get("muzik_bas", 0.0); kI, _ = lufs(konusma)
    mwav = os.path.join(GEC, "muzik.wav"); subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{mb}", "-t", f"{SURE:.3f}", "-i", muzik, "-ar", "48000", "-ac", "2", mwav], check=True); mI, _ = lufs(mwav)
    mg = (kI - T.get("muzik_fark", R.get("muzik_fark", 17))) - mI           # müzik, konuşmanın bu kadar LU altında
    karisim = os.path.join(GEC, "karisim.wav")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", konusma, "-i", mwav, "-filter_complex",
                    f"[1:a]volume={mg:.2f}dB,afade=in:d=0.25,afade=out:st={SURE - 0.6:.3f}:d=0.6[m];[0:a][m]amix=inputs=2:normalize=0[a]", "-map", "[a]", karisim], check=True)
    I, tepe = lufs(karisim); kazanc = -14.0 - I
    betik = os.path.join(GEC, "filtre.txt"); open(betik, "w").write(";\n".join(filtre + [f"[{son}]trim=0:{SURE:.4f},setpts=PTS-STARTPTS[v]"]))
    subprocess.run(["ffmpeg", "-y", "-v", "error", *girdi, "-i", karisim, "-filter_complex_script", betik, "-map", "[v]", "-map", f"{len(kap) + 1}:a",
                    "-af", f"volume={kazanc:.2f}dB,alimiter=limit=0.84:level=false", "-t", f"{SURE:.4f}",
                    "-c:v", "libx264", "-profile:v", "high", "-level", "4.2", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", "-r", str(FPS),
                    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", cikti], check=True)
    shutil.rmtree(GEC, ignore_errors=True); sI, sT = lufs(cikti)
    print(f"{ad}.mp4  {SURE:.1f} sn  {os.path.getsize(cikti) / 1e6:.1f} MB  {sI:.1f} LUFS (tepe {sT:.1f} dB)  müzik {mg:+.1f} dB")
    print("   satırlar:", " | ".join(f"{a:.2f}-{b:.2f}" for a, b, _ in zaman)); print("   sahneler:", " ".join(f"{k}@{ta:.2f}-{tb:.2f}" for k, _, _, ta, tb, _, _ in sahne))
    return {"ad": ad, "sure_sn": SURE, "satirlar": [(round(a, 2), round(b, 2)) for a, b, _ in zaman], "sahneler": [(k, round(ta, 2), round(tb, 2)) for k, _, _, ta, tb, _, _ in sahne]}

if __name__ == "__main__":
    ozet = []
    for T in R["shorts"]:
        if istenen and T["ad"] not in istenen: continue
        if KOMUT == "ses":
            harf = sum(seslendir(T["ad"], i, s) for i, s in enumerate(T["satirlar"])); print(f"{T['ad']}: {harf} harf seslendirildi")
            for i, s in enumerate(T["satirlar"]):
                oran, ing, yazi, soz_sn, dosya_sn = denetle(T["ad"], i, s); print(f"   {i} {s['k']} {'TAMAM' if oran >= 0.9 and not ing else 'SORUN'} {oran} {soz_sn} sn | {s['metin']}  =>  {yazi}")
        elif KOMUT == "kur": ozet.append(kur(T))
    if ozet:
        eski = {}; yol = os.path.join(KL, "kurgu-ozet.json")
        if os.path.exists(yol): eski = {o["ad"]: o for o in json.load(open(yol, encoding="utf8"))}
        eski.update({o["ad"]: o for o in ozet}); json.dump(list(eski.values()), open(yol, "w", encoding="utf8"), ensure_ascii=False, indent=1)
