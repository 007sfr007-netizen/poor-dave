import json,subprocess,numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
SR=48000;d=json.load(open('lines.json'));D=d['D'];N=int(D*SR);T={l['k']:l['s'] for l in d['L']};E={l['k']:l['s']+l['end'] for l in d['L']}
rng=np.random.default_rng(8);t=np.arange(N)/SR;fx=np.zeros(N);vo=np.zeros(N)
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
for l in d['L']:
    _,w=wavfile.read('L'+l['k']+'.wav');w=bp(w/32768,70,13000);w=w/np.sqrt((w[np.abs(w)>.01]**2).mean())*.125;s=int(l['s']*SR);w=w[:N-s]
    if l['k']=='g': # a little cave echo on the verse
        e=w.copy()
        for dl,a in((.09,.22),(.17,.14),(.27,.09),(.4,.05)): n=int(dl*SR);e=np.pad(e,(0,max(0,len(w)+n-len(e))));e[n:n+len(w)]+=w*a
        w=e[:N-s]
    vo[s:s+len(w)]+=w
def add(s,x):
    s=int(max(0,s)*SR);e=min(N,s+len(x));fx[s:e]+=x[:e-s]
def step(a):
    q=np.arange(int(.16*SR))/SR;return a*(bp(rng.normal(size=len(q)),250,2600)*np.exp(-q*30)+.7*np.sin(2*np.pi*70*q)*np.exp(-q*40))
wind=bp(rng.normal(size=N),140,800)*(.55+.45*np.sin(2*np.pi*t*.1+1));fx+=wind*np.interp(t,[0,.4,T['f'],T['g'],T['h']-.3,T['h'],T['k']-.4,T['k'],D],[.02,.035,.03,.012,.012,.03,.03,.015,.015])
def torch(a,b,v):
    i=slice(int(a*SR),int(b*SR));n=i.stop-i.start;x=bp(rng.normal(size=n),300,3000)*.25;c=np.zeros(n);k=rng.integers(0,n,int((b-a)*14));c[k]=rng.uniform(.4,1,len(k));x+=np.convolve(c,np.exp(-np.arange(400)/60)*rng.normal(size=400),'same');w=np.minimum(1,np.minimum(np.arange(n),n-np.arange(n))/(.3*SR));fx[i]+=v*x*w
torch(.1,T['b']-.2,.05);torch(T['b']+3.3,T['c']-.2,.06);torch(T['e'],T['f'],.05);torch(T['h']-.2,E['i'],.07)
for a,b,g,v in((T['b']+3.3,T['c']-.2,.285,.12),(T['e']-.2,T['e']+1.5,.33,.13),(T['e']+3.5,T['f']-.2,.62,.16),(T['j']-.2,T['k']-.3,.34,.1)):
    q=a;k=0
    while q<b: add(q,step(v*(1-.7*(q-a)/(b-a) if v==.1 else 1)));add(q+.09,step(v*.6));q+=g
for i in range(26): # tiny silk plucks
    q=np.arange(int(.35*SR))/SR;f=[880,988,1175,1319,1568][i%5];add(T['d']+.1+i*.2,.012*np.sin(2*np.pi*f*q)*np.exp(-q*11))
q=np.arange(int(2.6*SR))/SR;add(T['g']-.3,.03*sum(np.sin(2*np.pi*f*q) for f in(220,330,440))*np.sin(np.pi*q/2.6)**2)
v=np.stack([vo+fx]*2,1)*np.clip((D-t)/.6,0,1)[:,None];wavfile.write('x.wav',SR,(np.clip(v*.8,-1,1)*32767).astype(np.int16))
subprocess.run(['ffmpeg','-v','error','-y','-i','x.wav','-af','loudnorm=I=-14:TP=-1.2:LRA=11','-ar','48000','mix.wav'],check=True);print(int(D*30))
