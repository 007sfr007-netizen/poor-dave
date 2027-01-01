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

seg(low,0,D,.03,.6);seg(mid,0,D,.006,.6)
def adim(a,b,dt,v,f=52):
    x=a
    while x<b: add(x,thud(v,f+rng.uniform(-5,5),12));x+=dt*rng.uniform(.9,1.1)
def cekirge(a,b,v):
    x=a
    while x<b:
        q=np.arange(int(.16*SR))/SR;add(x,v*np.sin(2*np.pi*4300*q)*(np.sin(2*np.pi*38*q)>0)*np.sin(np.pi*q/.16));x+=rng.uniform(.3,.55)
adim(T['b']-.1,T['c']-.2,.42,.12);adim(T['e'],T['f']-.2,.5,.16)
adim(T['f']+.4,T['f']+2.6,.13,.13,60);add(T['f']+.4,noise(2.4,.05,200,1800))
Y=W('g','yavrusu')-.2;seg(hi,T['g']-.1,W('g','anne')-.15,.008)
for i in range(4): damla(T['g']+.3+i*.42,.02)
add(Y,thud(.35,44,6));add(T['h']-.15,thud(.3,42,6))
add(T['i']-.1,noise(2.6,.07,200,1600));adim(T['i']+.3,T['j']-.3,.48,.17,46)
add(W('j','beni')+.55,noise(.5,.03,400,2200));pad(W('j','beni')-.1,(196,294,392,494),.016)
add(T['l']-.25,thud(.25,45,6))
M=W('m','düşeni')-.25;N_=W('m','arkada')-.15;cekirge(T['m']-.2,M,.012);seg(hi,M,N_,.03,.15);adim(N_,T['n']-.3,.45,.13);pad(N_,(196,294,392,494),.018)
for i in range(3): add(T['n']+.4+i*.8,bell(.01,(2100+i*160,3400),9,.5))
Z=W('o','arkanda')-.35
for i in range(int((Z-T['o'])/.11)): add(T['o']+i*.11,noise(.02,.014,2500,6500))
add(T['o']+.1,bell(.02,(1900,2850,3800),5,.8));add(T['o']+.32,bell(.02,(1900,2850,3800),5,.8))
adim(Z,D-.3,.5,.11);pad(Z,(196,294,392,587),.022)
env=np.convolve(np.abs(vo),np.ones(4800)/4800,'same')[:N];duck=1-.45*np.clip(env/.05,0,1);duck=np.convolve(duck,np.ones(9600)/9600,'same')[:N];fx*=duck*.5
print('oran',[(k,round(float(np.sqrt((vo[int(T[k]*SR):int(E[k]*SR)]**2).mean())/np.sqrt((fx[int(T[k]*SR):int(E[k]*SR)]**2).mean())),1)) for k in T])
v=np.stack([vo+fx]*2,1)*np.clip((D-t)/.3,0,1)[:,None]
wavfile.write('x.wav',SR,(np.clip(v*.8,-1,1)*32767).astype(np.int16))
subprocess.run(['ffmpeg','-v','error','-y','-i','x.wav','-af','loudnorm=I=-14:TP=-1.2:LRA=11','-ar','48000','mix.wav'],check=True);print(D,int(D*30))
