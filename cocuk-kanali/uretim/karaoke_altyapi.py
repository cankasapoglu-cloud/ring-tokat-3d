#!/usr/bin/env python3
"""Karaoke altyapısı: kamu malı bir ezginin notalarından (JSON) çocuk şarkısı düzenlemesi kurar, FluidSynth (FluidR3 GM) ile çalar.
Melodi önde: parlak piyano + glockenspiel (çocuklar takip etsin). Eşlik: zıplayan piyano akorları, bas, hafif davul, kızak çanı.
Kullanım: python3 karaoke_altyapi.py <ezgi.json> <çıktı adı (uzantısız)>   (ezgi.json içinde "transpoze": yarım ses, isteğe bağlı)   -> <ad>.mid, <ad>.wav, <ad>.mp3, <ad>.zaman.json (her notanın saniyesi)
Kredi harcamaz (yerel)."""
import json, os, re, subprocess, sys, pretty_midi as pm
E = json.load(open(sys.argv[1], encoding="utf8")); CIK = sys.argv[2]
bpm, olcu = E["bpm"], E["olcu"]; TR = E.get("transpoze", 0); vs = 60.0 / bpm; t0 = E.get("giris_olcu", 2) * olcu * vs
AKOR = {"G": [55, 59, 62], "C": [55, 60, 64], "D7": [54, 57, 60, 62], "A7": [57, 61, 64, 67], "D": [54, 57, 62], "Em": [55, 59, 64], "Am": [57, 60, 64], "F": [57, 60, 65]}
KOK = {"G": 43, "C": 36, "D7": 38, "A7": 45, "D": 38, "Em": 40, "Am": 45, "F": 41}
m = pm.PrettyMIDI(initial_tempo=bpm)
mel = pm.Instrument(program=0, name="melodi piyano"); gl = pm.Instrument(program=9, name="glockenspiel")
pi = pm.Instrument(program=4, name="eslik"); bas = pm.Instrument(program=32, name="bas"); dav = pm.Instrument(program=0, is_drum=True, name="davul")
zaman, t = [], t0
for nota, sure in E["melodi"]:
    if nota:
        nota += TR
        mel.notes.append(pm.Note(100, nota, t, t + sure * vs * 0.92)); gl.notes.append(pm.Note(62, nota + 12, t, t + min(sure, 1) * vs * 0.8))
    zaman.append({"nota": nota, "bas": round(t, 3), "sure": round(sure * vs, 3)}); t += sure * vs
akorlar = E["akorlar"]; n_olcu = len(akorlar); son = t0 + n_olcu * olcu * vs
giris = [akorlar[0]] * E.get("giris_olcu", 2); bitis = [akorlar[-1]] * E.get("bitis_olcu", 1)
for k, a in enumerate(giris + akorlar + bitis):
    b = k * olcu * vs; sonuncu = k == len(giris) + n_olcu + len(bitis) - 1
    if sonuncu:
        for n in AKOR[a]: pi.notes.append(pm.Note(80, n + TR, b, b + 2.5 * vs))
        bas.notes.append(pm.Note(95, KOK[a] + TR, b, b + 2.5 * vs)); dav.notes += [pm.Note(100, 36, b, b + .1), pm.Note(90, 49, b, b + .5)]; continue
    for v in range(olcu):
        if v % 2 == 1:
            for n in AKOR[a]: pi.notes.append(pm.Note(70, n + TR, b + v * vs, b + (v + .8) * vs))      # vuruş 2 ve 4: akor
        bas.notes.append(pm.Note(92, KOK[a] + TR + (7 if v % 2 else 0), b + v * vs, b + (v + .9) * vs))   # kök - beşli
        dav.notes.append(pm.Note(88 if v % 2 == 0 else 60, 36 if v % 2 == 0 else 38, b + v * vs, b + v * vs + .1))
        for y in (0, .5): dav.notes.append(pm.Note(70 if y == 0 else 50, 83, b + (v + y) * vs, b + (v + y) * vs + .1))   # kızak çanı (GM 83)
    if k == 0: dav.notes.append(pm.Note(70, 49, b, b + .5))
m.instruments += [mel, gl, pi, bas, dav]
m.write(CIK + ".mid")
SF = "/usr/share/sounds/sf2/FluidR3_GM.sf2"
subprocess.run(["fluidsynth", "-ni", "-g", "0.6", "-r", "48000", "-F", CIK + ".ham.wav", SF, CIK + ".mid"], check=True, capture_output=True)
olc = subprocess.run(["ffmpeg", "-v", "info", "-i", CIK + ".ham.wav", "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
I = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", olc)[-1]); k = -14.0 - I
uz = son + len(bitis) * olcu * vs + 0.6
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", CIK + ".ham.wav", "-af", f"volume={k:.2f}dB,alimiter=limit=0.89:level=disabled,afade=out:st={uz - 0.8:.2f}:d=0.8", "-t", f"{uz:.2f}", CIK + ".wav"], check=True)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", CIK + ".wav", "-c:a", "libmp3lame", "-b:a", "192k", CIK + ".mp3"], check=True); os.unlink(CIK + ".ham.wav")
json.dump({"bpm": bpm, "vurus_sn": vs, "ilk_nota_sn": t0, "notalar": zaman}, open(CIK + ".zaman.json", "w"), indent=1)
print(f"{CIK}.mp3: {uz:.1f} sn, {len(zaman)} nota, ilk nota {t0:.2f} sn, kazanç {k:+.1f} dB")
