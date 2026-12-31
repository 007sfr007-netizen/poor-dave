import json,subprocess,numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
SR=48000;d=json.load(open('lines.json'));D=d['D'];N=int(D*SR);T={l['k']:l['s'] for l in d['L']};E={l['k']:l['s']+l['end'] for l in d['L']}
rng=np.random.default_rng(5);t=np.arange(N)/SR;fx=np.zeros(N);vo=np.zeros(N)
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
for l in d['L']:
    _,w=wavfile.read('L'+l['k']+'.wav');w=w/32768;w=bp(w,70,13000);w=w/np.sqrt((w[np.abs(w)>.01]**2).mean())*.125;s=int(l['s']*SR);w=w[:N-s]
    if l['k'] in 'fm':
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
seg(low,0,T['j'],.02)
# opening: stones settle
add(0,thud(.4,48,8));add(.02,noise(1.1,.045,300,3500,.5))
for i in range(12): add(.15+i*.13+rng.uniform(0,.08),thud(.07*(1-i/14),120+rng.integers(0,120),30))
B=W('a','biri')-.12;add(B,thud(.35,42,7));add(B,noise(1.0,.03,60,400,.6))
# crowd: many short vowels
def crowd(a,b,v,rate=18):
    x=np.zeros(N)
    for k in range(int((b-a)*rate)):
        q=np.arange(int(rng.uniform(.12,.3)*SR))/SR;f=rng.uniform(110,260);s=sum(np.sin(2*np.pi*f*h*q+rng.uniform(0,6))*np.exp(-((f*h-rng.choice([500,700,1000]))/420)**2) for h in range(1,9))
        s=s*np.clip(np.sin(np.pi*q/q[-1]),0,1)**1.2;p=int(rng.uniform(a,b)*SR);e=min(N,p+len(s));x[p:e]+=s[:e-p]*rng.uniform(.3,1)
    seg(x,a,b+.3,v,.25)
G=W('b','gözlerine')-.15;crowd(T['b']-.1,G,.022)
for i in range(10): add(T['b']+i*.17,thud(.06,80,28))
crowd(G,T['c']-.1,.035,24);add(T['c']-.05,thud(.4,55,9))
crowd(T['d'],T['e']-.4,.014)
q=np.arange(int(3.4*SR))/SR;pad=lambda x,fs,v:add(x,v*sum(np.sin(2*np.pi*f*q) for f in fs)*np.sin(np.pi*q/3.4)**2)
pad(T['e']-.2,(147,220,294),.022);pad(T['f']+.8,(165,220,330),.016)
fx[int((T['g']-.2)*SR):int((T['g']+2)*SR)]*=.4
crowd(T['h']-.05,T['h']+.5,.012)
for k in range(3): # sparrow
    for m in range(2):
        z=np.arange(int(.08*SR))/SR;add(T['i']+1.0+k*.75+m*.12,.03*np.sin(2*np.pi*(3800*z+9000*z*z*(1 if m else -1)))*np.sin(np.pi*z/.08))
add(T['i'],noise(.5,.04,500,2500))
crowd(W('i','ama')-.1,T['j']-.1,.02);add(T['j']-.1,thud(.6,48,7));crowd(E['j']-.7,T['k']+.6,.06,30);crowd(T['k']+.6,T['l']-.4,.022)
# fire
A=W('k','ateşe')-.1;co=W('m','serin');end=T['o']-.3
env_=np.interp(t,[0,T['j']-.1,T['j'],T['k']-.2,T['k']+1.6,A+.35,A+.5,A+1.6,T['l'],T['m'],co,co+1.2,T['n']-.3,T['n'],W('n','ama')-.2,W('n','ama'),end,end+.4,D],[0,0,.012,.015,.03,.03,.11,.05,.035,.04,.04,.014,.014,.06,.06,.02,.015,0,0])
fx+=(low*1.1+mid*.55)*env_*(.8+.2*np.sin(2*np.pi*t*3.1)*np.sin(2*np.pi*t*1.7))
x=T['j']
while x<end:
    v=np.interp(x,t[::480],env_[::480]);add(x,noise(.03,v*rng.uniform(.5,1.6),1500,9000,.6));x+=rng.uniform(.03,.2)
add(A+.35,noise(1.4,.12,80,900,.6));add(A+.4,thud(.45,40,4))
add(co-.1,noise(1.8,.07,2500,9000,.9));pad(T['l']+.6,(147,220,294,370),.02);pad(T['m']+.4,(175,262,349,440),.02)
for i,f in enumerate((587,740,880,1175)): add(co+i*.22,bell(.02,(f,f*2),1.6,2.6))
crowd(W('n','ama')+.5,T['o']-.4,.028)
seg(low,T['o']-.3,W('o','ateşe'),.02)
for i in range(16): add(T['o']+i*.27,thud(.035,75,28))
for i,f in enumerate((392,494,587,784)): add(W('o','ateşe')+i*.25,bell(.022,(f,f*2),1.4,2.8))
pad(W('o','ateşe')+.2,(196,294,392,494),.022);pad(E['o']-.6,(196,294,392,494),.02)
env=np.convolve(np.abs(vo),np.ones(4800)/4800,'same')[:N];duck=1-.45*np.clip(env/.05,0,1);duck=np.convolve(duck,np.ones(9600)/9600,'same')[:N];fx*=duck
print('oran',[(k,round(float(np.sqrt((vo[int(T[k]*SR):int(E[k]*SR)]**2).mean())/np.sqrt((fx[int(T[k]*SR):int(E[k]*SR)]**2).mean())),1)) for k in T])
v=np.stack([vo+fx]*2,1)*np.clip((D-t)/.6,0,1)[:,None]
wavfile.write('x.wav',SR,(np.clip(v*.8,-1,1)*32767).astype(np.int16))
subprocess.run(['ffmpeg','-v','error','-y','-i','x.wav','-af','loudnorm=I=-14:TP=-1.2:LRA=11','-ar','48000','mix.wav'],check=True);print(D,int(D*30))
