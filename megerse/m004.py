"""Meğerse 4: Soğan neden ağlatır. Kaynaklar: The Conversation (hücre patlar, enzimler, gaz; hayvan ve zararlıları kaçırmak için), Live Science (gaz korneadaki sinirleri uyarır;
savunma olarak evrimleşmiş olması muhtemel; keskin bıçak, yavaş kesim), Nautilus + arXiv 2505.06016 (kör ve hızlı bıçak daha çok damla; dolap tüyosu tartışmalı, videoda YOK)."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','kit'))
from stil2 import *
ON=(.93,.62,.28); GAS=(.72,.90,.30)
def mutfak(p,t,warm=0):
    c=p.c; c.rectangle(-900,-900,2900,2300); lg(c,0,-200,0,1300,(0,(.36,.72,.74)),(1,(.74,.90,.84))); c.fill()
    for i in range(24):
        for j in range(7): rect(p,(1,1,1,.16 if (i+j)%2 else .05),-900+i*120,640+j*110,112,102)
    rect(p,INK,-900,630,2900,8)
    # window
    c.rectangle(90,40,360,430); lg(c,0,40,0,470,(0,(.99,.86,.55)),(1,(.98,.66,.44))); c.fill_preserve(); c.set_source_rgb(.97,.95,.90); c.set_line_width(30); c.stroke_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke(); p.seg((270,50),(270,460),14,(.97,.95,.90),0); p.seg((100,250),(440,250),14,(.97,.95,.90),0)
    for q in(-1,1): shape(p,[(270+q*210,10),(270+q*60,16),(270+q*130,200),(270+q*215,300)],(.90,.34,.32),8,.25)
    # shelf with pots
    rect(p,(.58,.38,.24),560,330,520,34); rect(p,INK,560,326,520,7); rect(p,INK,560,362,520,7)
    for x,col,h in((630,(.86,.32,.28),110),(770,(.98,.78,.32),150),(910,(.32,.56,.72),120),(1020,(.50,.70,.42),90)): shape(p,[(x-46,326),(x-52,326-h),(x+52,326-h),(x+46,326)],col,8,.3); shape(p,[(x-58,326-h),(x-50,300-h),(x+50,300-h),(x+58,326-h)],(.95,.92,.85),7,.2)
    for i,x in enumerate((620,740,860,980)): p.seg((x,364),(x,440+10*sin(t*2+i)),7); ell(p,x,500+10*sin(t*2+i),40,52,((.80,.82,.86),(.66,.44,.30),(.80,.82,.86),(.90,.66,.30))[i],8)
def tezgah(p,y=1400):
    c=p.c; c.rectangle(-900,y,2900,1400); lg(c,0,y,0,y+700,(0,(.82,.58,.36)),(1,(.50,.31,.22))); c.fill(); rect(p,(.95,.78,.54),-900,y,2900,34); rect(p,INK,-900,y-5,2900,9); rect(p,INK,-900,y+34,2900,6)
    for i in range(9): p.line([(-900+i*330,y+110+i%3*90),(-700+i*330,y+122+i%3*90),(-560+i*330,y+104+i%3*90)],6,(.46,.28,.20),.5)
def tahta(p,x,y,w=430): shape(p,[(x-w,y),(x+w,y),(x+w+30,y+90),(x-w-30,y+90)],(.96,.84,.62),10,.2); p.seg((x-w-30,y+92),(x+w+30,y+92),14,(.66,.46,.30),0)
def sogan(p,t,x=0,y=0,sc=1,f='kotu',look=(0,0),helmet=True,arms=None,cut=0,wet=0,rot=0,cry=0):
    """the onion, radius about 150"""
    with at(p,x,y,sc,rot):
        for i in range(7): a=-.5+i/6; p.line([(a*90,140),(a*130,172),(a*120+8*sin(i),200)],7,(.80,.66,.46),1)
        if not helmet: [p.line([(d*12,-150),(d*34,-215),(d*66,-262+10*sin(t*4+d))],20,(.42,.68,.34),1) for d in(-1,0,1)]
        shape(p,[(0,-176),(44,-138),(120,-92),(162,0),(130,96),(60,142),(0,150),(-60,142),(-130,96),(-162,0),(-120,-92),(-44,-138)],ON,11,.34)
        for d in(-.72,-.38,.38,.72): p.line([(d*30,-150),(d*150,-60),(d*165,20),(d*70,138)],7,(.76,.42,.18),.6)
        ell(p,-86,-50,16,34,(1,.92,.72,.5))
        with at(p,0,8,1.12): yuz(p,t,None,f,look,2,wet)
        if cut: p.line([(70,-150),(96,-60),(84,40),(100,120)],16,(1,1,.9),1); p.line([(70,-150),(96,-60),(84,40),(100,120)],6,j=1)
        if helmet: shape(p,[(-150,-66),(-128,-150),(-60,-204),(0,-214),(60,-204),(128,-150),(150,-66),(0,-92)],(.40,.50,.30),11,.35); shape(p,[(-172,-62),(0,-94),(172,-62),(166,-36),(0,-64),(-166,-36)],(.33,.42,.25),9,.3); [ell(p,xx,yy,18,12,(.30,.38,.22)) for xx,yy in((-70,-130),(-6,-168),(64,-126),(20,-112))]
        for q,h in zip((-1,1),arms or ()): limb(p,[(q*140,40),((q*160+h[0])/2+q*26,(60+h[1])/2+22),h],ON,24); ell(p,h[0],h[1],24,22,(.98,.74,.42),8)
def sprey(p,x,y,sc=1,rot=0):
    with at(p,x,y,sc,rot): shape(p,[(-34,-50),(34,-50),(36,90),(-36,90)],(.86,.30,.28),9,.35); shape(p,[(-22,-86),(22,-86),(26,-50),(-26,-50)],(.88,.88,.90),8,.2); rect(p,(1,.86,.25),-32,4,64,40); big(p.c,"GAZ",34,30,INK,x=0,out=False)
def bulut(p,x,y,r,a=1,f=None,t=0):
    for i in range(7): b=i*.9+t*1.2; ell(p,x+r*.62*cos(b),y+r*.45*sin(b),r*.55,r*.5,(*GAS,.62*a))
    ell(p,x,y,r*.72,r*.62,(*GAS,.9*a))
    if f:
        with at(p,x,y,r/150): yuz(p,t+x,None,f,(-.6,.3),x%5)
def gaz(p,t,x0,y0,x1,y1,n=14,sp=1.4,r=64):
    for i in range(n): u=(t*sp+i/n)%1; g=random.Random(i); s=sin(pi*min(1,u*1.05)); ell(p,lerp(x0,x1,u)+g.uniform(-70,70)*u,lerp(y0,y1,u)+g.uniform(-70,70)*u,r*(.3+u),r*(.3+u),(*GAS,.62*(1-u*.6)))
def usta(p,t,x,y,sc=1,f='bagir',look=(0,0),hands=((-190,330),(150,320)),wet=0,cry=0,goz=False,knife=True,red=0):
    """the cook behind the counter, head centre at x,y"""
    with at(p,x,y,sc):
        shape(p,[(-50,86),(-140,140),(-168,330),(-160,560),(160,560),(168,330),(140,140),(50,86)],(.97,.96,.93),11,.28); shape(p,[(-86,210),(86,210),(112,560),(-112,560)],(.86,.32,.30),9,.25); [ell(p,q*18,z,7,7,INK) for q in(-1,1) for z in(140,180)]
        for q in(-1,1): ell(p,q*96,2,18,24,SK[0],8)
        shape(p,[(0,-98),(62,-80),(96,-14),(80,56),(40,92),(0,98),(-40,92),(-80,56),(-96,-14),(-62,-80)],SK[0],9,.22)
        if red: [ell(p,q*36,-10,44,48,(.95,.35,.32,.5*red)) for q in(-1,1)]
        yuz(p,t,None,f,look,5,wet)
        shape(p,[(-64,30),(-28,16),(0,26),(28,16),(64,30),(30,42),(0,36),(-30,42)],(.25,.17,.14),7)
        shape(p,[(-92,-54),(-104,-150),(-60,-206),(0,-190),(60,-210),(108,-150),(92,-54),(0,-74)],(1,1,1),10,.18); shape(p,[(-96,-60),(0,-82),(96,-60),(92,-26),(0,-46),(-92,-26)],(.93,.93,.95),8,.1)
        if cry:
            for q in(-1,1):
                for i in range(7): u=(t*1.6+i/7)%1; ell(p,q*(44+190*u*cry),0-120*u+330*u*u,15,20,(.45,.76,.98),5)
        if goz: shape(p,[(-86,-44),(0,-52),(86,-44),(92,-6),(74,28),(18,22),(0,2),(-18,22),(-74,28),(-92,-6)],(.96,.62,.20),10); [ell(p,q*42,-12,34,27,(.62,.86,.96),7) or ell(p,q*42+look[0]*9,-12+look[1]*7,10,11,INK) for q in(-1,1)]; p.line([(104,60),(130,-20),(126,-190)],26,INK,0); p.line([(104,60),(130,-20),(126,-190)],15,(.96,.62,.20),0)
        for q,h in zip((-1,1),hands): limb(p,[(q*138,170),((q*160+h[0])/2+q*36,(190+h[1])/2+20),h],(.97,.96,.93),40); ell(p,h[0],h[1],30,28,SK[0],9)
        if knife: 
            with at(p,hands[1][0],hands[1][1],1,.0): shape(p,[(-16,-14),(16,-14),(16,60),(-16,60)],(.35,.22,.18),8); shape(p,[(-22,-14),(26,-14),(26,-190),(-10,-220),(-26,-150)],(.86,.89,.93),9,.3)
def s0(p,t,s):
    A=w(s,'Sana')
    if t<A:
        u=back((t-.25)/.35); k=ss(.75,A,t)
        with cam(p,540,1120,lerp(1.95,2.2,t/A),.03*sin(t*9),4,t): mutfak(p,t); tezgah(p); tahta(p,540,1390); sogan(p,t,520,1230,1.0,'kotu' if t<.7 else 'bagir',(.5,.2),arms=((-170,90),(150,120-150*max(0,u)))); sprey(p,680,1350-150*max(0,u),.95,-.12-.5*k)
        for i in range(9):
            v=(t*1.7+i/9)%1; g=random.Random(i); k>0 and ell(p,lerp(770,540,v)+g.uniform(-260,260)*v,lerp(1080,1120,v)+g.uniform(-300,300)*v,40+330*v,40+300*v,(*GAS,.42*k*(1-v*.7)))
        vig(p)
    else:
        q=t-A; z=lerp(1.9,1.0,back(q/.35))
        with cam(p,540,lerp(1130,1010,ss(0,.3,q)),z,0,9*max(0,1-q),t):
            mutfak(p,t); usta(p,t,790,820,1.0,'bagir',(-1,.4),((-150,140),(170,130)),cry=1,knife=False,red=1); tezgah(p); tahta(p,420,1390,360); sogan(p,t,330,1240,1.12,'bagir',(1,-.3),arms=((-190,-40),(200,-40))); sprey(p,560,1180,1.25,.5); gaz(p,t,610,1100,780,840,16,2.2)
        vig(p); yazi(p,"PSSST!",330,850,150,(q-.12)/.18,GAS,-.1)
def hucre(p,x,y,r,t,b,k):
    """a cell; b: burst 0..1"""
    if b<1:
        q=1+.25*sin(b*pi); shape(p,[(x+r*q*cos(i*pi/4+.2)*(1+.05*sin(t*5+i+k)),y+r*q*sin(i*pi/4+.2)*(1+.05*cos(t*5+i+k))) for i in range(8)],(.88,.96,.72),9,.2)
        ell(p,x-r*.3,y+r*.34,r*.2,r*.2,(.62,.42,.78),6); ell(p,x+r*.34,y+r*.38,r*.18,r*.18,(.98,.62,.30),6)
        with at(p,x,y-r*.12,r/170): yuz(p,t,None,'smile' if b<=0 else 'sok',(1,0),k)
def s1(p,t,s):
    A=w(s,'patlar'); B=w(s,'havaya'); C=w(s,'hücreleri')
    if t<C-.05:
        d=abs(sin(t*9)); 
        with cam(p,560,960,lerp(1.25,1.4,t/C),0,4*(d<.25),t): mutfak(p,t); usta(p,t,700,790,1.0,'ne',(-.6,.8),((-190,370),(60,420-120*d)),knife=True); tezgah(p); tahta(p,540,1390); sogan(p,t,540,1262,1.0,'sok',(.6,-1),helmet=False,cut=1); 
        vig(p); yazi(p,"ÇAT!",270,760,150,(t-.35)/.15,(1,1,1),-.08)
    else:
        c=p.c; c.rectangle(0,0,W,H); lg(c,0,0,0,H,(0,(.98,.93,.72)),(1,(.80,.88,.52))); c.fill(); bl=ss(A-.06,A+.12,t); kx=lerp(-300,1250,ss(C,A+.15,t))
        G=[(230,760),(560,720),(880,770),(160,1090),(500,1060),(840,1110),(270,1430),(620,1400),(940,1450)]
        for k,(x,y) in enumerate(G): hucre(p,x,y,158,t,bl if t<A+.12 else 1,k)
        if t>A:
            q=t-A
            for k,(x,y) in enumerate(G):
                for i in range(8): a=i*.785+k; d=60+420*(1-math.exp(-q*5)); ell(p,x+d*cos(a)*.5,y+d*sin(a)*.5,18*max(0,1-q*1.2)+1,18*max(0,1-q*1.2)+1,(.62,.42,.78,.9) if i%2 else (.98,.62,.30,.9))
            for k,(x,y) in enumerate(G): u=ss(B-.35,B+.5,t); u>0 and bulut(p,x,y-u*(90+50*(k%3)),(90+60*u),u,'kotu' if k%2==0 else None,t)
        if t<A+.3:
            with at(p,kx,1080,2.6,1.15): shape(p,[(-22,-14),(26,-14),(26,-190),(-10,-220),(-26,-150)],(.86,.89,.93),5,.3)
        vig(p,.3); yazi(p,"PAT!",540,640,220,(t-A)/.15 if t<B else 0,(1,.45,.35),-.06)
def goz(p,x,y,r,t,red,look=(0,0)):
    c=p.c; shape(p,[(x-r*1.75,y),(x-r*.9,y-r*.95),(x,y-r*1.2),(x+r*.9,y-r*.95),(x+r*1.75,y),(x+r*.9,y+r*.9),(x,y+r*1.1),(x-r*.9,y+r*.9)],(1,1,1),16)
    rg(c,x,y,r*1.7,(0,(1,.3,.25,0)),(.5,(1,.3,.25,.1*red)),(1,(1,.25,.2,.75*red))); path(c,[(x-r*1.75,y),(x-r*.9,y-r*.95),(x,y-r*1.2),(x+r*.9,y-r*.95),(x+r*1.75,y),(x+r*.9,y+r*.9),(x,y+r*1.1),(x-r*.9,y+r*.9)]); c.fill()
    if red>.3:
        for a in(.25,-.3,2.9,3.5,.6,2.5): p.line([(x+r*1.5*cos(a),y+r*.85*sin(a)),(x+r*1.15*cos(a+.1),y+r*.75*sin(a+.12)),(x+r*.86*cos(a),y+r*.66*sin(a))],7,(.90,.28,.26),1)
    X,Y=x+look[0]*r*.3,y+look[1]*r*.2; ell(p,X,Y,r*.62,r*.62,(.45,.30,.18),11); ell(p,X,Y,r*.32,r*.32,INK); ell(p,X+r*.2,Y-r*.22,r*.13,r*.13,(1,1,1))
def beyin(p,t,x,y,r,f='bagir'):
    shape(p,[(x+r*cos(i*pi/7)*(1+.09*(i%2)),y+r*.82*sin(i*pi/7)*(1+.09*(i%2))) for i in range(14)],(.97,.62,.66),12,.25)
    for q in(-1,1): p.line([(x+q*r*.35,y-r*.74),(x+q*r*.62,y-r*.52),(x+q*r*.36,y-r*.36)],9,(.80,.38,.44),.6)
    p.seg((x,y-r*.8),(x,y-r*.42),9,(.80,.38,.44))
    for q in(-1,1):
        for a,b in((.92,-.12),(.86,.22),(.66,.52)): p.line([(x+q*r*a,y+r*b),(x+q*r*(a-.16),y+r*(b+.10)),(x+q*r*(a-.26),y+r*(b-.02))],9,(.80,.38,.44),.6)
    with at(p,x,y+r*.12,r/170): yuz(p,t,None,f,(0,.4),1)
    shape(p,[(x-r*.72,y-r*.62),(x-r*.5,y-r*1.12),(x,y-r*1.3),(x+r*.5,y-r*1.12),(x+r*.72,y-r*.62),(x,y-r*.76)],(.88,.22,.20),11,.3); shape(p,[(x-r*.95,y-r*.58),(x,y-r*.76),(x+r*.95,y-r*.58),(x+r*.9,y-r*.46),(x,y-r*.62),(x-r*.9,y-r*.46)],(.74,.16,.16),9); ell(p,x,y-r*.98,r*.13,r*.15,(1,.84,.30),7)
def s2(p,t,s):
    A=w(s,'yanar'); B=w(s,'Beynin'); C=w(s,'hortumu')
    if t<B:
        rect(p,SK[0],0,0,W,H); c=p.c; rg(c,540,1000,1200,(0,(1,.86,.70)),(1,(.86,.56,.42))); c.paint(); p.line([(180,690+20*sin(t*20)*(t>A)),(520,560),(900,640)],60,(.25,.17,.14),2)
        r=ss(A-.2,A+.2,t); goz(p,540,1080,300*(1+.03*sin(t*30)*r),t,r,(.5*sin(t*6),0) if t<A else (.1*sin(t*50),0))
        for k in range(4): u=.30+.70*ss(0,A,t); bulut(p,lerp(1350,820,u)-k*40+60*sin(t*3+k),lerp(500,820,u)+k*190-160,120,.95,'kotu' if k!=2 else 'bagir',t)
        vig(p,.35); yazi(p,"YANDIM!",540,640,170,(t-A)/.18,(1,.45,.35),-.05)
    else:
        c=p.c; f=.5+.5*sin(t*16); c.rectangle(0,0,W,H); lg(c,0,0,0,H,(0,(.62+.25*f,.16,.20)),(1,(.28,.08,.18))); c.fill()
        for i in range(10): a=i*2*pi/10+t*3; c.move_to(540,980); c.line_to(540+1700*cos(a),980+1700*sin(a)); c.line_to(540+1700*cos(a+.3),980+1700*sin(a+.3)); c.close_path(); c.set_source_rgba(1,.45,.30,.20); c.fill()
        on=ss(C,C+.2,t)
        with cam(p,540,1010,lerp(1.15,1.0,ss(B,C,t)),0,5,t):
            beyin(p,t,440,1050,290); limb(p,[(230,1220),(260,1340),(560,1330)],(.97,.62,.66),36); limb(p,[(650,1200),(720,1290),(700,1330)],(.97,.62,.66),36); p.line([(-60,1640),(200,1520),(480,1350),(720,1330)],60,INK,0); p.line([(-60,1640),(200,1520),(480,1350),(720,1330)],42,(.95,.74,.24),0); shape(p,[(700,1290),(820,1306),(820,1362),(700,1376)],(.82,.84,.88),9,.3)
            if on: 
                for i in range(34): u=(t*2.2+i/34)%1; g=random.Random(i); ell(p,830+u*420,1334+g.uniform(-30,30)*(1+4*u)-120*u+260*u*u,20+26*u,20+26*u,(.45,.78,.99,.95),5 if i%3==0 else 0)
        vig(p,.35); yazi(p,"SU! SU!",700,1540,170,(t-C)/.18,(.62,.88,1),.05)
def toprak(p,t):
    c=p.c; c.rectangle(-900,-900,2900,1700); lg(c,0,-100,0,800,(0,(.32,.68,.92)),(1,(.86,.95,.86))); c.fill(); [cloud(p,(i*520+t*40)%2100-500,380+(i%2)*90,1.0,.95) for i in range(4)]
    c.rectangle(-900,800,2900,1500); lg(c,0,800,0,1900,(0,(.56,.37,.25)),(1,(.24,.15,.14))); c.fill()
    for i in range(60): g=random.Random(i); ell(p,g.uniform(-600,1700),g.uniform(880,2000),g.uniform(8,30),g.uniform(6,20),((.42,.27,.19),(.68,.50,.36),(.33,.21,.17))[i%3])
    shape(p,[(-900+i*60,790+(24 if i%2 else -26)) for i in range(50)]+[(2100,860),(-900,860)],(.40,.68,.32),9)
def kostebek(p,t,x,y,sc=1,f='smile',look=(-1,0),cry=0,flip=1,run=0):
    G=(.42,.34,.38)
    with at(p,x,y,sc,.06*sin(t*20)*run):
        p.c.scale(flip,1); shape(p,[(-110,60),(-60,-20),(80,-30),(210,40),(230,130),(120,170),(-60,160)],G,11,.3)
        for q in(0,1): limb(p,[(20+q*120,140),(10+q*120+34*sin(t*24+q*3)*run,190)],G,28)
        shape(p,[(0,-98),(66,-80),(98,-14),(82,56),(40,92),(0,98),(-40,92),(-82,56),(-98,-14),(-66,-80)],G,11,.25); yuz(p,t,None,f,look,1); ell(p,-6,22,34,25,(.98,.62,.66),8); [p.seg((q*40,30+e*12),(q*104,22+e*22),4,j=.6) for q in(-1,1) for e in(0,1)]
        shape(p,[(-120,90),(-70,70),(-40,110),(-70,146),(-120,136)],(.98,.72,.70),9,.2)
        if cry: [ell(p,q*(40+130*((t*1.8+i/5)%1)),-10-60*((t*1.8+i/5)%1)+200*((t*1.8+i/5)%1)**2,12,17,(.45,.76,.98),5) for q in(-1,1) for i in range(5)]
def s3(p,t,s):
    A=w(s,'kaçırmak'); I=w(s,'kemiren')
    with cam(p,lerp(560,540,t/s.D),1150,lerp(1.32,1.12,ss(A,A+.3,t)) if t>A-.1 else lerp(1.12,1.32,t/A),0,7*max(0,1-abs(t-A-.2)*3),t):
        toprak(p,t); shape(p,[(480,1100),(700,1040),(1300,1080),(1700,1060),(1700,1420),(1200,1440),(700,1430),(520,1380)],(.20,.12,.13),11)
        for d in(-1,0,1): p.line([(300+d*16,1060),(300+d*50,880),(300+d*110,640+20*sin(t*2+d))],34,INK,0); p.line([(300+d*16,1060),(300+d*50,880),(300+d*110,640+20*sin(t*2+d))],20,(.42,.72,.34),0)
        if t<A:
            kostebek(p,t,lerp(1050,640,ss(0,I,t))+(12*sin(t*30) if t>I else 0),1240,.95,'smile' if t<I else 'talk'); sogan(p,t,310,1230,1.15,'ne' if t<I else 'kotu',(1,0),helmet=t>I)
            if t>I: yazi(p,"KIRT KIRT",700,980,84,(t-I)/.2,(1,1,1),.06)
        else:
            q=t-A; sogan(p,t,310,1230,1.15,'bagir',(1,0),arms=((-190,-30),(190,10))); sprey(p,520,1230,1.1,1.2); gaz(p,t,590,1230,1150,1180,18,2.0,84); kostebek(p,t,700+620*max(0,q-.35)**1.3,1240,.95,'bagir',(-1,-.2),1,-1 if q>.35 else 1,1); yazi(p,"DEFOL!",720,960,150,(q-.05)/.18,GAS,-.08)
    vig(p)
def s4(p,t,s):
    A=w(s,'keskin'); B=w(s,'yavaş'); d=(sin(t*2.6) if t>B else sin(t*5))
    with cam(p,560,lerp(900,960,t/s.D),lerp(1.1,1.32,ss(B-.1,B+.3,t))):
        mutfak(p,t); usta(p,t,690,790,1.05,'smile',(-.5,.8),((-210,340),(70,430-60*abs(d))),knife=True); tezgah(p); tahta(p,540,1390); sogan(p,t,520,1262,1.0,'uz',(.6,-1),helmet=False,cut=t>B)
        if t>A and t<B:
            for i in range(4): a=i*pi/2+t*2; X,Y=765,1050; p.seg((X-46*cos(a),Y-46*sin(a)),(X+46*cos(a),Y+46*sin(a)),10,(1,1,.85))
    vig(p)
def s5(p,t,s):
    B=w(s,'Kendini'); C=w(s,'koruyormuş')
    with cam(p,lerp(500,540,ss(0,B,t)),lerp(1130,950,ss(B-.1,B+.25,t)),lerp(1.65,1.0,ss(B-.1,B+.25,t)),0,3 if t<B else 0,t):
        mutfak(p,t); usta(p,t,770,850,1.0,'smile' if t<C else 'talk',(-1,.4),((-150,330),(210,60-20*sin(t*10))),goz=True,knife=False); tezgah(p); tahta(p,420,1390,360)
        sogan(p,t,370,1240,1.12,'uz' if t<B else 'sok',(1,-.6),arms=((-150,120),(150,120)) if t<B else ((-190,-90),(190,-90)),wet=4,helmet=True)
        if t<B: shape(p,[(480,1270),(560,1250),(590,1340),(500,1370)],(1,1,1),8,.1)
        else: sprey(p,600,1420,1.0,1.5); limb(p,[(190,1180),(166,960)],(.60,.42,.28),12); shape(p,[(166,960),(60,950),(50,1060),(172,1070)],(1,1,1),8,.12)
    vig(p,.3); yazi(p,"MEĞERSE!",540,610,175,(t-C)/.2,(1,.86,.25),-.05)
N=lambda q:('N',q,q)
S=[Scene([N("Soğan seni ağlatmıyor. Sana saldırıyor!")],s0,gap=.45,music='bounce'),
 Scene([N("Bıçak değince hücreleri patlar, ve havaya bir gaz yayılır.")],s1,gap=.3,music='chase'),
 Scene([N("Gaz gözüne gelince, gözün yanar. Beynin de hemen hortumu açar!")],s2,gap=.4,music='chase'),
 Scene([N("Peki neden? Büyük ihtimalle, onu kemiren hayvanları kaçırmak için!")],s3,gap=.6,music='bounce'),
 Scene([N("Az ağlamak istersen, keskin bıçak kullan, ve yavaş kes.")],s4,gap=.3,music='calm'),
 Scene([N("Meğerse soğan zalim değilmiş. Kendini koruyormuş.")],s5,gap=.9,music='bounce')]
if __name__=='__main__':
    Ep(104,S,[(0,L('Sana'),'crash'),(0,L('Sana',.05),'whoosh'),(1,.35,'thud'),(1,L('patlar'),'pop'),(1,L('patlar',.08),'crash'),(1,L('havaya'),'whoosh'),(2,L('yanar'),'thud'),(2,L('Beynin'),'alarm'),(2,L('Beynin',.75),'alarm'),(2,L('hortumu'),'splash'),
     (3,L('kemiren'),'pop'),(3,L('kaçırmak'),'whoosh'),(3,L('kaçırmak',.35),'screech'),(4,L('keskin'),'ding'),(4,L('yavaş'),'pop'),(5,L('Kendini'),'whoosh'),(5,L('koruyormuş'),'ding'),(5,L('koruyormuş'),'thud')],work='/tmp/megerse').main()
