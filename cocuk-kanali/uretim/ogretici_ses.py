#!/usr/bin/env python3
"""Öğretici bölüm seslendirmesi (genel). Kullanım: python3 ogretici_ses.py <bölüm klasörü>
senaryo.json'daki her satırı ElevenLabs ile seslendirir (model: "ses_modeli"; eleven_v3 ise duygu etiketi eklenir), sonra Scribe ile yazıya döküp metinle karşılaştırır.
Çıktı: ses/<blok>_<satır>.mp3 + .json (sözcük başlangıç/bitiş sn) + .stt.json; ses/denetim.json. Var olan dosya yeniden üretilmez (yenilemek için üç dosya silinir).
senaryo.json "tts_metni": {"<blok>_<satır>": "[excited] Aa! [curious] Bu ne?"} seslendirmeye gidecek etiketli metni elle verir.
Not: eleven_v3 sözcük zamanlarında İLK sözcük 0,1-0,5 sn geç görünür (etiket süreyi yutar); ses dosyası kesilmeden kullanılmalıdır.
API anahtarı ağ geçidinde eklenir (başlıktaki değer yer tutucudur)."""
import base64, difflib, json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
D = os.path.abspath(sys.argv[1]); S = json.load(open(os.path.join(D, "senaryo.json"), encoding="utf8"))
MODEL = S.get("ses_modeli", "eleven_v3"); OZEL = S.get("tts_metni", {}); os.makedirs(os.path.join(D, "ses"), exist_ok=True)
ISLER = [(b["ad"], i, s) for b in S["bolumler"] for i, s in enumerate(b["satirlar"])]

def etiketli(ad, k, metin):
    if ad in OZEL: return OZEL[ad]
    if MODEL != "eleven_v3": return metin
    if k == "A": t = "[excited]" if "!" in metin else "[warmly]"
    else: t = "[curious]" if "?" in metin and "!" not in metin else "[excited]" if "!" in metin else "[cheerful]"
    return t + " " + metin

def uret(is_):
    b, i, (k, metin, _) = is_; ad = f"{b}_{i}"; yol = os.path.join(D, "ses", ad)
    if os.path.exists(yol + ".mp3"): return ad, "var"
    govde = json.dumps({"text": etiketli(ad, k, metin), "model_id": MODEL, "language_code": "tr", "voice_settings": {"stability": 0.5, "similarity_boost": 0.8}})
    r = subprocess.run(["curl", "-sS", "-m", "180", "-X", "POST", f"https://api.elevenlabs.io/v1/text-to-speech/{S['sesler'][k]}/with-timestamps?output_format=mp3_44100_128",
                        "-H", "xi-api-key: proxy-injected", "-H", "Content-Type: application/json", "-d", govde], capture_output=True, text=True)
    try: d = json.loads(r.stdout); ses = base64.b64decode(d["audio_base64"]); al = d["alignment"]
    except Exception: return ad, "HATA " + r.stdout[:200]
    open(yol + ".mp3", "wb").write(ses)
    c, ts, te = al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]; kel, bas = [], None
    for j, ch in enumerate(c + [" "]):
        if ch.strip() and bas is None: bas = j
        if not ch.strip() and bas is not None:
            w = "".join(c[bas:j])
            if not (w.startswith("[") or w.endswith("]")): kel.append({"w": w, "s": ts[bas], "e": te[j - 1]})
            bas = None
    json.dump({"metin": metin, "kelimeler": kel}, open(yol + ".json", "w", encoding="utf8"), ensure_ascii=False)
    return ad, f"tamam {len(kel)} sözcük"

with ThreadPoolExecutor(3) as ex:
    for ad, s in ex.map(uret, ISLER):
        if s != "var": print(ad, s, flush=True)

n = lambda s: re.findall(r"\w+", s.lower().replace("â", "a").replace("'", ""))
def bak(is_):
    b, i, (k, m, _) = is_; f = os.path.join(D, "ses", f"{b}_{i}.mp3"); j = f[:-4] + ".stt.json"
    if not os.path.exists(f): return f"{b}_{i}", k, 0.0, False, m, "(ses yok)"
    if not os.path.exists(j):
        open(j, "w").write(subprocess.run(["curl", "-sS", "-m", "120", "-X", "POST", "https://api.elevenlabs.io/v1/speech-to-text", "-H", "xi-api-key: proxy-injected",
                                           "-F", "model_id=scribe_v1", "-F", "language_code=tur", "-F", "file=@" + f], capture_output=True, text=True).stdout)
    try: t = json.load(open(j)).get("text", "")
    except Exception: t = ""
    oran = difflib.SequenceMatcher(None, n(m), n(t)).ratio(); ing = bool(re.search(r"excited|curious|warmly|playfully|cheerful", t, re.I))
    return f"{b}_{i}", k, round(oran, 3), ing, m, t
R = list(ThreadPoolExecutor(6).map(bak, ISLER))
json.dump(R, open(os.path.join(D, "ses", "denetim.json"), "w", encoding="utf8"), ensure_ascii=False, indent=1)
kotu = [r for r in R if r[2] < 1.0 or r[3]]
print("ortalama doğruluk %.3f, tam uymayan %d/%d" % (sum(r[2] for r in R) / len(R), len(kotu), len(R)))
for r in kotu: print(r)
