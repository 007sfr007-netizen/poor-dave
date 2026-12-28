import sys,math,random,subprocess,os,cairocffi as cairo, soundfile as sf
from base import Pen,ss,font,W,H,FPS,INK,PAPER,RED,bg
sin,cos,pi=math.sin,math.cos,math.pi
SKY=(.78,.89,.94); YEL=(.98,.85,.45,1); PJ=(.55,.70,.90,1); WOOD=(.62,.43,.28,1); GR=(.5,.5,.52)
TX=["This is Dave. Dave just wanted to sleep in.","But at seven A.M. the Earth stopped spinning.","Here's the problem. At the equator, the ground is moving a thousand miles an hour. So is Dave. And so is his bed.","The ground stopped. Dave... did not.","Oh no. Oh no, no, no, no!","He's now flying east, almost twice as fast as a passenger jet.","The air keeps going too. That's a wind three times faster than the worst tornado ever measured.","And the oceans? Yeah. Also still moving.",None,"The only calm place is near the poles, where the ground barely moves at all.","Which is exactly where Dave's cat went. Yesterday.","Poor Dave. What should happen to him tomorrow?"]
AU=[[0],[1],[2],[3],[4],[5],[6],[7],[8,9],[10],[11],[12]]
du=[sf.info(f'd{i}.wav').duration for i in range(13)]
LEAD=.1; GAP=[.3,.3,.3,.55,.35,.3,.3,.45,.45,.3,.9,1.6]; MID=.25
D=[round((sum(du[k] for k in a)+MID*(len(a)-1)+LEAD+g)*FPS)/FPS for a,g in zip(AU,GAP)]
def big(c,s,y,size,col=INK,a=1,x=W/2,sc=1,rot=0,out=True):
    font(c,size); w=c.text_extents(s)[4]; c.save(); c.translate(x,y); c.rotate(rot); c.scale(sc,sc); c.move_to(-w/2,0); c.text_path(s)
    if out: c.set_source_rgba(1,1,1,a); c.set_line_width(size*.2); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve()
    c.set_source_rgba(*col,a); c.fill(); c.restore()
class at:
    def __init__(s,p,x,y,sc=1,rot=0): s.p,s.v=p,(x,y,sc,rot)
    def __enter__(s): c=s.p.c; c.save(); c.translate(*s.v[:2]); c.rotate(s.v[3]); c.scale(s.v[2],s.v[2])
    def __exit__(s,*a): s.p.c.restore()
def person(p,face,t=0,hands=((-60,215),(60,215)),feet=((-32,335),(32,335)),body=PJ,skin=YEL,who='dave'):
    """head centre at 0,0; ~340 tall"""
    for s,f in zip((-1,1),feet): p.line([(s*16,195),((s*20+f[0])/2+s*8,(195+f[1])/2),f],11); p.seg(f,(f[0]+s*20,f[1]+2),11)
    p.line([(-26,72),(-38,140),(-34,205),(34,205),(38,140),(26,72)],9,close=True,fill=body,j=1.5)
    if who=='dave':
        for y in(115,155): p.seg((-32,y),(32,y),5,(.35,.5,.72),1)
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
def room(p,t,sunx=0,hole=0,catbed=True):
    c=p.c; c.rectangle(70,560,940,FL-560); c.set_source_rgb(.90,.86,.93); c.fill()
    p.line([(620,680),(860,680),(860,930),(620,930)],9,close=True,fill=(*SKY,1)); 
    c.save(); c.rectangle(625,685,230,240); c.clip(); p.circ(740-sunx,800,46,7,fill=YEL); c.restore(); p.seg((740,680),(740,930),7); p.seg((620,805),(860,805),7)
    p.seg((70,FL),(70,560),13); p.line([(20,565),(540,480),(1060,565)],13)
    if hole: 
        p.seg((1010,560),(1010,FL-440),13); p.line([(1010,FL-440),(985,FL-400),(1030,FL-370),(1000,FL-340)],10); p.line([(1010,FL),(990,FL-50),(1025,FL-90)],10)
    else: p.seg((1010,560),(1010,FL),13)
    p.line([(x,FL) for x in range(-20,W+60,100)],12)
    if catbed:
        p.line([(800,FL-10),(790,FL-55),(880,FL-40),(970,FL-55),(960,FL-10)],9,close=True,fill=(.86,.74,.90,1)); p.line([(845,FL-130),(925,FL-130),(925,FL-62),(845,FL-62)],7,close=True,fill=(1,1,1,1),j=1); big(p.c,"BRB",FL-82,34,x=885,out=False)
def sleeper(p,t,x=400,y=FL-92,face='sleep',cl="6:59",sh=0):
    p.seg((x-300,FL),(x-300,FL-150),9); 
    with at(p,x,y,1.12):
        bed(p); pillow(p)
        with at(p,-150,-70,.8,-pi/2+.25): 
            person(p,face,t,((-20,200),(20,200)),((-10,300),(10,300)))
        blanket(p,5*sin(t*2.4) if face=='sleep' else 0)
def zz(p,t,x,y):
    for i in range(3): q=(t*.6+i/3)%1; big(p.c,"z",y-q*200,60+50*q,INK,sin(q*pi),x=x+q*90,out=False)
def b0(p,t):
    room(p,t); clock(p,250,800,"6:59"); sleeper(p,t); zz(p,t,330,1180)
    if t<1.15: big(p.c,"DAVE",1130,86,RED,ss(.35,.5,t),x=640,rot=-.05); p.line([(560,1155),(480,1200),(400,1270)],8,RED)
def b1(p,t):
    if t<1.05: room(p,t); clock(p,250,800,"7:00",.09*sin(t*60)); sleeper(p,t); zz(p,t,330,1180); return
    q=t-1.05; st=.72; rot=6*min(q,st); sh=26*math.exp(-6*(q-st))*sin(q*70) if q>st else 0
    globe(p,W/2+sh,1090,360,rot,'wow' if q>st else 'smile')
    if q>st:
        for k in range(8): a=k*pi/4+.2; p.seg((W/2+410*cos(a),1090+410*sin(a)),(W/2+475*cos(a),1090+475*sin(a)),11,RED)
        big(p.c,"SCREEEECH",1650,110,RED,sc=.7+.3*ss(st,st+.12,q),rot=-.05)
    else:
        for s in(-1,1): p.line([(W/2+s*430,1090-s*170),(W/2+s*470,1090),(W/2+s*430,1090+s*170)],10,GR)
def tag(p,x,y,a,t,s=1):
    if a<=0: return
    with at(p,x,y,a*s):
        p.line([(-175,-42),(120,-42),(190,0),(120,42),(-175,42)],8,close=True,fill=RED+(1,)); font(p.c,52); p.c.set_source_rgb(1,1,1); w=p.c.text_extents("1,000 mph")[4]; p.c.move_to(-w/2-14,18); p.c.show_text("1,000 mph")
def b2(p,t):
    room(p,t,sunx=t*22-40); clock(p,250,800,"6:59"); sleeper(p,t)
    for i in range(12): x=1200-((t*-700+i*110)%1300); p.seg((x,FL+45+(i%3)*42),(x+50,FL+45+(i%3)*42),7,GR)
    tag(p,540,FL+210,ss(1.9,2.1,t),t,1.25); tag(p,400,1165,ss(4.35,4.55,t),t); tag(p,690,1330,ss(5.5,5.7,t),t)
def b3(p,t):
    q=t-1.12; go=q>0; sh=20*math.exp(-5*t)*sin(t*80); p.c.save(); p.c.translate(sh,0)
    room(p,t,40,hole=q>.17,catbed=True); clock(p,250,800,"7:00")
    if not go: sleeper(p,t,x=400+4*sin(t*50),face='meh' if t>.5 else 'sleep')
    else:
        with at(p,400+q*3200,FL-92-q*300,1.12,-.05): flybed(p,t)
        if q>.17:
            for i in range(16): g=random.Random(i); z=q-.17; x=1000+z*g.uniform(-250,500); y=FL-220+g.uniform(-160,160)+z*g.uniform(-600,100)+900*z*z; p.line([(x,y),(x+34,y+8),(x+20,y+34)],7,close=True,fill=(.90,.86,.93,1))
            big(p.c,"CRASH!",1000,150,RED,1,x=560,sc=.7+.3*ss(.17,.3,q),rot=-.08)
    p.c.restore()
def b4(p,t):
    sky(p,t); 
    with at(p,560+18*sin(t*9),1260+26*sin(t*6),1.55,.07*sin(t*7)-.06): flybed(p,t)
def b5(p,t):
    sky(p,t)
    x=1500-t*560
    with at(p,x,860+8*sin(t*5),1.15):
        p.line([(-330,-20),(-250,-62),(200,-62),(300,-20),(315,8),(230,48),(-250,42)],9,close=True,fill=(1,1,1,1)); p.line([(-300,-45),(-370,-160),(-310,-160),(-220,-60)],9,close=True,fill=RED+(1,)); p.line([(-20,10),(-150,130),(-80,130),(90,12)],9,close=True,fill=(.8,.82,.86,1))
        for i in range(6): p.circ(-170+i*62,-20,13,6,fill=(*SKY,1))
        p.circ(240,-22,17,6,fill=YEL); p.circ(243,-15,4,5,fill=(*INK,1))
    if x<1250: big(p.c,"575 mph",700,64,INK,x=x-20)
    with at(p,420+14*sin(t*9)+60*ss(0,2,t),1420+20*sin(t*6),1.35,.06*sin(t*7)-.05): flybed(p,t)
    big(p.c,"1,037 mph",1680,96,RED,ss(.5,.7,t))
def tree(p,s=1): p.seg((0,0),(0,150),22,WOOD[:3]); p.line([(85*cos(k*pi/5)*(1+.15*cos(k*3)),-50+95*sin(k*pi/5)) for k in range(10)],9,close=True,fill=(.56,.75,.45,1))
def cow(p,t):
    for x in(-60,-35,40,65): p.seg((x,35),(x+10*sin(t*15+x),95),11)
    p.line([(-90,-35),(0,-48),(85,-38),(92,35),(0,46),(-88,38)],9,close=True,fill=(1,1,1,1)); p.circ(-30,-5,20,5,fill=(*INK,1)); p.circ(42,8,15,5,fill=(*INK,1))
    p.line([(95,-75),(150,-70),(165,-25),(120,-10),(88,-35)],9,close=True,fill=(1,1,1,1)); p.circ(118,-50,4,6,fill=(*INK,1)); p.circ(145,-30,8,5,fill=(.96,.72,.70,1))
def b6(p,t):
    sky(p,t,1900,(.80,.84,.86))
    for i in range(7):
        y=600+i*175; X=-((t*2600+i*400)%700); p.line([(X+k*150,y+26*sin(k*1.3+i+t*3)) for k in range(14)],7,(1,1,1),2)
    for i,(f,y,s,v) in enumerate(((tree,800,1.1,900),(lambda q:cow(q,t),1440,1.3,1000),(tree,1330,.9,1250))):
        x=-250+((t*v+i*620)%1650)
        if t>2.4 and i==1: continue
        with at(p,x,y+40*sin(t*4+i),s,t*(3+i)): f(p)
    if t>2.4:
        q=t-2.4; x=640+ss(1.75,2.8,q)*900; w=lambda k:(30+k*24)
        with at(p,x,1130+500*(1-ss(0,.3,q)),1.1,.05*sin(t*8)+.5*ss(1.6,2,q)):
            for k in range(9): p.circ(14*sin(t*9+k),190-k*48,w(k),9,fill=(.72,.74,.78,1),ry=26)
            for s in(-1,1): p.circ(s*42,-120,20,7,fill=(1,1,1,1)); p.circ(s*42+6,-118,4,6,fill=(*INK,1)); p.seg((s*25,-160+(0)),(s*66,-148),7)
            p.circ(0,-55,12,7,fill=(*INK,1))
        if x<900: big(p.c,"300 mph",820,80,INK,ss(.2,.4,q),x=x)
    big(p.c,"WIND: 1,000 mph",1690,92,RED,ss(1.0,1.2,t))
def b7(p,t):
    sky(p,t,1000); z=ss(.55,1.3,t); c=p.c
    top=1480-ss(.3,1.4,t)*230
    P=[(-60,2000),(-60,top-330*z)]+[(-20+k*60,top-330*z+ (k**1.7)*17*z+16*sin(k*.9+t*7)) for k in range(0,8)]+[(560+k*90,top+130*z+18*sin(k*1.1+t*8)) for k in range(0,8)]+[(1250,2000)]
    p.line(P,12,(.25,.45,.62),2,True,(.45,.70,.85,1))
    p.line([(x-6,y+34) for x,y in P[2:18]],12,(1,1,1),4)
    for i in range(3): q=(t*1.1+i*.33)%1; 
    for i in range(3):
        q=(t*1.0+i*.33)%1
        with at(p,150+i*330+q*160,1700-900*q*(1-q),1,-1+2*q): p.line([(-45,0),(0,-24),(42,0),(0,24)],8,close=True,fill=(.98,.72,.45,1)); p.line([(-42,0),(-72,-22),(-72,22)],8,close=True,fill=(.98,.72,.45,1)); p.circ(20,-4,3,5)
    with at(p,620+16*sin(t*8),top+15+14*sin(t*7),1.3,.12+.07*sin(t*6)): flybed(p,t)
def bub(p,x,y,s,a,tx,col=INK):
    if a<=0: return
    font(p.c,60); w=p.c.text_extents(s)[4]/2+50
    with at(p,x,y,a):
        p.line([(w*cos(k*pi/8),74*sin(k*pi/8)) for k in range(16)],8,close=True,fill=(1,1,1,1),j=1.6); p.line([(tx*30,64),(tx*70,128),(tx*80,54)],8,close=True,fill=(1,1,1,1),j=1); big(p.c,s,20,60,col,x=0,out=False)
def b8(p,t):
    sky(p,t,1400); e=ss(0,.35,t); x2=LEAD+du[8]+MID
    with at(p,730,1520+18*sin(t*6),1.15,.06*sin(t*7)-.05): flybed(p,t,'scream' if t<.5 or t>x2 else 'meh')
    with at(p,-300+590*e+10*sin(t*7),920+20*sin(t*5),1.25,.08*sin(t*4)):
        p.line([(-110,60),(-120,-60),(-60,-95),(60,-95),(110,-60),(105,60)],10,close=True,fill=(.50,.62,.45,1))
        person(p,'angry' if t<x2 else 'meh',t,((-95,130),(150,60+18*sin(t*16)) if t<x2 else (95,130)),((60,260),(100,260)),(.93,.80,.62,1),(.96,.66,.58,1),'nb')
        p.line([(-125,165),(130,165),(125,235),(-120,235)],10,close=True,fill=(.50,.62,.45,1)); 
        for s in(-1,1): p.line([(s*120,110),(s*165,115),(s*165,235),(s*122,235)],10,close=True,fill=(.42,.54,.38,1))
    bub(p,650,650,"DAVE! Was this YOU?!",ss(.1,.25,t)*(1-ss(x2-.1,x2,t)),-1,RED); bub(p,690,1130,"I was ASLEEP!",ss(x2,x2+.12,t),-1)
def b9(p,t):
    x,y,r=385,1120,325; globe(p,x,y,r,t*1.6)
    for k,(la,L) in enumerate(((0,1),(.75,.66),(1.2,.3))):
        a=ss(.3+k*.25,.5+k*.25,t)
        for s in((1,-1) if la else (1,)):
            X=x+r*cos(la)+22; Y=y-s*r*sin(la); l=250*L*a
            if a>.05: p.seg((X,Y),(X+l,Y),12,RED); p.seg((X+l,Y),(X+l-24,Y-20),12,RED); p.seg((X+l,Y),(X+l-24,Y+20),12,RED)
    big(p.c,"1,000 mph",y+85,52,RED,ss(.4,.6,t),x=880)
    a=ss(2.1,2.3,t); p.circ(x,y-r,15,8,fill=(1,1,1,1)); big(p.c,"0 mph",y-r-45,84,(.20,.50,.32),a,sc=1+.15*max(0,sin(t*7)),x=x)
def cat(p,t):
    F=(.60,.60,.64,1)
    p.line([(150,30),(215,10+18*sin(t*2)),(230,-50+18*sin(t*2)),(262,-70+20*sin(t*2))],22); p.line([(150,30),(215,10+18*sin(t*2)),(230,-50+18*sin(t*2)),(262,-70+20*sin(t*2))],9,F[:3])
    p.line([(-60,-10),(20,-48),(130,-35),(165,20),(120,55),(0,58),(-60,40)],10,close=True,fill=F)
    for s in(-1,1): p.line([(-110+s*55,-85),(-110+s*66,-160),(-110+s*18,-118)],10,close=True,fill=F,j=1)
    p.circ(-110,-55,72,10,fill=F,ry=62)
    for s in(-1,1): p.line([(-110+s*36-28,-78),(-110+s*36+28,-78),(-110+s*36+22,-44),(-110+s*36-22,-44)],7,close=True,fill=(*INK,1),j=1)
    p.seg((-120,-76),(-100,-76),8,j=.5); p.line([(-130,-18),(-118,-10),(-110,-20),(-102,-10),(-90,-18)],6,j=.5)
def b10(p,t):
    c=p.c; c.set_source_rgb(.80,.90,.96); c.paint(); p.line([(-40,1500),(250,1440),(600,1470),(900,1430),(1150,1470),(1150,2000),(-40,2000)],11,(.6,.7,.78),2,True,(1,1,1,1))
    for i in range(22): g=random.Random(i); p.circ((g.uniform(0,W)+30*sin(t+i))%W,520+(g.uniform(0,1300)+t*90)%1350,5,5,col=(1,1,1))
    X=840; p.seg((X-22,1460),(X-22,900),9); p.seg((X+22,1460),(X+22,900),9)
    for k in range(7): p.line([(X-20,1440-k*78),(X+20,1410-k*78),(X+20,1372-k*78),(X-20,1402-k*78)],3,RED,.8,True,RED+(1,))
    p.circ(X,870,38,9,fill=YEL); p.line([(X-170,980),(X+150,980),(X+150,1070),(X-170,1070)],9,close=True,fill=(1,1,1,1)); big(c,"NORTH POLE",1042,46,x=X-10,out=False)
    p.line([(140,1340),(420,1535),(700,1500)],14,WOOD[:3]); p.seg((300,1450),(230,1620),13,WOOD[:3]); p.seg((560,1520),(620,1640),13,WOOD[:3])
    with at(p,440,1430,1.25,.10): cat(p,t)
    p.line([(700,1560),(780,1560),(765,1650),(715,1650)],8,close=True,fill=(.98,.72,.45,1)); p.seg((750,1558),(785,1490),7,RED)
def b11(p,t):
    c=p.c; c.set_source_rgb(*SKY); c.paint(); g=cairo.RadialGradient(W/2,1150,30,W/2,1150,850); g.add_color_stop_rgba(0,1,.95,.7,.9); g.add_color_stop_rgba(1,1,.95,.7,0); c.set_source(g); c.paint()
    p.line([(-40,1640),(300,1600),(700,1610),(1150,1650),(1150,2000),(-40,2000)],11,(.7,.6,.4),2,True,(.96,.88,.66,1))
    p.line([(700,1620),(730,1400),(700,1180),(640,1000)],46); p.line([(700,1620),(730,1400),(700,1180),(640,1000)],28,WOOD[:3])
    for a in(-.2,.45,1.4,2.2,2.9,3.5): p.line([(640,990),(640+170*cos(a),940+70*sin(a)),(640+300*cos(a),1000+130*abs(sin(a))+30*sin(t*2+a))],30,(.42,.62,.36))
    with at(p,470,1370+6*sin(t*3),.95,pi+.16*sin(t*2.2)): person(p,'meh',t,((-70,-60),(70,-60)),((-20,335),(50,325)))
    with at(p,250,1640,.8,.5): bed(p)
    big(c,"POOR DAVE",660,150,RED,1,sc=.6+.4*ss(0,.2,t),rot=-.04); 
    if t>.9: big(c,"You decide. Comment!",790,72,INK,ss(.95,1.15,t))
AN=[b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11]
def chunks(i):
    if not TX[i]: return []
    ws=TX[i].split(); d=du[AU[i][0]]; wt=[len(w)+1.5+(4.5 if w[-1] in '.!?' else 3 if w[-1]==',' else 0) for w in ws]; s=sum(wt[:-1])+len(ws[-1])+1.5; t=LEAD; out=[];cur=[]
    for w,k in zip(ws,wt):
        cur.append((w,t)); t+=k/s*(d-.1)
        if len(cur)==4 or (w[-1] in '.!?,' and w!='A.M.') or sum(len(q[0])+1 for q in cur)>17: out.append(cur);cur=[]
    return out+([cur] if cur else [])
CH=[chunks(i) for i in range(12)]
def cap(c,i,t):
    ch=[x for x in CH[i] if x[0][1]<=t+.12]
    if not ch: return
    cur=ch[-1]; font(c,94); sp=c.text_extents('a b')[4]-c.text_extents('ab')[4]; ws=[c.text_extents(w)[4] for w,_ in cur]; tot=sum(ws)+sp*(len(ws)-1); s=min(1,940/tot); c.save(); c.translate(W/2,410); c.scale(s,s); x=-tot/2; on=max([k for k,(w,a) in enumerate(cur) if a<=t+.03] or [0])
    for k,(w,_) in enumerate(cur):
        c.move_to(x,0); c.text_path(w); c.set_source_rgb(1,1,1); c.set_line_width(20); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve(); c.set_source_rgb(*(RED if k==on else INK)); c.fill(); x+=ws[k]+sp
    c.restore()
def frame(i,f):
    t=f/FPS; s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); c=cairo.Context(s); c.set_source_surface(bg); c.paint(); c.save(); AN[i](Pen(c,f//4),t); c.restore(); cap(c,i,t); return s
if __name__=='__main__':
    print(D,sum(D))
    if sys.argv[1]=='still':
        for n,(i,t) in enumerate([(0,.9),(1,.6),(1,2.3),(2,6),(3,.8),(3,1.4),(4,.8),(5,1.7),(6,1.6),(6,3.6),(7,1.9),(8,.8),(8,2.1),(9,3),(10,2),(11,2)]): frame(i,int(t*FPS)).write_to_png(f'pt_{n:02}.png')
    else:
        for i in map(int,sys.argv[2:]):
            e=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt bgr0 -s {W}x{H} -r {FPS} -i - -vf format=yuv420p -c:v libx264 -crf 18 -preset veryfast -threads 1 ptmp{i}.mp4'.split(),stdin=subprocess.PIPE)
            for f in range(round(D[i]*FPS)): e.stdin.write(bytes(frame(i,f).get_data()))
            e.stdin.close(); assert e.wait()==0; os.rename(f'ptmp{i}.mp4',f'p{i}.mp4')
