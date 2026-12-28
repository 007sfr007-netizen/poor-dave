import cairocffi as cairo, math, random, subprocess, sys, os
W,H,FPS=1080,1920,30
GY=1370
INK=(.13,.12,.14); PAPER=(.965,.945,.905); WARM=(1,.80,.36); RED=(.78,.25,.20)
def ss(a,b,x):
    t=min(1,max(0,(x-a)/(b-a))); return t*t*(3-2*t)
class Pen:
    def __init__(s,c,boil): s.c=c; s.r=random.Random(boil*7919+3)
    def line(s,pts,w=11,col=INK,j=2.2,close=False,fill=None):
        c=s.c; P=[(x+s.r.uniform(-j,j),y+s.r.uniform(-j,j)) for x,y in pts]
        n=len(P); c.new_path(); c.move_to(*P[0])
        rng=range(n if close else n-1)
        for i in rng:
            g=(lambda k:P[k%n]) if close else (lambda k:P[min(n-1,max(0,k))])
            a,b,d,e=g(i-1),g(i),g(i+1),g(i+2)
            c.curve_to(b[0]+(d[0]-a[0])/6,b[1]+(d[1]-a[1])/6,d[0]-(e[0]-b[0])/6,d[1]-(e[1]-b[1])/6,*d)
        if fill: c.set_source_rgba(*fill); c.fill_preserve()
        c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.set_source_rgb(*col); c.stroke()
    def seg(s,a,b,w=11,col=INK,j=2.2):
        s.line([(a[0]+(b[0]-a[0])*k/3,a[1]+(b[1]-a[1])*k/3) for k in range(4)],w,col,j)
    def circ(s,x,y,r,w=11,fill=None,col=INK,ry=None):
        s.line([(x+r*math.cos(k*math.pi/6),y+(ry or r)*math.sin(k*math.pi/6)) for k in range(12)],w,col,2.2,True,fill)
def ik(a,b,l1,l2,side):
    dx,dy=b[0]-a[0],b[1]-a[1]; d=max(1,min(l1+l2-1,math.hypot(dx,dy))); t=math.atan2(dy,dx)
    k=math.acos(max(-1,min(1,(l1*l1+d*d-l2*l2)/(2*l1*d))))*side
    m=(a[0]+l1*math.cos(t+k),a[1]+l1*math.sin(t+k)); return m,(a[0]+d*math.cos(t),a[1]+d*math.sin(t))
def man(p,x,ph=None,lean=0,dir=1,mood='flat',sit=False,hands=None,look=0,blink=False,scarf=None,down=0):
    """returns neck and hand positions"""
    bob=0 if ph is None else abs(math.sin(ph))*8
    hip=(x,GY-(150 if sit else 205)+bob); L=205
    n=(hip[0]+dir*L*math.sin(lean),hip[1]-L*math.cos(lean))
    for s in (0,1):
        if sit: k=(x+dir*(105+s*14),hip[1]+6); f=(x+dir*(108+s*22),GY); 
        else:
            q=(ph or 0)+s*math.pi
            f=(x+(dir*72*math.sin(q) if ph is not None else (-34 if s else 34)),GY-(max(0,math.cos(q))*38 if ph is not None else 0))
            k,f=ik(hip,f,105,105,-dir)
        p.line([hip,k,f],11); p.seg(f,(f[0]+dir*30,f[1]+1),11)
    p.seg(hip,n,12)
    sh=(n[0]+(hip[0]-n[0])*.14,n[1]+(hip[1]-n[1])*.14); out=[]
    for s in (0,1):
        if hands and hands[s]: t=hands[s]
        else:
            q=(ph or 0)+(1-s)*math.pi; sw=70*math.sin(q) if ph is not None else (18 if s else -18)
            t=(sh[0]+dir*sw+dir*8,sh[1]+168) if not sit else (x+dir*(85+s*12),hip[1]-8)
        e,h=ik(sh,t,92,92,dir); p.line([sh,e,h],10); out.append(h)
    hd=(n[0]+dir*(62*math.sin(lean)+down*26),n[1]-62*math.cos(lean)+down*18)
    p.circ(hd[0],hd[1],64,11,fill=(*PAPER,1))
    ex=hd[0]+dir*(16+look*8); ey=hd[1]-6+down*14
    for o in (-18,22):
        if blink: p.seg((ex+dir*o-7,ey),(ex+dir*o+7,ey),7,j=.6)
        else: p.circ(ex+dir*o,ey,4.5,7,fill=(*INK,1))
    m={'flat':0,'sad':-9,'smile':11,'fake':7}[mood]; my=ey+31
    p.line([(ex+dir*2-17,my-m*.6),(ex+dir*2,my+m*.6),(ex+dir*2+17,my-m*.6)],7,j=.7)
    if scarf:
        p.line([(n[0]-26,n[1]+6),(n[0],n[1]+16),(n[0]+26,n[1]+6)],20,scarf,1.5)
        p.line([(n[0]-dir*18,n[1]+12),(n[0]-dir*40,n[1]+50),(n[0]-dir*46,n[1]+92)],17,scarf,3)
    return n,out,hd
def scrib(p,x,y,r,t,sd=1):
    """tangled ball of ink"""
    g=random.Random(sd); a=[g.uniform(0,6.28) for _ in range(6)]; N=170; P=[]
    for i in range(N):
        u=i/N*2*math.pi*13; k=.62+.38*math.sin(u*.37+a[0]+t*.5)
        P.append((x+r*k*math.cos(u+a[1]+.5*math.sin(u*.21+a[2])),y+r*k*.92*math.sin(u*1.07+a[3]+.4*math.sin(u*.33+a[4]))))
    p.line(P,7,j=3)
def tree(p,x,s=1):
    p.seg((x,GY),(x,GY-240*s),10); 
    p.line([(x+130*s*(1+.12*math.sin(k*2.4+x))*math.cos(k*math.pi/5),GY-330*s+120*s*(1+.1*math.cos(k*3))*math.sin(k*math.pi/5)) for k in range(10)],9,close=True,fill=(*PAPER,1),col=(.42,.40,.41))
def house(p,x,w,h):
    G=(.68,.65,.62); p.line([(x,GY),(x,GY-h/2),(x,GY-h)],6,G); p.seg((x,GY-h),(x+w,GY-h),6,G); p.seg((x+w,GY-h),(x+w,GY),6,G)
    for i in range(2):
        for j in range(int(h//150)):
            a,b=x+w*(.2+.42*i),GY-h+50+j*140; p.line([(a,b),(a+w*.2,b),(a+w*.2,b+60),(a,b+60)],5,G,1.5,True)
def street(p,cam):
    for i in range(-1,14):
        X=i*330-cam*.35
        if -400<X<W+100: g=random.Random(i+50); house(p,X,g.randint(210,280),g.randint(330,720))
def lamp(p,x,on):
    c=p.c
    if on>0:
        g=cairo.RadialGradient(x,GY-690,20,x,GY-420,780); g.add_color_stop_rgba(0,*WARM,.75*on); g.add_color_stop_rgba(.55,*WARM,.25*on); g.add_color_stop_rgba(1,*WARM,0)
        c.set_source(g); c.rectangle(0,0,W,H); c.fill()
    p.seg((x,GY),(x,GY-650),12); p.line([(x-52,GY-650),(x-34,GY-735),(x+34,GY-735),(x+52,GY-650)],10,close=True,fill=(*(WARM if on>.3 else PAPER),1))
def bench(p,x):
    for y in (150-14,255,310): p.seg((x-250,GY-y),(x+250,GY-y),11,(.45,.33,.24))
    for s in (-200,200): p.seg((x+s,GY-310),(x+s,GY),10,(.45,.33,.24))
def ground(p): p.line([(x,GY+4) for x in range(-20,W+80,90)],10)
def bubble(p,x,y,txt,k,tail=1,col=INK):
    if k<=0: return
    c=p.c; c.save(); c.translate(x,y); c.scale(k,k); c.translate(-x,-y)
    font(c,62); w=c.text_extents(txt)[4]/2+52
    p.line([(x+w*math.cos(a*math.pi/8)*(1.0),y+72*math.sin(a*math.pi/8)) for a in range(16)],8,close=True,fill=(1,1,1,1),j=1.6)
    p.line([(x+tail*20,y+72),(x+tail*52,y+122),(x+tail*62,y+62)],8,j=1,fill=(1,1,1,1))
    c.set_source_rgb(*col); c.move_to(x-w+52,y+21); c.show_text(txt); c.restore()
def font(c,s): c.select_font_face("Comic Relief",cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD); c.set_font_size(s)
def caption(c,lines,t,size=74,y=360,out=None):
    font(c,size); i=0
    for k,l in enumerate(lines):
        hot=l.startswith('*'); l=l.lstrip('*'); x=(W-c.text_extents(l)[4])/2
        for w in l.split(' '):
            a=ss(.12+i*.16,.34+i*.16,t); 
            c.set_source_rgba(*(RED if hot else INK),a); c.move_to(x,y+k*size*1.28+(1-a)*14); c.show_text(w); x+=c.text_extents(w+' ')[4]; i+=1
sp=5.6 # walk cadence rad/s
def s1(p,t,D):
    street(p,t*250); ground(p); x=520
    n,_,_=man(p,x,t*sp,.20,mood='sad',down=.4,blink=t%2.6>2.48); scrib(p,n[0]-125,n[1]+50+6*math.sin(t*sp*2),105,t)
    caption(p.c,["Sırtında kimsenin","görmediği","*bir yük vardı."],t+.35)
def s2(p,t,D):
    street(p,900+min(t,.9)*200); ground(p); st=ss(.7,1,t); go=t<.9
    fx=1250-470*ss(0,1.0,t); 
    n,_,hd=man(p,400,t*sp if go else None,.20-.08*st,mood='fake' if t>1.7 else 'sad',blink=1.5<t<1.6); scrib(p,n[0]-125,n[1]+50,105+22*ss(2,2.6,t),t)
    man(p,fx,t*sp if t<1 else None,.03,-1,'smile',scarf=(.24,.45,.55),hands=(None,(fx-110,GY-470-20*math.sin(t*9))) if 1<t<2.2 else None)
    bubble(p,780,GY-690,"Nasılsın?",ss(1.0,1.2,t)*(1-ss(2.0,2.1,t)),-1); bubble(p,400,GY-690,"İyiyim.",ss(2.0,2.2,t),1)
    caption(p.c,["Soran herkese","aynı şeyi söyledi."],t)
def s3(p,t,D):
    street(p,1600+t*130); ground(p); k=t/D; step=ss(.5,.8,t)+ss(1.5,1.8,t)+ss(2.5,2.8,t)
    n,_,_=man(p,590,t*4,.28+.17*step,mood='sad',down=.6+.12*step,blink=t%1.7>1.58); r=127+52*step
    scrib(p,n[0]-r*.95-15,n[1]+75-r*.42,r,t)
    for i,(bx,by) in enumerate(((850,GY-625),(250,GY-790),(850,GY-805))):
        a=.45+i; bubble(p,bx,by,"İyiyim.",ss(a,a+.18,t),-1 if bx>500 else 1)
    caption(p.c,["Her “iyiyim” dediğinde","*yük biraz daha büyüdü."],t,68)
def s4(p,t,D):
    lamp(p,905,ss(.3,.5,t)*(.93+.07*math.sin(t*23)) if t<1 else 1); ground(p); bench(p,500)
    scrib(p,185,GY-300,215,t,1)
    n,_,_=man(p,400,None,.24,mood='sad',sit=True,down=.8,blink=t%2.3>2.15)
    if t<1.7:
        man(p,1200-560*ss(.2,1.7,t),t*sp,.03,-1,'flat',scarf=(.24,.45,.55))
    else: man(p,640,None,.02,1,'flat',sit=True,scarf=(.24,.45,.55),blink=3<t<3.12)
    caption(p.c,["Bir akşam biri yanına oturdu.","*Hiçbir şey sormadı."] if t>1.9 else ["Bir akşam biri yanına oturdu."],t if t<1.9 else 9 if t>3 else 1.1+(t-1.9),62)
def s5(p,t,D):
    lamp(p,905,1); ground(p); bench(p,500); q=ss(1.5,3.2,t)
    scrib(p,185+25*q,GY-300+45*q,215-75*q,t*(1+q),1)
    n,_,_=man(p,400,None,.24-.14*q,mood='sad' if t<2.4 else 'flat',sit=True,down=.8-.7*q,blink=.6<t<.8)
    man(p,640,None,.02,-1 if t>1.7 else 1,'flat' if t<2.2 else 'smile',sit=False if 0 else True,scarf=(.24,.45,.55))
    bubble(p,400,GY-650,"İyi değilim.",ss(1.1,1.35,t),1,RED)
    caption(p.c,["Ve adam ilk kez","doğruyu söyledi."],t)
def s6(p,t,D):
    lx=1250-t*110; lamp(p,lx,1); 
    ground(p); ph=t*4.6; b=5*math.sin(ph*2); y=GY-262+b
    a,bx=300,790
    p.seg((a+40,y),(bx-10,y),13,(.45,.33,.24)); 
    p.seg((545,y),(545,y+25),7); scrib(p,545,y+116,92,t,1)
    man(p,a,ph,.05,mood='smile' if t>2 else 'flat',hands=((a+75,y),(a+95,y)),blink=t%2.4>2.28)
    man(p,bx,ph+.5,.04,mood='smile',scarf=(.24,.45,.55),hands=((bx-25,y),(bx-5,y)))
    caption(p.c,["Yük kaybolmadı.","*Ama artık iki kişi taşıyordu."] if t>1.4 else ["Yük kaybolmadı."],t if t<1.4 else .7+(t-1.4) ,62)
def s7(p,t,D):
    c=p.c; g=cairo.RadialGradient(W/2,1150,30,W/2,1150,800); g.add_color_stop_rgba(0,*WARM,.55); g.add_color_stop_rgba(1,*WARM,0); c.set_source(g); c.paint()
    ground(p); man(p,440,None,.03,1,'smile',hands=(None,(585,GY-330)),blink=1.2<t<1.32); man(p,700,None,.03,-1,'smile',scarf=(.24,.45,.55),hands=(None,(560,GY-330)))
    scrib(p,215,GY-52,50,t,1)
    caption(c,["Sana hep “iyiyim” diyen","birini düşün.","*Bunu ona gönder."],t,72)
SC=[(s1,3.4),(s2,3.8),(s3,4.0),(s4,4.6),(s5,4.2),(s6,4.6),(s7,4.0)]
random.seed(4); SPK=[(random.random()*W,random.random()*H,random.random()*1.7+.4) for _ in range(900)]
bg=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); _c=cairo.Context(bg); _c.set_source_rgb(*PAPER); _c.paint(); _c.set_source_rgba(.5,.42,.3,.16)
for x,y,r in SPK: _c.arc(x,y,r,0,6.3); _c.fill()
def frame(i,f):
    fn,D=SC[i]; t=f/FPS; s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); c=cairo.Context(s); c.set_source_surface(bg); c.paint()
    fn(Pen(c,f//4),t,D)
    a=0
    if i in(3,6): a=1-ss(0,.25,t)
    if i in(2,5): a=ss(D-.25,D-.03,t)
    if a: c.set_source_rgba(*PAPER,a); c.paint()
    return s
if __name__=='__main__':
    if sys.argv[1]=='still':
        for i,t in [(0,1.8),(1,1.5),(1,3),(2,3.4),(3,1.2),(3,4),(4,3.6),(5,4),(6,3)]: frame(i,int(t*FPS)).write_to_png(f'st_{i}_{t}.png')
    else:
        for i in map(int,sys.argv[2:]):
            e=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt bgr0 -s {W}x{H} -r {FPS} -i - -vf format=yuv420p -c:v libx264 -crf 17 -preset veryfast -threads 1 tmp{i}.mp4'.split(),stdin=subprocess.PIPE)
            for f in range(round(SC[i][1]*FPS)): e.stdin.write(bytes(frame(i,f).get_data()))
            e.stdin.close(); assert e.wait()==0; os.rename(f'tmp{i}.mp4',f's{i}.mp4')
