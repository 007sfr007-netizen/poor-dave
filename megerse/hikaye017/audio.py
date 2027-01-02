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

seg(low,0,D,.02,.6);seg(mid,0,D,.004,.6)
def zing(x,v=.022,fs=(1046,1568)): add(x,bell(v,fs,5,.7));add(x,thud(.14,120,20))
def teker(a,b,v=.03):
    seg(mid,a,b,v*.7,.15);x=a
    while x<b: add(x,bell(v*.16*rng.uniform(.4,1),(rng.uniform(2200,3800),rng.uniform(3900,5200)),26,.16));x+=rng.uniform(.07,.16)
def adim(a,b,dt=.45,v=.1):
    x=a
    while x<b: add(x,thud(v,110,30));x+=dt
crowd(0,T['c']-.2,.012);B=W('a','biterdi')-.05
for k in range(5): add(.7+k*.55,thud(.16,150,26))
add(B+.22,thud(.5,70,10));add(B+.25,noise(.4,.05,500,4000,.6))
for k in range(5): add(B+.9+k*.08,thud(.15,190,30))
zing(W('b','bin')+.1);zing(W('c','baktı')-.1,.03,(784,1175,1568));zing(W('c','altına')-.05,.02,(660,990));zing(W('c','üstüne')-.1,.02,(880,1320));cam=None
add(W('c','taktırdı'),noise(.3,.04,2000,7000,.7))
crowd(T['d'],T['g']-.3,.011)
for k in range(4): add(T['d']+k*.25,thud(.16,130,22));add(T['d']+k*.25,bell(.01,(2400,3300),14,.3))
zing(T['d']+.35);adim(W('d','ama')-.1,T['e']-.1)
add(T['e']+.25,noise(.25,.03,300,2000));add(T['f']+.4,thud(.3,70,12))
zing(W('g','vazgeçmedi'),.03,(784,1175,1568));add(W('g','para')-.15,noise(.5,.03,600,3000,1))
for k in range(3): add(W('g','birkaç')-.2+k*.16,thud(.2,140,20))
crowd(T['h'],T['k']-.2,.013);teker(T['h'],T['i']-.1,.035);adim(T['h'],T['i']-.1,.45,.07);teker(T['i'],W('i','ben')-.3,.02);teker(W('i','ben')-.1,T['k']-.3,.04)
zing(W('k','müşteri')-.15);M=W('k','mankenlermiş')-.1;zing(M,.035,(784,1175,1568,2093));pad(M,(262,330,392,523),.022);add(M,noise(.9,.02,1500,6000,1))
teker(T['l'],D-.3,.03);zing(W('l','küçük')-.1,.025,(880,1320));pad(W('l','oyunla')-.3,(262,330,392,523),.02)
env=np.convolve(np.abs(vo),np.ones(4800)/4800,'same')[:N];duck=1-.45*np.clip(env/.05,0,1);duck=np.convolve(duck,np.ones(9600)/9600,'same')[:N];fx*=duck*.5
print('oran',[(k,round(float(np.sqrt((vo[int(T[k]*SR):int(E[k]*SR)]**2).mean())/np.sqrt((fx[int(T[k]*SR):int(E[k]*SR)]**2).mean())),1)) for k in T])
v=np.stack([vo+fx]*2,1)*np.clip((D-t)/.3,0,1)[:,None]
wavfile.write('x.wav',SR,(np.clip(v*.8,-1,1)*32767).astype(np.int16))
subprocess.run(['ffmpeg','-v','error','-y','-i','x.wav','-af','loudnorm=I=-14:TP=-1.2:LRA=11','-ar','48000','mix.wav'],check=True);print(D,int(D*30))
