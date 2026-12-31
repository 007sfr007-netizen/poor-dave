import json,subprocess,numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
SR=48000;d=json.load(open('lines.json'));D=d['D'];N=int(D*SR);LN={l['k']:l for l in d['L']};T={k:l['s'] for k,l in LN.items()};E={k:l['s']+l['end'] for k,l in LN.items()}
rng=np.random.default_rng(9);t=np.arange(N)/SR;fx=np.zeros(N);vo=np.zeros(N)
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
W=lambda k,w,n=0:T[k]+[x for x in LN[k]['w'] if x[2].lower().startswith(w)][n][0]
for l in d['L']:
    _,w=wavfile.read('L'+l['k']+'.wav');w=bp(w/32768,70,13000);w=w/np.sqrt((w[np.abs(w)>.01]**2).mean())*.125;s=int(l['s']*SR);w=w[:N-s]
    if l['k'] in 'fl':
        e=np.pad(w,(0,int(.5*SR)))
        for dl,a in((.11,.2),(.2,.13),(.33,.08)): n=int(dl*SR);e[n:n+len(w)]+=w*a
        w=e[:N-s]
    vo[s:s+len(w)]+=w
def add(s,x):
    s=int(max(0,s)*SR);e=min(N,s+len(x));fx[s:e]+=x[:e-s]
hit=W('g','vur')+.1;ar=W('a','arkalar')-.1;fb=W('b','firavun',1)-.1;fi=W('i','firavun')-.1;yo=W('m','yol')-.15;cl=T['j']+.5
sea=bp(rng.normal(size=N),120,1400)*(.55+.45*np.sin(2*np.pi*t*.17)**2);hi=bp(rng.normal(size=N),1500,6000)*(.4+.6*np.sin(2*np.pi*t*.17+.6)**4)
pts=[(0,.05),(ar,.05),(ar+.2,.008),(T['c']-.3,.006),(T['c'],.055),(T['f']-.3,.05),(T['f'],.022),(T['g']-.4,.025),(T['g'],.05),(hit,.07),(hit+.3,.16),(T['h']+2,.13),(T['h']+3.5,.045),(T['i'],.04),(fi+1,.045),(T['j'],.06),(cl+.6,.2),(cl+1.8,.24),(cl+3.2,.1),(T['k'],.07),(T['l']-.4,.06),(T['l']-.1,.012),(T['m']-.4,.012),(T['m'],.028),(yo,.03),(yo+1.2,.07),(yo+3,.035),(D,.02)]
g=np.interp(t,*zip(*pts));fx+=sea*g+hi*g*.45
def hoof(a):
    q=np.arange(int(.12*SR))/SR;return a*(np.sin(2*np.pi*95*q)*np.exp(-q*45)+.5*bp(rng.normal(size=len(q)),400,2500)*np.exp(-q*70))
def horses(a,b,v,n=3):
    for k in range(n):
        q=a+rng.uniform(0,.2)
        while q<b:
            for o in(0,.09,.2): add(q+o,hoof(v*rng.uniform(.6,1)))
            q+=.42+rng.uniform(-.02,.02)
    i=slice(int(a*SR),int(b*SR));m=i.stop-i.start;fx[i]+=bp(rng.normal(size=m),40,160)*v*.35*np.minimum(1,np.minimum(np.arange(m),m-np.arange(m))/(.3*SR))
horses(ar,T['b']-.2,.09,4);horses(fb,T['c']-.2,.12,4);horses(fi,T['j']+.6,.1,3)
def boom(a,f,dec,dur=2.2):
    q=np.arange(int(dur*SR))/SR;return a*(np.sin(2*np.pi*(f*q+f*.12*(1-np.exp(-q*14))))*np.exp(-q*dec)+.35*bp(rng.normal(size=len(q)),80,900)*np.exp(-q*dec*1.2))
add(hit,boom(.8,48,2.6));add(hit+.02,.25*bp(rng.normal(size=int(.5*SR)),800,7000)*np.exp(-np.arange(int(.5*SR))/SR*9))
q=np.arange(int(3*SR))/SR;add(T['h']-.1,.3*bp(rng.normal(size=len(q)),40,220)*np.sin(np.pi*q/3)**1.2)
add(cl+1.0,boom(.7,42,2.0,2.6));add(cl+1.35,boom(.45,55,2.6))
q=np.arange(int(3.2*SR))/SR;add(T['f']-.4,.028*sum(np.sin(2*np.pi*f*q) for f in(196,294,392))*np.sin(np.pi*q/3.2)**2)
q=np.arange(int(4*SR))/SR;add(yo,.03*sum(np.sin(2*np.pi*f*q) for f in(220,330,440,554))*np.sin(np.pi*q/4)**2)
for i in range(16): # bubbles
    q=np.arange(int(.09*SR))/SR;add(T['l']-.2+i*.24+rng.uniform(0,.1),.03*np.sin(2*np.pi*(300+rng.uniform(0,300)+2500*q)*q)*np.exp(-q*35))
env=np.convolve(np.abs(vo),np.ones(4800)/4800,'same')[:N];duck=1-.45*np.clip(env/.05,0,1);duck=np.convolve(duck,np.ones(9600)/9600,'same')[:N]
v=np.stack([vo+fx*duck]*2,1)*np.clip((D-t)/.6,0,1)[:,None];wavfile.write('x.wav',SR,(np.clip(v*.75,-1,1)*32767).astype(np.int16))
subprocess.run(['ffmpeg','-v','error','-y','-i','x.wav','-af','loudnorm=I=-14:TP=-1.2:LRA=11','-ar','48000','mix.wav'],check=True);print(int(D*30))
i=slice(int(T['h']*SR),int(E['h']*SR));import sys;print('ses/efekt',np.sqrt((vo[i]**2).mean()).round(3),np.sqrt(((fx*duck)[i]**2).mean()).round(3),file=sys.stderr)
