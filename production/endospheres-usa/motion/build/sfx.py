import numpy as np, json, wave
SR=44100;D=147.2;n=int(SR*D);out=np.zeros(n)
def add(t,sig,g=1.0):
    i=int(t*SR);j=min(n,i+len(sig))
    if i<n: out[i:j]+=sig[:j-i]*g
def tone(f,d,dec=8,wave_='sin'):
    t=np.arange(int(d*SR))/SR;s=np.sin(2*np.pi*f*t)
    if wave_=='tri': s=2/np.pi*np.arcsin(s)
    return s*np.exp(-dec*t)
def click(f=1800,d=.05): return tone(f,d,70)
def whoosh(d=.5,f0=300,f1=3000):
    t=np.arange(int(d*SR))/SR;nz=np.random.RandomState(1).randn(len(t))
    k=np.sin(np.pi*t/d)**2;f=np.linspace(f0,f1,len(t))
    ph=np.cumsum(f)/SR;return (nz*0.5+np.sin(2*np.pi*ph)*.5)*k*.5
def boom(d=.8): t=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*(55-25*t)*t)*np.exp(-5*t)


import json
cuts=json.load(open('cuts.json'))
add(0.0,boom(),.9)
for i in range(3): add(.4+i*.7,click(1200,.05),.15)
for c in cuts[1:]: add(c-.1,whoosh(.4,300,3200),.5);add(c,boom(.5),.4)
for tt in [5.0,6.2,7.5]: add(tt,tone(220,.5,6,'tri'),.2)
add(7.3,whoosh(.5,400,3000),.5)
# уведомления/подсветки: дин в ключевых местах
for tt in json.load(open('dings.json')): add(tt,tone(1568,.4,7)*.7+tone(2093,.4,7)*.4,.18)
# подложка 96 bpm
bpm=96;beat=60/bpm;roots=[110,87.31,98,82.41];t=0;bar=0
while t<D:
    r=roots[bar%4]
    add(t,tone(r,beat*4,.8,'tri'),.22*(0.5 if (t<3.2 or t>141) else 1))
    for b4 in range(4):
        if t>=3.2: add(t+b4*beat,tone(r*2,beat,5),.06)
    if t>=3.2:
        for q in range(8): add(t+q*beat/2,click(6000,.015),.02)
    t+=beat*4;bar+=1
fade=np.minimum(1,np.minimum(np.arange(n)/SR/.05,(D-np.arange(n)/SR)/1.2));out*=fade
out=out/max(1e-9,np.abs(out).max())*.85
w=wave.open('sfx4.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((out*32767).astype(np.int16).tobytes());w.close()
print('ok')
