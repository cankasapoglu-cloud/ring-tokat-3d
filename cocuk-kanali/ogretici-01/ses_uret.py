#!/usr/bin/env python3
"""Senaryodaki her satırı ElevenLabs konuşma sentezi ile seslendirir (model: senaryo.json "ses_modeli"; eleven_v3 ise duygu etiketi eklenir) (sözcük zamanlarıyla). Var olan dosya yeniden üretilmez.
Çıktı: ses/<bölüm>_<satır>.mp3 ve .json (sözcük başlangıç/bitiş sn). API anahtarı ağ geçidinde eklenir."""
import base64, json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
D = os.path.dirname(os.path.abspath(__file__)); S = json.load(open(os.path.join(D, "senaryo.json"), encoding="utf8"))
AYAR = {"A": {"stability": 0.55, "similarity_boost": 0.8, "style": 0.25, "speed": 0.92},
        "P": {"stability": 0.45, "similarity_boost": 0.8, "style": 0.4, "speed": 0.95},
        "B": {"stability": 0.6, "similarity_boost": 0.8, "style": 0.2, "speed": 0.9}}
MODEL = S.get("ses_modeli", "eleven_multilingual_v2")
def etiket(k, metin):                                         # eleven_v3 duygu etiketleri (konuşulmaz; sözcük listesinden çıkarılır)
    if MODEL != "eleven_v3": return metin
    if k == "P": t = "[curious]" if "?" in metin and "!" not in metin else "[excited]" if "!" in metin else "[cheerful]"
    elif k == "B": t = "[playfully]" if "soru:" in metin else "[warmly]"
    else: t = "[warmly]"
    return t + " " + metin
def uret(is_):
    b, i, (k, metin, _) = is_; yol = os.path.join(D, "ses", f"{b}_{i}")
    if os.path.exists(yol + ".mp3"): return yol, "var"
    ayar = {"stability": 0.5, "similarity_boost": 0.8} if MODEL == "eleven_v3" else AYAR[k]
    govde = json.dumps({"text": etiket(k, metin), "model_id": MODEL, "language_code": "tr", "voice_settings": ayar})
    r = subprocess.run(["curl", "-sS", "-m", "180", "-X", "POST", f"https://api.elevenlabs.io/v1/text-to-speech/{S['sesler'][k]}/with-timestamps?output_format=mp3_44100_128",
                        "-H", "xi-api-key: proxy-injected", "-H", "Content-Type: application/json", "-d", govde], capture_output=True, text=True)
    try: d = json.loads(r.stdout); ses = base64.b64decode(d["audio_base64"]); al = d["alignment"]
    except Exception: return yol, "HATA " + r.stdout[:200]
    open(yol + ".mp3", "wb").write(ses)
    c, ts, te = al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]; kel, bas = [], None
    for j, ch in enumerate(c + [" "]):
        if ch.strip() and bas is None: bas = j
        if not ch.strip() and bas is not None:
            w = "".join(c[bas:j])
            if not (w.startswith("[") or w.endswith("]")): kel.append({"w": w, "s": ts[bas], "e": te[j - 1]})
            bas = None
    json.dump({"metin": metin, "kelimeler": kel}, open(yol + ".json", "w"), ensure_ascii=False)
    return yol, f"tamam {len(kel)} sözcük"
isler = [(b["ad"], i, s) for b in S["bolumler"] for i, s in enumerate(b["satirlar"])]
with ThreadPoolExecutor(3) as ex:
    for y, s in ex.map(uret, isler):
        if s != "var": print(os.path.basename(y), s, flush=True)
