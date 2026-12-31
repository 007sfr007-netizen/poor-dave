"""Episode 5: Dave shrinks to the size of an ant.
Sources: Michael LaBarbera, The Biology of B-Movie Monsters (relative strength up, small animals cannot be hurt by a fall, a drop of water sticks to him, eats his own weight daily);
J.B.S. Haldane, On Being the Right Size (falls, a wet insect is trapped by surface tension, small warm bodies lose heat and must eat a lot); shrews: Missouri Dept. of Conservation, NBC News."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','kit'))
from stil2 import *
T_=lambda s,e,t:e if s.lang=='en' else t
_dave=dave
def dave(*a,**k): k.setdefault('k',2); _dave(*a,**k)      # no blink on the first frame of a shot
KR=(.70,.27,.19); KR2=(.52,.18,.14); BRD=(.90,.68,.38)
R=random.Random
# ---------- creatures ----------
def antkafa(p,t,x,y,sc,f='kotu',look=(0,0),k=0,crown=False):
    with at(p,x,y,sc):
        for q in(-1,1):
            z=10*sin(t*9+q+k); p.line([(q*34,-78),(q*62,-150),(q*(120+z),-176-z)],15); p.line([(q*34,-78),(q*62,-150),(q*(120+z),-176-z)],5,KR,0); ell(p,q*(122+z),-178-z,14,14,KR,7)
        for q in(-1,1): shape(p,[(q*44,66),(q*84,84),(q*(60+6*sin(t*12)),130),(q*18,128),(q*46,104)],KR2,8,.2)
        shape(p,[(0,-94),(70,-78),(104,-14),(86,56),(44,92),(0,98),(-44,92),(-86,56),(-104,-14),(-70,-78)],KR,10,.30)
        yuz(p,t,KR,f,look,k+1)
def karinca(p,t,x,y,sc=1,f='kotu',look=(0,0),flip=1,walk=1,k=0,load=None):
    """ant from the side, feet at y+170"""
    with at(p,x,y,sc):
        p.c.scale(flip,1); b=6*abs(sin(t*14+k))*walk
        for far in(1,0):
            for i,(ox,fx) in enumerate(((-45,-120),(5,0),(50,110))):
                a=t*14+k+i*2.1+far*pi; d=34*sin(a)*walk; u=22*max(0,cos(a))*walk; col=KR2 if far else KR
                limb(p,[(ox,10-b),((ox+fx)/2+fx*.35,30-b),(fx+d+far*26,166-u-far*10)],col,15)
        shape(p,[(-300,-10-b),(-262,-84-b),(-180,-96-b),(-104,-46-b),(-90,8-b),(-150,56-b),(-246,54-b)],KR,10,.30); [p.line([(xx,-86-b+abs(xx+190)*.15),(xx-14,-14-b),(xx-4,48-b)],7,KR2) for xx in(-226,-176)]
        ell(p,-74,2-b,26,24,KR2,8); shape(p,[(-56,0-b),(-30,-48-b),(30,-54-b),(74,-24-b),(66,30-b),(0,44-b),(-44,32-b)],KR,10,.25)
        if load: load(p)
        antkafa(p,t,142,-66-b,.86,f,look,k)
def patlamis(p,x,y,s,k=0):
    """popcorn"""
    with at(p,x,y,s,k*.7):
        P=((-70,10,66),(66,20,70),(-20,-64,72),(56,-52,56),(0,54,62),(-84,-40,44))
        for a,b,r in P: ell(p,a,b,r+5,r+3,INK)
        for a,b,r in P: ell(p,a,b,r-5,r-7,(1,.96,.84)); ell(p,a+r*.2,b+r*.34,r*.55,r*.36,(.97,.84,.52,.55)); ell(p,a-r*.25,b-r*.3,r*.34,r*.24,(1,1,1))
        ell(p,4,4,34,26,(.90,.62,.22),7)
def tac(p,x,y,s=1):
    with at(p,x,y,s): shape0(p,[(-70,40),(-84,-44),(-38,-6),(0,-70),(38,-6),(84,-44),(70,40)],(1,.80,.22)); [ell(p,a,b,11,11,(.92,.24,.30),5) for a,b in((-84,-48),(0,-74),(84,-48))]; ell(p,0,14,13,13,(.30,.66,.92),5)
def shape0(p,P,col,lw=9):
    c=p.c; c.new_path(); [c.line_to(*q) for q in P]; c.close_path(); c.set_source_rgba(*(col if len(col)==4 else (*col,1))); c.fill_preserve()
    if lw: c.set_source_rgb(*INK); c.set_line_width(lw); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    c.new_path()
# ---------- places ----------
def gok(p,t):
    c=p.c; c.rectangle(-900,-900,2900,2500); lg(c,0,-100,0,1200,(0,(.30,.66,.95)),(.7,(.80,.94,.98)),(1,(1,.95,.80))); c.fill()
    rg(c,860,160,620,(0,(1,.97,.75,.95)),(.25,(1,.93,.6,.5)),(1,(1,.9,.6,0))); c.paint()
    for i in range(14):
        g=R(i); x=-700+i*190; ell(p,x,1010+g.uniform(-40,40),g.uniform(170,260),g.uniform(180,330),((.42,.70,.42,.9),(.34,.62,.40,.9),(.52,.76,.44,.9))[i%3])
def ortu(p,y0=1180):
    """checkered table cloth in perspective"""
    c=p.c; hz=900; D=1100; z1=D/(y0-hz); f=lambda X,z:(540+X/z*1.0,hz+D/z)
    c.rectangle(-900,y0,2900,1500); lg(c,0,y0,0,2000,(0,(1,.98,.94)),(1,(.95,.90,.86))); c.fill()
    zs=[z1-i*.36 for i in range(12) if z1-i*.36>.5]
    for i in range(len(zs)-1):
        for j in range(-22,22):
            if (i+j)%2==0: shape0(p,[f(j*330,zs[i]),f(j*330+330,zs[i]),f(j*330+330,zs[i+1]),f(j*330,zs[i+1])],(.90,.27,.25),0)
    p.seg((-900,y0),(2000,y0),12); lg(c,0,y0,0,y0+260,(0,(.4,.15,.2,.35)),(1,(.4,.15,.2,0))); c.rectangle(-900,y0,2900,260); c.fill()
def bardak(p,t,x,y,s):
    with at(p,x,y,s):
        shape0(p,[(-170,-760),(170,-760),(136,0),(-136,0)],(.92,.97,1,.65),12); shape0(p,[(-156,-610),(156,-610),(130,-14),(-130,-14)],(1,.86,.32,.92),0)
        for a,b,r in((-60,-500,.2),(66,-540,-.3),(20,-390,.5)):
            with at(p,a,b,1,r): shape0(p,[(-58,-58),(58,-58),(58,58),(-58,58)],(.95,.99,1,.75),7)
        ell(p,150,-760,96,96,(1,.80,.24),10); ell(p,150,-760,72,72,(1,.93,.55)); [p.seg((150,-760),(150+70*cos(a),-760+70*sin(a)),6,(1,.80,.24),0) for a in(0,1.05,2.1,3.14,4.2,5.2)]
        p.line([(-20,-600),(-70,-900),(-190,-960)],34); p.line([(-20,-600),(-70,-900),(-190,-960)],20,(.92,.30,.36),0); p.seg((-128,-690),(-104,-60),16,(1,1,1),0)
def kase(p,x,y,s):
    with at(p,x,y,s):
        for i in range(17): g=R(i+3); a=(i%6)-2.5; patlamis(p,a*92+g.uniform(-14,14)+(i//6)*40,-330-(i//6)*84+abs(a)*(i//6)*34,.62,i)
        shape(p,[(-330,-320),(330,-320),(280,-60),(180,0),(-180,0),(-280,-60)],(.28,.58,.86),12,.3); [p.seg((q*92,-300),(q*66,-20),26,(1,1,1),0) for q in(-2,0,2)]; p.seg((-326,-318),(326,-318),14)
def sandvic(p,x,y,s,bite=0):
    """huge sandwich, bottom at y; width 1000"""
    with at(p,x,y,s):
        shape(p,[(-500,0),(-520,-60),(-490,-120),(490,-120),(520,-60),(500,0)],BRD,12,.3); rect(p,(1,.90,.68),-484,-104,968,60)
        shape(p,[(-540,-120)]+[(-540+i*72,-150+(26 if i%2 else -14)) for i in range(16)]+[(540,-120),(300,-100),(-300,-100)],(.48,.76,.30),9,.2)
        shape0(p,[(-500,-200),(500,-200),(520,-150),(330,-150),(270,-86),(210,-150),(-240,-150),(-290,-104),(-340,-150),(-520,-150)],(1,.80,.28),9)
        for i in range(5): shape(p,[(-480+i*196,-250),(-470+i*196,-200),(-300+i*196,-200),(-292+i*196,-250)],(.90,.26,.22),9,.2)
        shape(p,[(-500,-250),(-530,-330),(-440,-430),(-200,-476),(200,-476),(440,-430),(530,-330),(500,-250)],BRD,12,.3); rect(p,(1,.90,.68),-484,-290,968,34)
        for i in range(18): g=R(i+5); ell(p,g.uniform(-400,400),g.uniform(-452,-350),15,9,(1,.95,.78),5)
def masa(p,t,sw=False):
    gok(p,t); ortu(p)
    if sw: return
    bardak(p,t,930,1300,.86); kase(p,60,1290,.78)
def ot(p,x,y,h,b,col,w=46,lw=9):
    """blade of grass"""
    L_=[(x-w+b*u*u,y-h*u) for u in(0,.35,.7)]; R_=[(x+w*(1-u*.6)+b*u*u,y-h*u) for u in(.7,.35,0)]; P=[(L_[i][0]+w*.5*(.0+i*.35),L_[i][1]) for i in range(3)]+[(x+b*1.05,y-h)]+R_
    if lw: shape(p,P,col,lw,.28); p.line([(x,y),(x+b*.14+4,y-h*.4),(x+b*.6,y-h*.8)],5,tuple(q*.8 for q in col),0)
    else: path(p.c,P); p.c.set_source_rgb(*col); p.c.fill()
def papatya(p,t,x,y,h,s):
    b=20*sin(t*1.3+x); p.line([(x,y),(x+20,y-h/2),(x+b,y-h)],36); p.line([(x,y),(x+20,y-h/2),(x+b,y-h)],20,(.36,.66,.30),0)
    with at(p,x+b,y-h,s):
        for i in range(11):
            with at(p,0,0,1,i*2*pi/11): shape(p,[(-24,-50),(-42,-160),(0,-196),(42,-160),(24,-50)],(1,1,1),8,.12)
        ell(p,0,0,66,62,(1,.78,.22),9)
def orman(p,t,fl=1):
    """the lawn, seen by an ant"""
    c=p.c; c.rectangle(-900,-900,2900,3300); lg(c,0,0,0,1500,(0,(.86,.97,.72)),(.5,(.46,.78,.42)),(1,(.13,.40,.26))); c.fill(); rg(c,700,260,900,(0,(1,1,.75,.85)),(1,(1,1,.6,0))); c.paint()
    for i in range(24): g=R(i); ot(p,-650+i*105,1560,g.uniform(800,1500),g.uniform(-160,160)+14*sin(t+i),(.38,.70,.36) if i%2 else (.30,.60,.33),g.uniform(34,56),0)
    for i in range(4): shape0(p,[(500+i*240,-300),(610+i*240,-300),(40+i*300,1600),(-140+i*300,1600)],(1,1,.8,.13),0)
    if fl: papatya(p,t,70,1560,760,.85); papatya(p,t+2,1030,1560,930,.72)
    c.rectangle(-900,1500,2900,1000); lg(c,0,1500,0,2000,(0,(.55,.38,.25)),(1,(.32,.20,.15))); c.fill(); p.line([(-900+i*90,1502+10*sin(i*2.3)) for i in range(33)],11)
    for i in range(18): g=R(i+60); ell(p,g.uniform(-500,1500),g.uniform(1560,1950),g.uniform(16,46),g.uniform(12,28),((.66,.52,.42),(.52,.46,.46))[i%2],7)
def on_ot(p,t):
    for x,h,b in((-60,760,110),(60,520,-60),(1000,560,70),(1130,840,-130)): ot(p,x,2000,h,b+16*sin(t*1.5+x),(.24,.60,.30),64)
def yuva(p,t):
    """throne room in the anthill"""
    c=p.c; c.rectangle(-900,-900,2900,3300); lg(c,0,200,0,1900,(0,(.20,.11,.11)),(.6,(.44,.25,.17)),(1,(.24,.13,.12))); c.fill(); rg(c,540,900,900,(0,(1,.72,.30,.70)),(.5,(1,.55,.20,.25)),(1,(1,.5,.2,0))); c.paint()
    for x,y,r in((40,860,150),(1040,860,150),(-330,1000,170),(1420,1000,170)): ell(p,x,y,r,r*1.15,(.14,.07,.08),12)
    for i in range(34): g=R(i+8); ell(p,g.uniform(-500,1600),g.uniform(200,1300),g.uniform(10,34),g.uniform(8,24),(.36,.21,.16),5)
    for x,s in((-40,1),(1120,1.1),(880,.62)):
        rg(c,x,1330,200*s,(0,(.5,1,.85,.5)),(1,(.5,1,.85,0))); c.paint(); shape(p,[(x-20*s,1480),(x-14*s,1360),(x+14*s,1360),(x+20*s,1480)],(.90,.92,.80),8,.2); shape(p,[(x-86*s,1372),(x-60*s,1300),(x,1268),(x+60*s,1300),(x+86*s,1372)],(.35,.82,.76),9,.3); [ell(p,x+a*s,1330+b*s,11*s,9*s,(.9,1,.95)) for a,b in((-34,8),(6,-24),(40,10))]
    c.rectangle(-900,1470,2900,900); lg(c,0,1470,0,2000,(0,(.60,.38,.24)),(1,(.34,.20,.15))); c.fill(); p.line([(-900+i*90,1472+8*sin(i*2)) for i in range(33)],11)
def taht(p,x,y):
    def kup(a,b,w):
        shape0(p,[(a,b),(a+w,b),(a+w,b-w),(a,b-w)],(.98,.97,1)); shape0(p,[(a,b-w),(a+34,b-w-26),(a+w+34,b-w-26),(a+w,b-w)],(1,1,1)); shape0(p,[(a+w,b),(a+w+34,b-26),(a+w+34,b-w-26),(a+w,b-w)],(.78,.80,.92))
        [ell(p,a+R(i+a).uniform(16,w-16),b-R(i*7+b).uniform(16,w-16),4,4,(.80,.82,.94)) for i in range(9)]
    for a,b in((-250,0),(-85,0),(80,0),(-165,-160),(0,-160)): kup(x+a,y+b,160)
def halk(p,t,xs,y,sc=.5,f='smile'):
    for i,x in enumerate(xs): karinca(p,t,x,y+(i%2)*26,sc,f,(0,-1),1 if x<540 else -1,.35,i)
def damla(p,t,x,y,r,a=.45,wob=0):
    c=p.c; P=[(x+r*(1+.05*wob*sin(t*18+k))*cos(k*pi/6),y+r*(1-.05*wob*sin(t*18+k))*sin(k*pi/6)) for k in range(12)]; path(c,P); rg(c,x-r*.3,y-r*.4,r*1.6,(0,(.92,1,1,a*.6)),(.6,(.50,.82,.98,a)),(1,(.15,.48,.86,a+.3))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(11); c.stroke()
    p.line([(x-r*.72,y-r*.2),(x-r*.58,y-r*.52),(x-r*.28,y-r*.74)],22,(1,1,1),0); ell(p,x+r*.5,y+r*.55,r*.13,r*.09,(1,1,1,.8))
def golge(p,x,y,r): ell(p,x,y,r,r*.17,(.25,.08,.12,.35))
# ---------- scenes ----------
def s0(p,t,s):
    B=s.words and w(s,T_(s,'And','Bu'))
    if t<B:
        q=ss(0,B,t)
        with cam(p,540,1080,lerp(1.0,1.10,q),.02*sin(t*3),4,t):
            masa(p,t); golge(p,280,1820,220)
            karinca(p,t,1010,1290,2.1,'kotu',(.9,.5),-1,.12)
            dave(p,t,270,1290,1.22,'bagir',(1,-.5),((-150,60),(140,70)),wear='tee',wet=3)
    else:
        q=(t-B)/(s.D-B)
        with cam(p,560,1330,lerp(1.22,1.36,q)):
            masa(p,t); golge(p,360,1692,110); golge(p,760,1692,220)
            karinca(p,t,770,1572,.72,'bagir',(-1,0),-1,.3); dave(p,t,350,1370,.60,'kotu',(1,0),((-90,230),(110,80)),wear='tee',wet=2)
        yazi(p,T_(s,"0.2 INCHES","5 MİLİMETRE"),540,600,T_(s,120,108),(t-B-.15)/.2,(1,1,1))
    vig(p,.28)
def s1(p,t,s):
    A=w(s,T_(s,'super','çok')); B=s.at[1]-.12
    if t<B:
        u=back((t-A)/.25) if t>A else 0; X=470
        with cam(p,540,1090,lerp(1.02,1.12,t/B),0,3 if A-.5<t<A else 0,t):
            masa(p,t)
            x=lerp(1250,-250,t/B); karinca(p,t,x,1300,.42,'smile',(-1,0),-1,1,2,load=lambda p:tac(p,-60,-130,1.1))
            golge(p,X,1700,240); j=5*sin(t*60) if t<A else 0
            hy=lerp(330,-150,u); dave(p,t,X+j,1240+30*(1-u),.86,'sik' if t<A else 'smile',(0,-1 if t>A else 0),((-150,hy),(150,hy)),((-70,520),(70,520)),wear='tee',wet=2 if t<A else 0)
            patlamis(p,X+j,lerp(1590,930,u),lerp(1.35,1.45,u),.1*sin(t*4)) if t>=A else patlamis(p,X+j,1590,1.35)
    else:
        q=t-B
        with cam(p,560,1100,1.06,0):
            masa(p,t); golge(p,320,1700,170); golge(p,790,1712,250)
            shape(p,[(270,1300),(370,1300),(400+20*sin(t*6),1640),(250+40*sin(t*6),1660),(150+30*sin(t*6),1600)],(.98,.96,.92),9,.25)      # napkin cape
            dave(p,t,320,1200,.92,'talk' if t<s.at[1]+s.du[1] else 'ne',(1 if q>.9 else 0,-.2),((-150,-160),(130,260)),((-80,520),(80,520)),wear='tee'); patlamis(p,170,960,.8)
            karinca(p,t,800,1560,.82,'uz' if q<.7 else 'kotu',(-1,0),-1,0,load=lambda p:[patlamis(p,a,b,.95,i) for i,(a,b) in enumerate(((-150,-190),(10,-190),(-70,-340),(-80,-490)))])
    vig(p,.28)
def masabacak(p,Y):
    shape0(p,[(740,-900),(1000,-900),(1000,2600),(740,2600)],(.72,.48,.30),12)
    for i in range(12): y=(i*330+Y)%3960-900; p.line([(790,y),(806,y+110),(784,y+230)],7,(.56,.35,.22),0); p.line([(930,y+60),(912,y+190),(936,y+260)],7,(.56,.35,.22),0)
def karahindiba(p,t,x,y,s):
    """the cat under a dandelion seed"""
    with at(p,x,y,s,.10*sin(t*2)):
        for i in range(17): a=pi*1.0+i*pi/16; p.line([(0,-300),(190*cos(a)*.6,-300+190*sin(a)*.7),(230*cos(a),-300+200*sin(a))],6,(1,1,1),.6); ell(p,230*cos(a),-300+200*sin(a),13,13,(1,1,1))
        p.seg((0,-300),(0,-110),9,(.62,.48,.34)); kedi(p,t,0,0,.8,arms=((-40,-130),(40,-130)))
def s2(p,t,s):
    A=w(s,T_(s,'hurt','olmaz')); B=w(s,T_(s,'The','Hava')); c=p.c
    if t<A-.15:
        q=t/(A-.15)
        with cam(p,540,1080,1.05,0):
            gok(p,t); c.rectangle(-900,1180,2900,1500); lg(c,0,1180,0,2000,(0,(.50,.76,.42)),(1,(.26,.56,.30))); c.fill(); [ot(p,-300+i*120,2150,R(i).uniform(260,420),R(i).uniform(-60,60),(.38,.70,.34),50) for i in range(15)]
            c.save(); c.rectangle(-900,1500,1420,60); c.restore()
            shape0(p,[(-900,1500),(560,1500),(560,1590),(-900,1590)],(.72,.48,.30),12); shape0(p,[(-900,1440),(590,1440),(590,1500)]+[(590-i*74,1560 if i%2 else 1510) for i in range(1,21)]+[(-900,1500)],(.92,.28,.26),11)
            r=ss(.25,1,q); x=lerp(440,690,r); patlamis(p,130,1330,.9)
            dave(p,t,x+120*r,1130+240*r*r,.70,'smile' if q<.3 else 'sok',(1,.3),((-150,-40+40*sin(t*30)),(150,-40-40*sin(t*30))),((-70,520),(60+60*r,500)),wear='tee',rot=1.0*r*r)
            karinca(p,t,210,1322,.62,'smile',(1,0),1,0)
    else:
        q=t-A+.15; v=1700 if t<B else 420; Y=-(1700*q if t<B else 1700*(B-A+.15)+420*(t-B))
        c.rectangle(0,0,W,H); lg(c,0,0,0,H,(0,(.34,.68,.95)),(.7,(.80,.94,.90)),(1,(.55,.80,.45))); c.fill()
        for i in range(16): g=R(i); y=(i*230+Y*.35)%3700-900; ell(p,g.uniform(-60,1100),y,g.uniform(150,260),g.uniform(150,260),((.46,.76,.50,.55),(.62,.86,.56,.55),(.98,.80,.86,.5))[i%3])
        masabacak(p,Y)
        if t<B:
            for i in range(9): y=(i*290+Y*2)%2500-300; p.seg((40+i*118,y),(40+i*118,y+190),9,(1,1,1),0)
            with cam(p,540,1010,1.0,0,7,t): dave(p,t,430,1010,1.25,'bagir',(0,1),((-190,-60+30*sin(t*25)),(190,-60-30*sin(t*25))),((-120,470),(120,450)),wear='tee',rot=.25*sin(t*7),wet=2)
        else:
            z=(t-B)/(s.D-B); x=370+26*sin(t*2.2); dave(p,t,x,960+30*sin(t*3),1.06,'ne' if z<.75 else 'smile',(1,-.1),((-150,250),(130,60)),((-150,390),(130,400)),wear='tee',rot=.06*sin(t*2.2))
            karahindiba(p,t,800,lerp(1010,1330,ss(0,1,z)),.86)
    vig(p,.25)
def s3(p,t,s):
    A=w(s,T_(s,"That's",'İşte')); B=w(s,T_(s,'It','Yapışır')); C=s.at[0]+s.du[0]-.05
    if t<A:
        q=t/A
        with cam(p,540,1070,lerp(1.0,1.06,q)):
            orman(p,t); golge(p,470,1690,150); ot(p,1180,1600,1050,-560,(.34,.68,.30),70)
            r=120*(1+.12*sin(t*5)); y=lerp(700,1000,max(0,(t-A+.18)/.18)**2); damla(p,t,600,y,r*1.15,.5,1)
            dave(p,t,470,1210,.86,'smile' if t<A-.35 else 'sok',(.6,-1),((-120,250),(110,-60 if t<A-.35 else 40)),wear='tee')
    else:
        z=B; close=t>=B
        with cam(p,540 if not close else 500,1130 if not close else 1080,lerp(1.02,1.08,(t-A)/(B-A)) if not close else lerp(1.55,1.68,(t-B)/(s.D-B)),0,12*max(0,1-(t-A)*4)+(3 if close else 0),t):
            orman(p,t); golge(p,480,1690,330); pop=t>C; X=490+10*sin(t*8)
            dave(p,t,X,1160,.88,('sok' if not pop else 'ne') if not close else ('sik' if not pop else 'uz'),(.5*sin(t*5),0),((-170,90+60*sin(t*9)),(170,90-60*sin(t*9))),((-70,500),(70,500)),wear='tee',wet=0 if not pop else 4)
            if not pop:
                damla(p,t,X,1330,390,.34,1)
                for i in range(6): u=(t*.8+i/6)%1; ell(p,X+(150+i*16)*(1 if i%2 else -1),1330-240*u,12+8*u,12+8*u,(.95,1,1,.7),5)
            else:
                q=(t-C)*3
                for i in range(14): a=i*.45; d=200+420*q; ell(p,X+d*cos(a),1200+d*sin(a)+200*q*q,26,30,(.55,.84,.98,max(0,1-q*.8)),7 if q<1 else 0)
            if close: karinca(p,t,870-(20 if pop else 0),1560,.62,'kotu',(-1,-.4),-1,0)
        if not close: on_ot(p,t)
        if pop: yazi(p,T_(s,"POP!","PAT!"),780,640,170,(t-C)/.12,rot=.08)
    vig(p,.3)
def terazi(p,t,s,q):
    """see-saw: Dave against one day of food. Toothpick on a pea"""
    r=.20*math.exp(-q*2.2)*cos(q*9)+ (.0 if q>.0 else .2); ell(p,540,1590,92,92,(.52,.78,.30),11); ell(p,510,1555,24,18,(.80,.94,.55))
    with at(p,540,1490,1,r):
        shape0(p,[(-470,-14),(-400,-22),(400,-22),(470,-14),(400,14),(-400,14)],(.88,.70,.44),10)
        with at(p,-300,-300,.60): dave(p,t,0,0,1,'ne' if q<1.0 else 'smile',(1,.1),((-120,300),(120,300)),((-60,440),(70,440)),wear='tee',wet=1)
        for i,(a,b,k) in enumerate(((200,-70,1),(300,-74,1.1),(392,-64,.9),(246,-168,1),(346,-164,1),(296,-256,.95))):
            if q>.10*i:
                y=b-300*max(0,1-(q-.10*i)*7); shape(p,[(a-52*k,y+40),(a-60*k,y-14),(a-18*k,y-50),(a+34*k,y-46),(a+60*k,y),(a+44*k,y+44)],((.90,.66,.36),(1,.80,.30),(.90,.30,.26))[i%3],9,.28); [ell(p,a+u,y+v,6,5,(1,.95,.8)) for u,v in((-20,-10),(14,8),(20,-24))]
def s4(p,t,s):
    B=w(s,T_(s,'so','Her'))-.05
    if t<B:
        q=t/B
        with cam(p,500,lerp(1150,1100,q),lerp(1.05,1.32,q)):
            orman(p,t); golge(p,480,1700,170); j=7*sin(t*70)
            dave(p,t,480+j,1220,.88,'kotu',(.3,.2),((40,220),(-40,240)),((-28,520),(28,520)),wear='tee',tint=(.45,.76,1,.82),wet=3)
            for i in range(3): u=(t*.9+i/3)%1; ell(p,570+u*170,1260-u*60,16+44*u,13+32*u,(1,1,1,.65*(1-u)))
            karinca(p,t,900,1560,.55,'ne',(-1,-.6),-1,0)
        on_ot(p,t)
        for i in range(4): u=(t*1.3+i/4)%1; g=R(i); p.line([(120+i*260,900-140*u),(140+i*260,870-140*u),(120+i*260,840-140*u),(140+i*260,810-140*u)],12,(.75,.93,1),.5) if u<.85 else None
    elif t>w(s,T_(s,'every','yemesi'))-.05:
        q=t-w(s,T_(s,'every','yemesi')); m=1+.05*abs(sin(t*8))
        with cam(p,560,1230,lerp(1.42,1.52,q)):
            orman(p,t); golge(p,480,1700,220); dave(p,t,480,1240,.85,'talk',(.7,.2),((-150,200),(120,120+20*sin(t*16))),((-90,520),(90,520)),wear='tee')
            ell(p,484,1450,140*m,120*m,(.24,.66,.60),10); ell(p,436,1404,40,26,(1,1,1,.25)); ell(p,484,1456,44*m,42*m,(1,.86,.30),7); big(p.c,'D',1478,64,INK,x=484,out=False)
            for i,(a,b,k) in enumerate(((740,1660,1),(850,1656,1.1),(796,1570,1))[:3 if q<.4 else 2]): shape(p,[(a-52*k,b+40),(a-60*k,b-14),(a-18*k,b-50),(a+34*k,b-46),(a+60*k,b),(a+44*k,b+44)],((.90,.66,.36),(1,.80,.30),(.90,.30,.26))[i],9,.28)
            for i in range(6): u=(t*1.8+i/6)%1; ell(p,560+R(i).uniform(-40,60),1310+260*u*u,8,7,(.96,.78,.45,1-u*.6),4)
    else:
        q=t-B
        with cam(p,540,1120,lerp(1.0,1.08,q/(s.D-B))): orman(p,t,0); golge(p,540,1700,340); terazi(p,t,s,q)
        yazi(p,T_(s,"FOOD FOR 1 DAY","1 GÜNLÜK YEMEK"),540,620,T_(s,94,94),(q-.5)/.2,(1,1,1))
    vig(p,.3)
def isirik(p,x,y,s,q):
    [ell(p,x+a*s,y+b*s,r*s,r*s,(1,.95,.80),0) for a,b,r in((-26,0,30),(16,-14,32),(30,22,28),(-8,28,28))]
def s5(p,t,s):
    A=w(s,T_(s,'Of','Yanlış')); B=s.at[1]-.15
    if t<B:
        with cam(p,480 if t<A else 540,1130 if t<A else 1080,lerp(1.45,1.5,t/A) if t<A else lerp(.95,.88,(t-A)/(B-A)),0):
            gok(p,t); ortu(p,1300)
            sandvic(p,900,1650,1.55) if t<A else sandvic(p,740,1560,.92)
            if t<A:
                m=abs(sin(t*9)); golge(p,300,1700,120); dave(p,t,262+22*m,1235,.82,'talk',(1,0),((-90,250),(130,130)),wear='tee'); isirik(p,418,1290,.7,1)
                for i in range(7): u=(t*1.6+i/7)%1; ell(p,390+R(i).uniform(-30,90),1290+320*u*u,9,8,(.96,.78,.45,1-u*.6),4)
            else: dave(p,t,196,1456,.28,'smile',(1,0),((-90,250),(130,130)),wear='tee'); isirik(p,266,1486,.24,1); yazi(p,T_(s,"YUM","HAM"),190,1330,76,1,(1,1,1))
    else:
        q=t-B; e=back(q/.35)
        with cam(p,540,1080,lerp(1.0,1.09,q/(s.D-B)),0,9*max(0,1-q*2.5),t):
            gok(p,t); rect(p,(.12,.05,.14,.35*min(1,q*4)),-900,-900,2900,2500)
            komsu(p,t,520,lerp(1900,880,e),2.35,'bagir',(-.8,1),-1)
            # magnifying glass over one eye
            y=lerp(1900,880,e)-30; limb(p,[(700,y+150),(840,y+420)],(.62,.36,.24),34); ell(p,622,y+2,172,172,(.82,.95,1),20); ell(p,622,y+2,142,146,(1,1,1),8); ell(p,580+8*sin(t*6),y+62,62,64,(.36,.24,.16),8); ell(p,578+8*sin(t*6),y+64,34,36,INK); ell(p,556,y+34,18,18,(1,1,1)); p.line([(500,y-60),(560,y-104),(640,y-112)],15,(1,1,1),0)
            ortu(p,1400); sandvic(p,700,1660,.86)
            dave(p,t,170,1590,.27,'bagir',(1,-1),((-150,-60),(150,-60)),wear='tee',wet=2); isirik(p,264,1600,.22,1)
    vig(p,.3)
def s6(p,t,s):
    B=w(s,T_(s,'To','Yeni'))-.08; K=w(s,T_(s,'king','krallarına'))
    if t<B:
        q=t/B
        with cam(p,540,1140,1.05,0,4,t):
            gok(p,t); ortu(p,1240); X=lerp(480,800,q)
            fx=lerp(-60,150,ss(.0,.45,q)); fy=lerp(760,1560,ss(.15,.45,q)) if q<.7 else lerp(1560,1200,ss(.7,.95,q)); shape(p,[(fx-150,fy-2600),(fx+110,fy-2600),(fx+124,fy-1100),(fx+130,fy-160),(fx+80,fy),(fx-20,fy+50),(fx-120,fy),(fx-160,fy-160),(fx-154,fy-1100)],(.96,.68,.58),14,.3); shape(p,[(fx-60,fy-110),(fx+60,fy-110),(fx+50,fy),(fx-20,fy+26),(fx-60,fy-10)],(1,.86,.80),9)
            for i in(0,1,2): golge(p,X-250+i*290,1705,150)
            for i in(0,1,2): karinca(p,t*1.4,X-250+i*290,1590,.66,('kotu','smile','bagir')[i],(1,0),1,1,i*1.3)
            with at(p,X-230,1424-8*abs(sin(t*19)),1,-pi/2): dave(p,t,0,0,.98,'sok',(-1,0),((-170,-40+30*sin(t*20)),(150,60)),((-60,520),(60,500)),wear='tee',wet=2)
            for i in range(5): u=(t*2+i/5)%1; ell(p,X-500-140*u,1690-60*u,30+34*u,24+26*u,(1,1,1,.7*(1-u)))
    else:
        q=t-B
        with cam(p,540,1080 if t<K else 1010,1.0 if t<K else lerp(1.42,1.52,(t-K)/(s.D-K)),0,3 if t<K else 0,t):
            yuva(p,t); taht(p,524,1480)
            kedi(p,t,540,960,1.0,arms=((-120,200),(120,200)) if t<K else ((-120,200),(150,40+10*sin(t*5)))); tac(p,540,856,1.0)
            if t<K: halk(p,t,(60,260,820,1010),1560,.55)
            if t>=K: halk(p,t,(250,830),1590,.42)
            if t<K: 
                c=p.c; rg(c,540,1000,900,(0,(.05,.02,.05,.84)),(.6,(.05,.02,.05,.95)),(1,(.05,.02,.05,.97))); c.paint(); [ell(p,540+z*36,954,18,18,(.98,.90,.4)) for z in(-1,1)]; 
        if t>=K:
            for i in range(26): g=R(i); y=(g.random()*1500+t*g.uniform(260,460))%1500+400; ell(p,g.uniform(0,W)+30*sin(t*3+i),y,13,8,((1,.84,.3),(.95,.4,.45),(.5,.85,.95))[i%3],0)
    vig(p,.35)
def s7(p,t,s):
    B=w(s,T_(s,'Poor','Zavallı')); q=ss(.0,.5,t); e=ss(B+.7,B+1.2,t)
    with cam(p,lerp(590,540,q),lerp(1090,1060,q),lerp(1.35,.98,q)):
        yuva(p,t); taht(p,674,1480); halk(p,t,(990,),1600,.5)
        kedi(p,t,690,970,.95,arms=((-130,190),(120,150))); tac(p,690,870,.95)
        with at(p,820,1080,.55): patlamis(p,0,0,1)
        a=.35*sin(t*5); golge(p,300,1722,150)
        dave(p,t,300,1240,.86,'uz' if t<B+.7 else 'sok',(1,-.3) if t<B+.7 else (-1,0),((-60,210),(150,130)),wear='tee',wet=2)
        with at(p,430,1356,1,.25+a):       # clover fan
            limb(p,[(0,0),(0,-230)],(.36,.66,.30),18); [shape(p,[(z,-250),(z+dx-60,-320+dy),(z+dx,-370+dy),(z+dx+60,-320+dy)],(.40,.74,.34),9,.25) for z,dx,dy in((0,-90,40),(0,90,40),(0,0,-50))]
        karinca(p,t,lerp(-420,15,e),1590,.95,'kotu',(1,-.6),1,1-e,1)
    vig(p,.35); yazi(p,T_(s,"POOR DAVE","ZAVALLI DAVE"),540,640,T_(s,160,116),(t-B)/.2,(1,.86,.25),-.04)
N=lambda e,t:('N',e,t)
S=[Scene([N("Dave just shrank to the size of an ant. And this ant is angry.","Dave az önce karınca kadar küçüldü. Bu karınca da çok kızgın.")],s0,gap=.25,music='chase'),
 Scene([N("The good news? For his size, he's super strong.","İyi haber mi? Boyuna göre çok güçlü."),('DAVE',"I'm a superhero!","Ben süper kahramanım!")],s1,gap=.45,music='bounce'),
 Scene([N("Falls can't hurt him now. The air slows him down.","Düşse de bir şey olmaz. Hava onu yavaşlatır.")],s2,gap=.5,music='chase'),
 Scene([N("But one drop of water? That's a trap. It sticks, and won't let go.","Ama tek bir damla su? İşte o bir tuzak. Yapışır ve bırakmaz.")],s3,gap=.55,music='bounce'),
 Scene([N("Tiny bodies lose heat fast, so he must eat his own weight every day.","Küçük bedenler çabuk soğur. Her gün kendi ağırlığı kadar yemesi gerek.")],s4,gap=.3,music='calm'),
 Scene([N("So he takes a bite. Of the wrong sandwich.","O da bir ısırık alır. Yanlış sandviçten."),('NEIGHBOR',"Dave! Was this you?!","Dave! Bunu sen mi yaptın?!")],s5,gap=.3,music='bounce'),
 Scene([N("Luckily, the ants save him. To serve their new king.","Neyse ki karıncalar onu kurtarır. Yeni krallarına götürürler.")],s6,gap=.45,music='chase'),
 Scene([N("It's always the cat. Poor Dave.","Tabii ki yine kedi. Zavallı Dave.")],s7,gap=1.1,music='bounce')]
if __name__=='__main__':
    Ep(5,S,[(0,0,'crash'),(0,LL('And','Bu'),'pop'),(1,LL('super','çok'),'whoosh'),(1,lambda s:s.at[1],'ding'),(2,LL('hurt','olmaz',-.4),'whoosh'),(2,LL('hurt','olmaz'),'wind'),(2,LL('The','Hava'),'pop'),(3,LL("That's",'İşte'),'splash'),(3,lambda s:s.at[0]+s.du[0]-.05,'pop'),(3,lambda s:s.at[0]+s.du[0]-.05,'splash'),
     (4,LL('so','Her'),'thud'),(4,LL('so','Her',.5),'pop'),(5,.1,'pop'),(5,.5,'pop'),(5,lambda s:s.at[1]-.15,'crash'),(6,0,'whoosh'),(6,.8,'thud'),(6,LL('king','krallarına'),'ding'),(7,LL('Poor','Zavallı'),'thud'),(7,LL('Poor','Zavallı'),'ding')]).main()
