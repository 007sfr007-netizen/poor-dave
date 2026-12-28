import numpy as np, soundfile as sf
from pd import D,LEAD,AU,MID,du
SR=44100; T=sum(D); N=int(T*SR); st=np.cumsum([0]+D); V,M,X=(np.zeros(N+SR*4) for _ in range(3)); rg=np.random.default_rng(2)
def put(b,t,y): i=int(t*SR); b[i:i+len(y)]+=y
for i,a in enumerate(AU):
    t=st[i]+LEAD
    for k in a: y,sr=sf.read(f'd{k}.wav'); y=y/np.sqrt((y[abs(y)>.01]**2).mean())*.12; put(V,t,np.interp(np.arange(int(len(y)*SR/sr))*sr/SR,np.arange(len(y)),y)); t+=du[k]+MID
hz=lambda m:440*2**((m-69)/12)
def pl(t,m,v,d=.5,k=9): x=np.arange(int(d*SR))/SR; put(M,t,v*(np.sin(2*np.pi*hz(m)*x)+.4*np.sin(4*np.pi*hz(m)*x)+.18*np.sin(6*np.pi*hz(m)*x))*np.exp(-x*k)*np.minimum(1,x/.004))
def kick(t,v=.5): x=np.arange(int(.18*SR))/SR; put(M,t,v*np.sin(2*np.pi*(50*x+6*(1-np.exp(-x*40))))*np.exp(-x*18))
def hat(t,v=.06): n=int(.05*SR); put(M,t,v*np.diff(rg.normal(size=n+1))*np.exp(-np.arange(n)/SR*70))
# lullaby
crash=st[3]+1.29; stop=st[1]+1.77
t=0;k=0
while t<st[1]+1: pl(t,[72,76,79,76][k%4],.16,1.2,4); t+=.42; k+=1
t=st[2]; k=0; b=60/112/2; C=[(45,60,64,69),(41,60,65,69),(48,60,64,67),(43,59,62,67)]
while t<st[3]-.1:
    c=C[(k//8)%4]; (pl(t,c[0],.28) if k%4==0 else pl(t,c[1+k%3],.09)); t+=b;k+=1
t=crash;k=0;b=60/152/2
while t<st[9]-.05:
    c=C[(k//8)%4]
    if k%2==0: pl(t,c[0],.26); 
    else: [pl(t,q,.09) for q in c[1:]]; hat(t)
    if k%4==0: kick(t)
    if (k//8)%2: pl(t,c[1+(k*2)%3]+12,.07)
    t+=b;k+=1
t=st[9];k=0;b=60/100/2
while t<T-1:
    c=[(48,64,67,71),(41,65,69,72)][(k//8)%2]
    if k%4==0: pl(t,c[0],.26,.8,5)
    if k%4 in(2,3): [pl(t,q,.08) for q in c[1:]]
    t+=b;k+=1
def noise(t,d,v,w,env): n=int(d*SR); y=np.convolve(rg.normal(size=n),np.ones(w)/w,'same')*w**.5; put(X,t,v*y*env(np.linspace(0,1,n)))
def thud(t,v=1): x=np.arange(int(.8*SR))/SR; put(X,t,v*(np.sin(2*np.pi*(48*x+14*(1-np.exp(-x*18))))*np.exp(-x*6)+.3*rg.normal(size=len(x))*np.exp(-x*20)))
def pop(t,f=500): x=np.arange(int(.1*SR))/SR; put(X,t,.3*np.sin(2*np.pi*(f*x+2200*x*x))*np.exp(-x*40))
for q in range(3): x=np.arange(int(.12*SR))/SR; put(X,st[1]+.05+q*.24,.13*np.sign(np.sin(2*np.pi*1050*x))*np.minimum(1,(.12-x)/.02))
x=np.arange(int(.55*SR))/SR; f=1500-900*x/.55+40*np.sin(2*np.pi*60*x); put(X,stop-.12,.16*np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*x/.55)); thud(stop+.4,.5)
thud(st[3],.6); thud(crash,1); noise(crash,.5,.25,3,lambda u:np.exp(-u*8))
noise(crash,st[8]-crash,.07,40,lambda u:np.minimum(1,u*20)*(.75+.25*np.sin(u*70))); noise(st[6],D[6],.12,60,lambda u:np.sin(np.pi*u)**.5); noise(st[7]+.3,2.3,.16,18,lambda u:np.sin(np.pi*u)); noise(st[8],D[8],.05,40,lambda u:np.minimum(1,(1-u)*6)); noise(st[5]+.2,2.2,.12,25,lambda u:np.sin(np.pi*u)**2)
for a,b_ in((2,1.9),(2,4.35),(2,5.5),(9,2.1),(11,.9)): pop(st[a]+b_)
thud(st[11]+.05,.5)
V/=abs(V).max(); e=np.repeat(np.convolve(abs(V[::100]),np.ones(130)/130,'same'),100)[:len(V)]; dk=1-.55*np.minimum(1,e/.05)
o=(V*.95+M*dk*.38+X*(1-.35*np.minimum(1,e/.05))*.42)[:N]; o*=np.minimum(1,(T-np.arange(N)/SR)/.7); sf.write('pmix.wav',np.tanh(o*1.1)*.85,SR)
