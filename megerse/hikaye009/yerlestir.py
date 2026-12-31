import json,re,subprocess
S='/home/claude/sesler/';L=json.load(open(S+'istek/deniz.json'))['satirlar']
gap=dict(a=.4,b=.35,c=.15,d=.6,e=.35,f=1.0,g=1.5,h=.9,i=.5,j=1.0,k=.7,l=1.7,m=2.8)
t0=.5;out=[]
for l in L:
    k=l['k'];z=json.load(open(f'{S}ses/deniz/{k}.json'))['zaman']
    w=[(a,b,x) for x,a,b in zip(z['words'],z['wordStartTimeSeconds'],z['wordEndTimeSeconds']) if re.search(r'\w',x) and not x.strip().startswith('[')]
    q=l['metin'].split()
    if len(q)!=len(w): print('UYUMSUZ',k,len(q),[x[2] for x in w])
    st=max(0,w[0][0]-.05);en=w[-1][1]+.12
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(st),'-t',str(en-st+.15),'-i',f'{S}ses/deniz/{k}.wav','-af',f'afade=t=in:d=0.02,afade=t=out:st={en-st+.05}:d=0.1','-ar','48000','-ac','1','L'+k+'.wav'],check=True)
    ww=[[round(a-st,3),round(b-a,3),x] for (a,b,_),x in zip(w,q)];e=en-st
    out.append(dict(k=k,t=l['metin'],s=round(t0,3),end=e,w=ww));print(k,l['ses'],round(t0,2),round(e,2));t0+=e+gap[k]
json.dump(dict(L=out,D=t0),open('lines.json','w'),ensure_ascii=False);print('D',t0)
