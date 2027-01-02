import json,re,subprocess,numpy as np
from scipy.io import wavfile
S='/home/claude/sesler/';L=json.load(open(S+'istek/isik.json'))['satirlar']
gap=dict(a=.2,b=.25,c=.22,d=.25,f=.12,g=.1,h=.4,i=.25,j=.3,k=.3,l=.5)
t0=.5;out=[]
for l in L:
    k=l['k']
    if k=='e': continue  # kisaltma: cikarildi
    z=json.load(open(f'{S}ses/isik/{k}.json'))['zaman']
    w=[(a,b,x) for x,a,b in zip(z['words'],z['wordStartTimeSeconds'],z['wordEndTimeSeconds']) if re.search(r'\w',x) and not x.strip().startswith('[')]
    q=l['metin'].split()
    if k=='f': n=q.index('Bin');q=q[n:];w=w[n:];l['metin']=' '.join(q)  # ilk cumle cikarildi
    if len(q)!=len(w): print('UYUMSUZ',k,len(q),[x[2] for x in w])
    R=1.13 if l['ses']=='Arda' else 1.06
    st=max(0,w[0][0]-.05);en=w[-1][1]+.12
    sr,x=wavfile.read(f'{S}ses/isik/{k}.wav');x=x.astype(float);x=x.mean(1) if x.ndim>1 else x
    # cumle icindeki uzun susmalari .26 sn'ye indir (bosluk ortasindan, 8 ms gecisle)
    for i in range(len(w)-1,0,-1):
        g=w[i][0]-w[i-1][1]
        if g>.34:
            c=g-.26;p=int((w[i-1][1]+.13)*sr);n=int(c*sr);f=int(.008*sr);r=np.linspace(0,1,f)
            x=np.concatenate([x[:p],x[p:p+f]*(1-r)+x[p+n:p+n+f]*r,x[p+n+f:]]);w=w[:i]+[(a-c,b-c,y) for a,b,y in w[i:]]
    st=max(0,w[0][0]-.05);en=w[-1][1]+.12;wavfile.write('tmp.wav',sr,np.clip(x,-32768,32767).astype(np.int16))
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(st),'-t',str(en-st+.15),'-i','tmp.wav','-af',f'afade=t=in:d=0.02,afade=t=out:st={en-st+.05}:d=0.1,atempo={R}','-ar','48000','-ac','1','L'+k+'.wav'],check=True)
    ww=[[round((a-st)/R,3),round((b-a)/R,3),x] for (a,b,_),x in zip(w,q)];e=(en-st)/R
    out.append(dict(k=k,t=l['metin'],s=round(t0,3),end=e,w=ww));print(k,l['ses'],round(t0,2),round(e,2));t0+=e+gap[k]
json.dump(dict(L=out,D=t0),open('lines.json','w'),ensure_ascii=False);print('D',t0)
