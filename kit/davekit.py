"""Poor Dave drawing, voice, caption and sound kit. See GUIDE.md."""
import sys,os,math,random,subprocess,glob,cairocffi as cairo,numpy as np,soundfile as sf
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from base import Pen,ss,font,W,H,FPS,INK,PAPER,RED,bg
sin,cos,pi=math.sin,math.cos,math.pi
SKY=(.78,.89,.94); YEL=(.98,.85,.45,1); PJ=(.55,.70,.90,1); WOOD=(.62,.43,.28,1); GR=(.5,.5,.52); GREEN=(.56,.75,.45,1); SKIN2=(.96,.66,.58,1)
def big(c,s,y,size,col=INK,a=1,x=W/2,sc=1,rot=0,out=True):
    font(c,size); w=c.text_extents(s)[4]; c.save(); c.translate(x,y); c.rotate(rot); c.scale(sc,sc); c.move_to(-w/2,0); c.text_path(s)
    if out: c.set_source_rgba(1,1,1,a); c.set_line_width(size*.2); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve()
    c.set_source_rgba(*col,a); c.fill(); c.restore()
class at:
    def __init__(s,p,x,y,sc=1,rot=0): s.p,s.v=p,(x,y,sc if abs(sc)>.001 else .001,rot)
    def __enter__(s): c=s.p.c; c.save(); c.translate(*s.v[:2]); c.rotate(s.v[3]); c.scale(s.v[2],s.v[2])
    def __exit__(s,*a): s.p.c.restore()
def person(p,face,t=0,hands=((-60,215),(60,215)),feet=((-32,335),(32,335)),body=PJ,skin=YEL,who='dave',wear=1):
    """head centre at 0,0; ~340 tall. wear<1: that part of the pajamas is left (from the top), heart underpants below"""
    for s,f in zip((-1,1),feet): p.line([(s*16,195),((s*20+f[0])/2+s*8,(195+f[1])/2),f],11); p.seg(f,(f[0]+s*20,f[1]+2),11)
    T=[(-26,72),(-38,140),(-34,205),(34,205),(38,140),(26,72)]
    if wear<1:
        p.line(T,9,close=True,fill=skin,j=1.5); p.line([(-37,158),(37,158),(38,212),(8,214),(0,200),(-8,214),(-38,212)],8,close=True,fill=(1,1,1,1),j=1)
        for x,y in((-20,182),(18,180)): p.line([(x,y+9),(x-9,y-2),(x-4,y-8),(x,y-3),(x+4,y-8),(x+9,y-2)],3,RED,.4,True,(*RED,1))
        p.c.save(); p.c.rectangle(-60,40,120,32+140*wear); p.c.clip()
    if wear>0:
        p.line(T,9,close=True,fill=body,j=1.5)
        if who=='dave':
            for y in(115,155): p.seg((-32,y),(32,y),5,(.35,.5,.72),1)
    if wear<1: p.c.restore()
    for s,h in zip((-1,1),hands): p.line([(s*28,92),((s*28+h[0])/2+s*14,(92+h[1])/2+8),h],10)
    p.circ(0,0,64,10,fill=skin)
    if who=='dave':
        for a,b in((-34,-104),(-4,-116),(28,-106)): p.line([(a*.45,-60),(a*.8,-86),(a,b)],8,j=2.5)
    else:
        p.line([(-26,22),(0,14),(26,22)],15,(.45,.30,.22),1.2); 
        for s in(-1,1): p.seg((s*58,-20),(s*66,8),14,(.6,.6,.6))
    if face=='sleep':
        for s in(-1,1): p.line([(s*23-11,-6),(s*23,2),(s*23+11,-6)],7,j=.6)
        p.circ(4,28,6,6,fill=(*INK,1))
    elif face=='scream':
        for s in(-1,1): p.circ(s*24,-12,17,7,fill=(1,1,1,1),); p.circ(s*24,-12,3,6,fill=(*INK,1))
        p.circ(0,30,14+2*sin(t*30),7,fill=(.45,.12,.12,1),ry=20+3*sin(t*30))
    elif face=='meh':
        for s in(-1,1): p.circ(s*23,-6,4,7,fill=(*INK,1)); p.seg((s*23-14,-20),(s*23+14,-20),6,j=.6)
        p.seg((-14,30),(14,30),7,j=.6)
    elif face=='angry':
        for s in(-1,1): p.circ(s*23,-6,4,7,fill=(*INK,1)); p.seg((s*10,-18),(s*36,-32),8,j=.6)
        p.circ(0,38,9+5*abs(sin(t*14)),6,fill=(.45,.12,.12,1),ry=5+7*abs(sin(t*14)))
def bed(p):
    p.line([(-235,40),(-235,-105),(-215,-105),(-215,40)],9,close=True,fill=WOOD); p.line([(225,40),(225,-45),(243,-45),(243,40)],9,close=True,fill=WOOD)
    p.line([(-215,-12),(0,-14),(225,-12),(225,34),(0,36),(-215,34)],9,close=True,fill=(1,1,1,1)); 
    for x in(-226,234): p.seg((x,40),(x,86),13)
def pillow(p,x=-155,y=-36,r=0):
    with at(p,x,y,1,r): p.line([(-55,-14),(0,-24),(55,-14),(58,16),(0,24),(-58,16)],8,close=True,fill=(1,1,1,1))
def blanket(p,z=0):
    p.line([(-85,-62+z),(20,-78+z),(130,-60+z),(222,-30),(230,20),(60,26),(-92,20)],9,close=True,fill=RED+(1,)); 
    for x in(-30,50,130): p.seg((x,-60+z*.6),(x+8,16),5,(.92,.55,.48))
def flybed(p,t,face='scream'):
    """Dave clinging to the headboard-end of a flying bed"""
    f=lambda k:sin(t*17+k)*16
    with at(p,-90,-150,.8,.12): person(p,face,t,((-120,-70+f(0)),(118,-78+f(2))),((-10,205),(48,205)))
    bed(p); 
    p.line([(-60,-20),(-160,-60+f(1)),(-270,-30+f(2)*1.5),(-390,-75+f(3)*2.4),(-385,0+f(3)*2),(-250,45+f(2)*1.5),(-90,18)],9,close=True,fill=RED+(1,))
def cloud(p,x,y,s,a=1):
    p.line([(x+s*q[0],y+s*q[1]) for q in((-120,20),(-105,-28),(-50,-38),(-12,-72),(50,-52),(100,-30),(122,16),(40,34),(-50,34))],8,(.55,.65,.72),2,True,(1,1,1,a))
def sky(p,t,v=1500,col=SKY):
    c=p.c; c.set_source_rgb(*col); c.paint()
    for i in range(7):
        g=random.Random(i); s=g.uniform(.7,1.5); cloud(p,1300-(t*v*s*.6+i*390)%1700,[560,1560,760,1700,1250,640,1450][i]+g.uniform(-40,40),s)
    for i in range(9):
        g=random.Random(i+40); x=1300-(t*v*2+i*271)%1700; y=g.uniform(520,1750); p.seg((x,y),(x+g.uniform(120,260),y),6,(1,1,1),1)
BL=[(0,.35,.42),(.9,-.30,.36),(1.7,.55,.30),(2.5,-.1,.46),(3.6,.42,.38),(4.4,-.45,.34),(5.3,.05,.40)]
def globe(p,x,y,r,rot,mood='smile'):
    c=p.c; p.circ(x,y,r,11,fill=(.55,.77,.88,1))
    c.save(); c.arc(x,y,r-5,0,7); c.clip()
    for i,(lo,la,s) in enumerate(BL):
        l=(lo-rot+pi)%(2*pi)-pi
        if abs(l)<1.75:
            k=max(.12,cos(l*.88)); g=random.Random(i); xx=x+r*sin(max(-1.57,min(1.57,l)))*1.02*cos(la)*(1+max(0,abs(l)-1.4)); 
            p.line([(xx+r*s*k*g.uniform(.75,1.15)*cos(q*pi/5),y-r*la*1.25+r*s*.8*g.uniform(.7,1.15)*sin(q*pi/5)) for q in range(10)],6,(.33,.50,.28),1.5,True,(.56,.75,.45,1))
    c.restore(); p.circ(x,y,r,11); e=r*.26
    for s in(-1,1): q=1.6 if mood=='wow' else 1; p.circ(x+s*e,y-r*.06,r*.085*q,8,fill=(1,1,1,1)); p.circ(x+s*e,y-r*.05,r*.03,9,fill=(*INK,1))
    if mood=='wow': p.circ(x,y+r*.25,r*.08,9,fill=(*INK,1))
    else: p.line([(x-r*.13,y+r*.18),(x,y+r*.26),(x+r*.13,y+r*.18)],9,j=1)
def clock(p,x,y,s,shake=0):
    with at(p,x,y,1,shake):
        p.line([(-105,-48),(105,-48),(105,48),(-105,48)],9,close=True,fill=(.2,.2,.24,1),j=1); font(p.c,64); w=p.c.text_extents(s)[4]; p.c.set_source_rgb(.98,.45,.35); p.c.move_to(-w/2,23); p.c.show_text(s)
FL=1500
def room(p,t,sunx=0,hole=0,catbed=True,sign="BRB"):
    c=p.c; c.rectangle(70,560,940,FL-560); c.set_source_rgb(.90,.86,.93); c.fill()
    p.line([(620,680),(860,680),(860,930),(620,930)],9,close=True,fill=(*SKY,1)); 
    c.save(); c.rectangle(625,685,230,240); c.clip(); p.circ(740-sunx,800,46,7,fill=YEL); c.restore(); p.seg((740,680),(740,930),7); p.seg((620,805),(860,805),7)
    p.seg((70,FL),(70,560),13); p.line([(20,565),(540,480),(1060,565)],13)
    if hole: 
        p.seg((1010,560),(1010,FL-440),13); p.line([(1010,FL-440),(985,FL-400),(1030,FL-370),(1000,FL-340)],10); p.line([(1010,FL),(990,FL-50),(1025,FL-90)],10)
    else: p.seg((1010,560),(1010,FL),13)
    p.line([(x,FL) for x in range(-20,W+60,100)],12)
    if catbed:
        p.line([(800,FL-10),(790,FL-55),(880,FL-40),(970,FL-55),(960,FL-10)],9,close=True,fill=(.86,.74,.90,1)); p.line([(845,FL-130),(925,FL-130),(925,FL-62),(845,FL-62)],7,close=True,fill=(1,1,1,1),j=1); big(p.c,sign,FL-82,34 if len(sign)<4 else 19,x=885,out=False)
def sleeper(p,t,x=400,y=FL-92,face='sleep',cl="6:59",sh=0):
    p.seg((x-300,FL),(x-300,FL-150),9); 
    with at(p,x,y,1.12):
        bed(p); pillow(p)
        with at(p,-150,-70,.8,-pi/2+.25): 
            person(p,face,t,((-20,200),(20,200)),((-10,300),(10,300)))
        blanket(p,5*sin(t*2.4) if face=='sleep' else 0)
def zz(p,t,x,y):
    for i in range(3): q=(t*.6+i/3)%1; big(p.c,"z",y-q*200,60+50*q,INK,sin(q*pi),x=x+q*90,out=False)
def tree(p,s=1): p.seg((0,0),(0,150),22,WOOD[:3]); p.line([(85*cos(k*pi/5)*(1+.15*cos(k*3)),-50+95*sin(k*pi/5)) for k in range(10)],9,close=True,fill=(.56,.75,.45,1))
def cow(p,t):
    for x in(-60,-35,40,65): p.seg((x,35),(x+10*sin(t*15+x),95),11)
    p.line([(-90,-35),(0,-48),(85,-38),(92,35),(0,46),(-88,38)],9,close=True,fill=(1,1,1,1)); p.circ(-30,-5,20,5,fill=(*INK,1)); p.circ(42,8,15,5,fill=(*INK,1))
    p.line([(95,-75),(150,-70),(165,-25),(120,-10),(88,-35)],9,close=True,fill=(1,1,1,1)); p.circ(118,-50,4,6,fill=(*INK,1)); p.circ(145,-30,8,5,fill=(.96,.72,.70,1))
def bub(p,x,y,s,a,tx,col=INK):
    if a<=0: return
    font(p.c,60); w=p.c.text_extents(s)[4]/2+50
    with at(p,x,y,a):
        p.line([(w*cos(k*pi/8),74*sin(k*pi/8)) for k in range(16)],8,close=True,fill=(1,1,1,1),j=1.6); p.line([(tx*30,64),(tx*70,128),(tx*80,54)],8,close=True,fill=(1,1,1,1),j=1); big(p.c,s,20,60,col,x=0,out=False)
def cat(p,t):
    F=(.60,.60,.64,1)
    p.line([(150,30),(215,10+18*sin(t*2)),(230,-50+18*sin(t*2)),(262,-70+20*sin(t*2))],22); p.line([(150,30),(215,10+18*sin(t*2)),(230,-50+18*sin(t*2)),(262,-70+20*sin(t*2))],9,F[:3])
    p.line([(-60,-10),(20,-48),(130,-35),(165,20),(120,55),(0,58),(-60,40)],10,close=True,fill=F)
    for s in(-1,1): p.line([(-110+s*55,-85),(-110+s*66,-160),(-110+s*18,-118)],10,close=True,fill=F,j=1)
    p.circ(-110,-55,72,10,fill=F,ry=62)
    for s in(-1,1): p.line([(-110+s*36-28,-78),(-110+s*36+28,-78),(-110+s*36+22,-44),(-110+s*36-22,-44)],7,close=True,fill=(*INK,1),j=1)
    p.seg((-120,-76),(-100,-76),8,j=.5); p.line([(-130,-18),(-118,-10),(-110,-20),(-102,-10),(-90,-18)],6,j=.5)

def neighbor(p,x,y,t,face='angry',sc=1.25,point=True):
    """The neighbor in his armchair, head centre at x,y"""
    with at(p,x,y,sc,.08*sin(t*4)):
        p.line([(-110,60),(-120,-60),(-60,-95),(60,-95),(110,-60),(105,60)],10,close=True,fill=(.50,.62,.45,1))
        person(p,face,t,((-95,130),(150,60+18*sin(t*16)) if point else (95,130)),((60,260),(100,260)),(.93,.80,.62,1),SKIN2,'nb')
        p.line([(-125,165),(130,165),(125,235),(-120,235)],10,close=True,fill=(.50,.62,.45,1))
        for s in(-1,1): p.line([(s*120,110),(s*165,115),(s*165,235),(s*122,235)],10,close=True,fill=(.42,.54,.38,1))
def endcard(p,t,lang):
    big(p.c,"POOR DAVE" if lang=='en' else "ZAVALLI DAVE",660,150 if lang=='en' else 128,RED,1,sc=.6+.4*ss(0,.2,t),rot=-.04)
    if t>.9: big(p.c,"You decide. Comment!" if lang=='en' else "Sen seç, yorumlara yaz!",790,72 if lang=='en' else 66,INK,ss(.95,1.15,t))

# ---------- voices ----------
MD=os.environ.get('DAVE_MODELS',os.path.expanduser('~/dave_models')); _v={}
EN={'N':'am_puck','DAVE':'am_fenrir','NEIGHBOR':'bm_george'}
TR={'N':('fahrettin',1),'DAVE':('fettah',1.09),'NEIGHBOR':('fahrettin',.84)}
def speak(who,text,lang,speed=1.05):
    if lang=='en':
        from kokoro_onnx import Kokoro
        k=_v.setdefault('k',None) or _v.update(k=Kokoro(MD+'/k.onnx',MD+'/v.bin')) or _v['k']; v=EN[who]
        y,sr=k.create(text,voice=v,speed=speed,lang='en-gb' if v[0]=='b' else 'en-us')
    else:
        from piper import PiperVoice,SynthesisConfig
        m,p=TR[who]
        if m not in _v: _v[m]=PiperVoice.load(glob.glob(f'{MD}/{m}/*.onnx')[0])
        sr=22050; y=np.concatenate([np.concatenate([c.audio_float_array,np.zeros(int(.16*sr))]) for c in _v[m].synthesize(text.replace("Dave'in","Deyvin").replace("Dave","Deyv"),SynthesisConfig(length_scale=p/speed))])
        y=np.interp(np.arange(int(len(y)/p))*p,np.arange(len(y)),y)
    k=np.where(abs(y)>.012)[0]; return y[max(0,k[0]-500):k[-1]+1500],sr
# ---------- episode ----------
LEAD=.1; MID=.25
class Scene:
    """lines: [(who, english, turkish)], draw(p,t,s), gap: silence after, cap: show captions, music: calm|bounce|chase|None"""
    def __init__(s,lines,draw,gap=.35,cap=True,music='bounce'): s.lines,s.draw,s.gap,s.cap,s.music=lines,draw,gap,cap,music
class Episode:
    def __init__(s,num,scenes,cues=(),work='/tmp/dave'): s.num,s.sc,s.cues=num,scenes,cues; s.dir=f'{work}/ep{num:03}'; os.makedirs(s.dir,exist_ok=True)
    def wav(s,l,i,k): return f'{s.dir}/{l}_{i}_{k}.wav'
    def voice(s,l):
        for i,c in enumerate(s.sc):
            for k,ln in enumerate(c.lines): y,sr=speak(ln[0],ln[1 if l=='en' else 2],l); sf.write(s.wav(l,i,k),y,sr)
        s.time(l); print(l,'scene lengths',[round(d,2) for d in s.D],'total',round(sum(s.D),1)); print('line starts',[[round(x,2) for x in c.at] for c in s.sc])
    def time(s,l):
        s.lang=l; s.D=[]
        for i,c in enumerate(s.sc):
            t=LEAD; c.at=[]; c.du=[]; c.words=[]; c.lang=l
            for k,ln in enumerate(c.lines):
                d=sf.info(s.wav(l,i,k)).duration; c.at.append(t); c.du.append(d); ws=ln[1 if l=='en' else 2].split()
                wt=[len(w)+1.5+(4.5 if w[-1] in '.!?' else 3 if w[-1]==',' else 0) for w in ws]; S=sum(wt[:-1])+len(ws[-1])+1.5; q=t; cur=[]
                for w,g in zip(ws,wt):
                    cur.append((w,q)); q+=g/S*(d-.1)
                    if len(cur)==4 or w[-1] in '.!?,' or sum(len(z[0])+1 for z in cur)>17: c.words.append(cur); cur=[]
                if cur: c.words.append(cur)
                t+=d+MID
            c.D=round((t-MID*(len(c.lines)>0)+c.gap)*FPS)/FPS; s.D.append(c.D)
    def frame(s,i,f):
        c0=s.sc[i]; t=f/FPS; im=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); c=cairo.Context(im); c.set_source_surface(bg); c.paint(); c.save(); c0.draw(Pen(c,f//4),t,c0); c.restore()
        ch=[x for x in c0.words if x[0][1]<=t+.12] if c0.cap else []
        if ch:
            cur=ch[-1]; font(c,94); sp=c.text_extents('a b')[4]-c.text_extents('ab')[4]; ws=[c.text_extents(w)[4] for w,_ in cur]; tot=sum(ws)+sp*(len(ws)-1); z=min(1,940/tot); c.save(); c.translate(W/2,410); c.scale(z,z); x=-tot/2; on=max([k for k,(w,a) in enumerate(cur) if a<=t+.03] or [0])
            for k,(w,_) in enumerate(cur):
                c.move_to(x,0); c.text_path(w); c.set_source_rgb(1,1,1); c.set_line_width(20); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve(); c.set_source_rgb(*(RED if k==on else INK)); c.fill(); x+=ws[k]+sp
            c.restore()
        return im
    def stills(s,l):
        """one sheet, two frames of every scene (35% and 85%)"""
        import cv2; s.time(l); o=[]
        for i,d in enumerate(s.D):
            for q in(.35,.85): a=np.frombuffer(bytes(s.frame(i,int(d*q*FPS)).get_data()),np.uint8).reshape(H,W,4)[:,:,:3]; o.append(cv2.copyMakeBorder(cv2.resize(a,(324,576),interpolation=cv2.INTER_AREA),4,4,4,4,cv2.BORDER_CONSTANT,value=(255,255,255)))
        while len(o)%6: o.append(np.full_like(o[0],255))
        f=f'{s.dir}/stills_{l}.jpg'; cv2.imwrite(f,np.vstack([np.hstack(o[k:k+6]) for k in range(0,len(o),6)])); print(f)
    def part(s,l,ids):
        s.time(l)
        for i in ids:
            e=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt bgr0 -s {W}x{H} -r {FPS} -i - -vf format=yuv420p -c:v libx264 -crf 20 -preset veryfast -threads 1 {s.dir}/tmp{l}{i}.mp4'.split(),stdin=subprocess.PIPE)
            for f in range(round(s.D[i]*FPS)): e.stdin.write(bytes(s.frame(i,f).get_data()))
            e.stdin.close(); assert e.wait()==0; os.rename(f'{s.dir}/tmp{l}{i}.mp4',f'{s.dir}/{l}{i}.mp4')
    def render(s,l,out):
        s.time(l); n=len(s.sc); ps=[subprocess.Popen([sys.executable,sys.argv[0],'part',l]+[str(i) for i in range(j,n,2)]) for j in(0,1)]
        assert all(p.wait()==0 for p in ps); s.mix(l)
        open(f'{s.dir}/{l}.txt','w').write(''.join(f"file '{s.dir}/{l}{i}.mp4'\n" for i in range(n)))
        subprocess.check_call(f'ffmpeg -y -v error -f concat -safe 0 -i {s.dir}/{l}.txt -i {s.dir}/{l}_mix.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.5 -ar 44100 -c:a aac -b:a 160k -movflags +faststart {out}'.split()); print(out,round(sum(s.D),1),'s',os.path.getsize(out)//1000,'kB')
    def mix(s,l):
        SR=44100; T=sum(s.D); N=int(T*SR); st=np.cumsum([0]+s.D); V,M,X=(np.zeros(N+SR*5) for _ in range(3)); rg=np.random.default_rng(s.num)
        def put(b,t,y): i=int(max(0,t)*SR); y=y[:max(0,len(b)-i)]; b[i:i+len(y)]+=y
        for i,c in enumerate(s.sc):
            for k,t in enumerate(c.at): y,sr=sf.read(s.wav(l,i,k)); y=y/np.sqrt((y[abs(y)>.01]**2).mean())*.12; put(V,st[i]+t,np.interp(np.arange(int(len(y)*SR/sr))*sr/SR,np.arange(len(y)),y))
        hz=lambda m:440*2**((m-69)/12); ax=lambda d:np.arange(int(d*SR))/SR
        def pl(t,m,v,d=.5,k=9): x=ax(d); put(M,t,v*(np.sin(2*pi*hz(m)*x)+.4*np.sin(4*pi*hz(m)*x)+.18*np.sin(6*pi*hz(m)*x))*np.exp(-x*k)*np.minimum(1,x/.004))
        key=[0,2,-2,3,-3,5][s.num%6]; C=[[(45,60,64,69),(41,60,65,69),(48,60,64,67),(43,59,62,67)],[(48,64,67,72),(45,60,64,69),(41,60,65,69),(43,59,62,67)],[(50,62,65,69),(46,62,65,70),(41,60,65,69),(48,60,64,67)]][s.num%3]
        i=0
        while i<len(s.sc):
            j=i
            while j<len(s.sc) and s.sc[j].music==s.sc[i].music: j+=1
            md=s.sc[i].music; t,e=st[i],min(st[j],T-1); b=60/{'calm':84,'bounce':112,'chase':152}.get(md,100)/2; k=0
            while md and t<e-.05:
                c=[q+key for q in C[(k//8)%4]]
                if md=='calm':
                    if k%4==0: pl(t,c[0],.22,1.2,4)
                    pl(t,c[1+[0,1,2,1][k%4]]+12,.09,1.2,4)
                elif md=='bounce':
                    if k%4==0: pl(t,c[0],.26,.8,5)
                    if k%4 in(2,3): [pl(t,q,.08) for q in c[1:]]
                else:
                    if k%2==0: pl(t,c[0],.26)
                    else: [pl(t,q,.09) for q in c[1:]]; put(M,t,.06*np.diff(rg.normal(size=int(.05*SR)+1))*np.exp(-ax(.05)[:int(.05*SR)]*70))
                    if k%4==0: x=ax(.18); put(M,t,.5*np.sin(2*pi*(50*x+6*(1-np.exp(-x*40))))*np.exp(-x*18))
                t+=b; k+=1
            i=j
        def noise(t,d,v,w,env): n=int(d*SR); put(X,t,v*np.convolve(rg.normal(size=n),np.ones(w)/w,'same')*w**.5*env(np.linspace(0,1,n)))
        for sc,t,kind in [(a,(b(s.sc[a]) if callable(b) else b),c) for a,b,c in s.cues]:
            t+=st[sc]
            if kind=='thud': x=ax(.8); put(X,t,np.sin(2*pi*(48*x+14*(1-np.exp(-x*18))))*np.exp(-x*6)+.3*rg.normal(size=len(x))*np.exp(-x*20))
            elif kind=='pop': x=ax(.1); put(X,t,.3*np.sin(2*pi*(500*x+2200*x*x))*np.exp(-x*40))
            elif kind=='ding': x=ax(1.2); put(X,t,.2*(np.sin(2*pi*1320*x)+.5*np.sin(2*pi*2640*x))*np.exp(-x*5))
            elif kind=='alarm': [put(X,t+q*.24,.13*np.sign(np.sin(2*pi*1050*ax(.12)))) for q in range(3)]
            elif kind=='screech': x=ax(.55); put(X,t,.16*np.sin(2*pi*np.cumsum(1500-900*x/.55+40*np.sin(2*pi*60*x))/SR)*np.sin(pi*x/.55))
            elif kind=='whoosh': noise(t,.7,.2,20,lambda u:np.sin(pi*u)**2)
            elif kind=='crash': noise(t,.6,.3,3,lambda u:np.exp(-u*8))
            elif kind=='wind': noise(t,s.D[sc]-(t-st[sc]),.08,40,lambda u:np.minimum(1,np.minimum(u,1-u)*8)*(.75+.25*np.sin(u*40)))
            elif kind=='splash': noise(t,1.2,.2,8,lambda u:np.exp(-u*4)*np.minimum(1,u*20))
            else: raise ValueError(kind)
        V/=abs(V).max(); ev=np.repeat(np.convolve(abs(V[::100]),np.ones(130)/130,'same'),100)[:len(V)]; q=np.minimum(1,ev/.05)
        o=(V*.95+M*(1-.55*q)*.38+X*(1-.35*q)*.42)[:N]; o*=np.minimum(1,(T-np.arange(N)/SR)/.7); sf.write(f'{s.dir}/{l}_mix.wav',np.tanh(o*1.1)*.85,SR)
    def main(s):
        a=sys.argv[1:]
        if a[0]=='voice': [s.voice(l) for l in a[1:] or ('en','tr')]
        elif a[0]=='stills': [s.stills(l) for l in a[1:] or ('en',)]
        elif a[0]=='part': s.part(a[1],map(int,a[2:]))
        elif a[0]=='render': s.render(a[1],a[2])
