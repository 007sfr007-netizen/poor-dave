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
wind=bp(rng.normal(size=N),150,900)*(.55+.45*np.sin(2*np.pi*t*.11+1))*(.5+.5*np.sin(2*np.pi*t*.043))
wg=np.interp(t,[0,.5,E['f'],T['g'],E['g'],T['h'],T['l']-.6,T['l']-.2,D],[.02,.03,.03,.045,.05,.02,.03,.004,.006]);fx+=wind*wg
a=T['c']-.25
for i in range(int((T['d']-.1-a)/.683)): add(a+.2+i*.683,thud(.035,70,28))
for x in[q*(T['e1']-.12-T['d']+.1) for q in(.13,.41,.69)]: add(T['d']-.1+x+.28,thud(.3,95,14))
for i in range(6): add(T['f']-.1+i*.72,thud(.16,52,13));add(T['f']+.09+i*.72,thud(.1,48,15))
add(E['g']+.1,noise(.35,.03,2500,8000))
c=T['h']+.25;add(c+.05,noise(.35,.12,300,1500));add(c+.36,thud(.75,46,6));add(c+.36,noise(1.6,.22,80,700,.6))
for i in range(7): add(c+.55+i*.1+rng.uniform(0,.05),thud(.28,90+rng.integers(0,60),18))
add([l['s']+l['w'][-1][0] for l in d['L'] if l['k']=='l'][0],thud(.35,60,9));add(E['o']-1.2,noise(.8,.05,500,3000))
v=np.stack([vo+fx]*2,1)*np.clip((D-t)/.6,0,1)[:,None]
wavfile.write('x.wav',SR,(np.clip(v*.8,-1,1)*32767).astype(np.int16))
subprocess.run(['ffmpeg','-v','error','-y','-i','x.wav','-af','loudnorm=I=-14:TP=-1.2:LRA=11','-ar','48000','mix.wav'],check=True);print(D,int(D*30))
