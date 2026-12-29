"""Episode 3: friction disappears. Walking, screws, threads need friction; recoil does not.
Slipper: about 0.3 kg at 10 m/s against 75 kg gives 4 cm/s, so 3 m take a bit over a minute."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','kit'))
from davekit import *
L=lambda s,e,t: e if s.lang=='en' else t
WALL=(.97,.89,.74); STEEL=(.78,.80,.84,1); GRASS=(.60,.78,.48)
def rect(p,col,x,y,w,h): p.c.set_source_rgb(*col); p.c.rectangle(x,y,w,h); p.c.fill()
def box(p,x,y,w,h,fill,lw=9): p.line([(x,y),(x+w/2,y),(x+w,y),(x+w,y+h/2),(x+w,y+h),(x+w/2,y+h),(x,y+h),(x,y+h/2)],lw,close=True,fill=fill,j=1)
def poly(p,P,fill,lw=9,j=1.2):
    c=p.c; q=[(x+p.r.uniform(-j,j),y+p.r.uniform(-j,j)) for x,y in P]; c.new_path(); [c.line_to(*z) for z in q]; c.close_path(); c.set_source_rgba(*fill); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
def arrow(p,x,y,dx,col=RED,w=16):
    p.seg((x,y),(x+dx,y),w,col); k=1 if dx>0 else -1
    for q in(-1,1): p.seg((x+dx,y),(x+dx-k*42,y+q*34),w,col)
def slipper(p,x,y,r=0,sc=1):
    with at(p,x,y,sc,r): p.line([(-26,10),(-28,-6),(0,-22),(30,-12),(46,2),(44,12)],7,close=True,fill=(*RED,1),j=1); p.seg((-22,-4),(2,-2),5,(.95,.75,.6),.6)
def exting(p,hose=1):
    """bottom centre 0,0, stands about 170 tall"""
    p.line([(-34,0),(-36,-60),(-34,-118),(0,-134),(34,-118),(36,-60),(34,0)],9,close=True,fill=(.86,.20,.17,1),j=1); box(p,-24,-88,48,40,(1,1,1,1),5)
    p.seg((0,-136),(0,-156),12); p.seg((-6,-160),(40,-172),10)
    if hose: p.line([(8,-152),(58,-140),(64,-90),(56,-50)],9,j=1)
def pancake(p,x,y,r=0):
    with at(p,x,y,1,r): p.circ(0,0,62,8,fill=(.90,.66,.34,1),ry=17); box(p,-13,-20,26,13,(1,.93,.55,1),5)
def plate(p,x,y,r=0):
    with at(p,x,y,1,r): p.line([(-96,-9),(96,-9),(56,15),(-56,15)],8,close=True,fill=(1,1,1,1),j=1)
def kitchen(p,t,shelf=True,door=False,win=True):
    rect(p,WALL,0,0,W,H); 
    for i in range(12): rect(p,(.95,.85,.68),i*100+20,0,34,1500)
    rect(p,(.90,.80,.70),0,1500,W,420); p.seg((-10,1500),(1090,1500),12)
    for y in(1590,1720,1880): p.seg((-10,y),(1090,y),5,(.72,.60,.50),1)
    for i in range(-4,9): p.seg((540+(i-2)*150,1504),(540+(i-2)*330,1920),5,(.72,.60,.50),1)
    if win:
        box(p,80,640,250,260,(*SKY,1)); p.circ(150,715,34,7,fill=YEL); p.seg((205,640),(205,900),7); p.seg((80,770),(330,770),7)
    if shelf: shelfd(p,790,800)
    if door:
        poly(p,[(110,960),(390,960),(390,1500),(110,1500)],(.80,.92,.98,1),11); poly(p,[(114,1400),(250,1385),(386,1420),(386,1495),(114,1495)],(*GRASS,1),6)
        poly(p,[(110,960),(20,920),(20,1555),(110,1500)],(*WOOD[:3],1)); p.circ(42,1240,9,6,fill=YEL)
def jar(p,x,y,col,r=0):
    with at(p,x,y,1,r): box(p,-32,-84,64,84,(*col,1),8); box(p,-36,-104,72,22,(.95,.95,.92,1),7)
def shelfd(p,x,y): 
    box(p,x-170,y,340,22,WOOD); p.seg((x-120,y+24),(x-120,y+70),9); p.seg((x+120,y+24),(x+120,y+70),9)
    for i,c in enumerate(((.85,.45,.35),(.55,.72,.50),(.95,.80,.45))): jar(p,x-100+i*100,y-4,c)
def table(p,x=540,y=1230): 
    for q in(-1,1): p.seg((x+q*230,y+20),(x+q*230,1500),17,WOOD[:3]); p.seg((x+q*230-8,y+20),(x+q*230-8,1500),4)
    box(p,x-290,y,580,30,WOOD)
def Y(x): return 1590-330*((x-540)/540)**2
def ang(x): return math.atan(-660*(x-540)/540**2)
def ground(p):
    P=[(x,Y(x)) for x in range(-60,1141,60)]; p.line(P+[(1200,2000),(-120,2000)],12,(.36,.52,.28),1.5,True,(*GRASS,1))
def valley(p,t,clouds=True):
    rect(p,SKY,0,0,W,H)
    for i in range(3*clouds): cloud(p,(180+i*430+t*14)%1400-120,[590,740,560][i],[.8,1,.7][i])
    for x,h,col in((20,250,(.95,.80,.70)),(190,190,(.85,.87,.95)),(730,200,(.96,.90,.72)),(900,270,(.88,.93,.82))):
        b=Y(x+75)+70; poly(p,[(x,b),(x,b-h-60),(x+150,b-h-60),(x+150,b)],(*col,1),7); poly(p,[(x-18,b-h-56),(x+75,b-h-140),(x+168,b-h-56)],(.78,.42,.34,1),7); box(p,x+50,b-h-20,48,50,(.75,.90,.97,1),6)
    ground(p)
    for i in range(14): g=random.Random(i); x,y=g.uniform(20,1060),g.uniform(1690,1900); p.line([(x-12,y-24),(x,y),(x+12,y-26)],6,(.40,.58,.32),1)
def onhill(p,x,sc=1,extra=0): return at(p,x,Y(x),sc,ang(x)+extra)
def dave(p,face,t,hands,feet=((-32,335),(32,335)),wear=0,sl=(1,1),lift=335):
    """feet at 0,0"""
    with at(p,0,-lift):
        person(p,face,t,hands,feet,wear=wear)
        for k,f in enumerate(feet):
            if sl[k]: slipper(p,f[0]+6,f[1]-2)
def car(p):
    p.line([(-170,-40),(-165,-95),(-95,-105),(-55,-165),(60,-165),(105,-105),(170,-92),(175,-40)],10,close=True,fill=(.55,.75,.80,1),j=1); box(p,-45,-148,85,44,(.88,.95,.98,1),6)
    for x in(-95,95): p.circ(x,-30,32,10,fill=(.35,.35,.38,1)); p.circ(x,-30,10,5,fill=STEEL)
def goggles(p):
    p.line([(-182,-66),(-110,-74),(-40,-66)],13,(.50,.32,.22),1)
    for s in(-1,1): p.circ(-110+s*34,-62,31,8,fill=(.72,.90,.96,1),col=(.40,.25,.18)); p.circ(-110+s*34-6,-60,5,7,fill=(*INK,1))

def s0(p,t,s):                                   # breakfast, friction goes off
    e=s.at[0]+s.du[0]*.72; q=max(0,t-e); kitchen(p,t)
    dx=520*max(0,q-.75)**2
    p.seg((430,1210),(430,1500),14,WOOD[:3]); p.seg((650,1210),(650,1500),14,WOOD[:3]); box(p,415,1000,250,30,WOOD)
    with at(p,540-dx,985,1.12,-min(.5,dx/500)): person(p,'meh' if q<.15 else 'scream',t,((-105,190),(100,150+18*sin(t*6))) if q<.15 else ((-130,40),(130,20)))
    table(p); a=560*q*q; b=560*max(0,q-.35)**2
    def off(d): x=540+d; o=max(0,x-840); return x,1212+o*1.4,min(1.2,o/160)
    x,y,r=off(b); plate(p,x,y,r); x,y,r=off(a); pancake(p,x,y-(18 if r==0 else 0),r)
    big(p.c,L(s,"FRICTION: OFF","SÜRTÜNME: YOK"),585,86,RED,ss(e,e+.15,t),rot=-.03)
    X=700-t*125
    with at(p,X,1745,.95): p.line([(200,-15),(262,-6),(300,-28)],9,(.55,.40,.28)); cat(p,t); 
    with at(p,X+390,1800,.95,-.35): exting(p)
def run(p,t,face='scream',hands=None):
    f=lambda k:(95*sin(t*17+k),335-62*max(0,cos(t*17+k)))
    g=lambda k:(k*70+60*sin(t*17+(0 if k>0 else pi)),150)
    dave(p,face,t,(g(-1),g(1)),(f(0),f(pi)),wear=1)
def s1(p,t,s):                                   # running on the spot
    kitchen(p,t)
    with at(p,540,1560,1.45,.12): run(p,t)
    for i in range(4): u=(t*3+i/4)%1; p.seg((360-u*190,1545+i*14),(300-u*190,1545+i*14),8,(.55,.48,.42))
    big(p.c,L(s,"0 mph","0 km/sa"),600,120,RED,ss(s.at[1]-.1,s.at[1]+.05,t))
def s2(p,t,s):                                   # close-up: feet slip
    rect(p,WALL,0,0,W,H); rect(p,(.90,.80,.70),0,1420,W,500); p.seg((-10,1420),(1090,1420),14)
    for i in range(5): p.seg((60+i*250,1430),(-60+i*290,1920),6,(.72,.60,.50),1)
    u=(t*1.5)%1; x=700-380*ss(0,.7,u); up=150*sin(pi*ss(.7,1,u)); x=x+380*ss(.7,1,u)
    p.line([(620,520),(640,800),(x-40,1290-up)],64,INK,2); p.line([(620,520),(640,800),(x-40,1290-up)],46,PJ[:3],2)
    slipper(p,x-20,1378-up,0,4.2)
    if u<.7: [p.seg((x+230,1330+i*34),(x+330+i*20,1330+i*34),10,(.55,.48,.42)) for i in range(3)]
    k=s.at[1]
    arrow(p,700,1530,-330)
    big(p.c,L(s,"PUSH","İTME"),1680,120,INK,1,x=540)
    a=ss(k,k+.2,t)
    if a>0: p.seg((330,1700),(330+420*a,1700-90*a),20,RED)
def s3(p,t,s):                                   # screw turns out by itself
    rect(p,WALL,0,0,W,H); p.line([(-40,480),(1120,480),(1120,900),(-40,900)],13,close=True,fill=WOOD,j=1.5)
    for i in range(4): p.line([(-20,560+i*85),(300,550+i*85),(700,572+i*85),(1100,556+i*85)],6,(.50,.33,.20),1)
    d=s.D-.55; q=max(0,t-d); y=150*min(t,d)/d*2.2+1500*q*q; X=540
    p.c.save(); p.c.rectangle(0,902,W,1100); p.c.clip()
    top=640+y; bot=1010+y; poly(p,[(X-34,bot),(X-34,top),(X,top-70),(X+34,top),(X+34,bot)],STEEL,10)
    for i in range(9):
        yy=top+20+((i*42+(t*110)%42)); 
        if yy<bot-6: p.seg((X-52,yy+12),(X+52,yy-12),11)
    p.c.restore(); 
    if q<.02: p.circ(X,902,64,9,fill=(*INK,1),ry=12); p.c.save(); p.c.rectangle(0,902,W,400); p.c.clip(); p.c.set_source_rgba(*STEEL); p.c.rectangle(X-30,902,60,26); p.c.fill(); p.c.restore()
    p.line([(X-120,bot),(X+120,bot),(X+92,bot+58),(X-92,bot+58)],11,close=True,fill=STEEL,j=1)
    w=cos(t*7)*92; p.seg((X+w-0,bot+8),(X+w*.86,bot+50),14)
    if q==0:
        for sd in(-1,1):
            P=[(X+sd*210*cos(a),bot+30+62*sin(a)*sd) for a in(-.7,-.3,.1,.5,.9)]; p.line(P,13,RED); xx,yy=P[-1]; p.seg((xx,yy),(xx+sd*8,yy-sd*48),13,RED); p.seg((xx,yy),(xx+sd*46,yy-sd*4),13,RED)
def s4(p,t,s):                                   # furniture falls apart
    kitchen(p,t,shelf=False); T=[s.at[0]+s.du[0]*k for k in(.12,.45,.76)]
    # chair (front left)
    q=max(0,t-T[0]); f=min(1,q*3.4)**2
    with at(p,350,1690):
        for x,r in((-70,-1.45),(60,1.4)): 
            with at(p,x+f*r*40,-8,1,r*f): p.seg((0,0),(0,-170),18,WOOD[:3])
        with at(p,0,-176+158*f,1,.06*f): box(p,-100,-12,200,26,WOOD)
        with at(p,-85+20*f,-180+170*f,1,-1.45*f): box(p,-12,-210,26,210,WOOD)
    q=max(0,t-T[1]); f=min(1,q*3.2)**2
    for x,r in((-190,-1.4),(190,1.4)):
        with at(p,590+x+r*70*f,1500+60*f,1,r*f): p.seg((0,0),(0,-245),18,WOOD[:3])
    with at(p,590,1240+290*f,1,-.07*f): box(p,-260,0,520,30,WOOD)
    with at(p,590,1240+290*f): plate(p,60,-16-60*max(0,sin(min(pi,q*7))) )
    q=max(0,t-T[2]); f=min(1,q*3)**2
    with at(p,800,800+560*f,1,.5*f*(1-f)+.08*f): box(p,-170,0,340,22,WOOD); p.seg((-120,24),(-120,70),9); p.seg((120,24),(120,70),9); [jar(p,-100+i*100,-4-150*max(0,sin(pi*f))*(i+1)/3,c,.6*f*(i-1)) for i,c in enumerate(((.85,.45,.35),(.55,.72,.50),(.95,.80,.45)))]
    for i in range(12):
        g=random.Random(i); tt=T[i%3]; q=t-tt
        if 0<q<.7: x0=(330,590,800)[i%3]; y0=(1480,1260,820)[i%3]; screwbit(p,x0+g.uniform(-300,300)*q,y0-500*q*g.uniform(.6,1)+1300*q*q,q*12+i)
def screwbit(p,x,y,r):
    with at(p,x,y,1,r): p.seg((0,-18),(0,20),9,(.55,.57,.62)); p.seg((-14,-20),(14,-20),11)
def pile(p,x,y,r):
    if r>.05: 
        for k in range(3): p.line([(x+r*(150-k*30)*cos(a*.9+k),y-r*30*k+r*(40-6*k)*sin(a*.9+k)) for a in range(8)],10,PJ[:3],3,True)
def s5(p,t,s):                                   # pajamas unravel
    kitchen(p,t,shelf=False); a=s.at[0]+.5; w=1-ss(a,s.at[1]+s.du[1]*.75,t); f='meh' if t<s.at[1]-.2 else 'scream'
    hem=72+140*w; sc=1.55; bx,by=480,980; j=14*sin(t*22)*(0<w<1)
    pile(p,860,1640,1-w)
    h=((-70,200),(70,200)) if t<s.at[1]-.2 else ((-54,205),(54,205)) if w<.35 else ((-120,20),(120,20))
    with at(p,bx,by,sc,.03*sin(t*20)*(0<w<1)):
        person(p,f,t,h,wear=w if w<.995 else 1); slipper(p,-26,333); slipper(p,38,333)
    if .01<w<.99: p.line([(bx+36*sc,by+hem*sc),(660,by+hem*sc+50+j),(740,1450-j),(820,1520+j),(860,1610)],9,PJ[:3])
def throwpose(q): return ((-90,150),(60+80*ss(0,.12,q),-60+110*ss(0,.2,q))) if q>0 else ((-90,150),(70,-70))
def s6(p,t,s):                                   # throw the slipper: recoil
    kitchen(p,t,shelf=False,win=False); e=s.at[1]+s.du[1]*.45; q=max(0,t-e); x=430-70*q
    with at(p,x,1590,1.4): 
        hs=((-80,190),(110,60)) if q==0 else ((-110,90),(140,70)); hs=(hs[0],(110-60*ss(e-.35,e-.1,t),60-90*ss(e-.35,e-.1,t))) if q==0 else hs
        dave(p,'meh',t,hs,sl=(1,0))
        if q==0: slipper(p,hs[1][0]+12,hs[1][1]-335-14,-.3)
    if q: slipper(p,x+230+900*q,1200+40*q,q*9)
    if q>.12:
        arrow(p,330,850,-190,INK); 
        if x+230+900*q<1100 or 1: arrow(p,640,850,330)
        big(p.c,L(s,"FAST","HIZLI"),770,84,RED,x=800); big(p.c,L(s,"slooow","yavaaaş"),770,84,INK,x=240 if s.lang=='en' else 250)
def s7(p,t,s):                                   # a minute later, the door
    kitchen(p,t,shelf=False,win=False,door=True); u=t/s.D; x=640-390*ss(0,s.D*.66,t)
    sec=int(8+72*ss(.1,s.D*.62,t)); p.circ(790,770,120,11,fill=(1,1,1,1)); a=sec/60*2*pi-pi/2; p.seg((790,770),(790+85*cos(a),770+85*sin(a)),9,RED); p.circ(790,770,6,8,fill=(*INK,1))
    for i in range(12): b=i*pi/6; p.seg((790+100*cos(b),770+100*sin(b)),(790+108*cos(b),770+108*sin(b)),7,j=.5)
    big(p.c,f"{sec} "+L(s,"sec","sn"),985,80,INK,x=790)
    with at(p,x,1580,1.25): dave(p,'meh',t,((-60,215),(60,215)),sl=(1,0))
def slope(p,t,v=900):
    rect(p,SKY,0,0,W,H)
    for i in range(3): cloud(p,1200-(t*260+i*460)%1500,[560,680,600][i],[.8,1,.7][i])
def s8(p,t,s):                                   # downhill
    slope(p,t)
    with at(p,540,1330,1,.38):
        pass
        rect(p,GRASS,-900,8,1800,1300); p.seg((-900,0),(900,0),12,(.36,.52,.28),1)
        for i in range(3):
            with at(p,900-(t*900+i*600)%1800,-150,1): tree(p)
        for i in range(12): g=random.Random(i); X=900-(t*1100+i*163)%1800; y=g.uniform(60,560); p.seg((X,y),(X+90,y),8,(.45,.63,.36))
        with at(p,150+25*sin(t*3),0,1.15,-.55):                 # Dave leaning back
            dave(p,'scream',t,((-125,-20+15*sin(t*16)),(125,-30+15*sin(t*16+2))),((40,318),(95,290)),sl=(1,0),lift=318)
        k=ss(s.at[1]-.3,s.at[1]+.5,t)
        with at(p,-300-520*(1-k),-95,1.0,.06*sin(t*9)): cow(p,t)
        with at(p,-190-520*(1-k),340,1.25): car(p)
        with at(p,345,350,1.0): big(p.c,L(s,"NO BRAKES","FREN YOK"),0,68,RED,k,x=-20)
def s9(p,t,s):                                   # neighbour
    slope(p,t); e=s.at[1]
    with at(p,540,1480,1,.16):
        rect(p,GRASS,-900,0,1900,1300); p.seg((-900,0),(900,0),12,(.36,.52,.28),1)
        for i in range(12): g=random.Random(i); X=900-(t*1100+i*163)%1800; y=g.uniform(60,360); p.seg((X,y),(X+90,y),8,(.45,.63,.36))
    neighbor(p,280,1130,t*.6,'angry' if t<e else 'meh',1.2,t<e)
    with at(p,790,1520,1.15,-.12+.1*sin(t*3)): dave(p,'meh' if t<e else 'scream',t,((-60,205),(60,205)) if t<e else ((-125,60),(125,60)),sl=(1,0))
    bub(p,440,740,L(s,"DAVE! Was this you?!","DAVE! Sen mi yaptın?!"),ss(.1,.25,t)*(1-ss(e-.15,e-.05,t)),-1,RED); bub(p,640,880,L(s,"I was having breakfast!","Kahvaltı ediyordum!"),ss(e,e+.12,t),1)
def s10(p,t,s):                                  # to and fro in the valley
    valley(p,t); m=540-165*cos(1.65*pi*t/s.D)
    with onhill(p,m-300,.85): 
        with at(p,0,-100): cow(p,t)
    with onhill(p,m+305,.78): 
        neighbor(p,0,-262,t*.3,'angry',1.1,False)
    with onhill(p,m,.95): dave(p,'scream',t,((-115,-10+12*sin(t*14)),(115,-20+12*sin(t*14+2))),sl=(1,0))
def s11(p,t,s):                                  # last slipper comes back
    valley(p,t); e=s.at[0]+s.du[0]*.75; T=1.5; q=t-e; hit=e+T; x=540-(26*q if q>0 else 0)
    with onhill(p,x,1.45): 
        hs=((-80,190),(110,40)) if q<0 else ((-90,150),(130,70)) if t<hit else ((-120,20),(120,20))
        dave(p,'meh' if t<hit else 'scream',t,hs,sl=(0,0))
        if q<0: slipper(p,122,40-335-14,-.3)
    if q>=0:
        if t<hit: k=q/T; X=x+190+330*sin(pi*k); h=170*max(0,1-k*4)+(230*max(0,(k-.9)/.1)); slipper(p,X,Y(X)-22-h,ang(X),1.4)
        else:
            z=t-hit; slipper(p,x+100+260*z,1130-240*z+900*z*z,z*8,1.4)
            if z<.35: [p.seg((x+85+60*cos(a),1110+60*sin(a)),(x+85+115*cos(a),1110+115*sin(a)),12,RED) for a in(-1.4,-.7,0,.7,1.4)]
def plume(p,t,x,y):
    for i in range(9): u=(t*2.4+i/9)%1; g=random.Random(i); r=26+80*u; p.c.set_source_rgba(1,1,1,.92*(1-u*.8)); p.c.arc(x+u*430,y+g.uniform(-50,50)*u,r,0,7); p.c.fill_preserve(); p.c.set_source_rgba(.6,.68,.74,.8*(1-u)); p.c.set_line_width(6); p.c.stroke()
def s12(p,t,s):                                  # the cat's rocket
    valley(p,t); go=s.D-.75; q=max(0,t-go)
    with onhill(p,250,1.0): dave(p,'meh',t,((-60,205),(60,205)),sl=(0,0))
    x=640+900*(1-ss(0,.9,t))-1500*q*q; y=790+14*sin(t*5)-200*q*q
    with at(p,x,y,1.15,.08+.03*sin(t*6)):
        plume(p,t,215,102)
        with at(p,-10,100,1.05,pi/2): exting(p,0)
        cat(p,t); goggles(p); p.line([(-50,-10),(20,-30+8*sin(t*18)),(90,-62+14*sin(t*18+1))],15,RED)
def s13(p,t,s):
    valley(p,t,False); x=540+330*sin(t*2.1)
    with onhill(p,x,1.2): dave(p,'scream',t,((-115,-10+12*sin(t*14)),(115,-20+12*sin(t*14+2))),sl=(0,0))
    endcard(p,t,s.lang)
S=[
 Scene([('N',"Dave is having breakfast. Then friction disappears.","Dave kahvaltı ediyor. Birden sürtünme yok oluyor."),('DAVE',"My pancake!","Krepim!")],s0,gap=.55,music='calm'),
 Scene([('N',"So he runs.","Hemen koşuyor."),('N',"He goes nowhere.","Ama yerinde sayıyor.")],s1,music='chase'),
 Scene([('N',"To walk, you push the floor back.","Yürürken yeri geriye itersin."),('N',"But now, his feet just slip.","Ama şimdi ayakları kayıyor.")],s2,music='chase'),
 Scene([('N',"Friction also keeps screws in place.","Vidaları da yerinde sürtünme tutar.")],s3,gap=.6,music='bounce'),
 Scene([('N',"Goodbye, chair. Goodbye, table. Goodbye, shelf.","Elveda sandalye. Elveda masa. Elveda raf.")],s4,gap=.5,music='bounce'),
 Scene([('N',"And it holds threads together.","İplikleri bir arada tutan da o."),('DAVE',"No! Not the pajamas!","Hayır! Pijamam olmaz!")],s5,gap=.6,music='bounce'),
 Scene([('N',"There is one way to move.","Hareket etmenin bir yolu var."),('N',"Throw something, and you drift the other way.","Bir şey fırlat, ters yöne kayarsın.")],s6,gap=.6,music='bounce'),
 Scene([('N',"About a minute later, he reaches the door.","Bir dakika kadar sonra kapıda."),('DAVE',"Finally!","Sonunda!")],s7,music='calm'),
 Scene([('N',"Outside, there's a hill.","Dışarıda bir yokuş var."),('N',"And nobody has brakes.","Ve kimsenin freni tutmuyor.")],s8,music='chase'),
 Scene([('NEIGHBOR',"Dave! Was this you?!","Dave! Bunu sen mi yaptın?"),('DAVE',"I was having breakfast!","Ben kahvaltı ediyordum!")],s9,gap=.4,cap=False,music='chase'),
 Scene([('N',"They all slide down. Then up. Then down again.","Hepsi aşağı kayıyor. Sonra yukarı. Yine aşağı.")],s10,gap=.4,music='chase'),
 Scene([('N',"Dave has one slipper left.","Tek bir terliği kaldı."),],s11,gap=1.9,music='bounce'),
 Scene([('N',"And the cat? She packed a rocket.","Peki ya kedi? O yanına roket almıştı.")],s12,gap=.85,music='bounce'),
 Scene([('N',"Poor Dave. What should go wrong tomorrow?","Zavallı Dave. Yarın başına ne gelsin?")],s13,gap=1.5,music='calm')]
E0=lambda s:s.at[0]+s.du[0]*.72; HIT=lambda s:s.at[0]+s.du[0]*.75
Episode(3,S,[(0,E0,'pop'),(0,lambda s:E0(s)+.85,'whoosh'),(1,0,'whoosh'),(1,lambda s:s.at[1]-.1,'pop'),(2,.1,'screech'),(2,lambda s:s.at[1],'pop'),(3,lambda s:s.D-.55,'whoosh'),
 (4,lambda s:s.at[0]+s.du[0]*.12+.25,'crash'),(4,lambda s:s.at[0]+s.du[0]*.45+.28,'crash'),(4,lambda s:s.at[0]+s.du[0]*.76+.3,'crash'),(5,.5,'whoosh'),(5,lambda s:s.at[1]+s.du[1]*.75,'pop'),
 (6,lambda s:s.at[1]+s.du[1]*.45,'whoosh'),(7,lambda s:s.at[1]-.15,'ding'),(8,0,'wind'),(8,lambda s:s.at[1]-.2,'screech'),(9,0,'thud'),(10,0,'wind'),(11,HIT,'whoosh'),(11,lambda s:HIT(s)+1.5,'thud'),(12,0,'whoosh'),(12,lambda s:s.D-.75,'whoosh'),(13,0,'thud'),(13,.95,'pop')]).main()
