import re,json,subprocess,sys
audio=sys.argv[1]; script=open('script5.txt',encoding='utf8').read()
dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',audio]).decode())
txt=re.sub(r'\[[^\]]*\]','',script).replace('́','')
MAP=[('Ватсапе','WhatsApp'),('Фейсбуке','Facebook'),('Телеграме','Telegram'),('Вагаро','Vagaro'),('Зелл','Zelle'),('Венмо','Venmo'),('Йелп','Yelp'),('Гугл','Google'),('эй-ай','AI'),('«ДЕМО»','ДЕМО')]
for a,b in MAP: txt=txt.replace(a,b)
txt=txt.replace('«','').replace('»','')
txt=re.sub(r'—','',txt)
sents=[x.strip() for x in re.split(r'(?<=[.?!])\s+',txt.strip()) if x.strip()]
# silences
out=subprocess.run(['ffmpeg','-i',audio,'-af','silencedetect=noise=-30dB:d=0.10','-f','null','-'],capture_output=True,text=True).stderr
st=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',out)]
en=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',out)]
sil=list(zip(st,en[:len(st)]))
# speech start/end
t0=en[0] if st and st[0]<0.05 and en else 0.0
t1=st[-1] if st and st[-1]>dur-1.5 else dur
w=lambda s:sum(len(x)+2 for x in s.split())
tot=sum(w(s) for s in sents)
# base proportional boundaries
cum=0;bounds=[]
for s in sents:
    cum+=w(s);bounds.append(t0+(t1-t0)*cum/tot)
# snap boundaries to silence centre within 0.9s
snapped=[];prev=t0
for i,b in enumerate(bounds[:-1]):
    best=None;bs=-9
    for a,e in sil:
        c=(a+e)/2
        if abs(c-b)<1.4 and c>prev+0.6:
            sc=(e-a)-0.25*abs(c-b)
            if sc>bs: bs=sc;best=(a,e)
    snapped.append(best if best else (b,b))
    if best: prev=(best[0]+best[1])/2
words=[];ps=t0
for i,s in enumerate(sents):
    last=i==len(sents)-1
    se=t1 if last else snapped[i][0]
    nxt=ps
    toks=s.split();tw=sum(len(x)+1 for x in toks);c=ps
    for x in toks:
        d=(se-ps)*(len(x)+1)/tw
        words.append({'w':x,'s':round(c,3),'e':round(c+d*.92,3)});c+=d
    if not last: ps=snapped[i][1]
json.dump(words,open('words3.json','w'),ensure_ascii=False)
print(len(sents),len(words),dur,t0,t1)
print([ (round(a,1),round(e,1)) for a,e in sil][:60])
