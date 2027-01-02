import json,subprocess,numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
SR=48000;d=json.load(open('lines.json'));D=d['D'];N=int(D*SR);T={l['k']:l['s'] for l in d['L']};E={l['k']:l['s']+l['end'] for l in d['L']}
rng=np.random.default_rng(5);t=np.arange(N)/SR;fx=np.zeros(N);vo=np.zeros(N)
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
for l in d['L']:
    _,w=wavfile.read('L'+l['k']+'.wav');w=w/32768;w=bp(w,70,13000);w=w/np.sqrt((w[np.abs(w)>.01]**2).mean())*.125;s=int(l['s']*SR);w=w[:N-s]
    if False:
        e=np.pad(w,(0,int(.5*SR)))
        for dl,aa in((.11,.18),(.2,.12),(.33,.07)): n=int(dl*SR);e[n:n+len(w)]+=w*aa
        w=e[:N-s]
    vo[s:s+len(w)]+=w
def add(s,x):
    s=int(s*SR);e=min(N,s+len(x));fx[s:e]+=x[:e-s]
def thud(a,f=85,dec=16):
    q=np.arange(int(.5*SR))/SR;return a*(np.sin(2*np.pi*(f*q+f*.05*(1-np.exp(-q*30))))*np.exp(-q*dec)+.5*bp(rng.normal(size=len(q)),200,1800)*np.exp(-q*45))
def noise(dur,a,lo,hi,p=1.5):
    q=np.arange(int(dur*SR))/SR;return a*bp(rng.normal(size=len(q)),lo,hi)*np.clip(np.sin(np.pi*q/dur),0,1)**p
LN={l['k']:l for l in d['L']};W=lambda k,w,n=0:T[k]+[x for x in LN[k]['w'] if x[2].lower().startswith(w)][n][0]
def bell(a,fs,dec=2.2,dur=2.4):
    q=np.arange(int(dur*SR))/SR;return a*sum(np.sin(2*np.pi*f*q)*np.exp(-q*dec*(1+i*.3)) for i,f in enumerate(fs))*np.minimum(1,q/.01)
def seg(x,a,b,v,f=.3):
    i=slice(int(max(0,a)*SR),int(min(D,b)*SR));m=i.stop-i.start;fx[i]+=x[i]*v*np.minimum(1,np.minimum(np.arange(m),m-np.arange(m))/(f*SR))
low=bp(rng.normal(size=N),60,300);mid=bp(rng.normal(size=N),250,1600);hi=bp(rng.normal(size=N),1500,7000)
def crowd(a,b,v,rate=18):
    x=np.zeros(N)
    for k in range(int((b-a)*rate)):
        q=np.arange(int(rng.uniform(.12,.3)*SR))/SR;f=rng.uniform(110,260);s=sum(np.sin(2*np.pi*f*h*q+rng.uniform(0,6))*np.exp(-((f*h-rng.choice([500,700,1000]))/420)**2) for h in range(1,9))
        s=s*np.clip(np.sin(np.pi*q/q[-1]),0,1)**1.2;p=int(rng.uniform(a,b)*SR);e=min(N,p+len(s));x[p:e]+=s[:e-p]*rng.uniform(.3,1)
    seg(x,a,b+.3,v,.25)
q=np.arange(int(3.4*SR))/SR;pad=lambda x,fs,v:add(x,v*sum(np.sin(2*np.pi*f*q) for f in fs)*np.sin(np.pi*q/3.4)**2)
def damla(x,a=.05):
    z=np.arange(int(.12*SR))/SR;s=np.sin(2*np.pi*(900*z+5200*z*z))*np.exp(-z*45)
    for k in range(5): add(x+k*.17,a*s*.45**k)

seg(low,0,D,.03,.6);seg(mid,0,D,.005,.6)
def cuf(a,b,dt,v):
    x=a
    while x<b: add(x,noise(.2,v,250,2600,1.1));add(x,thud(v*1.1,58,18));x+=dt
def duduk(x,v=.03,dur=.9):
    z=np.arange(int(dur*SR))/SR;e=np.minimum(1,z/.06)*np.minimum(1,(dur-z)/.15);add(x,v*e*(sum(np.sin(2*np.pi*f*z+.6*np.sin(2*np.pi*6*z)) for f in(523,659,784))+.8*bp(rng.normal(size=len(z)),1500,5000)))
def cam(x,v=.05):
    for k in range(14): add(x+rng.uniform(0,.35)*(k>2),bell(v*rng.uniform(.3,1),(rng.uniform(2500,6500),rng.uniform(4000,9000)),16,.3))
    add(x,noise(.12,v*2.4,2500,9000,.6))
cuf(0,T['b']-.3,.42,.05)
for k,w in(('b','kırmızı'),('b','yeşil'),('b','beyaz')): add(W(k,w)-.05,thud(.16,120,20));add(W(k,w)-.05,bell(.02,(880,1320),5,.7))
cam(W('c','kırılınca')-.05)
duduk(T['d']-.35);cuf(T['d'],T['f']-.3,.3,.055)
add(W('d','devam')-.1,thud(.28,60,9))
cuf(W('f','amerika')-.2,T['g']-.1,.24,.06);duduk(T['g']-.15,.022,.7)
q=np.arange(int(1.6*SR))/SR;add(T['h']-.05,.012*np.sin(2*np.pi*(2300*q-180*q*q)+2*np.sin(2*np.pi*31*q))*np.minimum(1,q/.1)*np.minimum(1,(1.6-q)/.3));add(T['h'],noise(1.6,.03,1800,7000,.8))
K=W('h','kaza')-.1;add(K,thud(.5,42,6));add(K,noise(1.3,.08,80,1200,.5));add(K+.5,noise(1.8,.03,1500,7000,1))
for k,w in(('i','vazgeçti'),('i','yeşile'),('i','sarı')): add(W(k,w)-.05,thud(.16,120,20));add(W(k,w)-.05,bell(.02,(880,1320,1760),5,.8))
seg(mid,T['j']-.2,D,.016);pad(W('j','trenlerden')-.3,(196,294,392,494),.016);pad(T['k'],(196,294,392,587),.02)
add(W('k','geç')-.05,bell(.025,(1046,1568),4,1));pad(T['l']+1.6,(196,294,392,494),.02);cuf(W('l','bir')-.1,D-.4,.45,.03)
env=np.convolve(np.abs(vo),np.ones(4800)/4800,'same')[:N];duck=1-.45*np.clip(env/.05,0,1);duck=np.convolve(duck,np.ones(9600)/9600,'same')[:N];fx*=duck*.5
print('oran',[(k,round(float(np.sqrt((vo[int(T[k]*SR):int(E[k]*SR)]**2).mean())/np.sqrt((fx[int(T[k]*SR):int(E[k]*SR)]**2).mean())),1)) for k in T])
v=np.stack([vo+fx]*2,1)*np.clip((D-t)/.3,0,1)[:,None]
wavfile.write('x.wav',SR,(np.clip(v*.8,-1,1)*32767).astype(np.int16))
subprocess.run(['ffmpeg','-v','error','-y','-i','x.wav','-af','loudnorm=I=-14:TP=-1.2:LRA=11','-ar','48000','mix.wav'],check=True);print(D,int(D*30))
