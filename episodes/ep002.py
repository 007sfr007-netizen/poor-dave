"""Episode 2: Dave falls through the Earth (38 minutes, PREM density, no air). Klotz 2015, arXiv:1308.1342."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','kit'))
from davekit import *
GRASS=(.60,.78,.48); SAND=(.96,.87,.64); DARK=(.20,.14,.12)
L=lambda s,e,t: e if s.lang=='en' else t
mix=lambda a,b,k:tuple(x+(y-x)*k for x,y in zip(a,b))
def fillrect(p,col,x,y,w,h): p.c.set_source_rgb(*col); p.c.rectangle(x,y,w,h); p.c.fill()
def hole(p,x,y,rx=135,ry=36): p.circ(x,y,rx,10,fill=(*DARK,1),ry=ry)
class inhole:
    """what is drawn inside is hidden below the front rim of the hole"""
    def __init__(s,p,x,y,rx=128,ry=32): s.p,s.v=p,(x,y,rx,ry)
    def __enter__(s):
        c=s.p.c; x,y,rx,ry=s.v; c.save(); c.new_path(); c.move_to(-900,-900); c.line_to(2000,-900); c.line_to(2000,y); c.line_to(x+rx,y)
        for k in range(1,16): c.line_to(x+rx*cos(k*pi/16),y+ry*sin(k*pi/16))
        c.line_to(x-rx,y); c.line_to(-900,y); c.close_path(); c.clip()
    def __exit__(s,*a): s.p.c.restore()
def lawn(p,t,s,sign=True):
    fillrect(p,SKY,0,0,W,H)
    for i in range(3): cloud(p,(220+i*420+t*16)%1400-120,[620,760,560][i],[.9,1.1,.8][i])
    p.line([(-30,1440),(300,1425),(700,1436),(1120,1428),(1120,2000),(-30,2000)],11,(.36,.52,.28),2,True,(*GRASS,1))
    p.line([(-40,1470),(-40,900),(330,900),(330,1470)],10,close=True,fill=(.95,.86,.74,1),j=1); p.line([(-60,905),(150,740),(370,905)],12,close=True,fill=(*RED,1),j=1)
    p.line([(170,1470),(170,1130),(290,1130),(290,1470)],9,close=True,fill=(*WOOD[:3],1),j=1); p.circ(268,1305,8,6,fill=YEL)
    p.line([(10,1010),(110,1010),(110,1110),(10,1110)],8,close=True,fill=(.7,.86,.95,1),j=1)
    for i in range(14): g=random.Random(i); x,y=g.uniform(20,1060),g.uniform(1640,1880); p.line([(x-12,y-24),(x,y),(x+12,y-26)],6,(.40,.58,.32),1)
def catdoor(p,s,x=960,y=1500):
    p.seg((x,y),(x,y-190),13,WOOD[:3]); p.line([(x-105,y-330),(x+105,y-330),(x+105,y-185),(x-105,y-185)],9,close=True,fill=(1,1,1,1),j=1)
    big(p.c,L(s,"CAT","KEDİ"),y-268,50,x=x,out=False); big(p.c,L(s,"DOOR","KAPISI"),y-210,44,x=x,out=False)
def paper(p,x,y,r=0):
    with at(p,x,y,1,r): p.line([(-52,-17),(52,-17),(52,17),(-52,17)],7,close=True,fill=(.97,.97,.93,1),j=1); p.seg((-10,-16),(-10,16),7,RED)
def tunnel(p,t,v,a=0,b=None):
    """a: 0 surface dirt, 1 glowing centre"""
    m=mix((.55,.38,.26),(.93,.50,.20),min(1,a*2)); m=mix(m,(1,.80,.35),max(0,a*2-1)); fillrect(p,m,0,0,W,H)
    fillrect(p,mix(m,(.12,.08,.07),.72-.45*a),215,0,650,H)
    for sd in(0,1):
        X=215 if sd==0 else 865; P=[(X+22*sin((k*140-(t*v)%2100)*.013*(1+sd*.1)+k*2.1),k*140-60) for k in range(16)]
        P=[(X+random.Random(int(k+(t*v)//140)+sd*50).uniform(-24,24),k*140-(t*v)%140-60) for k in range(16)]
        q=-40 if sd==0 else W+40; p.line([(q,-90)]+P+[(q,2100)],12,INK,1.5,True,(*m,1))
        for i in range(5):
            g=random.Random(i+sd*9); y=(i*440+sd*200-t*v)%2200-120; x=g.uniform(50,130)+(sd*(W-180)); r=g.uniform(22,44); p.line([(x+r*cos(k)*g.uniform(.8,1.2),y+r*.7*sin(k)) for k in range(6)],7,close=True,fill=(*mix(m,(0,0,0),.18),1))
    for i in range(9):
        g=random.Random(i+70); x=g.uniform(270,810); y=(i*271-t*v*1.6)%2300-250; p.seg((x,y),(x,y+g.uniform(120,240)),6,mix(m,(1,1,1),.45),1)
def fallman(p,x,y,t,sc=1.35,face='scream',rot=0,news=False):
    f=lambda k:sin(t*15+k)*18
    with at(p,x,y,sc,rot):
        person(p,face,t,((-128,-45+f(0)),(128,-55+f(2))),((-62+f(1)*.6,325),(66+f(3)*.6,315)))
        if news: paper(p,150,-75+f(2),.5+f(1)*.01)
def cut(p,x,y,r,u,s=None,t=0,trail=True):
    """the Earth cut open; u=-1 our side, 1 the other side"""
    for k,col in((1,(.62,.45,.32)),(.95,(.90,.50,.28)),(.55,(.98,.72,.32)),(.2,(1,.92,.62))): p.circ(x,y,r*k,11 if k==1 else 7,fill=(*col,1))
    p.line([(x+r*cos(k),y+r*sin(k)) for k in[-pi/2+i*.26-1.3 for i in range(11)]],17,(.45,.66,.36),1)
    w=30; p.c.set_source_rgb(*DARK); p.c.rectangle(x-w,y-r-6,2*w,2*r+12); p.c.fill()
    for q in(-w,w): p.seg((x+q,y-r-4),(x+q,y+r+4),8,j=1.2)
    with at(p,x-120,y-r-14,1,-.32): p.line([(-40,8),(-40,-44),(40,-44),(40,8)],8,close=True,fill=(.95,.86,.74,1),j=1); p.line([(-54,-42),(0,-92),(54,-42)],8,close=True,fill=(*RED,1),j=1)
    with at(p,x+115,y+r+4,1,pi-.3): p.line([(0,10),(8,-50),(-4,-100)],14,WOOD[:3]); [p.line([(-4,-100),(-4+48*cos(a),-108+30*sin(a)-14),(-4+80*cos(a),-86+34*abs(sin(a)))],12,(.38,.58,.32)) for a in(.1,1,2.2,3.0)]
    p.circ(x,y+u*r,27,8,fill=YEL)
    for q in(-1,1): p.circ(x+q*10,y+u*r-3,3,5,fill=(*INK,1))
def beach(p,t):
    fillrect(p,(.70,.88,.95),0,0,W,H); p.circ(880,660,82,10,fill=YEL)
    for i in range(10): a=i*pi/5+t*.3; p.seg((880+108*cos(a),660+108*sin(a)),(880+145*cos(a),660+145*sin(a)),10,(.93,.70,.25))
    p.line([(-30,1130),(1120,1130),(1120,1420),(-30,1420)],10,(.25,.50,.62),1,True,(.45,.74,.84,1))
    for i in range(3): p.line([(k*110-60+30*sin(t*1.5+i*2),1200+i*62+9*sin(k*1.7+t*3+i)) for k in range(12)],7,(1,1,1),1)
    p.line([(-30,1400),(300,1375),(700,1392),(1120,1370),(1120,2000),(-30,2000)],11,(.76,.64,.42),2,True,(*SAND,1))
def coolcat(p,t,x=800,y=1500,sc=1.05):
    with at(p,x-20,y-15,sc):
        p.line([(-250,-60),(-150,60),(210,60)],15,WOOD[:3]); p.seg((-110,60),(-140,150),13,WOOD[:3]); p.seg((160,60),(190,150),13,WOOD[:3]); p.seg((-10,58),(0,-0),1)
        cat(p,t)
    p.seg((x+235,y+150),(x+190,y-380),12,WOOD[:3]); p.line([(x-60,y-330),(x+10,y-440),(x+175,y-490),(x+290,y-440),(x+320,y-370)],10,close=True,fill=(*RED,1)); p.seg((x+175,y-488),(x+110,y-338),7,(1,1,1)); p.seg((x+180,y-488),(x+230,y-350),7,(1,1,1))
def drink(p,x,y): p.line([(x-36,y-62),(x+36,y-62),(x+24,y+34),(x-24,y+34)],8,close=True,fill=(.98,.72,.45,1),j=1); p.seg((x+4,y-60),(x+34,y-124),8,RED); p.circ(x-34,y-64,17,6,fill=(.75,.86,.4,1))

def s0(p,t,s):                                   # newspaper, hole
    lawn(p,t,s); d=s.D-.62; hole(p,730,1590); q=max(0,t-d); X=330+400*ss(.2,d,t)
    paper(p,900,1700,.15) ; catdoor(p,s,925,1545)
    with inhole(p,730,1590):
        with at(p,X,1175+(1500*q*q if q else -abs(sin(t*9))*10),1.2):
            w=sin(t*9)*42*(q==0); person(p,'meh' if q<.05 else 'scream',t,((-70,190),(70,190)) if q<.05 else ((-110,-90),(110,-90)),((-w-24,335),(w+24,335)))
    if q==0 and t>s.at[0]: big(p.c,"DAVE",1010-0,80,RED,ss(.3,.5,t)*(1-ss(1.5,1.8,t)),x=X)
def s1(p,t,s):                                   # falls; the cut Earth
    if t<s.D*.42:
        tunnel(p,t,2200,.0); fallman(p,540+20*sin(t*7),1010,t,1.45,rot=.08*sin(t*5),news=False)
        y=(1900-t*2200*.75)
        with at(p,150,y+300,1.1): p.circ(0,0,70,9,fill=(.45,.36,.34,1)); [p.circ(q*24,-14,4,6,fill=(*INK,1)) for q in(-1,1)]; p.circ(0,12,13,6,fill=(.96,.66,.62,1)); p.seg((62,-20),(100,-74),12)
    else:
        q=t-s.D*.42; fillrect(p,(.17,.18,.27),0,0,W,H)
        for i in range(40): g=random.Random(i); p.circ(g.uniform(0,W),g.uniform(480,1880),2.5,4,col=(1,1,1))
        cut(p,540,1120,400,-1+.35*q*q)
def s2(p,t,s):                                   # cartoon rules
    tunnel(p,t,1900,.35); fallman(p,540+14*sin(t*7),1180,t,1.25,'scream' if t<s.at[1]-.1 else 'meh',.07*sin(t*5))
    for i,(e,tr) in enumerate((("AIR","HAVA"),("HEAT","SICAKLIK"))):
        a=ss(s.at[0]+.7+i*.75,s.at[0]+.9+i*.75,t); Y=650+i*225
        if a>0:
            with at(p,540,Y,a,-.04+.08*i): p.line([(-230,-90),(230,-90),(230,90),(-230,90)],10,close=True,fill=(1,1,1,1)); big(p.c,L(s,e,tr),30,88 if s.lang=='en' or i==0 else 76,x=0,out=False); k=ss(s.at[0]+.95+i*.75,s.at[0]+1.1+i*.75,t); p.seg((-200,70),(-200+400*k,70-140*k),18,RED) if k>.05 else 0
def meter(p,s,v,y=1610):
    p.line([(180,y-85),(900,y-85),(900,y+60),(180,y+60)],10,close=True,fill=(1,1,1,1),j=1.5); n=f"{int(v if s.lang=='en' else v*1.609):,}"; big(p.c,n+" mph" if s.lang=='en' else n.replace(',','.')+" km/sa",y+22,96,RED,out=False)
def s3(p,t,s):                                   # faster and faster
    k=t/s.D; tunnel(p,t+1.1*t*t,1500,.3+.4*k); sh=10*k*sin(t*60); fallman(p,540+sh,900,t,1.4,rot=.09*sin(t*6)); meter(p,s,1200+11800*k**1.2)
def s4(p,t,s):                                   # the centre
    q=ss(0,s.D*.45,t); fillrect(p,(.17,.18,.27),0,0,W,H)
    for i in range(40): g=random.Random(i); p.circ(g.uniform(0,W),g.uniform(480,1880),2.5,4,col=(1,1,1))
    cut(p,540,1060,370,-.7+.7*q)
    for k in range(8):
        a=k*pi/4+.2; r=ss(s.D*.45,s.D*.5,t)*(120+12*sin(t*12))
        if r>5: p.seg((540+r*.55*cos(a),1060+r*.55*sin(a)),(540+r*cos(a),1060+r*sin(a)),11,RED)
    meter(p,s,13000+4500*q,1640)
def s5(p,t,s):                                   # weightless
    tunnel(p,t,150,1); 
    for i in range(8):
        a=i*pi/4+pi/8; r=460+22*sin(t*5); X=lambda q:(540+q*.78*cos(a),1080+q*1.05*sin(a)); p.seg(X(r-90),X(r+30),15,RED); p.seg(X(r+30),(X(r+30)[0]-48*cos(a-.6),X(r+30)[1]-48*sin(a-.6)),15,RED); p.seg(X(r+30),(X(r+30)[0]-48*cos(a+.6),X(r+30)[1]-48*sin(a+.6)),15,RED)
    
    with at(p,540+10*sin(t*2),925+16*sin(t*2.6),1.1,.16*sin(t*1.7)): person(p,'meh',t,((-120,60+12*sin(t*3)),(120,40+12*sin(t*3+1))),((-60,310),(50,325)))
    with at(p,545,1345+12*sin(t*2.6+1),1,.05*sin(t*2)): p.line([(-120,-34),(120,-34),(120,34),(-120,34)],9,close=True,fill=(.85,.88,.92,1),j=1); big(p.c,L(s,"0 lb","0 kg"),22,60,RED,x=0,out=False)
def s6(p,t,s):                                   # too fast to stop, gravity brakes
    k=t/s.D; tunnel(p,6*t-.45*t*t*6/s.D,900,.75-.55*k); 
    fallman(p,540,980,t,1.35,rot=.07*sin(t*5)); 
    for q in(-1,1):
        for i in range(3): y=1500-i*90-((t*140)%90); p.line([(540+q*250-45,y+34),(540+q*250,y),(540+q*250+45,y+34)],16,(1,1,1),1)
    big(p.c,L(s,"GRAVITY","YERÇEKİMİ"),1625,84,RED,ss(s.at[0]+1.2,s.at[0]+1.4,t))
def popout(p,t,h,x=330,y=1590,face='scream',up=False,sc=1.2):
    """h: height above the rim; feet first at the beach"""
    with inhole(p,x,y):
        if up: 
            with at(p,x,y-h,sc): person(p,face,t,((-120,30+14*sin(t*14)),(120,20+14*sin(t*14+2))),((-40,335),(40,335)))
        else:
            with at(p,x,y-h,sc,pi+.05*sin(t*7)): person(p,face,t,((-115,-20+14*sin(t*14)),(115,-20+14*sin(t*14+2))),((-46+14*sin(t*10),330),(46+14*sin(t*10+2),325)))
def s7(p,t,s):                                   # other side
    beach(p,t); hole(p,330,1590); a=1.0; h=-330+560*(1-(1-min(1,t/1.25))**2); popout(p,t,h if t<1.25 else 230+8*sin(t*4),face='scream' if t<1.5 else 'meh'); coolcat(p,t); drink(p,640,1700)
    big(p.c,L(s,"38 minutes","38 dakika"),700,96,RED,ss(s.at[0]+.3,s.at[0]+.5,t),x=400)
def s8(p,t,s):                                   # zero speed, falls back
    d=s.at[1]-.15; q=max(0,t-d); beach(p,t); hole(p,330,1590); popout(p,t,230+8*sin(t*4)-900*q*q,face='meh' if q==0 else 'scream'); coolcat(p,t); drink(p,640,1700)
    big(p.c,L(s,"0 mph","0 km/sa"),700,120,RED,ss(.35,.5,t)*(1-ss(d,d+.2,t)),x=360)
def s9(p,t,s):                                   # the neighbour
    lawn(p,t,s); hole(p,770,1600); e=s.at[1]; h=lambda t:-260+640*max(0,1-((t-e-.55)/1.0)**2) if t>e-.6 else -400
    neighbor(p,270,1200,t,'angry' if t<e else 'meh',1.2,t<e)
    popout(p,t,h(t),770,1600,'scream',True,1.0)
    bub(p,480,880,L(s,"DAVE! Was this you?!","DAVE! Sen mi yaptın?!"),ss(.1,.25,t)*(1-ss(e-.15,e-.05,t)),-1,RED); bub(p,700,1000 if 0 else 900,L(s,"It was the CAT!","KEDİ yaptı!"),ss(e,e+.12,t),0)
def s10(p,t,s):                                  # forever
    fillrect(p,(.17,.18,.27),0,0,W,H)
    for i in range(40): g=random.Random(i); p.circ(g.uniform(0,W),g.uniform(480,1880),2.5,4,col=(1,1,1))
    u=-cos(t*3.6); cut(p,540,1080,370,u); big(p.c,L(s,"76 minutes, round trip","Gidiş dönüş 76 dakika"),1665,74,RED,ss(s.at[0]+1.6,s.at[0]+1.8,t))
def s11(p,t,s):                                  # the cat
    beach(p,t); 
    q=ss(s.D*.45,s.D*.55,t); h=-300+520*max(0,sin((t-s.D*.35)*2.2)); hole(p,200,1600); popout(p,t,h if t>s.D*.35 else -400,200,1600,sc=.95)
    coolcat(p,t,690,1530,1.35); drink(p,480,1740)
    with at(p,880,1850,.62): catdoor(p,s,0,100)
def s12(p,t,s):
    fillrect(p,SKY,0,0,W,H); p.c.translate(0,150); lawn(p,t,s); hole(p,540,1600); popout(p,t,-300+560*abs(sin(t*1.7)),540,1600,'scream',True,1.1); catdoor(p,s,900,1590)
    p.c.translate(0,-150); endcard(p,t,s.lang)
S=[
 Scene([('N',"This is Dave. Dave just wanted his newspaper.","Bu Dave. Dave sadece gazetesini almak istedi.")],s0,gap=.75,music='calm'),
 Scene([('N',"But this hole goes all the way through the Earth.","Ama bu delik Dünya'nın öbür ucuna kadar gidiyor.")],s1,music='chase'),
 Scene([('N',"Let's pretend there's no air, and no heat.","Diyelim ki içeride hava yok, sıcaklık da yok."),('N',"We like Dave.","Dave'i seviyoruz.")],s2,music='chase'),
 Scene([('N',"Every second, he falls faster.","Her saniye daha hızlı düşüyor."),('DAVE',"Oh no, no, no, no!","Olamaz, hayır, hayır, hayır!")],s3,music='chase'),
 Scene([('N',"At the center, he's going over seventeen thousand miles an hour.","Merkezde hızı saatte yirmi sekiz bin kilometreyi geçiyor.")],s4,music='chase'),
 Scene([('N',"Here, the Earth pulls him in every direction at once. So he weighs nothing.","Burada Dünya onu her yöne aynı anda çekiyor. Yani ağırlığı sıfır."),('DAVE',"Hey! I lost weight!","Aa! Zayıflamışım!")],s5,gap=.5,music='calm'),
 Scene([('N',"But he's too fast to stop. Now gravity is his brake.","Ama duramayacak kadar hızlı. Şimdi yerçekimi onu frenliyor.")],s6,music='chase'),
 Scene([('N',"About thirty-eight minutes after he fell in, he comes out. Feet first.","Düştükten yaklaşık otuz sekiz dakika sonra çıkıyor. Hem de ayakları önde.")],s7,music='bounce'),
 Scene([('N',"And right at the edge, he stops.","Ve tam kenarda duruyor."),('N',"Yeah. That's the problem.","Evet. Sorun da bu.")],s8,gap=.5,music='bounce'),
 Scene([('NEIGHBOR',"Dave! Was this you?!","Dave! Bunu sen mi yaptın?"),('DAVE',"It was the cat!","Kedi yaptı!")],s9,gap=.45,cap=False,music='chase'),
 Scene([('N',"With no air to slow him down, he does this forever.","Onu yavaşlatacak hava yok. Yani bu sonsuza kadar sürüyor.")],s10,gap=.6,music='bounce'),
 Scene([('N',"And the cat? She just wanted a shortcut to the beach.","Peki ya kedi? O sadece plaja kestirme yol istemişti.")],s11,gap=.6,music='bounce'),
 Scene([('N',"Poor Dave. What should happen to him tomorrow?","Zavallı Dave. Yarın başına ne gelsin?")],s12,gap=1.5,music='calm')]
Episode(2,S,[(0,lambda s:s.D-.6,'whoosh'),(1,0,'wind'),(1,.0,'whoosh'),(2,lambda s:s.at[0]+1,'pop'),(2,lambda s:s.at[0]+1.75,'pop'),(3,0,'wind'),(4,lambda s:s.D*.45,'thud'),(5,lambda s:s.at[1],'ding'),(6,0,'wind'),(7,.35,'pop'),(7,.1,'whoosh'),(8,.35,'ding'),(8,lambda s:s.at[1],'whoosh'),(9,0,'crash'),(9,lambda s:s.at[1]-.2,'whoosh'),(10,lambda s:s.at[0]+1.6,'pop'),(11,lambda s:s.D*.5,'whoosh'),(12,0,'thud'),(12,.95,'pop')]).main()
