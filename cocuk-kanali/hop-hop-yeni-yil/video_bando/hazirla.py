#!/usr/bin/env python3
"""Mutlu Yıllar! (Suno bando sürümü) kurgu hazırlığı: Hop Hop Yeni Yıl'ın hazır kare ve klipleriyle.
Yeni görüntü üretmez. Yaptıkları:
  1) ../ses/suno_bando.mp3 -> sarki.mp3: uzun çalgı girişi (16,5 sn) ölçü başından kesilir, son iki ölçü kalır; sona kapanış kartı payı eklenir.
     Hız, perde, sıkıştırma YOK.
  2) ham.scribe.json (özgün dosyanın Scribe dökümü) -> sarki.json: sözcük zamanları, kesime göre kaydırılmış.
  3) sozler.json: satırlar, sahneler, karaoke yazıları, geri sayım rakamları (sesteki sayıyla aynı anda, vuruşa oturtulmuş).
Kullanım: python3 hazirla.py   (klasörün içinden ya da herhangi bir yerden)
Sonra:   node ../../uretim/yazi.mjs . && python3 ../../uretim/yazi_temizle.py . && python3 ../../uretim/kurgu.py . sarki mutlu-yillar-hop-hop"""
import json, os, subprocess
import numpy as np, librosa
D = os.path.dirname(os.path.abspath(__file__)); os.chdir(D)
HAM = os.path.join("..", "ses", "suno_bando.mp3"); GIRIS_OLCU = 2; KART_PAYI = 2.0

# ---- 1) vuruşlar ve kesim noktası -----------------------------------------------------------------------------------
y, sr = librosa.load(HAM, sr=22050); _, vurus = librosa.beat.beat_track(y=y, sr=sr, units="time"); vurus = np.asarray(vurus, dtype=float)
sc = [w for w in json.load(open("ham.scribe.json", encoding="utf8"))["words"] if w.get("type") == "word"]
ilk = int(np.argmin(np.abs(vurus - sc[0]["start"])))                      # ilk sözün düştüğü vuruş (ölçü başı)
kesim = float(vurus[ilk - 4 * GIRIS_OLCU]) - 0.02                         # ilk sözden GIRIS_OLCU ölçü önceki ölçü başı
ham_sure = len(y) / sr
subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{kesim:.3f}", "-i", HAM, "-vn", "-map_metadata", "-1",
                "-af", f"afade=t=in:d=0.04,apad=pad_dur={KART_PAYI}", "-c:a", "libmp3lame", "-b:a", "256k", "-ar", "48000", "sarki.mp3"], check=True)
tempo = 60.0 / float(np.median(np.diff(vurus)))
print(f"ölçülen tempo {tempo:.1f} BPM; ilk söz {sc[0]['start']:.2f} sn -> kesim {kesim:.2f} sn (ilk söz artık {sc[0]['start'] - kesim:.2f}. saniyede); süre {ham_sure - kesim + KART_PAYI:.1f} sn")

# ---- 2) sözcük zamanları ---------------------------------------------------------------------------------------------
NAK = ["Hop hop hop, zıpla zıpla!", "Çırp çırp çırp, ellerle!", "Sağa dön, sola dön", "Yeni yıl geldi, hey, mutlu yıllar!"]
def nakarat(ilk_sahne):
    return {"ad": "Nakarat", "satirlar": NAK, "sahneler": [ilk_sahne, "t_cirp", "t_don", "t_dans_arkadas"], "klip_bas": [None, None, None, 2.0]}   # dans klibinin ilk 2 sn'si atlanır (köpek tutarsız)
bolumler = [
    nakarat("t_hop"),
    {"ad": "Kıta 1", "satirlar": ["Lapa lapa kar yağıyor", "Sokaklar ışıl ışıl", "Kardan adam kapıda", "Havuç burnu turuncu"], "sahneler": ["t_sokak", "t_kar_yakin", "t_kardan_adam", "t_havuc"]},
    nakarat("t_baslik"),
    {"ad": "Kıta 2", "satirlar": ["Annem, babam, kardeşim", "Sofrada gülen yüzler", "Gözümü kapar, dilek tutarım", "Herkes mutlu, herkes güler"], "sahneler": ["t_sofra", "t_sofra_yakin", "t_dilek", "t_sofra"]},
    nakarat("t_hop"),
    {"ad": "Köprü", "satirlar": ["On, dokuz, sekiz, yedi, altı, beş, dört, üç, iki, bir...", "MUTLU YILLAR!"], "sahneler": ["t_geri_sayim", "t_konfeti"], "yazi": [[], []]},   # [] = satır yazısı yok (rakamlar 'zamanli' ile)
    nakarat("t_konfeti"),                                                  # konfeti sahnesi "MUTLU YILLAR!"dan sonra kesintisiz sürer (klip_bas aşağıda hesaplanır)
    {"ad": "Final", "satirlar": ["Mutlu yıllar anneme,", "mutlu yıllar babama,", "Mutlu yıllar sana, bana, hepimize!"], "sahneler": ["t_sofra_yakin", "t_sofra", "t_final"]},   # alt banttaki yazı yüzleri kapatmasın diye pencere sahnesi yerine sofra
]
beklenen = [w for b in bolumler for s in b["satirlar"] for w in s.split()]
assert len(beklenen) == len(sc), (len(beklenen), len(sc))
sade = lambda s: "".join(c for c in s.replace("I", "ı").replace("İ", "i").lower() if c.isalnum())
uyusmayan = [(b, w["text"]) for b, w in zip(beklenen, sc) if sade(b) != sade(w["text"])]
print("sözcük sayısı", len(sc), "| dökümle uyuşmayan:", uyusmayan)
json.dump({"kaynak": "ElevenLabs Scribe (özgün dosya), zamanlar kesime göre kaydırıldı", "kesim_sn": round(kesim, 3),
           "words_timestamps": [{"word": b, "start_ms": int(round((w["start"] - kesim) * 1000)), "end_ms": int(round((w["end"] - kesim) * 1000))} for b, w in zip(beklenen, sc)]},
          open("sarki.json", "w", encoding="utf8"), ensure_ascii=False)

# ---- 3) geri sayım: her sayı sesteki sayıyla aynı anda (en yakın vuruşa oturtulur), bir sonraki gelince silinir ----------
FPS = 24; kare = lambda x: round(x * FPS) / FPS                             # anlar kare ızgarasına: yazı ile sahne aynı karede değişsin
i0 = sum(len(s.split()) for b in bolumler[:5] for s in b["satirlar"])       # "On" sözcüğünün sırası
def an(k):                                                                 # k. sözcüğün başlangıcı; vuruşa 0,12 sn'den yakınsa vuruş anı. Yazı 2 kare önce belirmeye başlar (0,08 sn'de tam görünür).
    t = sc[k]["start"]; v = float(vurus[int(np.argmin(np.abs(vurus - t)))]); return kare((v if abs(v - t) <= 0.12 else t) - kesim - 0.08)
t = [an(i0 + k) for k in range(11)]                                        # 10 sayı + "MUTLU"
n4_soz = sc[i0 + 12]["start"] - kesim                                      # 4. nakaratın ilk sözcüğü
n4_kes = kare(max(v for v in vurus - kesim if v <= n4_soz - 0.02))          # ondan önceki son vuruş: sahne orada yenilenir
kopru, nak4 = bolumler[5], bolumler[6]
kopru["kesim"] = [t[0], t[10]]                                             # pencere sahnesi "On" ile, konfeti sahnesi "MUTLU" ile aynı karede açılır
nak4["kesim"] = [n4_kes, None, None, None]
nak4["klip_bas"][0] = round(min(2.2, (n4_kes - t[10]) * 1.15), 2)           # konfeti klibi kaldığı yerden sürer (ilk parça 1,15 hızla oynar)
zamanli = [[f"n{10 - k}", round(t[k] - 0.005, 3), round(t[k + 1] - 0.02, 3), 960, 430] for k in range(10)]     # rakamlar: tek, büyük, ekranın ortasında
zamanli += [["mutlu", round(t[10] - 0.005, 3), round(n4_soz - 0.35, 3), 960, 890]]                             # "MUTLU YILLAR!" alt bantta (ortada yüzleri kapatıyordu)
print("geri sayım:", " ".join(f"{z[0][1:]}@{z[1]:.2f}" for z in zamanli[:10]), "| MUTLU YILLAR", zamanli[10][1], "-", zamanli[10][2], "| 4. nakarat kesimi", n4_kes, "klip_bas", nak4["klip_bas"][0])

# ---- 4) sozler.json -----------------------------------------------------------------------------------------------------
yazilar = {f"n{k}": [str(k), "altin", 0, 380] for k in range(1, 11)}
yazilar["mutlu"] = ["MUTLU YILLAR!", "renkli", 0, 190]; yazilar["kapanis"] = ["Mutlu Yıllar! / DuDeK Stüdyo", "altin"]
yazilar["kapak"] = ["Mutlu Yıllar!", "renkli", 0, 250]                         # yalnız kapak resmi için (kapak.py)
sira = 0
for b in bolumler:
    b.setdefault("yazi", [None] * len(b["satirlar"]))
    for j, s in enumerate(b["satirlar"]):
        if not isinstance(b["yazi"][j], list):
            for n in range(len(s.split()) + 1): yazilar[f"k_{sira}_{n}"] = [s, f"karaoke:{n}", 0, 120]     # karaoke: ilk n sözcük altın
        sira += 1
S = {"baslik": "Mutlu Yıllar! Hop Hop Yeni Yıl | Yılbaşı Dans Şarkısı | 10'dan Geri Sayım | DuDeK Stüdyo",
     "baslik_yazi": "Mutlu Yıllar!", "baslik_boy": 120, "baslik_karesi": "t_baslik", "baslik_y": 770,        # başlık da alt bantta, söz yazılarıyla aynı puntoda
     "soz_yazisi": "kelime", "vurus_hizala": True, "son_klip_sn": 5.8, "en_az_hiz": 0.8,   # geri sayım sahnesi 7,1 sn: klip 0,82 hızla, sonda donma olmadan
     "muzik": {"tur": "bando", "tempo": 132, "olculen_tempo": round(tempo), "ton": "majör", "olcu": "4/4", "solist": "erkek+çocuk korosu", "imza_calgi": "trumpet, trombone, tuba", "kaynak": "Suno (Pro hesap)"},
     "yazilar": yazilar, "bolumler": bolumler, "aralar": [{"satir": sira - 1, "sahneler": ["t_dans_arkadas"], "klip_bas": 2.0}], "zamanli": zamanli,
     "not": "Ses: Suno bando sürümü (kanal sahibinin seçtiği). Görüntüler Hop Hop Yeni Yıl'ın hazır kare ve klipleri. Çalgı girişi ölçü başından kısaltıldı (özgün 16,5 sn -> 2 ölçü); hız/perde/sıkıştırma yok."}
json.dump(S, open("sozler.json", "w", encoding="utf8"), ensure_ascii=False, indent=1)
for ad in ("kare", "klip"):
    if not os.path.lexists(ad): os.symlink(os.path.join("..", ad), ad)
print("sozler.json:", sira, "satır,", len(yazilar), "yazı")
