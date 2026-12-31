import json,subprocess,numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
SR=48000;d=json.load(open('lines.json'));D=d['D'];N=int(D*SR);T={l['k']:l['s'] for l in d['L']};E={l['k']:l['s']+l['end'] for l in d['L']}
rng=np.random.default_rng(5);t=np.arange(N)/SR;fx=np.zeros(N);vo=np.zeros(N)
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
for l in d['L']:
    _,w=wavfile.read('L'+l['k']+'.wav');w=w/32768;w=bp(w,70,13000);w=w/np.sqrt((w[np.abs(w)>.01]**2).mean())*.125;s=int(l['s']*SR);w=w[:N-s]
    if l['k'] in 'j':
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
seg(low,0,T['b'],.05);add(0,thud(.4,42,6));pad(-.0,(73,110,147),.02)
for x in(.9,2.3): damla(x)
seg(mid,T['c']-.1,T['d']-.2,.02);add(T['c']-.1,thud(.45,48,8));crowd(T['c']+.2,T['d']-.2,.03,26)
add(E['c']-.05,noise(.55,.09,300,2500,.8));add(T['d']-.02,thud(.5,40,6))
seg(low,T['d']-.2,T['e']-.1,.05)
for x in(.5,1.35): damla(T['d']+x,.045)
A=W('d','ama')-.1;pad(A,(196,294,392,494),.022)
for i,f in enumerate((587,784,988)): add(A+.2+i*.25,bell(.018,(f,f*2),1.5,2.4))
seg(mid,T['e']-.1,T['g']-.2,.012)
P=W('e','birkaç')-.15
for i in range(7): add(T['e']+i*.17,noise(.09,.03,400,1800))
for i in range(5): add(P+.5+i*.16,bell(.03,(2350+i*130,3700+i*90,5200),14,.4))
for i in range(12): add(T['f']+i*.33,thud(.05,75,26))
H=W('g','hazreti')-.2;add(H,thud(.45,45,5));pad(H-.2,(147,220,294,370),.026);add(H-.7,noise(.8,.05,1500,7000,2))
crowd(T['h']-.2,T['h']+.3,.012);add(T['h']-.1,thud(.25,50,9));add(T['h']+.3,thud(.25,50,9))
pad(T['i'],(165,247,330),.018);pad(T['j']-.1,(196,294,392,494),.02)
for i,f in enumerate((494,587,784)): add(T['j']+i*.3,bell(.018,(f,f*2),1.4,2.6))
K=W('k','bazen')-.2;add(K,noise(1.7,.05,400,5000,1.5));pad(K+.4,(196,294,392,587),.026)
for i,f in enumerate((587,740,880,1175)): add(K+.6+i*.2,bell(.02,(f,f*2),1.4,2.6))
env=np.convolve(np.abs(vo),np.ones(4800)/4800,'same')[:N];duck=1-.45*np.clip(env/.05,0,1);duck=np.convolve(duck,np.ones(9600)/9600,'same')[:N];fx*=duck
print('oran',[(k,round(float(np.sqrt((vo[int(T[k]*SR):int(E[k]*SR)]**2).mean())/np.sqrt((fx[int(T[k]*SR):int(E[k]*SR)]**2).mean())),1)) for k in T])
v=np.stack([vo+fx]*2,1)*np.clip((D-t)/.6,0,1)[:,None]
wavfile.write('x.wav',SR,(np.clip(v*.8,-1,1)*32767).astype(np.int16))
subprocess.run(['ffmpeg','-v','error','-y','-i','x.wav','-af','loudnorm=I=-14:TP=-1.2:LRA=11','-ar','48000','mix.wav'],check=True);print(D,int(D*30))
