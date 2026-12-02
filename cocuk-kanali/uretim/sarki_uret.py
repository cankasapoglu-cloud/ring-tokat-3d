#!/usr/bin/env python3
"""Şarkı üretimi (genel): ElevenLabs Music ile üretim. Sözler bölüm bölüm ve süreleriyle verilir (composition_plan, music_v2_5),
böylece model sözleri değiştiremez ve şarkı uzayıp boşluk bırakamaz. Yanıttaki sözcük zamanları da kaydedilir.

Kullanım: python3 sarki_uret.py <şarkı klasörü> <çıktı adı> <stil kümesi: tr | en | ing (İngilizce şarkı) | vokal | en+ (sozler.json içindeki ek_stil eklenir)> [tohum] [--zorla]
  <klasör>/sozler.json okunur; çıktı: <ad>.mp3, <ad>.json (plan + sözcük zamanları), <ad>.plan.json (gönderilen istek)

MÜZİK KİMLİĞİ (29.11.2026'dan itibaren her yeni şarkıda ZORUNLU; bkz. cocuk-kanali/MUZIK_KAYDI.md):
  sozler.json içinde "muzik": {"tur": "vals", "tempo": 96, "ton": "majör", "olcu": "3/4", "solist": "erkek", "imza_calgi": "akordeon", "kanca": "soru-cevap"}
  tur: marş | vals | 6/8 salınım | kalipso | country | rock'n'roll | ninni | türk halk-pop | denizci | disko | bossa | bando | a cappella koro | türk pop parti | funk-disko | swing
  solist: kadın | erkek | çocuk | düet | koro | kadın+çocuk korosu | çocuk-erkek düet | erkek+çocuk korosu
  "dogal": true -> canlı kayıt hissi satırları eklenir, "robotic/autotune/over-compressed" olumsuz stillere girer.      tempo: 80-150      ton: majör | minör      olcu: 2/4 | 3/4 | 4/4 | 6/8
  Stil kümesi (tr/en/ing) artık yalnız dil, telaffuz ve kalite satırlarını taşır; tür, tempo, solist ve çalgı "muzik" alanından gelir.
  Üretimden önce muzik_kaydi.json'daki son 5 şarkıyla tekrar yasağı denetlenir (aynı tür+solist yok, tempo farkı >= 15 BPM). --zorla denetimi atlar. --kuru: yalnız planı yazar, istek göndermez (kredi harcamaz).
  "muzik" alanı olmayan eski klasörler eski sabit stille çalışır (yalnız yeniden üretim için).
API anahtarı ağ geçidinde eklenir (başlıktaki değer yer tutucudur)."""
import json, os, subprocess, sys
D = os.path.abspath([a for a in sys.argv[1:] if not a.startswith("--")][0])
ARG = [a for a in sys.argv[1:] if not a.startswith("--")]
AD, STIL = ARG[1], ARG[2]; TOHUM = int(ARG[3]) if len(ARG) > 3 else None
S = json.load(open(os.path.join(D, "sozler.json"), encoding="utf8"))
STILLER = {
    "tr": (["coşkulu Türkçe çocuk şarkısı", "hızlı tempo, dakikada 130 vuruş", "neşeli ve enerjik kadın vokal", "net ve doğal Türkçe telaffuz",
            "ukulele, alkış, tef, zıplayan bas, canlı davul", "glockenspiel", "nakaratta çocuk korosu", "zıplatan, dans ettiren, birlikte söylenen",
            "yüksek prodüksiyon kalitesi"], ["ninni", "yavaş", "hüzünlü"]),
    "en": (["upbeat Turkish children's song", "fast, 130 BPM", "energetic joyful female lead vocal, native Turkish singer", "clear natural Turkish pronunciation",
            "ukulele, hand claps, tambourine, bouncy bass, live drums", "glockenspiel", "kids choir on the chorus", "sing-along, danceable, bouncy",
            "great production quality"], ["lullaby", "slow", "ballad", "foreign accent"]),
    "vokal": (["Turkish children's song vocal", "cheerful bright young female voice, native Turkish singer", "clear natural Turkish pronunciation", "a cappella, voice only"],
              ["instruments", "drums", "piano", "guitar", "bass", "reverb", "choir", "lullaby", "foreign accent"]),
    "ing": (["upbeat English children's song", "130 BPM", "joyful warm female lead vocal, native English singer", "clear natural English pronunciation",
             "ukulele, hand claps, sleigh bells, bouncy bass, live drums", "glockenspiel", "kids choir on the chorus", "sing-along, danceable, bouncy",
             "great production quality"], ["lullaby", "slow", "ballad", "foreign accent"]),
}
EK = STIL.endswith("+"); STIL = STIL.rstrip("+"); ZORLA = "--zorla" in sys.argv
DIL = {"tr": ["Turkish children's song", "native Turkish singer", "clear natural Turkish pronunciation", "great production quality"],
       "en": ["Turkish children's song", "native Turkish singer", "clear natural Turkish pronunciation", "great production quality"],
       "ing": ["English children's song", "native English singer", "clear natural English pronunciation", "great production quality"]}
TUR = {"marş": "cheerful children's march", "vals": "gentle children's waltz", "6/8 salınım": "swinging 6/8 sing-along", "kalipso": "calypso reggae groove with steel drums",
       "country": "country bluegrass romp", "rock'n'roll": "1950s rock'n'roll", "ninni": "soft tender lullaby", "türk halk-pop": "Turkish folk-pop",
       "denizci": "sea shanty", "disko": "kids disco", "bossa": "bossa nova", "bando": "marching brass band", "a cappella koro": "a cappella children's choir",
       "türk pop parti": "Turkish pop party song, Turkish New Year's Eve party vibe", "funk-disko": "funk disco party groove", "swing": "swing big band"}
SOLIST = {"kadın": "warm female lead vocal", "erkek": "friendly male lead vocal", "çocuk": "child lead vocal", "düet": "male and female duet vocals", "koro": "children's choir lead",
          "kadın+çocuk korosu": "joyful female lead vocal with children's choir", "çocuk-erkek düet": "child and adult male duet vocals", "erkek+çocuk korosu": "classy cheerful male crooner lead with children's choir"}
M = S.get("muzik")
if M and STIL in DIL:
    for alan in ("tur", "tempo", "ton", "olcu", "solist", "imza_calgi"): assert alan in M, "muzik alanında eksik: " + alan
    assert M["tur"] in TUR and M["solist"] in SOLIST and 80 <= int(M["tempo"]) <= 150, "muzik değerleri listede yok: " + json.dumps(M, ensure_ascii=False)
    kayit_yol = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "muzik_kaydi.json")
    if not ZORLA and os.path.exists(kayit_yol):
        bu = os.path.basename(D.rstrip("/")); son5 = [k for k in json.load(open(kayit_yol, encoding="utf8"))["sarkilar"] if k.get("klasor") != bu][-5:]
        for k in son5:
            if k.get("tur") == M["tur"] and k.get("solist") == M["solist"]: sys.exit(f"TEKRAR YASAĞI: '{k['ad']}' ile aynı tür+solist ({M['tur']}, {M['solist']}). Başka kimlik seç ya da --zorla.")
            if k.get("tempo") and abs(int(k["tempo"]) - int(M["tempo"])) < 15: sys.exit(f"TEKRAR YASAĞI: '{k['ad']}' temposu {k['tempo']} BPM; fark en az 15 olmalı.")
    poz = [TUR[M["tur"]], f"{int(M['tempo'])} BPM, {M['olcu']} time, {'major' if M['ton'] == 'majör' else 'minor'} key", SOLIST[M["solist"]], DIL[STIL][2],
           f"signature instrument: {M['imza_calgi']}", DIL[STIL][0], DIL[STIL][1], DIL[STIL][3]]
    neg = ["foreign accent", "off-key"] + ([] if M["tur"] == "ninni" else ["lullaby"])
    if M.get("dogal"):
        poz = poz[:4] + ["natural live band recording, real human singers, warm and organic, dynamic, not over-compressed"] + poz[4:]
        neg += ["robotic voice", "autotune", "over-compressed", "harsh bright mix", "synthetic vocals"]
    print("müzik kimliği:", json.dumps(M, ensure_ascii=False))
else:
    if STIL in DIL: print("UYARI: sozler.json'da 'muzik' alanı yok; eski sabit stil kullanılıyor (yalnız eski şarkıları yeniden üretmek için).")
    poz, neg = STILLER[STIL]
if EK: poz = poz + S.get("ek_stil", [])
chunks = [{"text": "[Instrumental Intro]", "duration_ms": S.get("giris_ms", 4000), "positive_styles": poz, "negative_styles": neg}]
for b in S["bolumler"]:
    chunks.append({"text": f"[{b['etiket']}]\n" + "\n".join(b["satirlar"]), "duration_ms": b["sure_ms"],
                   "positive_styles": poz[:4] + b.get("stiller_" + STIL, []), "negative_styles": neg})
chunks.append({"text": "[Instrumental Outro]", "duration_ms": S.get("bitis_ms", 3000), "positive_styles": [("kısa, neşeli bitiş, son vuruş" if STIL == "tr" and not M else "short happy ending, final hit")] + (poz[:2] if M else []) + S.get("bitis_stil", []), "negative_styles": neg})
istek = {"model_id": S.get("model", "music_v2_5"), "composition_plan": {"chunks": chunks}, "with_timestamps": True}
if TOHUM is not None: istek["seed"] = TOHUM
P = os.path.join(D, AD); json.dump(istek, open(P + ".plan.json", "w", encoding="utf8"), ensure_ascii=False, indent=1)
print("toplam süre %.1f sn, bölüm %d" % (sum(c["duration_ms"] for c in chunks) / 1000, len(chunks)))
if "--kuru" in sys.argv: print("--kuru: plan yazıldı, istek gönderilmedi:", P + ".plan.json"); sys.exit(0)
r = subprocess.run(["curl", "-sS", "-m", "900", "-X", "POST", "https://api.elevenlabs.io/v1/music/detailed?output_format=mp3_48000_192",
                    "-H", "xi-api-key: proxy-injected", "-H", "Content-Type: application/json", "--data-binary", "@" + P + ".plan.json",
                    "-D", P + ".basliklar.txt", "-o", P + ".yanit.bin", "-w", "%{http_code}"], capture_output=True, text=True)
kod = r.stdout.strip(); govde = open(P + ".yanit.bin", "rb").read(); bas = open(P + ".basliklar.txt", encoding="latin1").read()
if kod != "200": print("HATA", kod, govde[:600].decode("utf8", "replace")); sys.exit(1)
ct = [l for l in bas.splitlines() if l.lower().startswith("content-type:")][-1]; sinir = ct.split("boundary=")[1].strip().strip('"').encode()
for parca in govde.split(b"--" + sinir):
    if b"\r\n\r\n" not in parca: continue
    h, icerik = parca.split(b"\r\n\r\n", 1); icerik = icerik.rstrip(b"\r\n"); h = h.decode("latin1").lower()
    if "application/json" in h: open(P + ".json", "wb").write(icerik)
    elif "audio/" in h: open(P + ".mp3", "wb").write(icerik)
os.unlink(P + ".yanit.bin")
print(AD, "tamam:", [l.strip() for l in bas.splitlines() if l.lower().startswith(("song-id", "character-cost", "request-id"))], os.path.getsize(P + ".mp3"), "bayt")
