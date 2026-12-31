"""python3 kit/ses_al.py <sesler dalindaki ses/<ad> klasoru> <hedef klasor, or. /tmp/megerse/ep105>
Inworld seslerini (sahne_satir.wav) kirpar, tr_sahne_satir.wav ve kelime zamanlari olarak yazar."""
import sys,json,re,glob,os,subprocess
S,D=sys.argv[1:]; os.makedirs(D,exist_ok=True)
for f in sorted(glob.glob(S+'/*.wav')):
    k=os.path.basename(f)[:-4]; z=json.load(open(f[:-4]+'.json'))['zaman']
    w=[(a,b,x) for x,a,b in zip(z['words'],z['wordStartTimeSeconds'],z['wordEndTimeSeconds']) if re.search(r'\w',x) and not x.strip().startswith('[')]
    st=max(0,w[0][0]-.04); en=w[-1][1]+.12; o=f'{D}/tr_{k}.wav'
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(st),'-t',str(en-st),'-i',f,'-af',f'afade=t=in:d=0.02,afade=t=out:st={en-st-.08}:d=0.08','-ar','44100','-ac','1',o],check=True)
    json.dump([round(a-st,3) for a,b,x in w],open(o+'.json','w')); print(k,round(en-st,2),[x for _,_,x in w])
