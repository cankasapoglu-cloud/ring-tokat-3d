#!/usr/bin/env python3
"""Ezgi benzerliği denetimi (yerel, kredi harcamaz).

Her şarkıdan çıkarılanlar (önbelleğe yazılır, ikinci kez hesaplanmaz):
  - tempo ve vuruşlar (karışımdan), ton ve mod (kroma + Krumhansl kalıpları), vokal perde ortancası,
  - EZGİ: ayrılmış vokalin perdesi (pyin), YARIM VURUŞ ızgarasında ortanca (tempodan bağımsız) -> nota dizisi,
  - ARMONİ: vuruşa göre kroma, şarkının tonuna döndürülmüş (tondan bağımsız).
Karşılaştırma:
  - ezgi uzaklığı: A'nın 8 vuruşluk (16 yarım vuruş) her penceresi için B'deki en yakın pencere; pencereler kendi ortancasına göre
    kaydırılır (tondan bağımsız), ortak sesli noktalarda ortalama mutlak fark (yarım ses). A->B ve B->A ortancalarının ortalaması.
    Ayrıca "eşleşen pencere oranı": farkı 1 yarım sesten küçük pencerelerin payı (aynı ezgi parçası taşıyan bölüm).
  - armoni benzerliği: 8 vuruşluk kroma pencerelerinin en iyi kosinüs eşleşmelerinin ortalaması.
Kalibrasyon: aynı şarkının %8 hızlandırılmış ve 2 yarım ses kaydırılmış kopyası (aynı ezgi) ile farklı şarkı çiftleri karşılaştırılır.

Kullanım:
  python3 benzerlik_denetle.py paket                       # yükleme paketindeki yayınlanmış şarkılar: matris + en benzer çiftler
  python3 benzerlik_denetle.py yeni <şarkı.mp3> [--vokal v.wav]   # yeni şarkıyı yayınlanmışlarla karşılaştır; fazla benzerse çıkış kodu 2
  python3 benzerlik_denetle.py kalibre                      # aynı-ezgi ve farklı-ezgi dağılımlarını yazdırır
Gerekenler: audio-separator (UVR-MDX-NET-Voc_FT), librosa. Ayrılmış vokaller BENZERLIK_AYIR klasöründe aranır / oraya yazılır."""
import hashlib, json, os, subprocess, sys, numpy as np, librosa
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAKET = os.path.join(KOK, "buyume", "yukleme-paketi")
ONB = os.path.join(KOK, "dinleme", "onbellek", "benzerlik"); os.makedirs(ONB, exist_ok=True)
AYIR = os.environ.get("BENZERLIK_AYIR", "/tmp/benzerlik_ayir"); os.makedirs(AYIR, exist_ok=True)
SR, HOP, PEN = 22050, 256, 16
MAJ = np.array([6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88]); MIN = np.array([6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17])
NOTA = ["Do", "Do#", "Re", "Re#", "Mi", "Fa", "Fa#", "Sol", "Sol#", "La", "La#", "Si"]

def vokal_yolu(ses):
    ad = os.path.splitext(os.path.basename(ses))[0]; yol = os.path.join(AYIR, f"{ad}_(Vocals)_UVR-MDX-NET-Voc_FT.wav")
    if not os.path.exists(yol):
        subprocess.run(["audio-separator", ses, "-m", "UVR-MDX-NET-Voc_FT.onnx", "--output_dir", AYIR, "--single_stem", "Vocals", "--output_format", "WAV"], check=True, capture_output=True)
    return yol

def ozellik(ses, vokal=None, ad=None):
    h = hashlib.sha1(open(ses, "rb").read()).hexdigest()[:16]; onb = os.path.join(ONB, h + ".npz")
    if os.path.exists(onb):
        z = np.load(onb, allow_pickle=True); return {k: z[k].item() if z[k].shape == () else z[k] for k in z.files}
    y, _ = librosa.load(ses, sr=SR); tempo, vur = librosa.beat.beat_track(y=y, sr=SR, hop_length=HOP, start_bpm=120)
    tempo = float(np.atleast_1d(tempo)[0])
    if tempo > 150: vur, tempo = vur[::2], tempo / 2                       # iki kat ölçülen tempo (ör. vals): vuruşları yarıya indir
    vur_t = librosa.frames_to_time(vur, sr=SR, hop_length=HOP)
    kr = librosa.feature.chroma_cqt(y=y, sr=SR, hop_length=HOP); ort = kr.mean(1)
    puan = [(np.corrcoef(np.roll(MAJ, k), ort)[0, 1], k, "majör") for k in range(12)] + [(np.corrcoef(np.roll(MIN, k), ort)[0, 1], k, "minör") for k in range(12)]
    _, ton, mod = max(puan)
    kr_v = librosa.util.sync(kr, vur, aggregate=np.median); kr_v = np.roll(kr_v, -ton, axis=0); kr_v /= np.linalg.norm(kr_v, axis=0, keepdims=True) + 1e-9
    v, _ = librosa.load(vokal or vokal_yolu(ses), sr=SR)
    f0, _, _ = librosa.pyin(v, fmin=110, fmax=1000, sr=SR, hop_length=HOP); m = librosa.hz_to_midi(f0); t = librosa.times_like(f0, sr=SR, hop_length=HOP)
    yari = np.sort(np.concatenate([vur_t, (vur_t[:-1] + vur_t[1:]) / 2]))          # yarım vuruş ızgarası
    ezgi = np.full(len(yari) - 1, np.nan)
    for i in range(len(yari) - 1):
        s = m[(t >= yari[i]) & (t < yari[i + 1])]; s = s[~np.isnan(s)]
        if len(s) >= 3: ezgi[i] = np.median(s)
    o = {"ad": ad or os.path.basename(ses), "tempo": tempo, "ton": NOTA[ton] + " " + mod, "perde_hz": float(np.nanmedian(f0)) if np.any(~np.isnan(f0)) else 0.0,
         "ezgi": ezgi, "kroma": kr_v, "sure": len(y) / SR}
    np.savez(onb, **o); return o

def pencereler(ezgi):
    P = []
    for i in range(0, len(ezgi) - PEN + 1, 2):
        w = ezgi[i:i + PEN]
        if np.sum(~np.isnan(w)) >= 10 and np.nanmax(w) - np.nanmin(w) >= 2: P.append(w - np.nanmedian(w))   # düz (tek perde) pencereler sayılmaz
    return np.array(P)

def ezgi_uzaklik(a, b):
    A, B = pencereler(a["ezgi"]), pencereler(b["ezgi"])
    if len(A) == 0 or len(B) == 0: return np.nan, np.nan
    def yon(X, Y):
        d = np.abs(X[:, None, :] - Y[None, :, :]); ok = ~np.isnan(d); say = ok.sum(2)
        ort = np.where(say >= 8, np.nansum(d, 2) / np.maximum(say, 1), np.inf); en = ort.min(1); return en[np.isfinite(en)]
    ab, ba = yon(A, B), yon(B, A)
    return float((np.median(ab) + np.median(ba)) / 2), float((np.mean(ab < 1.0) + np.mean(ba < 1.0)) / 2)

def armoni(a, b, n=8):
    def pen(K): return np.array([K[:, i:i + n].ravel() / (np.linalg.norm(K[:, i:i + n]) + 1e-9) for i in range(0, K.shape[1] - n + 1, 2)])
    A, B = pen(a["kroma"]), pen(b["kroma"]); S = A @ B.T
    return float((S.max(1).mean() + S.max(0).mean()) / 2)

def paket_sarkilari():
    P = json.load(open(os.path.join(PAKET, "paket.json"), encoding="utf8"))["videolar"]; L = []
    for v in P:
        if v["sure_sn"] > 300: continue                                         # derleme
        mp4 = os.path.join(PAKET, v["dosya"]); wav = os.path.join(AYIR, "..", "ses", v["dosya"][:-4] + ".wav")
        if not os.path.exists(wav):
            os.makedirs(os.path.dirname(wav), exist_ok=True); subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", mp4, "-vn", "-ac", "2", "-ar", "44100", wav], check=True)
        L.append((v["sira"], v["baslik"].split("|")[0].strip(), wav))
    return L

def kopya(ses, oran=1.08, ys=2):
    yol = ses[:-4] + f"_kopya_{oran}_{ys}.wav"
    if not os.path.exists(yol):
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", ses, "-af", f"rubberband=tempo={oran}:pitch={2 ** (ys / 12):.5f}:formant=preserved:pitchq=quality", yol], check=True)
    return yol

if __name__ == "__main__":
    kip = sys.argv[1] if len(sys.argv) > 1 else "paket"
    S = paket_sarkilari(); F = {s: ozellik(w, ad=f"{s:02d} {a}") for s, a, w in S}
    if kip == "kalibre" or kip == "paket":
        ayni = []
        for s, a, w in S[:4]:
            k = ozellik(kopya(w), ad="kopya"); ayni.append(ezgi_uzaklik(F[s], k))
        print("KALİBRASYON aynı ezgi (aynı şarkı, %8 hızlı, +2 yarım ses):", [f"{d:.2f}/{p:.0%}" for d, p in ayni])
    if kip == "paket":
        ad = {s: a for s, a, _ in S}; ciftler = []; ham = {}
        for i, (s1, _, _) in enumerate(S):
            for s2, _, _ in S[i + 1:]:
                d, p = ezgi_uzaklik(F[s1], F[s2]); ham[(s1, s2)] = ham[(s2, s1)] = d; ciftler.append((d, p, armoni(F[s1], F[s2]), s1, s2))
        # "her şeye yakın" (genel kalıplı) şarkıların etkisini dengelemek: r = şarkının en yakın 5 şarkıya ortalama uzaklığı
        r = {a: float(np.mean(sorted(ham[(a, b)] for b, _, _ in S if b != a)[:5])) for a, _, _ in S}
        ciftler = [(d - (r[a] + r[b]) / 2, p, h, a, b, d) for d, p, h, a, b in ciftler]
        dd = np.array([c[5] for c in ciftler]); print(f"farklı şarkı çiftleri ({len(ciftler)}): ham ezgi uzaklığı ortanca {np.nanmedian(dd):.2f}, en küçük {np.nanmin(dd):.2f}, en büyük {np.nanmax(dd):.2f}")
        print("genel kalıp payı r (en yakın 5 şarkıya ortalama uzaklık; küçük = her şeye benzeyen):", ", ".join(f"{s:02d}:{r[s]:.2f}" for s, _, _ in S))
        print("\nŞARKILAR"); [print(f"  {F[s]['ad']:46s} tempo {F[s]['tempo']:5.1f}  ton {F[s]['ton']:10s} vokal perde {F[s]['perde_hz']:4.0f} Hz") for s, _, _ in S]
        print("\nEN BENZER 10 ÇİFT (dengelenmiş uzaklık; negatif = iki şarkının genel kalıbından da yakın)")
        for d, p, h, s1, s2, dh in sorted(ciftler)[:10]: print(f"  {d:+.2f} (ham {dh:.2f})  eşleşen pencere %{p * 100:4.1f}  armoni {h:.2f}   {F[s1]['ad']}  <->  {F[s2]['ad']}")
        json.dump({"r": {F[s]["ad"]: r[s] for s, _, _ in S},
                   "ciftler": [{"a": F[s1]["ad"], "b": F[s2]["ad"], "dengeli": d, "ezgi_uzaklik": dh, "eslesen_pencere": p, "armoni": h} for d, p, h, s1, s2, dh in sorted(ciftler)],
                   "sarkilar": [{"ad": F[s]["ad"], "tempo": F[s]["tempo"], "ton": F[s]["ton"], "perde_hz": F[s]["perde_hz"]} for s, _, _ in S]},
                  open(os.path.join(ONB, "paket_rapor.json"), "w", encoding="utf8"), ensure_ascii=False, indent=1)
    if kip == "yeni":
        ses = sys.argv[2]; vok = sys.argv[sys.argv.index("--vokal") + 1] if "--vokal" in sys.argv else None
        Y = ozellik(ses, vok, ad=os.path.basename(ses)); rap = json.load(open(os.path.join(ONB, "paket_rapor.json"), encoding="utf8"))
        esik = np.percentile([c["dengeli"] for c in rap["ciftler"]], 10)                      # yayınlanmış çiftlerin en benzer %10'u (dengelenmiş)
        ham = [(ezgi_uzaklik(Y, F[s]), F[s]["ad"]) for s, _, _ in S]; rY = float(np.mean(sorted(h[0][0] for h in ham)[:5]))
        sonuc = sorted(((d - (rY + rap["r"][a]) / 2, d, p, a) for (d, p), a in ham))
        print(f"{Y['ad']}: tempo {Y['tempo']:.0f}, ton {Y['ton']}; genel kalıp payı {rY:.2f}; eşik (dengelenmiş, yayınlanmış çiftlerin en benzer %10'u) {esik:+.2f}")
        for d, dh, p, a in sonuc[:5]: print(f"  {d:+.2f} (ham {dh:.2f})  eşleşen pencere %{p * 100:4.1f}  {a}" + ("   <-- FAZLA BENZER" if d <= esik else ""))
        sys.exit(2 if sonuc[0][0] <= esik else 0)
