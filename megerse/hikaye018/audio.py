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

seg(low,0,D,.018,.6);seg(mid,0,D,.004,.6)
def zing(x,v=.022,fs=(1046,1568)): add(x,bell(v,fs,5,.7));add(x,thud(.14,120,20))
def zil(x,dur=.9,v=.03):
    z=np.arange(int(dur*SR))/SR;add(x,v*(np.sin(2*np.pi*1180*z)+.8*np.sin(2*np.pi*1490*z)+.3*np.sin(2*np.pi*3100*z))*(.55+.45*np.sign(np.sin(2*np.pi*21*z)))*np.minimum(1,z/.01)*np.minimum(1,(dur-z)/.25))
zil(0,.5,.02)
for k in range(3): add(W('a','alo')-.05+k*.13,thud(.18,170+30*k,24))
pad(T['a']+2.3,(262,330,392,523),.02);pad(T['b'],(262,330,392,523),.018)
for w in('alessandra','lolita','oswaldo'): zing(W('b',w)-.08,.02)
for k in range(3): zing(W('b','baş')-.1+k*.18,.016,(1318,1976))
U=W('c','uydurma')-.06;add(U,thud(.6,65,9));add(U+.1,noise(.5,.06,1500,8000,.6));zing(W('c','bell')-.1,.02,(660,990));zing(W('c','mabel')+.3,.022,(1046,1318,1568))
for x in(W('d','karşıdakine')-.1,W('d','karşıdakine')+.4): add(x,thud(.18,200,22))
add(W('d','kimse')-.1,thud(.3,80,12))
Q=T['f']-.2;seg(mid,Q,T['g']-.05,.05,.2);add(Q,noise(1.7,.035,300,2600,.8))
for k in range(4):
    z=np.arange(int(.16*SR))/SR;add(Q+.1+k*.33,.016*np.sin(2*np.pi*(2100*z-2600*z*z))*np.sin(np.pi*z/.16))
x=T['g']+.2
while x<W('g','hello')-.35: add(x,noise(.1,.035,2500,7500,.7));x+=rng.uniform(.13,.2)
zing(W('g','hello')-.1,.028,(880,1320));zing(T['h']-.05,.02,(988,1480));add(W('h','hello',1),thud(.12,300,30))
for k in range(3): add(T['i']-.1+k*.22,thud(.26,110,16))
K=W('i','kazandı')-.1;zing(K,.032,(784,1175,1568,2093));add(K,noise(.7,.02,2000,7000,1))
for k,w in(('j','fransızcaya'),('j','bize')): add(W(k,w)-.45,noise(.5,.045,500,4000,1))
zing(T['j']-.05,.02);zing(W('j','allo')-.15,.02,(880,1320));seg(mid,W('j','bize')-.2,T['k']-.2,.03)
z=np.arange(int(1.1*SR))/SR;add(W('j','alo')+.2,.03*(np.sin(2*np.pi*196*z)+.6*np.sin(2*np.pi*247*z))*np.sin(np.pi*z/1.1)**.5)
add(W('k','değil')-.1,thud(.4,75,10));R=W('k','rakibinden')-.15;zing(R,.035,(784,1175,1568,2093));pad(R,(262,330,392,523),.022)
zing(W('l','kazansaydı')-.1,.025,(880,1320));zil(W('l','bugün')-.1,.8,.028);zil(W('l','böyle')-.05,.75,.028)
add(T['m']-.06,thud(.2,160,22));add(W('m','anneanne')+.2,thud(.22,240,20))
env=np.convolve(np.abs(vo),np.ones(4800)/4800,'same')[:N];duck=1-.45*np.clip(env/.05,0,1);duck=np.convolve(duck,np.ones(9600)/9600,'same')[:N];fx*=duck*.5
print('oran',[(k,round(float(np.sqrt((vo[int(T[k]*SR):int(E[k]*SR)]**2).mean())/np.sqrt((fx[int(T[k]*SR):int(E[k]*SR)]**2).mean())),1)) for k in T])
v=np.stack([vo+fx]*2,1)*np.clip((D-t)/.3,0,1)[:,None]
wavfile.write('x.wav',SR,(np.clip(v*.8,-1,1)*32767).astype(np.int16))
subprocess.run(['ffmpeg','-v','error','-y','-i','x.wav','-af','loudnorm=I=-14:TP=-1.2:LRA=11','-ar','48000','mix.wav'],check=True);print(D,int(D*30))
