import json,subprocess,numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
SR=48000;d=json.load(open('lines.json'));D=d['D'];N=int(D*SR);T={l['k']:l['s'] for l in d['L']};E={l['k']:l['s']+l['end'] for l in d['L']}
rng=np.random.default_rng(5);t=np.arange(N)/SR;fx=np.zeros(N);vo=np.zeros(N)
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
for l in d['L']:
    _,w=wavfile.read('L'+l['k']+'.wav');w=w/32768;w=bp(w,70,13000);w=w/np.sqrt((w[np.abs(w)>.01]**2).mean())*.125;s=int(l['s']*SR);w=w[:N-s];vo[s:s+len(w)]+=w
def add(s,x):
    s=int(s*SR);e=min(N,s+len(x));fx[s:e]+=x[:e-s]
def thud(a,f=85,dec=16):
    q=np.arange(int(.5*SR))/SR;return a*(np.sin(2*np.pi*(f*q+f*.05*(1-np.exp(-q*30))))*np.exp(-q*dec)+.5*bp(rng.normal(size=len(q)),200,1800)*np.exp(-q*45))
def noise(dur,a,lo,hi,p=1.5):
    q=np.arange(int(dur*SR))/SR;return a*bp(rng.normal(size=len(q)),lo,hi)*np.sin(np.pi*q/dur)**p
LN={l['k']:l for l in d['L']};W=lambda k,w,n=0:T[k]+[x for x in LN[k]['w'] if x[2].lower().startswith(w)][n][0]
def bell(a,fs,dec=2.2,dur=2.4):
    q=np.arange(int(dur*SR))/SR;return a*sum(np.sin(2*np.pi*f*q)*np.exp(-q*dec*(1+i*.3)) for i,f in enumerate(fs))*np.minimum(1,q/.01)
night=np.interp(t,[0,T['k']-.4,T['k']-.1,D],[1,1,0,0])
fx+=bp(rng.normal(size=N),120,700)*(.6+.4*np.sin(2*np.pi*t*.13))*(.012*night+.004)
# crickets
for f,p,ph,a in((4300,.62,0,.007),(3800,.83,.3,.005)):
    q=(t+ph)%p;fx+=a*night*np.sin(2*np.pi*f*t)*(q<.28)*np.sin(np.pi*np.clip(q/.28,0,1))*np.abs(np.sin(2*np.pi*17*t))
off=W('a','söndü')+.1;of2=W('e','söndü')+.05
def buzz(a,b,v):
    i=slice(int(a*SR),int(b*SR));u=t[i];m=len(u);e=np.minimum(1,np.minimum(np.arange(m),m-np.arange(m))/(.2*SR));fx[i]+=v*e*np.sin(2*np.pi*150*u+2*np.sin(2*np.pi*5*u))*(.6+.4*np.sin(2*np.pi*46*u))
buzz(0,off,.012);buzz(T['b']-.2,T['c1'],.012);buzz(T['d'],T['e']+.8,.011)
def fade_out(x): 
    q=np.arange(int(.9*SR))/SR;f=520*np.exp(-q*1.6);add(x,.07*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-q*4));add(x,noise(.4,.05,2500,8000))
fade_out(off);fade_out(of2)
add(W('a','herkes'),thud(.22,55,11));add(T['c1']-.1,noise(.25,.05,600,3000));add(T['c2']-.1,noise(.25,.05,600,3000))
for i in range(6): add(W('e','titredi')+i*.23,noise(.1,.03,3000,9000))
for i in range(9): add(T['g']+i*.42,thud(.05*(1-i/11),75,26))
for i in range(4): add(T['g']+.3+i*.55,noise(.3,.03,200,1200))
a=W('h','toprak')-.2;b=W('h','yaşlı')-.1
add(a,noise(b-a+.3,.06,50,300,.7))
for i in range(9): add(a+i*(b-a)/9,thud(.07,65+rng.integers(0,30),18))
add(b-.05,thud(.4,60,10));add(b,noise(.7,.1,300,2500,.5))
for i,f in enumerate((523,659,784,1047)): add(E['j']-.5+i*.16,bell(.028,(f,f*2)))
for i in range(4):
    x=T['k']+.1+i*.62;add(x,bell(.03,(1175,1760),9,.5))
    q=np.arange(int(.3*SR))/SR;add(x+.08,.05*np.sin(2*np.pi*165*q)*np.minimum(1,np.minimum(q,.3-q)/.02))
i=slice(int((T['l']-.2)*SR),int((W('l','söndüğü')-.2)*SR));m=i.stop-i.start;fx[i]+=bp(rng.normal(size=m),250,1400)*(.03*(.6+.4*np.sin(t[i]*9)))*np.minimum(1,np.minimum(np.arange(m),m-np.arange(m))/(.25*SR))
c=W('l','söndüğü')-.2;add(c,thud(.35,60,10));o=W('l','kim')-.15
q=np.arange(int(.8*SR))/SR;add(o,.02*np.sign(np.sin(2*np.pi*(90+60*q)*q))*bp(rng.normal(size=len(q)),300,2500)*3*np.sin(np.pi*q/.8))
for i,f in enumerate((392,523,659,784)): add(o+.5+i*.2,bell(.026,(f,f*2),1.6,2.6))
print('oran',[(k,round(float(np.sqrt((vo[int(T[k]*SR):int(E[k]*SR)]**2).mean())/np.sqrt((fx[int(T[k]*SR):int(E[k]*SR)]**2).mean())),1)) for k in T])
v=np.stack([vo+fx]*2,1)*np.clip((D-t)/.6,0,1)[:,None]
wavfile.write('x.wav',SR,(np.clip(v*.8,-1,1)*32767).astype(np.int16))
subprocess.run(['ffmpeg','-v','error','-y','-i','x.wav','-af','loudnorm=I=-14:TP=-1.2:LRA=11','-ar','48000','mix.wav'],check=True);print(D,int(D*30))
