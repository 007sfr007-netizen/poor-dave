"""Adds the "subscribe / follow" ending (about 2.5-3 s) to a finished video. Wanted by the owner, 1 Jan 2027, in every new video of both channels.
    python3 kit/abone.py <in.mp4> <out.mp4> tr|en [voice.wav]
tr without a voice file uses kit/ses/abone_tr.wav (Arda, Inworld); en uses the narrator of Poor Dave. Run it BEFORE kit/kucult.sh."""
import sys,os,subprocess,tempfile,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from stil2 import *
import soundfile as sf,cv2
K=os.path.dirname(os.path.abspath(__file__))
def el(p,x,y,s):
    """pointing hand, finger tip at x,y"""
    with at(p,x,y,s,-.35):
        shape(p,[(-20,8),(0,-10),(20,8),(22,96),(64,92),(104,112),(112,190),(84,262),(-34,262),(-88,172),(-62,138),(-24,164)],(1,1,1),10,.18); [p.seg((a,112),(a+2,150),6) for a in(26,64)]
def zil(p,x,y,s,r):
    with at(p,x,y,s,r): ell(p,0,62,17,17,(1,.80,.25),8); shape(p,[(0,-70),(42,-44),(50,16),(72,52),(-72,52),(-50,16),(-42,-44)],(1,.80,.25),9,.25)
def dugme(p,y,w_,h,txt,size,col,z):
    c=p.c
    with at(p,540,y,z):
        for k,cl in((14,INK),(0,col)):
            c.new_path(); r=h/2+k; c.arc(-w_/2+h/2,0,r,pi/2,3*pi/2); c.arc(w_/2-h/2,0,r,-pi/2,pi/2); c.close_path(); c.set_source_rgb(*cl); c.fill()
        font(c,size); tw=c.text_extents(txt)[4]; c.move_to(-tw/2,size*.35); c.set_source_rgb(1,1,1); c.show_text(txt)
def kare(bg_,t,D,l,dk,A=.55,B=1.25):
    im=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); c=cairo.Context(im); p=Pen(c,int(t*30)//4); c.set_source_surface(bg_); c.paint(); c.set_source_rgba(.07,.03,.09,.72*min(1,t/.2) if not dk else lerp(1,.72,min(1,t/.3))); c.paint()
    X=('ABONE OL','TAKİP ET') if l=='tr' else ('SUBSCRIBE','FOLLOW'); on=(t>A,t>B); q=lambda s:1-.10*max(0,1-abs(t-s)/.09)
    dugme(p,860,760,190,X[0],112,(.35,.62,.38) if on[0] else (.90,.14,.16),back((t-.02)/.2)*q(A))
    dugme(p,1120,760,190,X[1],112,(.35,.62,.38) if on[1] else (.16,.45,.90),back((t-.12)/.2)*q(B))
    zil(p,540,650,1.25*back((t-.1)/.25),.30*sin(t*22)*max(0,1-abs(t-A-.35)*1.6) if on[0] else 0)
    u=ss(.15,A,t); v=ss(A+.15,B,t); el(p,lerp(1000,760,u)-20*v,lerp(1600,900,u)+lerp(0,260,v),.95*q(A)*q(B)); return im
def main():
    a,o,l=sys.argv[1:4]; T=tempfile.mkdtemp(); S='/'.join
    if len(sys.argv)>4: v=sys.argv[4]
    elif l=='tr': v=f'{K}/ses/abone_tr.wav'
    else: v=f'{T}/v.wav'; y,sr=davekit.speak('N',"Subscribe. Dave needs all the help he can get.",'en'); sf.write(v,y,sr)
    dv=sf.info(v).duration; D=round((dv+.55)*30)/30
    pr=lambda s,e:subprocess.check_output(['ffprobe','-v','error','-select_streams',s,'-show_entries',e,'-of','csv=p=0',a]).decode().strip().split(',')
    n=int(subprocess.check_output(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',a]).decode().strip().strip(',')); L_=n/30
    for k in(1,30,60,90):      # the last picture; a video that fades to black gives an earlier one
        subprocess.check_call(['ffmpeg','-v','error','-y','-i',a,'-vf',f"select='eq(n,{n-k})'",'-frames:v','1',f'{T}/s.png'])
        if cv2.imread(f'{T}/s.png').mean()>30: break
    bg_=cairo.ImageSurface.create_from_png(f'{T}/s.png'); dk=k>1
    subprocess.check_call(['ffmpeg','-v','error','-y','-i',a,'-vn','-ac','1','-ar','44100',f'{T}/b.wav'])
    def lev(f_): y,sr=sf.read(f_); y=y if y.ndim==1 else y.mean(1); m=sr//20; q=np.sqrt((y[:len(y)//m*m].reshape(-1,m)**2).mean(1)); return np.percentile(q,90)
    gain=min(4,lev(f'{T}/b.wav')/lev(v))      # as loud as the voice in the video
    e=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt bgr0 -s {W}x{H} -r 30 -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -crf 17 -preset fast {T}/e.mp4'.split(),stdin=subprocess.PIPE)
    for i in range(round(D*30)): e.stdin.write(bytes(kare(bg_,i/30,D,l,dk).get_data()))
    e.stdin.close(); assert e.wait()==0
    SR=44100; x=np.zeros(int(D*SR)); ax=np.arange(int(.1*SR))/SR
    for s in(.55,1.25): i=int(s*SR); x[i:i+len(ax)]+=.12*np.sin(2*pi*(500*ax+2200*ax*ax))*np.exp(-ax*40)
    sf.write(f'{T}/p.wav',x,SR)
    subprocess.check_call(['ffmpeg','-v','error','-y','-i',a,'-i',f'{T}/e.mp4','-i',v,'-i',f'{T}/p.wav','-filter_complex',
     f"[0:v]fps=30,setsar=1,format=yuv420p[v0];[1:v]setsar=1,format=yuv420p[v1];[v0][v1]concat=n=2:v=1[v];"
     f"[0:a]aresample=44100,aformat=channel_layouts=stereo,apad,atrim=0:{L_},asetpts=N/SR/TB[a0];[2:a]aresample=44100,volume={gain:.3f},alimiter=limit=0.85:level=0,aformat=channel_layouts=stereo,adelay=120:all=1[q];[3:a]aformat=channel_layouts=stereo[pp];[q][pp]amix=inputs=2:normalize=0,apad,atrim=0:{D},asetpts=N/SR/TB[a1];[a0][a1]concat=n=2:v=0:a=1[a]",
     '-map','[v]','-map','[a]','-c:v','libx264','-crf','17','-preset','medium','-c:a','aac','-b:a','160k','-movflags','+faststart',o]); print(o,'end card',D,'s, total',round(L_+D,2),'s')
if __name__=='__main__': main()
