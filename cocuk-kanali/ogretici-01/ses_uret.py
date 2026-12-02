#!/usr/bin/env python3
"""Senaryodaki her satırı ElevenLabs konuşma sentezi ile seslendirir (sözcük zamanlarıyla). Var olan dosya yeniden üretilmez.
Çıktı: ses/<bölüm>_<satır>.mp3 ve .json (sözcük başlangıç/bitiş sn). API anahtarı ağ geçidinde eklenir."""
import base64, json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
D = os.path.dirname(os.path.abspath(__file__)); S = json.load(open(os.path.join(D, "senaryo.json"), encoding="utf8"))
AYAR = {"A": {"stability": 0.55, "similarity_boost": 0.8, "style": 0.25, "speed": 0.92},
        "P": {"stability": 0.45, "similarity_boost": 0.8, "style": 0.4, "speed": 0.95},
        "B": {"stability": 0.6, "similarity_boost": 0.8, "style": 0.2, "speed": 0.9}}
def uret(is_):
    b, i, (k, metin, _) = is_; yol = os.path.join(D, "ses", f"{b}_{i}")
    if os.path.exists(yol + ".mp3"): return yol, "var"
    govde = json.dumps({"text": metin, "model_id": "eleven_multilingual_v2", "language_code": "tr", "voice_settings": AYAR[k]})
    r = subprocess.run(["curl", "-sS", "-m", "180", "-X", "POST", f"https://api.elevenlabs.io/v1/text-to-speech/{S['sesler'][k]}/with-timestamps?output_format=mp3_44100_128",
                        "-H", "xi-api-key: proxy-injected", "-H", "Content-Type: application/json", "-d", govde], capture_output=True, text=True)
    try: d = json.loads(r.stdout); ses = base64.b64decode(d["audio_base64"]); al = d["alignment"]
    except Exception: return yol, "HATA " + r.stdout[:200]
    open(yol + ".mp3", "wb").write(ses)
    c, ts, te = al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]; kel, bas = [], None
    for j, ch in enumerate(c + [" "]):
        if ch.strip() and bas is None: bas = j
        if not ch.strip() and bas is not None:
            kel.append({"w": "".join(c[bas:j]), "s": ts[bas], "e": te[j - 1]}); bas = None
    json.dump({"metin": metin, "kelimeler": kel}, open(yol + ".json", "w"), ensure_ascii=False)
    return yol, f"tamam {len(kel)} sözcük"
isler = [(b["ad"], i, s) for b in S["bolumler"] for i, s in enumerate(b["satirlar"])]
with ThreadPoolExecutor(3) as ex:
    for y, s in ex.map(uret, isler):
        if s != "var": print(os.path.basename(y), s, flush=True)
