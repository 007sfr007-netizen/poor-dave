"""Meğerse 2: Esnemek neden bulaşıcı. Kaynaklar: Bartholomew & Cirulli 2014 (222/328), Univ. of Washington (Provine), Norscia & Palagi 2011,
Joly-Mascheroni 2008 (21/29 köpek), NPR/Reissland 2012 (anne karnında), Wikipedia Yawn (oksijen)."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','kit'))
from davekit import *
SK=[(.98,.82,.66,1),(.93,.74,.56,1),(.99,.86,.72,1),(.88,.68,.50,1)]
def rect(p,col,x,y,w,h): p.c.set_source_rgb(*col); p.c.rectangle(x,y,w,h); p.c.fill()
def box(p,x,y,w,h,col,lw=9,j=1): p.line([(x,y),(x+w/2,y),(x+w,y),(x+w,y+h/2),(x+w,y+h),(x+w/2,y+h),(x,y+h),(x,y+h/2)],lw,close=True,fill=(*col,1),j=j)
def pulse(t,a,d=1.5): u=(t-a)/d; return 0 if u<=0 or u>=1 else sin(pi*u)**.7
def yuz(p,o,t,r=64):
    """face on a head of radius 64; o: how far the yawn is open"""
    for s in(-1,1):
        if o>.25: p.line([(s*24-13,-14),(s*24,-22-3*o),(s*24+13,-14)],6,j=.5)
        else: p.c.new_path(); p.c.arc(s*24,-10,7.5,0,7); p.c.set_source_rgb(*INK); p.c.fill()
        if o>.25: p.seg((s*24-15,-34-6*o),(s*24+15,-36-6*o),5,j=.5)
    if o>.08: p.circ(0,24+4*o,13+9*o,7,fill=(.50,.13,.14,1),ry=5+24*o); p.line([(-9,34+16*o),(0,28+16*o),(9,34+16*o)],8,(.93,.50,.50),.4) if o>.5 else 0
    else: p.line([(-13,26),(0,30),(13,26)],6,j=.5)
def sac(p,k,col):
    if k==0: p.line([(-66,-8),(-58,-50),(-10,-78),(44,-64),(66,-10),(40,-36),(-10,-44),(-44,-30)],8,close=True,fill=col,j=1)
    elif k==1: p.line([(-60,70),(-78,0),(-56,-58),(0,-80),(56,-58),(78,0),(60,70),(44,10),(36,-36),(-20,-46),(-46,-10)],8,close=True,fill=col,j=1)
    elif k==2:
        for s in(-1,1): p.line([(s*56,-30),(s*74,-8),(s*62,16)],16,col[:3],1)
    elif k==3: p.line([(-64,-14),(-66,-44),(-20,-84),(40,-74),(66,-40),(94,-30),(60,-22),(0,-34)],8,close=True,fill=col,j=1)
def insan(p,t,o=0,k=0,body=(.45,.62,.78,1),skin=0,hair=(.28,.19,.14,1),hands=((-60,215),(60,215)),feet=((-32,335),(32,335)),skirt=False,coat=False):
    h=list(hands)
    for s,f in zip((-1,1),feet): p.line([(s*16,195),((s*20+f[0])/2+s*8,(195+f[1])/2),f],11); p.seg(f,(f[0]+s*20,f[1]+2),11)
    if k==1: p.line([(-58,-20),(-76,60),(-50,100),(50,100),(76,60),(58,-20)],8,close=True,fill=hair,j=1)
    p.line([(-26,72),(-40,140),(-60 if skirt or coat else -34,270 if skirt or coat else 205),(60 if skirt or coat else 34,270 if skirt or coat else 205),(40,140),(26,72)],9,close=True,fill=body,j=1.5)
    if coat: p.seg((0,90),(0,262),5); p.circ(18,150,3,4)
    if o>.3: h[1]=(h[1][0]+(46-h[1][0])*min(1,o*1.3),h[1][1]+(46-h[1][1])*min(1,o*1.3))
    for s,q in zip((-1,1),h): p.line([(s*28,92),((s*28+q[0])/2+s*18,(92+q[1])/2+10),q],10)
    p.circ(0,0,64,10,fill=SK[skin]); sac(p,k,hair); yuz(p,o,t)
def sayac(p,n,t=9):
    box(p,640,1650,380,110,(1,1,1),9,1); font(p.c,44); p.c.set_source_rgb(*INK); p.c.move_to(672,1720); p.c.show_text("ESNEME:"); big(p.c,str(n),1728,74,RED,x=945,out=False)
def fon(p,a,b,t=0,n=12):
    c=p.c; c.set_source_rgb(*a); c.paint()
    for i in range(n):
        q=i*2*pi/n+t*.12; c.move_to(540,1080); [c.line_to(540+1700*cos(z),1080+1700*sin(z)) for z in(q,q+pi/n)]; c.close_path()
    c.set_source_rgb(*b); c.fill()
def F(s,k): return s.D*k
def s0(p,t,s):
    fon(p,(.45,.42,.66),(.52,.49,.74),t); o=pulse(t,F(s,.42),2.1)
    with at(p,540,1090+8*sin(t*2),3.5): 
        c=p.c; p.line([(-120,330),(-70,96),(70,96),(120,330)],9,close=True,fill=(.92,.55,.36,1),j=1); p.circ(0,0,64,7,fill=SK[0]); p.c.save(); sac(p,0,(.28,.19,.14,1)); p.c.restore(); yuz(p,o,t)
    big(p.c,"DAYANABİLİR MİSİN?",1610,80,RED,ss(F(s,.5),F(s,.55),t)); sayac(p,1 if t>F(s,.62) else 0) if 0 else None
def s1(p,t,s):
    rect(p,(.90,.86,.80),0,0,W,H); rect(p,(.70,.56,.44),0,1500,W,500); p.seg((-10,1500),(W+10,1500),12)
    box(p,250,540,580,330,(.18,.19,.24),14); o=pulse(t%1.7,.1,1.5)
    with at(p,540,700,1.25): p.circ(0,0,64,8,fill=SK[1]); sac(p,3,(.45,.38,.35,1)); yuz(p,o,t)
    n=0
    for r in range(2):
        for i in range(6):
            k=r*6+i; a=F(s,.40)+k*.17 if k%3!=2 else 99; n+=t>a+.4
            with at(p,110+i*172,1130+r*250,.86): insan(p,t,max(pulse(t,a,2.4),.0),[0,1,2,3][(k*7)%4],[(.80,.42,.36,1),(.42,.62,.52,1),(.45,.55,.78,1),(.85,.68,.36,1)][k%4],k%4,[(.28,.19,.14,1),(.55,.33,.18,1),(.62,.62,.62,1),(.36,.33,.45,1)][(k*7)%4])
    big(p.c,"3 kişiden 2'si",990,110,RED,ss(F(s,.72),F(s,.76),t)); sayac(p,1+n)
def s2(p,t,s):
    fon(p,(.93,.84,.66),(.97,.89,.73),t); A=F(s,.40); B=F(s,.66)
    if t<B-.15:
        with at(p,540,980,1.75): insan(p,t,pulse(t,A,1.9),1,(.42,.62,.52,1),2,(.55,.33,.18,1),((-62,150),(62,150)))
        with at(p,540,1345,1.1): p.line([(0,-70),(-170,-100),(-170,80),(0,110),(170,80),(170,-100)],11,close=True,fill=(*RED,1),j=1); p.seg((0,-70),(0,110),8); big(p.c,"ESNEMEK",24,58,(1,1,1),x=0,out=False)
    else:
        q=t-B
        with at(p,500,1090,1.5): insan(p,t,pulse(q,.45,1.9),0,(.45,.55,.78,1),0)
        for x,y,r in((680,960,16),(740,890,26)): p.circ(x,y,r,8,fill=(1,1,1,1))
        with at(p,740,690,ss(0,.2,q)): 
            p.line([(230*cos(k*pi/7)*(1+.08*(k%2)),145*sin(k*pi/7)*(1+.10*(k%2))) for k in range(14)],10,close=True,fill=(1,1,1,1)); p.c.save(); p.c.translate(0,0); p.circ(0,0,62,8,fill=SK[1]); yuz(p,1,t); p.c.restore()
    sayac(p,9+(t>A+.5)+(t>B+.9))
def s3(p,t,s):
    fon(p,(.60,.80,.88),(.66,.85,.92),0); rect(p,(.45,.46,.50),0,1450,W,500); [rect(p,(.95,.93,.85),(i*300-t*620)%1500-250,1660,150,22) for i in range(5)]
    y=8*sin(t*11); p.c.save(); p.c.translate(0,y)
    p.line([(40,1400),(30,880),(80,760),(880,750),(985,900),(1055,1120),(1060,1400)],14,close=True,fill=(.95,.75,.25,1),j=1.5); rect(p,RED,48,1255,1000,30)
    n=0
    for i in range(5):
        x=118+(4-i)*142 if 0 else 118+i*142; k=4-i; a=F(s,.30)+k*.42; o=pulse(t,a,2.0); n+=t>a+.4
        c=p.c; box(p,x-60,835,124,215,(.80,.92,.97),9); c.save(); c.rectangle(x-55,840,114,205); c.clip()
        with at(p,x,985,.82): p.line([(-50,150),(-40,70),(40,70),(50,150)],8,close=True,fill=[(.80,.42,.36,1),(.42,.62,.52,1),(.45,.55,.78,1),(.70,.50,.70,1),(.85,.55,.36,1)][i],j=1); p.circ(0,0,64,9,fill=SK[i%4]); sac(p,[1,3,0,2,1][i],[(.28,.19,.14,1),(.42,.36,.34,1),(.28,.19,.14,1),(.65,.65,.65,1),(.60,.36,.18,1)][i]); yuz(p,o,t)
        c.restore()
    p.line([(835,840),(890,845),(985,1045),(835,1045)],10,close=True,fill=(.80,.92,.97,1),j=1); c=p.c; c.save(); c.rectangle(835,845,150,200); c.clip(); z=F(s,.30)+5*.42
    with at(p,885+4*(t>z)*sin(t*40),985,.78): p.circ(0,0,64,9,fill=SK[1]); sac(p,3,(.30,.30,.36,1)); [p.circ(q*22,-10,14 if t>z else 5,7,fill=(1,1,1,1) if t>z else (*INK,1)) for q in(-1,1)]; [p.circ(q*22,-10,3,5,fill=(*INK,1)) for q in(-1,1)]; p.line([(-24,28),(-10,22),(4,30),(20,22)],7,j=1.5)
    c.restore()
    for x in(230,840): p.circ(x,1405,84,14,fill=(.25,.25,.28,1)); p.circ(x,1405,34,9,fill=(.8,.8,.82,1)); p.seg((x-30*cos(t*14),1405-30*sin(t*14)),(x+30*cos(t*14),1405+30*sin(t*14)),7)
    p.c.restore(); bub(p,740,640,"Dayan, dayan...",ss(z,z+.12,t),1,RED); sayac(p,11+n)
def s4(p,t,s):
    rect(p,(.94,.80,.74),0,0,W,H); rect(p,(.66,.48,.40),0,1520,W,500); p.seg((-10,1520),(W+10,1520),12); box(p,400,590,280,200,(.99,.95,.86),10); p.line([(430,760),(500,670),(560,720),(610,650),(655,760)],8,(.45,.62,.45),1)
    p.line([(60,1500),(50,1080),(110,960),(970,960),(1030,1080),(1020,1500)],14,close=True,fill=(.42,.55,.62,1),j=1.5); L=[(210,.95,2,1,(.55,.45,.60,1),(.65,.65,.65,1)),(430,1.05,0,0,(.80,.42,.36,1),(.28,.19,.14,1)),(655,1.0,1,2,(.42,.62,.52,1),(.55,.33,.18,1)),(860,.74,0,2,(.95,.75,.30,1),(.42,.26,.16,1))]
    n=0
    for i,(x,z,k,sk,b,h) in enumerate(L):
        a=F(s,.16)+i*.5; n+=t>a+.4
        with at(p,x,1420-330*z,z*1.05): insan(p,t,pulse(t,a,2.2),k,b,sk,h,((-50,190),(50,190)),((-60,300),(60,300)))
    p.line([(40,1520),(40,1230),(110,1210),(130,1400),(950,1400),(970,1210),(1040,1230),(1040,1520)],13,close=True,fill=(.36,.48,.56,1),j=1.5)
    for i,(w,a) in enumerate((("1. AİLE",.42),("2. ARKADAŞ",.62),("3. YABANCI",.80))): big(p.c,w,1480+i*0 if 0 else 640+i*100,78 if i else 92,RED,ss(F(s,a),F(s,a)+.12,t),x=540 if 0 else 540) if 0 else None
    z=[i for i,a in enumerate((.42,.62,.80)) if t>F(s,a)]
    if z: big(p.c,("1. AİLE","2. ARKADAŞ","3. YABANCI")[z[-1]],900,112,RED)
    sayac(p,16+n)
def kopek(p,o,t):
    B=(.80,.58,.34,1); p.line([(120,60),(175,10+30*sin(t*12)),(190,-40+34*sin(t*12))],20,B[:3]); p.line([(-60,40),(-70,150),(-60,215),(120,215),(140,120),(90,40)],10,close=True,fill=B,j=1.5)
    for x in(-40,30,95): p.line([(x-18,170),(x-20,222),(x+22,222),(x+16,170)],9,close=True,fill=B,j=1)
    p.circ(0,-20,96,11,fill=B,ry=88); 
    for q in(-1,1): p.line([(q*70,-84),(q*122,-70),(q*128,20),(q*92,30),(q*84,-30)],10,close=True,fill=(.52,.34,.20,1),j=1)
    for q in(-1,1):
        if o>.25: p.line([(q*36-14,-44),(q*36,-54),(q*36+14,-44)],7,j=.5)
        else: p.circ(q*36,-44,6,8,fill=(*INK,1))
    p.circ(0,18+12*o,46,8,fill=(.96,.86,.70,1),ry=32+26*o); p.circ(0,-6,15,6,fill=(*INK,1),ry=11)
    if o>.08: p.circ(0,32+14*o,16+12*o,7,fill=(.50,.13,.14,1),ry=6+26*o); p.line([(-10,46+20*o),(0,40+22*o),(10,46+20*o)],9,(.95,.52,.52),.5) if o>.4 else 0
    else: p.line([(-20,28),(0,36),(20,28)],6,j=.5)
def s5(p,t,s):
    fon(p,(.62,.80,.60),(.68,.85,.66),0); p.line([(-20,1480),(500,1465),(1110,1485),(1110,2000),(-20,2000)],11,close=True,fill=(.46,.66,.42,1)); A=F(s,.05); B=F(s,.26)
    with at(p,290,1040,1.3): insan(p,t,pulse(t,A,1.8),0,(.45,.55,.78,1),0)
    with at(p,745,1200,1.25): kopek(p,max(pulse(t,B,1.8),pulse(t,F(s,.74),1.4)),t)
    if t>F(s,.55): 
        for i in range(29):
            x,y=150+(i%10)*87,560+(i//10)*92; a=F(s,.55)+i*.035
            if t>a:
                on=i<21; q=ss(a,a+.1,t)
                with at(p,x,y,q*.30): p.circ(0,0,96,24,fill=(.80,.58,.34,1) if on else (.85,.85,.85,1),ry=88); [p.line([(z*70,-84),(z*122,-70),(z*120,20),(z*88,20)],20,close=True,fill=(.52,.34,.20,1) if on else (.7,.7,.7,1),j=1) for z in(-1,1)]; p.circ(0,26,26 if on else 8,14,fill=(.50,.13,.14,1) if on else (*INK,1),ry=36 if on else 5)
    big(p.c,"21 / 29",930,120,RED,ss(F(s,.78),F(s,.82),t),x=780) if 0 else None
    sayac(p,20+(t>A+.4)+(t>B+.4))
def s6(p,t,s):
    fon(p,(.24,.30,.42),(.28,.35,.48),0); box(p,120,560,840,820,(.80,.82,.85),16); box(p,175,615,730,640,(.06,.12,.13),12); p.circ(840,1318,20,8,fill=(*RED,1)); p.circ(770,1318,20,8,fill=(.4,.75,.5,1)); p.seg((540,1380),(540,1500),40,(.6,.62,.66)); p.seg((380,1505),(700,1505),30,(.6,.62,.66))
    c=p.c; c.save(); c.rectangle(185,625,710,620); c.clip(); G=(.55,.86,.80)
    c.move_to(540,560); c.arc(540,560,760,pi*.25,pi*.75); c.close_path(); c.set_source_rgb(.10,.22,.23); c.fill()
    for i in range(110): g=random.Random(i+int(t*8)*7); p.circ(g.uniform(200,880),g.uniform(640,1240),2,3,col=(.25,.42,.42))
    o=max(pulse(t,F(s,.42),1.9),0); 
    with at(p,540,935+10*sin(t*2),1.15,-.25+.05*sin(t*1.6)):
        p.line([(40,40),(130,50),(190,120),(170,210),(80,240),(-10,190),(-20,110)],11,G,1.5,True,(.20,.42,.40,1)); p.line([(150,190),(60,150),(110,250),(20,262)],15,G,1.5); p.circ(-60,-20,112,11,col=G,fill=(.26,.50,.47,1),ry=104)
        for q in(-1,1): p.line([(-70+q*42-15,-36),(-70+q*42,-28),(-70+q*42+15,-36)],8,G,.5)
        p.circ(-70,34,8+18*o,8,col=G,fill=(.05,.12,.12,1),ry=4+30*o); p.line([(20,90),(-10,130-40*o),(-34,96-30*o)],13,G,1)
    a=(t*1.1)%1; c.move_to(540,560); c.line_to(540+780*cos(pi*(.25+.5*a)),560+780*sin(pi*(.25+.5*a))); c.set_source_rgba(.6,.95,.88,.35); c.set_line_width(12); c.stroke(); c.restore()
    sayac(p,22+(t>F(s,.42)+.5))
def s7(p,t,s):
    fon(p,(.72,.84,.90),(.77,.88,.94),t); A=F(s,.02); B=F(s,.56)
    with at(p,310,1080,1.4): insan(p,t,pulse(t,A,1.8),3,(.80,.42,.36,1),1,(.42,.36,.34,1))
    box(p,640,980,250,470,(.40,.62,.82),14); p.line([(700,975),(710,900),(820,900),(830,975)],11,close=True,fill=(.75,.78,.82,1),j=1); big(p.c,"O₂" if 0 else "OKSİJEN",1235,44,(1,1,1),x=765,out=False)
    big(p.c,"?",800,230,RED,ss(F(s,.30),F(s,.35),t)*(t<B),x=765,rot=.1*sin(t*5))
    if t>B: k=ss(B,B+.18,t); p.seg((590,900),(590+350*k,900+590*k),34,RED); (p.seg((940,900),(940-350*ss(B+.18,B+.36,t),900+590*ss(B+.18,B+.36,t)),34,RED) if t>B+.2 else 0)
    sayac(p,23+(t>A+.4))
def s8(p,t,s):
    rect(p,(.88,.92,.92),0,0,W,H); rect(p,(.62,.70,.72),0,1500,W,500); p.seg((-10,1500),(W+10,1500),12); box(p,170,540,740,340,(.20,.38,.33),16); big(p.c,"NEDEN",665,96,(1,1,1),x=540,out=False); big(p.c,"ESNİYORUZ?",795,96,(1,1,1),x=540,out=False)
    n=0; e=F(s,.80)
    for i,(x,k,h,b) in enumerate(((210,2,(.65,.65,.65,1),0),(540,1,(.45,.27,.16,1),2),(870,0,(.22,.17,.15,1),1))):
        a=F(s,.24)+i*.62; n+=t>a+.4
        with at(p,x,1090,1.22): insan(p,t,max(pulse(t,a,2.0),pulse(t,F(s,.70)+i*.1,2.6)),k,(1,1,1,1),b,h,((-62,190),(62,190)),coat=True); [p.circ(q*24,-12,17,5) for q in(-1,1)]; p.seg((-7,-12),(7,-12),5)
    sayac(p,24+n+(t>F(s,.80))*3) if t<=e else None
    if t>e: big(p.c,"MEĞERSE!",1610,165,RED,sc=.6+.4*ss(e,e+.15,t),rot=-.04)
X=lambda *a:[('N',q,q) for q in a]
S=[Scene(X("Bunu biliyor muydunuz? Bu video bitmeden esneyebilirsiniz. Hatta belki başladınız bile."),s0,gap=.25,music='bounce'),
 Scene(X("Çünkü esnemek bulaşıcı. Bir araştırmada, üç dakika esneme videosu izleyenlerin üçte ikisi esnedi."),s1,music='bounce'),
 Scene(X("Görmek şart bile değil. Okumak yetiyor. Hatta düşünmek bile yetiyor."),s2,gap=.7,music='bounce'),
 Scene(X("Dolmuşta biri bir başlasa, dalga dalga şoföre kadar gelir."),s3,gap=.9,music='chase'),
 Scene(X("En çok da sevdiklerimizden kapıyoruz. Önce aile, sonra arkadaşlar, en son yabancılar."),s4,music='calm'),
 Scene(X("Köpekler bile insandan kapıyor! Bir deneyde, yirmi dokuz köpekten yirmi biri esnedi."),s5,gap=.5,music='bounce'),
 Scene(X("Bebekler ise, daha anne karnındayken esniyor."),s6,gap=.6,music='calm'),
 Scene(X("Peki neden esniyoruz? Oksijen azaldığı için mi? Deneyler bunu doğrulamadı."),s7,music='bounce'),
 Scene(X("Meğerse bilim insanları da nedenini tam olarak bilmiyormuş. Hâlâ araştırıyorlar."),s8,gap=1.3,music='bounce')]
K=lambda k:(lambda s:s.D*k)
Episode(102,S,[(0,K(.42),'whoosh'),(0,K(.5),'pop'),(1,K(.40),'whoosh'),(1,K(.72),'pop'),(2,K(.40),'whoosh'),(2,K(.66),'pop'),(3,0,'wind'),(3,lambda s:s.D*.30+2.1,'alarm'),(4,K(.42),'pop'),(4,K(.62),'pop'),(4,K(.80),'pop'),(5,K(.26),'whoosh'),(5,K(.55),'pop'),(6,K(.42),'ding'),(7,K(.30),'pop'),(7,K(.56),'thud'),(8,K(.24),'whoosh'),(8,K(.80),'ding')],work='/tmp/megerse').main()
