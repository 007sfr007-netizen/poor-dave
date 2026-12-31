import json,re,subprocess
S='/home/claude/sesler/';L=json.load(open(S+'istek/atesbocegi.json'))['satirlar']
gap=dict(a=.55,b=.3,c1=.12,c2=.3,d=.35,e=.55,f1=.12,f2=.3,g=.55,h=.45,i=.45,j=1.1,k=.45,l=2.2)
t0=.5;out=[]
for l in L:
    k=l['k'];z=json.load(open(f'{S}ses/atesbocegi/{k}.json'))['zaman']
    w=[(a,b,x) for x,a,b in zip(z['words'],z['wordStartTimeSeconds'],z['wordEndTimeSeconds']) if re.search(r'\w',x) and not x.strip().startswith('[')]
    q=l['metin'].split()
    if len(q)!=len(w): print('UYUMSUZ',k,len(q),[x[2] for x in w])
    st=max(0,w[0][0]-.05);en=w[-1][1]+.12
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(st),'-t',str(en-st+.15),'-i',f'{S}ses/atesbocegi/{k}.wav','-af',f'afade=t=in:d=0.02,afade=t=out:st={en-st+.05}:d=0.1','-ar','48000','-ac','1','L'+k+'.wav'],check=True)
    ww=[[round(a-st,3),round(b-a,3),x] for (a,b,_),x in zip(w,q)];e=en-st
    out.append(dict(k=k,t=l['metin'],s=round(t0,3),end=e,w=ww));print(k,l['ses'],round(t0,2),round(e,2));t0+=e+gap[k]
json.dump(dict(L=out,D=t0),open('lines.json','w'),ensure_ascii=False);print('D',t0)
