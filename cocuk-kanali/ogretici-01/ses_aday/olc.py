import json,subprocess,re,sys,numpy as np,librosa,difflib,os
T={"P":"Vay! Bütün gece kar yağmış! Ama bu kar nereden geldi? Gökyüzünde kocaman bir kar deposu mu var?",
   "A":"Pıtır sabah uyandı ve pencereden dışarı baktı. Her yer bembeyazdı! Pıtır kırmızı atkısını taktı, beresini giydi ve bahçeye koştu.",
   "B":"Hu hu! Merhaba küçük Pıtır. Şimdi sana bir sır vereyim. Gel, şu kar tanesine büyüteçle bakalım."}
ad=json.load(open('adlar.json'))
ID={"P":["Hr3W7yWIljG9YBJn39oK","rtnDjO8siSxeTEeTVczO","sJ0xHHPzz1LOio4QNlB0"],"A":["DqkEc6nlvKNIUjWfMgVg","aEJD8mYP0nuof1XHShVY","KAGDtM2gzDrjWlUp2KNe"],"B":["MuOq11XzQTthwLhmGZ2V","cnssGWqE7kJax1MvsjA8","DM4ogDUNaqwcuIIRkVZK"]}
n=lambda s:re.findall(r"\w+",s.lower())
sesli=lambda s:len(re.findall(r"[aeıioöuüâîû]",s.lower()))
R=[]
for f in sorted(os.listdir('.')):
    if not re.match(r"[PAB](\d|0eski|0v3)\.mp3$",f): continue
    r=f[0]; y,sr=librosa.load(f,sr=16000)
    f0,v,_=librosa.pyin(y,fmin=70,fmax=700,sr=sr); f0=f0[~np.isnan(f0)]
    st=12*np.log2(f0/np.median(f0))
    if not os.path.exists(f+'.stt.json'):
        open(f+'.stt.json','w').write(subprocess.run(["curl","-sS","-m","120","-X","POST","https://api.elevenlabs.io/v1/speech-to-text","-H","xi-api-key: x","-F","model_id=scribe_v1","-F","language_code=tur","-F","file=@"+f],capture_output=True,text=True).stdout)
    d=json.load(open(f+'.stt.json')); W=[w for w in d['words'] if w['type']=='word']
    lp=np.array([w['logprob'] for w in W])
    sp=W[-1]['end']-W[0]['start']
    acc=difflib.SequenceMatcher(None,n(T[r]),n(d['text'])).ratio()
    k=f[1:-4]; isim=ad.get(ID[r][int(k)-1],'') if k.isdigit() else ("ESKİ ("+("v2" if k=="0eski" else "v3")+")")
    R.append((r,f,isim[:22],round(float(np.median(f0))),round(float(np.std(st)),2),round(float(np.percentile(st,95)-np.percentile(st,5)),1),round(sesli(T[r])/sp,2),round(acc,3),round(float(lp.mean()),3),round(float(lp.min()),2)))
print("rol dosya isim | F0 medyan Hz | tonlama std(yarım ton) | tonlama aralığı 5-95 | hece/sn | doğruluk | ort.logprob | en kötü kelime logprob")
for x in sorted(R): print(*x,sep=" | ")
