#!/usr/bin/env python3
"""Her ses satırını Scribe ile yazıya döker, metinle karşılaştırır (sözcük doğruluğu); İngilizce etiket okunmuşsa yakalar. Çıktı: ses/denetim.json"""
import json,os,re,subprocess,difflib
from concurrent.futures import ThreadPoolExecutor
D=os.path.dirname(os.path.abspath(__file__)); S=json.load(open(os.path.join(D,"senaryo.json"),encoding="utf8"))
n=lambda s:re.findall(r"\w+",s.lower().replace("â","a"))
def bak(x):
    b,i,(k,m,_)=x; f=os.path.join(D,"ses",f"{b}_{i}.mp3"); j=f[:-4]+".stt.json"
    if not os.path.exists(j): open(j,"w").write(subprocess.run(["curl","-sS","-m","120","-X","POST","https://api.elevenlabs.io/v1/speech-to-text","-H","xi-api-key: x","-F","model_id=scribe_v1","-F","language_code=tur","-F","file=@"+f],capture_output=True,text=True).stdout)
    t=json.load(open(j)).get("text","")
    oran=difflib.SequenceMatcher(None,n(m),n(t)).ratio(); ing=bool(re.search(r"excited|curious|warmly|playfully|cheerful",t,re.I))
    return f"{b}_{i}",k,round(oran,3),ing,m,t
R=list(ThreadPoolExecutor(6).map(bak,[(b["ad"],i,s) for b in S["bolumler"] for i,s in enumerate(b["satirlar"])]))
json.dump(R,open(os.path.join(D,"ses","denetim.json"),"w"),ensure_ascii=False,indent=1)
kotu=[r for r in R if r[2]<0.9 or r[3]]
print("ortalama doğruluk %.3f, sorunlu %d/%d"%(sum(r[2] for r in R)/len(R),len(kotu),len(R)))
for r in kotu: print(r)
