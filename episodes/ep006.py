"""Episode 6: a whale swallows Dave.
Sources: National Geographic and BBC Discover Wildlife (a humpback's throat is about as big as a fist; National Geographic, IFLScience, Smithsonian: only the sperm whale's is wide enough for a person);
Smithsonian, IFLScience, Sciencing (four stomach chambers, no air, dark); McGill OSS, Natural History Museum (squid beaks are not digested, a waxy mass can form around them = ambergris);
Smithsonian, McGill OSS (leaves at the rear end, washes up on beaches, high price, used in perfume)."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','kit'))
from stil2 import *
T_=lambda s,e,t:e if s.lang=='en' else t
R=random.Random; HB=(.27,.36,.50); HB2=(.80,.85,.89); SP=(.42,.43,.50); WAX=(.90,.82,.60)
def poly(p,P,col,lw=9):
    c=p.c; c.new_path(); [c.line_to(*q) for q in P]; c.close_path(); c.set_source_rgba(*(col if len(col)==4 else (*col,1))); c.fill_preserve()
    if lw: c.set_source_rgb(*INK); c.set_line_width(lw); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    c.new_path()
# ---------- Dave and his float ----------
def simit(p,t,on):
    W_=(.98,.97,1)
    if not on: ell(p,0,262,176,54,W_,9); ell(p,0,256,112,26,(.72,.70,.80),7); return
    shape(p,[(-178,252),(-120,292),(0,306),(120,292),(178,252),(184,300),(120,352),(0,368),(-120,352),(-184,300)],W_,9,.28)
    for x,cl in((-110,(.98,.45,.60)),(-36,(1,.80,.30)),(40,(.40,.78,.95))): p.line([(x,298+abs(x)*-.03),(x+6,352-abs(x)*.05)],20,cl,0)
    with at(p,168,240,1,.10*sin(t*4)):
        shape(p,[(-36,50),(-30,-40),(-6,-104),(50,-112),(74,-74),(112,-52),(112,-16),(66,-10),(38,0),(40,56)],W_,9,.2)
        poly(p,[(16,-108),(50,-112),(52,-190)],(1,.80,.30),8); p.seg((26,-130),(46,-136),5); 
        for a,b,cl in((-14,-92,(.98,.45,.60)),(-32,-50,(.60,.50,.95)),(-38,-4,(.40,.78,.95))): ell(p,a,b,24,26,cl,7)
        ell(p,48,-70,8,11,INK); ell(p,94,-38,4,5,INK)
def yuzer(p,t,x,y,sc=1,f='smile',look=(0,0),hands=((-170,120),(170,90)),feet=((-50,510),(50,510)),rot=0,wet=0,tint=None,ring=True,k=2):
    with at(p,x,y,sc,rot):
        if ring: simit(p,t,0)
        dave(p,t,0,0,1,f,look,hands,feet,'shorts',wet,0,tint,k=k)
        if ring: simit(p,t,1)
# ---------- places ----------
def gok(p,t,hz=1060):
    c=p.c; c.rectangle(-1200,-1600,3500,4600); lg(c,0,-500,0,hz,(0,(.16,.48,.86)),(.6,(.50,.80,.96)),(1,(1,.93,.78))); c.fill()
    rg(c,880,300,640,(0,(1,.98,.80,.95)),(.18,(1,.95,.65,.6)),(1,(1,.9,.6,0))); c.paint(); [cloud(p,(i*470+t*30)%2500-700,(520,250,700,90,820)[i%5],(1.5,1.1,.9,1.7,.7)[i%5],.95) for i in range(6)]
def deniz(p,t,hz=1060,front=False):
    c=p.c
    if not front:
        c.rectangle(-1200,hz,3500,2200); lg(c,0,hz,0,hz+900,(0,(.35,.74,.84)),(.3,(.10,.50,.72)),(1,(.04,.22,.46))); c.fill(); p.seg((-1200,hz),(2300,hz),8)
        for i in range(34):
            g=R(i); u=g.random()**1.5; y=hz+22+u*700; x=(g.uniform(0,3000)+t*70*(.4+u))%3000-1000; q=.5+u*1.6; p.line([(x,y),(x+34*q,y-10*q),(x+70*q,y)],5+6*u,(.80,.95,.98),.6)
def dalga(p,t,y,col=(.10,.46,.70),n=0):
    """front wave that hides what is below the water"""
    P=[(-1200+i*100,y+26*sin(i*1.1+t*3+n)) for i in range(36)]; c=p.c; path(c,P,False); c.line_to(2300,y+1800); c.line_to(-1200,y+1800); c.close_path(); lg(c,0,y,0,y+700,(0,col),(1,(.03,.18,.40))); c.fill(); p.line(P,24,(1,1,1),0); p.line([(a,b-14) for a,b in P],8)
    for i in range(12): g=R(i+n*9); x=(g.uniform(0,2400)+t*90)%2400-700; yy=y+g.uniform(80,420); p.line([(x,yy),(x+50,yy-14),(x+100,yy)],9,(.55,.84,.94),.6)
def sualti(p,t,deep=0):
    c=p.c; c.rectangle(-1200,-1200,3500,4600); m=lambda a,b:tuple(lerp(u,v,deep) for u,v in zip(a,b)); lg(c,0,-100,0,2000,(0,m((.45,.86,.92),(.16,.46,.66))),(.5,m((.12,.52,.74),(.06,.24,.46))),(1,m((.03,.18,.38),(.02,.07,.20)))); c.fill()
    for i in range(6): x=-300+i*330+40*sin(t+i); poly(p,[(x,-300),(x+130,-300),(x-240,2200),(x-560,2200)],(1,1,1,.08),0)
    for i in range(26): g=R(i); u=(g.random()+t*g.uniform(.10,.3))%1; r=g.uniform(6,22); ell(p,g.uniform(-300,1400)+20*sin(t*3+i),2100-2300*u,r,r,(.85,.97,1,.30),4)
def kayik(p,t,x,y,sc=1,flip=1,look=(0,0),cap=False):
    """the cat in a rowing boat with an empty perfume bottle"""
    with at(p,x,y+10*sin(t*2.4),sc,.04*sin(t*2)):
        kedi(p,t,-10,-250,.92,arms=((-90,190),(110,60)),flip=flip,look=look,legs=False)
        with at(p,96*flip,-236,.5): sise(p,t,0,0,None)
        shape(p,[(-250,-60),(250,-70),(190,70),(-180,74)],(.80,.42,.26),11,.3); p.line([(-236,-16),(0,-4),(232,-22)],9,(1,.86,.62),0)
def sise(p,t,x,y,ic,sc=1,lab=None):
    """perfume bottle 300 x 380, bottom at y+190; ic() draws what is inside"""
    c=p.c
    with at(p,x,y,sc):
        poly(p,[(-46,-256),(46,-256),(46,-180),(-46,-180)],(1,.80,.30),9); ell(p,0,-290,60,48,(.96,.48,.62),9); ell(p,-18,-304,16,11,(1,1,1,.7))
        P=[(-150,-150),(-110,-186),(110,-186),(150,-150),(160,150),(120,190),(-120,190),(-160,150)]
        poly(p,P,(.97,.84,.93),0)
        if ic: c.save(); [c.line_to(*q) for q in P]; c.clip(); ic(); c.restore(); c.new_path()
        poly(p,P,(1,.80,.92,.22),11); p.seg((-122,-130),(-126,40),14,(1,1,1),0); p.seg((-122,76),(-120,100),14,(1,1,1),0)
        if lab: poly(p,[(-118,92),(118,92),(118,164),(-118,164)],(1,.97,.88),7); big(c,lab,139,29,INK,x=0,out=False)
# ---------- whales ----------
def kambur(p,t,o=1,f='acik',ic=None,eye=(0,0)):
    """humpback, mouth to the viewer, mouth centre 0,0, half width 400. o: open 0..1, ic: draws what is in the mouth"""
    c=p.c; h=70+300*o
    for q in(-1,1): shape(p,[(q*330,330),(q*560,300+40*sin(t*4)),(q*820,90+70*sin(t*4)),(q*800,190+60*sin(t*4)),(q*560,470),(q*330,560)],HB2,12,.2)
    shape(p,[(-330,160),(-420,520),(-400,1500),(400,1500),(420,520),(330,160)],HB,13,.3)
    U=[(-410,40),(-400,-h*.7-30),(-260,-h-190),(0,-h-260),(260,-h-190),(400,-h*.7-30),(410,40)]; shape(p,U,HB,13,.25)
    for a,b in((-210,-90),(-90,-170),(90,-170),(210,-90),(0,-110),(-130,-60),(130,-60)): ell(p,a,-h+b+10,26,20,(.38,.48,.62),7)
    Lw=[(-430,0),(-440,200+h*.3),(-310,h+290),(0,h+380),(310,h+290),(440,200+h*.3),(430,0),(0,h*.6)]; shape(p,Lw,HB2,13,.28)
    for i in range(-4,5): x=i*84; p.line([(x*.96,h*.72+70-abs(i)*26),(x*1.0,h+150-abs(i)*12),(x*.72,h+330-abs(i)*26)],8,(.52,.58,.68),.6)
    M=[(-372,0),(-330,-h*.72),(-170,-h),(0,-h*1.04),(170,-h),(330,-h*.72),(372,0),(330,h*.74),(170,h*1.0),(0,h*1.06),(-170,h*1.0),(-330,h*.74)]
    path(c,M); c.save(); c.clip_preserve(); rg(c,0,0,420,(0,(.20,.03,.08)),(.5,(.55,.14,.20)),(1,(.86,.38,.40))); c.fill()
    ell(p,0,h*.95,300,h*.55,(.96,.50,.52),10); p.seg((0,h*.50),(0,h*1.1),8,(.75,.30,.34)); c.restore(); c.new_path()
    if o>.3:
        for i in range(-13,14): x=i*25; top=-h*(1.02-.0016*(abs(i)**2)); poly(p,[(x-12,top-6),(x+12,top-6),(x+10,top+(96+10*(i%2))*o),(x-8,top+(104-10*(i%2))*o)],(.93,.87,.68) if i%2 else (.84,.76,.55),5)
    if ic:
        c.save(); c.new_path(); c.rectangle(-700,-1600,1400,1600); c.new_sub_path(); c.save(); c.scale(368,h*1.04); c.arc(0,0,1,0,2*pi); c.restore(); c.clip(); ic(); c.restore(); c.new_path()
    c.save(); c.rectangle(-700,h*.20,1400,1500); c.clip(); path(c,M); c.set_source_rgb(*INK); c.set_line_width(64); c.stroke(); path(c,M); c.set_source_rgb(.90,.93,.95); c.set_line_width(42); c.stroke(); c.restore(); path(c,M) if o>.3 else None; c.set_source_rgb(*INK); c.set_line_width(5 if o>.3 else 0.1); c.stroke()
    for q in(-1,1):
        ell(p,q*392,-62,48,52,(1,1,1),10); ell(p,q*392+eye[0]*14,-62+eye[1]*16,20,24,INK); ell(p,q*392+eye[0]*14+7,-72+eye[1]*16,7,7,(1,1,1)); p.line([(q*340,-142),(q*392,-150-20*o),(q*446,-126)],15,INK,.6)
def isper(p,t,o=0,bulge=None,f='smile',look=0):
    """sperm whale from the side, nose at -760, tail at +900, back at -230, belly +210"""
    c=p.c; k=18*sin(t*3)
    shape(p,[(640,-40),(860,-60+k),(1010,-230+k*3),(1090,-220+k*3),(1010,-20+k*2),(1080,170+k*3),(1000,180+k*3),(860,50+k),(640,80)],SP,13,.3)
    a=.06+.50*o
    with at(p,-330,120,1,-a): # lower jaw
        shape(p,[(30,-20),(-120,0),(-360,-8),(-390,20),(-350,44),(-120,70),(40,80)],(.72,.72,.78),12,.2)
        for i in range(8): poly(p,[(-360+i*40,0),(-338+i*40,0),(-349+i*40,-44)],(1,1,.94),6)
    if o>.1: poly(p,[(-700,104),(-320,90),(-330+(-380)*cos(a),120+380*sin(a)-10)],(.60,.16,.22),0)
    B=[(-760,-130),(-690,-230),(-400,-262),(0,-240),(340,-190),(640,-90),(720,0),(640,90),(340,190),(0,214),(-280,190),(-330,112),(-700,110),(-762,30)]
    if bulge is not None: B=[(x,y+(70*math.exp(-((x-bulge)/170)**2) if y>150 else -56*math.exp(-((x-bulge)/170)**2) if y<-150 else 0)) for x,y in B]
    shape(p,B,SP,13,.10); lg(c,0,-260,0,220,(0,(1,1,1,.14)),(.5,(1,1,1,0)),(1,(.05,.05,.2,.40))); path(c,B); c.fill()
    for i in range(7): p.line([(40+i*90,-120+i*14),(80+i*90,-112+i*12),(118+i*84,-122+i*16)],7,(.32,.33,.40),.5)
    p.line([(-690,110),(-330,112),(-250,70)],12); [p.line([(-640+i*100,-60-i*22),(-600+i*100,-20-i*18),(-620+i*100,20-i*16)],6,(.58,.59,.66),.5) for i in range(3)]
    shape(p,[(-130,110),(-40,120),(60,270+k),(0,300+k),(-90,230)],(.36,.37,.44),11,.25)
    x,y=-225,-10; ell(p,x,y,44,48,(1,1,1),9)
    if f=='sik': ell(p,x,y,44,48,SP,9); p.line([(x-34,y-8),(x,y+10),(x+34,y-8)],9)
    else: ell(p,x+12*look,y+4,18,22,INK); ell(p,x+12*look+7,y-5,6,6,(1,1,1))
    p.line([(x-44,y-76),(x,y-88),(x+46,y-70)],13,INK,.6); ell(p,x+40,y+78,34,20,(.95,.55,.55,.45))
def puskur(p,x,y,t,h=300):
    for i in range(12): u=(t*1.6+i/12)%1; g=R(i); ell(p,x+g.uniform(-1,1)*130*u,y-h*u,16+34*u,16+34*u,(.92,.98,1,.8*(1-u)))
# ---------- inside ----------
def mide(p,t,no=1,light=(540,1000)):
    c=p.c; c.rectangle(-1200,-1200,3500,4600); lg(c,0,0,0,1900,(0,(.34,.08,.18)),(.5,(.66,.22,.30)),(1,(.30,.07,.16))); c.fill()
    for i in range(-3,13):       # folds
        x=i*130-100; d=26*sin(t*1.6+i); P=[(x+d,-300),(x+40-d,300),(x-10+d,800),(x+30,1420)]; p.line(P,54,(.48,.13,.22),0); p.line([(a-16,b) for a,b in P],14,(.84,.40,.44),0)
    rg(c,*light,760,(0,(1,.86,.60,.62)),(.5,(1,.60,.40,.22)),(1,(1,.5,.3,0))); c.paint()
    F=[(-1200+i*120,1480+18*sin(i*1.7+t*2)) for i in range(30)]; path(c,F,False); c.line_to(2300,3200); c.line_to(-1200,3200); c.close_path(); lg(c,0,1480,0,2000,(0,(.72,.66,.28)),(1,(.36,.28,.14))); c.fill(); p.line(F,11)
    for i in range(12): g=R(i+4); u=(t*.6+g.random())%1; ell(p,g.uniform(-200,1280),1540+g.uniform(0,360),20*sin(u*pi)+2,12*sin(u*pi)+2,(.90,.86,.45,.9),5)
def gaga(p,x,y,s=1,r=0):
    """squid beak"""
    with at(p,x,y,s,r):
        shape(p,[(-50,-10),(-30,-56),(20,-60),(66,-26),(84,30),(40,6),(10,20),(-30,40)],(.30,.16,.12),8,.3); shape(p,[(-44,30),(-4,26),(36,24),(56,42),(10,66),(-34,62)],(.50,.28,.18),8,.3); p.line([(-22,-36),(14,-42),(44,-20)],6,(.78,.56,.44),0)
def lamba(p,x,y,s=1):
    """the cat's head lamp"""
    with at(p,x,y,s): p.line([(-92,10),(0,-10),(92,10)],20,(.90,.30,.28),0); ell(p,0,-8,34,32,(.35,.35,.42),8); ell(p,0,-8,22,21,(1,.97,.70)); rg(p.c,0,-8,150,(0,(1,1,.8,.9)),(1,(1,1,.7,0))); p.c.arc(0,-8,150,0,7); p.c.fill()
def tup(p,x,y,s=1):
    """air tank on the cat's back"""
    with at(p,x,y,s): shape(p,[(-40,-90),(0,-112),(40,-90),(42,110),(-42,110)],(.98,.76,.24),9,.3); rect(p,(.35,.35,.42),-16,-136,32,30)
def maske(p,x,y,s=1):
    with at(p,x,y,s): shape(p,[(-34,-20),(34,-20),(40,16),(0,40),(-40,16)],(.28,.30,.38),8,.2); p.line([(36,10),(110,30),(130,110)],15); p.line([(36,10),(110,30),(130,110)],6,(.5,.52,.6),0)
def mumtop(p,t,x,y,r,f='uz',look=(0,0),q=1,hands=True,clip=False):
    """wax ball with Dave's head on top; q: how much is wrapped"""
    with at(p,x,y,r/200):
        if hands:
            for z in(-1,1): h=(z*(262+10*sin(t*9)),-70+30*sin(t*9+z)); limb(p,[(z*150,40),(z*220,10),h],DSK,30); ell(p,*h,25,24,DSK,8)
        for z in(-1,1): limb(p,[(z*60,170),(z*66,240)],DSK,32); ayak(p,z*66,250,DSK)
        shape(p,[(200*cos(i*pi/7)*(1+.06*sin(i*2.4)),10+196*sin(i*pi/7)*(1+.05*cos(i*3.1))) for i in range(14)],WAX,12,.34)
        for a,b,rr in((-90,-30,22),(70,90,30),(-40,120,18),(120,-20,16)): ell(p,a,b,rr,rr*.7,(.80,.68,.42))
        ell(p,-96,-86,46,24,(1,1,.9,.7)); gaga(p,110,-60,.62,.5); gaga(p,-120,70,.62,-2.3); gaga(p,30,70,.56,1.2)
        with at(p,0,-226): davebas(p,t,DSK,f,look,0,False,2)
        shape(p,[(-104,-150),(-60,-136),(0,-130),(60,-136),(104,-150),(96,-84),(40,-104),(6,-70),(-34,-104),(-94,-84)],(.96,.90,.70),9,.2)
# ---------- scenes ----------
def damlalar(p,t,x,y,n=18,v=620,sd=0):
    for i in range(n): g=R(i+sd); a=-pi*g.uniform(.05,.95); q=(t*1.1+g.random()*.5)%1; ell(p,x+v*g.uniform(.5,1)*cos(a)*q,y+v*g.uniform(.7,1.3)*sin(a)*q+620*q*q,13,17,(.80,.95,1,1-q*.7),5)
def s0(p,t,s):
    B=w(s,T_(s,'Well','Yani'))-.06
    if t<B:
        q=t/B; o=1.0 if q<.72 else lerp(1,.35,ss(.72,1,q))
        with cam(p,540,1040,lerp(1.06,1.30,q),.02*sin(t*4),6,t):
            gok(p,t); deniz(p,t,1240)
            with at(p,540,1060,1.12): kambur(p,t,o,eye=(.3,.6),ic=lambda:yuzer(p,t,0,-60+70*q,.80-.10*q,'bagir',(0,1),((-200,-70+50*sin(t*26)),(200,-70-50*sin(t*26))),((-90,500),(90,500)),.12*sin(t*9),3))
            damlalar(p,t+.3,540,1500); dalga(p,t,1720)
    else:
        q=(t-B)/(s.D-B); ch=1+.03*sin(t*24)
        with cam(p,560,1110,lerp(.96,1.04,q),0,2,t):
            gok(p,t); deniz(p,t,1180)
            with at(p,430,1120,.80*ch): 
                def bac():
                    for z in(-1,1): a=.35*sin(t*20+z); limb(p,[(z*40,40),(z*70+40*a,-90),(z*90+120*a,-210)],DSK,40); ayak(p,z*90+120*a,-216,DSK,1.1)
                kambur(p,t,.0,ic=bac,eye=(.8*sin(t*5),-.8))
            dalga(p,t,1560); kayik(p,t,lerp(1040,880,q),1640,.72,-1); dalga(p,t,1700,(.06,.38,.62),3)
        yazi(p,T_(s,"?!","?!"),560,640,190,(t-B-.15)/.15,rot=.08)
    vig(p,.28)
def agiz(p,t):
    """the inside of the humpback's mouth, throat hole at 540,930"""
    c=p.c; c.rectangle(-1200,-1200,3500,4600); rg(c,540,930,1100,(0,(.46,.10,.16)),(.35,(.80,.30,.34)),(1,(.98,.58,.56))); c.fill()
    for i in range(7): r=300+i*150; c.new_path(); c.save(); c.translate(540,930); c.scale(1,.86); c.arc(0,0,r,pi*1.02,pi*1.98); c.restore(); c.set_source_rgba(.60,.16,.22,.55); c.set_line_width(20); c.stroke()
    for z in(-1,1):
        for i in range(9): x=540+z*(330+i*62); y=560-i*16; poly(p,[(x-30,y-700),(x+30,y-700),(x+16,y+430+i*60),(x-10,y+430+i*60)],(.96,.91,.74) if i%2 else (.88,.80,.60),7)
    shape(p,[(-200,2200),(40,1500),(330,1300),(540,1270),(750,1300),(1040,1500),(1280,2200)],(.97,.46,.50),14,.2); p.line([(540,1290),(530,1500),(550,1900)],14,(.78,.28,.34),0)
    for i in range(16): g=R(i); ell(p,g.uniform(150,930),g.uniform(1450,1900),18,11,(1,.70,.70,.8))
def s1(p,t,s):
    A=w(s,T_(s,'size','yumruk'))-.15; B=w(s,T_(s,'Dave','Dave'))-.06; c=p.c
    if t<A:
        q=t/A
        with cam(p,540,1060,lerp(1.0,1.12,q),.02*sin(t*3)):
            agiz(p,t); ell(p,540,930,74,80,(.14,.02,.05),13); ell(p,540,930,98,104,(.0,0,0,0),0); ell(p,540,1470,210,40,(.45,.08,.14,.35))
            yuzer(p,t,300,1000,.72,'ne',(1,-.3),((-170,120),(170,160)),wet=2)
        for i in range(3): yazi(p,"!",700+i*0,0,1,0)
    elif t<B:
        q=(t-A)/(B-A)
        with cam(p,560,930,lerp(1.75,1.95,q)):
            agiz(p,t); ell(p,540,930,82,88,(.14,.02,.05),13)
            x=lerp(900,712,back(min(1,(t-A)/.25))); limb(p,[(1100,1250),(930,1130),(x+30,970)],DSK,64)
            shape(p,[(x-74,876),(x-30,856),(x+20,856),(x+66,880),(x+78,940),(x+56,1000),(x-20,1010),(x-70,986),(x-84,930)],DSK,10,.25); [p.line([(x-72+i*6,900+i*26),(x-30+i*4,896+i*27),(x-12,902+i*26)],7) for i in range(4)]; p.line([(x+54,900),(x+10,930),(x+16,966)],8)
        yazi(p,"=",628,760,150,(t-A-.2)/.15,(1,1,1))
    else:
        q=(t-B)/(s.D-B)
        c.rectangle(0,0,W,H); rg(c,540,1040,1000,(0,(.60,.18,.24)),(.5,(.34,.07,.13)),(1,(.10,.01,.04))); c.fill()
        with cam(p,540,1040,lerp(1.0,1.14,q),.03*sin(t*9),5,t):
            for i in range(6): r=900-i*92; shape(p,[(540+r*(1+.04*sin(a_*3+t*6+i))*cos(a_),1040+r*(1+.04*cos(a_*2+t*5))*sin(a_)) for a_ in [k*pi/8 for k in range(16)]],(.40+.07*i,.10+.03*i,.16+.03*i),10)
            m=1+.04*sin(t*16); ell(p,540,1040,300,300,(.10,.01,.04),0)
            with at(p,540,1046,2.5): c.scale(.94*m,1.06/m); davebas(p,t,DSK,'sik',(0,0),3,False,2)
            for a in range(14):
                an=a*pi/7+.05*sin(t*8); x,y=540+318*cos(an),1040+322*sin(an); ell(p,x,y,88,78,(.88,.40,.44),10)
                ell(p,x-18,y-24,26,14,(1,.72,.72,.7))
        yazi(p,T_(s,"STUCK!","SIKIŞTI!"),540,600,150,(t-B-.12)/.15,rot=-.05)
    vig(p,.3)
def s2(p,t,s):
    A=w(s,T_(s,'spits','tükürür'))-.05; B=s.at[1]-.15
    if t<A:
        q=t/A
        with cam(p,540,1060,lerp(1.15,1.3,q),0,5,t):
            gok(p,t); deniz(p,t,1240)
            with at(p,540,1060,1.0): p.c.scale(1+.10*q+.02*sin(t*30),1); kambur(p,t,-.19,eye=(0,1))
            dalga(p,t,1640)
    elif t<B:
        q=(t-A)/(B-A)
        with cam(p,540,lerp(960,900,q),.92,0,8*(1-q),t):
            gok(p,t); deniz(p,t,1420)
            with at(p,420,1470,.66): kambur(p,t,.35,eye=(.4,-1))
            for i in range(30): u=(t*2.2+i/30)%1; g=R(i); ell(p,420+430*u+g.uniform(-60,60)*(.3+u),1440-900*u+340*u*u,20+34*u,20+34*u,(.80,.94,1,.85),6 if i%3==0 else 0)
            yuzer(p,t,lerp(500,800,q),lerp(1180,820,q),lerp(.42,.60,q),'sok',(1,-1),((-180,-60),(180,-60)),((-130,480),(60,510)),lerp(.3,2.2,q))
            dalga(p,t,1740); kayik(p,t,960,1790,.56,-1)
        yazi(p,T_(s,"PTUI!","TÜH!"),330,640,170,(t-A)/.12,rot=-.1)
    else:
        q=(t-B)/(s.D-B); c=p.c
        with cam(p,540,1010,lerp(1.05,1.2,ss(0,1,q)),.05*sin(t*3)):
            gok(p,t,1900)
            for i in range(5): g=R(i+3); cloud(p,g.uniform(-100,1200),(i*420+t*900)%2400-200,g.uniform(1.2,2.2),.9)
            yuzer(p,t,520,960,1.20,'bagir' if t<s.at[1]+s.du[1] else 'smile',(0,-.2),((-215,-60+20*sin(t*12)),(215,-60-20*sin(t*12))),((-130,470),(130,480)),.08*sin(t*5))
        for i in range(8): yy=(i*260+t*2200)%2300-300; p.seg((40+i*140,yy),(40+i*140,yy+170),8,(1,1,1),0)
    vig(p,.25)
def s3(p,t,s):
    A=w(s,T_(s,'That','Onun'))-.06; C=w(s,T_(s,'wide','geniş'))
    if t<A:
        q=t/A; o=lerp(.5,1.15,ss(0,.35,q)) if q<.82 else lerp(1.15,.1,ss(.82,1,q))
        with cam(p,540,1060,lerp(1.0,1.18,q),0,5,t):
            gok(p,t); deniz(p,t,1250)
            e=back(min(1,t/.35))
            damlalar(p,t+.2,560,1560,20,560,7)
            with at(p,740,lerp(2300,1700,e),1.0,1.25): isper(p,t,o,look=-1)
            if q<.9: yuzer(p,t,lerp(300,345,q),lerp(660,1060,q*q),lerp(.60,.46,q),'sok' if q<.4 else 'bagir',(0,1),((-190,-70+40*sin(t*24)),(190,-70-40*sin(t*24))),((-110,470),(110,480)),.15*sin(t*8))
            dalga(p,t,1600); kayik(p,t,190,1720,.58,1,(1,-1))
    else:
        q=(t-A)/(s.D-A)
        with cam(p,560,1060,lerp(.58,.63,q)):
            sualti(p,t,.2); b=lerp(-330,330,ss(.05,.85,q)); 
            for i in range(9): g=R(i+30); x=(g.uniform(0,2000)-t*260)%2200-500; y=g.uniform(1500,1900); shape(p,[(x-46,y),(x,y-22),(x+40,y),(x+70,y-24),(x+70,y+24),(x+40,y),(x,y+22)],(1,.72,.34),7,.2)
            with at(p,520,1090+14*sin(t*2),.92): isper(p,t,0,bulge=b,f='sik' if q>.25 else 'smile')
            kayik(p,t,0,330,.9,1) if 0 else None
        yazi(p,T_(s,"GULP!","GLUP!"),540,640,200,(t-max(A+.1,C-.1))/.15,rot=-.06)
    vig(p,.3)
def harita(p,t,s,F):
    """cutaway: the four stomach chambers"""
    c=p.c; sualti(p,t,.9)
    with at(p,500,1080,1): c.scale(.62,1.12); isper(p,t,0,f='sik')
    poly(p,[(0,0),(W*2,0),(W*2,H*2),(0,H*2)],(.02,.05,.15,.35),0)
    P=((265,1030,128,160),(480,1170,112,118),(665,1010,104,112),(835,1120,88,92))
    for a,b in zip(P,P[1:]): p.line([a[:2],((a[0]+b[0])/2,(a[1]+b[1])/2+40),b[:2]],92); p.line([a[:2],((a[0]+b[0])/2,(a[1]+b[1])/2+40),b[:2]],70,(.96,.56,.56),0)
    p.line([(60,1150),(150,1100),(250,1040)],60); p.line([(56,1152),(150,1100),(250,1040)],40,(.96,.56,.56),0)
    for i,(x,y,a,b) in enumerate(P):
        q=(t-F-.04-.13*i)/.16
        if q<=0: continue
        with at(p,x,y,back(q)):
            m=1+.04*sin(t*6+i); shape(p,[(a*m*cos(k*pi/5),b/m*sin(k*pi/5)) for k in range(10)],((.97,.60,.58),(.95,.50,.54),(.90,.42,.50),(.82,.34,.46))[i],11,.3); ell(p,-a*.4,-b*.55,a*.22,b*.12,(1,1,1,.5))
            if i: yazi(p,str(i+1),0,0,150,1,(1,1,1))
    yuzer(p,t,262,985,.34,'sok',(1,.5),((-190,60),(190,20)),wet=2,ring=True); yazi(p,"1",176,945,90,(t-F-.04)/.16,(1,1,1))
def s4(p,t,s):
    A=w(s,T_(s,'Total','Zifiri')); B=w(s,T_(s,'No','Hava'))-.08; F=w(s,T_(s,'four','Dört'))-.06; c=p.c
    if t<A:
        q=t/A; x,y=lerp(640,760,q),1000-50*sin(t*3)
        with cam(p,540,1080,lerp(1.12,1.2,q)):
            mide(p,t,light=(x,y)); g=cairo.RadialGradient(x,y,160,x,y,820); g.add_color_stop_rgba(0,.05,.01,.08,0); g.add_color_stop_rgba(1,.05,.01,.08,.95)
            yuzer(p,t,330,1090,.86,'sok',(1,-.2),((-150,120),(170,60)),wet=1); c.set_source(g); c.paint()
            rg(c,x,y,300,(0,(.5,1,.95,.75)),(1,(.4,1,.95,0))); c.paint()
            for i in range(5): xx=x-64+i*32; p.line([(xx,y+30),(xx+18*sin(t*6+i),y+110),(xx-14*sin(t*6+i),y+190)],9,(.55,.95,.92),0)
            shape(p,[(x-100,y+34),(x-84,y-50),(x,y-100),(x+84,y-50),(x+100,y+34),(x+50,y+22),(x,y+40),(x-50,y+22)],(.62,.98,.94),9,.15); [ell(p,x+z*30,y-16,8,11,INK) for z in(-1,1)]; p.line([(x-14,y+8),(x,y+14),(x+14,y+8)],6,j=.4)
    elif t<B:
        rect(p,(.05,.01,.04),0,0,W,H); bl=A+.3<t<A+.38
        if not bl: [ell(p,420+z*78,1060,58,68,(1,1,1)) or ell(p,420+z*78+20*sin(t*7),1064,18,21,(.05,.01,.04)) for z in(-1,1)]
        if t>A+.15 and not A+.5<t<A+.56: [ell(p,820+z*36,1120,21,25,(.98,.90,.40)) or ell(p,820+z*36-5,1120,6,18,(.05,.01,.04)) for z in(-1,1)]
    elif t<F:
        q=t-B; z=q/(F-B)
        with cam(p,540,1090,lerp(1.05,1.16,z)):
            mide(p,t,light=(640,1000)); poly(p,[(800,1010),(160,760),(160,1560)],(1,1,.75,.30),0)
            yuzer(p,t,330,1080,.86,'ne',(1,0),((-90,110),(80,110)),tint=(.45,.62,.98,min(.85,.3+z)),wet=3,ring=True)
            for zz_ in(-1,1): ell(p,330+zz_*50,1122,36+5*sin(t*9),32+5*sin(t*9),(.62,.72,.96),8)
            tup(p,900,1250,1.0); kedi(p,t,810,1080,1.04,arms=((-90,190),(80,180)),flip=-1); lamba(p,810,1020,1); maske(p,810,1120,1.0)
            for i in range(5): u=(t*1.2+i/5)%1; ell(p,740-30*sin(u*9),1110-330*u,10+12*u,10+12*u,(.9,1,1,.5),5)
        yazi(p,T_(s,"0% AIR","HAVA: 0"),T_(s,300,300),T_(s,650,650),T_(s,110,110),(q-.1)/.15,(.65,.90,1))
    else:
        with cam(p,540,1060,lerp(1.0,1.08,(t-F)/(s.D-F))): harita(p,t,s,F)
    vig(p,.4)
def s5(p,t,s):
    A=w(s,T_(s,'So','Bazen'))-.06; B=s.at[1]-.15
    if t<A:
        q=t/A
        with cam(p,540,1090,lerp(1.04,1.14,q),0,2,t):
            mide(p,t,light=(560,1050))
            for i in range(11): g=R(i+2); gaga(p,60+i*100,1610+g.uniform(-40,60),1.0,g.uniform(-3,3))
            yuzer(p,t,330,1090,.84,'sik' if sin(t*9)>0 else 'sok',(1,.5),((-150,60),(170,100)),wet=2)
            for i,(x,y) in enumerate(((150,1000),(560,1400),(120,1330),(530,1010))): d=26*abs(sin(t*9+i)); gaga(p,x+(d if x<330 else -d),y,.95,(0,3.0,-.3,2.7)[i])
            tup(p,930,1230,.9); kedi(p,t,850,1090,.98,arms=((-70,200),(120,10+14*sin(t*8))),flip=-1); lamba(p,850,1034,.95); maske(p,850,1128,.95); gaga(p,720,1070,.8,.4)
            shape(p,[(820,1400),(1010,1400),(985,1590),(845,1590)],(.40,.66,.86),10,.3); [gaga(p,870+i*48,1390-(i%2)*16,.55,i) for i in range(3)]
    elif t<B:
        q=(t-A)/(B-A); n=2+q*9
        with cam(p,480,1130,lerp(1.2,1.34,q),0,3,t):
            mide(p,t,light=(480,1100)); X,Y=480,1060
            yuzer(p,t*1.5,X,Y,.86,'sok',(sin(t*6),.6),((-170,90+30*sin(t*16)),(170,90-30*sin(t*16))),wet=2,rot=.12*sin(t*9),ring=q<.3)
            for i in range(int(n)): yy=Y+445-i*34; P=[(X-150,yy+16*sin(t*12+i)),(X-60,yy+34),(X+60,yy+34),(X+150,yy-16*sin(t*12+i))]; p.line(P,66); p.line(P,48,WAX if i%2 else (.96,.90,.70),0)
            for i in range(5): a=t*7+i*1.25; gaga(p,X+300*cos(a),Y+290+80*sin(a),.7,a)
    else:
        q=t-B; z=q/(s.D-B)
        with cam(p,540,1090,lerp(1.0,1.10,z),0,6*max(0,1-q*4),t):
            mide(p,t,light=(460,1000)); ell(p,420,1690,300,44,(.2,.05,.08,.4))
            with at(p,435,1340,1,.06*sin(t*6)): mumtop(p,t,0,0,282,'bagir' if t<s.at[1]+s.du[1] else 'uz',(1,0) if q>.9 else (0,0))
            tup(p,990,1290,.85); kedi(p,t,905,1130,.90,arms=((-80,180),(150,120+34*sin(t*13))),flip=-1); lamba(p,905,1080,.88); maske(p,905,1166,.88)
            shape(p,[(740,1216+30*sin(t*13)),(810,1196+30*sin(t*13)),(826,1270+30*sin(t*13)),(752,1290+30*sin(t*13))],(.55,.85,.95),8,.2)
    vig(p,.38)
def kumsal(p,t):
    c=p.c; gok(p,t,1000); deniz(p,t,1000)
    c.rectangle(-1200,1300,3500,1800); lg(c,0,1300,0,2000,(0,(1,.92,.70)),(1,(.90,.70,.44))); c.fill(); P=[(-1200+i*90,1300+16*sin(i*.9+t*2)) for i in range(40)]; p.line(P,34,(1,1,1),0); p.line([(a,b+18) for a,b in P],7)
    for i in range(30): g=R(i+90); ell(p,g.uniform(-300,1400),g.uniform(1380,1950),g.uniform(6,16),g.uniform(3,7),(.5,.35,.25,.25))
    with at(p,80,1640,.9): shape(p,[(0,-60),(20,-18),(64,-14),(30,14),(42,58),(0,32),(-42,58),(-30,14),(-64,-14),(-20,-18)],(.98,.50,.40),8,.2)
def para(p,x,y,s=1,r=0):
    with at(p,x,y,s,r): poly(p,[(-64,-34),(64,-34),(64,34),(-64,34)],(.52,.80,.50),7); ell(p,0,0,22,22,(.80,.94,.72),5); big(p.c,"$",13,36,(.16,.40,.22),x=0,out=False)
def s6(p,t,s):
    A=w(s,T_(s,"Don't",'Hiç'))-.05; B=w(s,T_(s,'But','Ama'))-.06; C=w(s,T_(s,'perfume','parfümcüler'))
    if t<B:
        q=t/B; po=t>A
        with cam(p,lerp(330,700,ss(0,.45,q)),1060,lerp(.80,.92,q),0,8 if A<t<A+.3 else 0,t):
            sualti(p,t,.1)
            with at(p,360,1060+12*sin(t*3),.90): isper(p,t,0,bulge=lerp(200,520,ss(0,.5,q)),f='sik')
            if po:
                u=t-A
                for i in range(20): g=R(i); d=ss(0,.6,u); ell(p,1010+g.uniform(-170,230)*d,1180+g.uniform(-160,190)*d,40+70*d*g.random(),40+70*d*g.random(),(.62,.52,.34,.88),0)
            if po or q>.35:
                e=back((t-(A-.35))/.2)
                with at(p,930,1130,e,-.06): poly(p,[(-330,-110),(330,-110),(330,110),(-330,110)],INK,0); big(p.c,T_(s,"CENSORED","SANSÜR"),38,T_(s,112,124),(1,1,1),x=0,out=False)
    else:
        q=t-B; z=q/(s.D-B)
        with cam(p,540,1080,lerp(1.0,1.10,z),0,0,t):
            def RAIN():
                for i in range(16 if t>C else 0): g=R(i+7); y=620+(g.random()*1400+(t-C)*g.uniform(420,700))%1400; para(p,g.uniform(0,1080)+30*sin(t*3+i),y,.62,sin(t*4+i))
            kumsal(p,t); r=min(1,q/.45); x=lerp(-260,390,ss(0,1,r)); ell(p,x,1640,250,36,(.4,.25,.15,.35))
            if t>C: RAIN()
            with at(p,x,1360,1,(1-r)*-5): mumtop(p,t,0,0,240,'ne' if t<C else 'sok',(1,0))
            kedi(p,t,868,1130,1.04,arms=((-80,170),(150,120+10*sin(t*7))),flip=-1)
            if t>C:
                for i in range(6): k=ss(0,.12,t-C-i*.07); para(p,712-i*2,1250-i*24+8*sin(t*7),.66*k,.15*(-1)**i) if k>0 else None
                with at(p,905,1640,1): [poly(p,[(-120+i*4,-i*30),(120+i*4,-i*30),(120+i*4,-28-i*30),(-120+i*4,-28-i*30)],(.52,.80,.50),7) for i in range(int(min(5,1+(t-C)*7)))]
            # price tag
            if q>.35:
                with at(p,x+140,1530,back((q-.35)/.2),.12+.06*sin(t*5)): poly(p,[(-90,-50),(80,-50),(80,50),(-90,50),(-130,0)],(1,.96,.80),9); ell(p,-92,0,10,10,INK); big(p.c,"$$$",24,64,(.20,.50,.28),x=6,out=False)
        yazi(p,T_(s,"AMBERGRIS","AKAMBER"),540,620,T_(s,130,140),(q-.15)/.2)
    vig(p,.28)
def salon(p,t):
    c=p.c; c.rectangle(-1200,-1200,3500,4600); lg(c,0,0,0,1600,(0,(.30,.48,.52)),(1,(.52,.70,.66))); c.fill()
    for i in range(-4,18):
        for j in range(0,9): x,y=i*130+(j%2)*65-100,300+j*150; ell(p,x,y,22,30,(.62,.79,.74,.7)); ell(p,x,y,8,10,(.95,.86,.62,.8))
    rg(c,900,640,700,(0,(1,.90,.60,.75)),(1,(1,.8,.5,0))); c.paint()
    poly(p,[(790,700),(1010,700),(960,540),(840,540)],(1,.86,.50),11); p.seg((900,700),(900,1480),16,(.45,.30,.22))
    poly(p,[(60,560),(330,560),(330,790),(60,790)],(.72,.46,.28),11); poly(p,[(88,588),(302,588),(302,762),(88,762)],(.62,.86,.95),7)
    with at(p,182,690,.105): isper(p,t,0)
    c.rectangle(-1200,1480,3500,1700); lg(c,0,1480,0,2000,(0,(.62,.38,.26)),(1,(.38,.20,.16))); c.fill(); p.seg((-1200,1480),(2300,1480),14)
    for i in range(12): p.seg((-400+i*190,1480),(-760+i*260,2100),6,(.45,.25,.18),0)
def s7(p,t,s):
    A=s.at[1]-.12; B=w(s,T_(s,'Poor','Zavallı')); c=p.c
    def icinde(f='bagir',lk=(0,-.5)):
        poly(p,[(-170,20+6*sin(t*4)),(170,20-6*sin(t*4)),(170,200),(-170,200)],(.98,.62,.78,.55),0)
        yuzer(p,t,0,-62,.40,f,lk,((-200,-20+40*sin(t*16)),(200,-20-40*sin(t*16))),((-50,480),(50,480)),wet=2)
    if t<A:
        q=t/A; up=s.at[0]+s.du[0]
        with cam(p,540,1060,lerp(1.02,1.16,q),0,4,t):
            salon(p,t); komsu(p,t,620,1060,1.16,'bagir',(-1,.3),-1)
            X,Y=245,1120+10*sin(t*15)
            for i in range(18): g=R(i); u=(t*1.7+i/18)%1; ell(p,X+60+300*u,Y-175-60*u+g.uniform(-110,110)*u,9+22*u,9+22*u,(1,.80,.92,.85*(1-u)),0)
            sise(p,t,X,Y,icinde,.82)
            limb(p,[(330,1250),(300,1290)],(.96,.68,.58),34)
    else:
        q=ss(0,.35,t-A)
        with cam(p,lerp(520,540,q),1090,lerp(1.25,1.0,q)):
            salon(p,t); rect(p,(.15,.08,.12,.25),-1200,-1200,3500,4600)
            kedi(p,t,880,1030,.94,arms=((-110,150),(80,190)),flip=-1); para(p,985,1190,.9,.2); para(p,1000,1170,.9,-.1)
            shape(p,[(-300,1560),(1400,1560),(1500,1660),(-400,1660)],(.80,.52,.32),13,.25); rect(p,(.50,.30,.20),-400,1660,2000,700); p.seg((-400,1662),(1600,1662),11)
            ell(p,420,1610,300,30,(.3,.15,.1,.4)); rg(c,420,1200,620,(0,(1,.85,.95,.6)),(1,(1,.8,.9,0))); c.paint()
            sise(p,t,420,1310,lambda:icinde('uz' if t>B else 'talk',(.6,-.2)),1.50,T_(s,"EAU DE DAVE","DAVE ESANSI"))
        yazi(p,T_(s,"POOR DAVE","ZAVALLI DAVE"),540,620,T_(s,165,122),(t-B)/.2,(1,.86,.25),-.04)
    vig(p,.35)
N=lambda e,t:('N',e,t)
S=[Scene([N("A whale just swallowed Dave. Well, it tried.","Bir balina Dave'i yuttu. Yani, yutmaya çalıştı.")],s0,gap=.3,music='chase'),
 Scene([N("A humpback's throat is about the size of a fist. Dave won't fit.","Kambur balinanın boğazı, yaklaşık yumruk kadardır. Dave sığmaz.")],s1,gap=.35,music='bounce'),
 Scene([N("So it spits him out.","O da Dave'i tükürür."),('DAVE',"I'm free!","Kurtuldum!")],s2,gap=.3,music='chase'),
 Scene([N("Right into a sperm whale. That throat is wide enough.","Hem de ispermeçet balinasına. Onun boğazı yeterince geniş.")],s3,gap=.35,music='chase'),
 Scene([N("Inside? Total darkness. No air. And four stomachs.","İçerisi mi? Zifiri karanlık. Hava yok. Dört tane de mide var.")],s4,gap=.45,music='calm'),
 Scene([N("Squid beaks don't digest. So sometimes, they get wrapped in wax.","Kalamar gagaları sindirilmez. Bazen mumsu bir şeyle kaplanır."),('DAVE',"Why am I a candle?!","Ben niye mum oldum?!")],s5,gap=.35,music='bounce'),
 Scene([N("How does it get out? Don't ask. But perfume makers pay a fortune.","Dışarı nasıl mı çıkar? Hiç sorma. Ama parfümcüler servet öder.")],s6,gap=.4,music='bounce'),
 Scene([('NEIGHBOR',"Dave! Was this you?!","Dave! Bu koku sen misin?!"),N("It was. Poor Dave.","Evet, o. Zavallı Dave.")],s7,gap=1.0,music='bounce')]
if __name__=='__main__':
    Ep(6,S,[(0,0,'splash'),(0,LL('Well','Yani'),'thud'),(1,LL('size','yumruk'),'pop'),(1,LL('Dave','Dave'),'thud'),(2,LL('spits','tükürür'),'splash'),(2,LL('spits','tükürür'),'whoosh'),(2,lambda s:s.at[1]-.15,'wind'),(3,0,'splash'),(3,LL('That','Onun'),'thud'),(3,LL('wide','geniş',-.1),'pop'),
     (4,LL('Total','Zifiri'),'thud'),(4,LL('No','Hava',-.08),'ding'),(4,LL('four','Dört'),'pop'),(4,LL('four','Dört',.17),'pop'),(4,LL('four','Dört',.3),'pop'),(4,LL('four','Dört',.43),'pop'),(5,.1,'pop'),(5,.5,'pop'),(5,LL('So','Bazen'),'whoosh'),(5,lambda s:s.at[1]-.15,'thud'),(6,LL("Don't",'Hiç'),'splash'),(6,LL("Don't",'Hiç',-.35),'pop'),(6,LL('But','Ama'),'whoosh'),(6,LL('perfume','parfümcüler'),'ding'),
     (7,.05,'whoosh'),(7,lambda s:s.at[1]-.12,'thud'),(7,LL('Poor','Zavallı'),'thud'),(7,LL('Poor','Zavallı'),'ding')]).main()
