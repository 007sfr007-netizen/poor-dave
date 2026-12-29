"""Meğerse 1: Derinkuyu yeraltı şehri. Kaynaklar: Snopes, History, Atlas Obscura, Wikipedia."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','kit'))
from davekit import *
ROCK=(.86,.72,.52); DK=(.27,.19,.15); LAMP=(1,.80,.42); STONE=(.80,.76,.68)
def rect(p,col,x,y,w,h): p.c.set_source_rgb(*col); p.c.rectangle(x,y,w,h); p.c.fill()
def box(p,x,y,w,h,col,lw=9,j=1): p.line([(x,y),(x+w/2,y),(x+w,y),(x+w,y+h/2),(x+w,y+h),(x+w/2,y+h),(x,y+h),(x,y+h/2)],lw,close=True,fill=(*col,1),j=j)
def poly(p,pts,col,lw=9):
    c=p.c; c.new_path(); [c.line_to(*q) for q in pts]; c.close_path(); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
def glow(p,x,y,r,a=.75):
    g=cairo.RadialGradient(x,y,5,x,y,r); g.add_color_stop_rgba(0,*LAMP,a); g.add_color_stop_rgba(1,*LAMP,0); p.c.set_source(g); p.c.arc(x,y,r,0,7); p.c.fill()
def amca(p,face='meh',t=0,hands=((-60,215),(60,215)),feet=((-32,335),(32,335)),body=(.45,.52,.38,1),cap=(.42,.36,.34,1),who='nb',skin=(.97,.80,.62,1)):
    person(p,face,t,hands,feet,body,skin,who)
    p.line([(-68,-24),(-62,-62),(-10,-88),(50,-70),(66,-34),(98,-24),(60,-20),(0,-30)],9,close=True,fill=cap,j=1)
def kadin(p,face,t,hands,col=(.78,.35,.40,1)):
    p.line([(-40,72),(-92,335),(92,335),(40,72)],10,close=True,fill=col,j=1.5)
    for s,h in zip((-1,1),hands): p.line([(s*30,100),((s*30+h[0])/2+s*14,(100+h[1])/2+8),h],10)
    p.line([(-78,60),(-84,-20),(-50,-78),(0,-90),(50,-78),(84,-20),(78,60),(0,86)],9,close=True,fill=(.93,.88,.78,1),j=1.2)
    p.circ(0,-2,54,8,fill=(.97,.80,.62,1))
    for s in(-1,1): p.circ(s*20,-8,4,7,fill=(*INK,1))
    p.line([(-14,24),(0,31),(14,24)],6,j=.6)
def tavuk(p,t,walk=1,egg=False):
    a=sin(t*12)*10*walk
    p.seg((-10,48),(-14+a,82),8,(.95,.60,.20)); p.seg((16,48),(18-a,82),8,(.95,.60,.20))
    p.line([(-86,-44),(-60,-2),(-38,-14),(10,-20),(34,-66),(66,-66),(74,-30),(58,24),(20,54),(-40,46),(-78,6)],9,close=True,fill=(1,1,1,1),j=1.4)
    p.line([(36,-68),(40,-92),(50,-74),(58,-94),(68,-66)],7,close=True,fill=(*RED,1),j=1); p.line([(74,-46),(102,-38),(74,-30)],7,close=True,fill=(.98,.72,.30,1),j=.8)
    p.circ(56,-48,4,6,fill=(*INK,1)); p.line([(-34,2),(-10,22),(16,6)],6,j=1)
def lamba(p,x,y): glow(p,x,y,120); p.line([(x-13,y+12),(x,y-26),(x+13,y+12)],6,close=True,fill=(1,.68,.25,1),j=2.5); p.seg((x-20,y+14),(x+20,y+14),8)
def goat(p,t):
    with at(p,0,0,.72): cow(p,t*.2)
def oda(p,x,y,w,h,k,t):
    """one lit cave room with something in it"""
    box(p,x,y,w,h,DK,10,2.5); lamba(p,x+w*.82,y+52); g=random.Random(k); f=y+h
    q=k%7
    if q in(0,3,5):
        for i in range(2): 
            with at(p,x+70+i*82,f-78+4*sin(t*4+i+k),.225): (amca if i else (lambda p,*a,**b: person(p,'meh',t,body=(.75,.45,.35,1),skin=(.97,.80,.62,1),who='x')))(p,'meh',t)
    elif q==1:
        with at(p,x+105,f-52,.62): cow(p,t*.3)
    elif q==2:
        for i in range(3): p.circ(x+48+i*56,f-34,25,7,fill=(*WOOD[:3],1),ry=32); p.seg((x+24+i*56,f-34),(x+72+i*56,f-34),5)
    elif q==4:
        with at(p,x+100,f-44,.52): tavuk(p,t+k,.3)
    else: p.seg((x+110,f-10),(x+110,y+34),10,STONE); p.seg((x+82,y+62),(x+138,y+62),10,STONE)
def sehir(p,t,oy,n=18,first=0,LH=250):
    """rock with n levels, top level at oy; shaft in the middle"""
    rect(p,ROCK,-10,max(-10,oy-120),W+20,H+40)
    for i in range(70):
        g=random.Random(i); y=(g.uniform(0,LH*n)+oy)
        if -20<y<H+20 and y>oy-60: p.seg((g.uniform(0,W),y),(g.uniform(0,W),y),7,(.74,.60,.42),1)
    rect(p,DK,498,oy-130,84,LH*n+120); p.seg((498,max(-20,oy-120)),(498,min(H+20,oy+LH*n)),9); p.seg((582,max(-20,oy-120)),(582,min(H+20,oy+LH*n)),9)
    for k in range(n):
        y=oy+k*LH
        if y<-LH or y>H: continue
        for s in(0,1): 
            x=45+(k%2)*22 if s==0 else 640+(k%2)*22; oda(p,x,y,330,178,k*2+s+first,t+k)
            a,b=(x+330,x+330-46) if s==0 else (x,x+46)
            rect(p,DK,min(a,498 if s==0 else 582),y+96,abs((498 if s==0 else 582)-a),70)
def koy(p,t,gy=1240,ev=True):
    rect(p,(.78,.89,.94),0,0,W,gy+20)
    for i in range(3): cloud(p,(180+i*400+t*14)%1350-120,[600,720,560][i],[.8,1,.7][i])
    for x,s in((120,1),(300,.8),(930,1.15),(780,.7)): p.line([(x-95*s,gy+20),(x-55*s,gy-190*s),(x-8,gy-330*s),(x+45*s,gy-190*s),(x+95*s,gy+20)],9,close=True,fill=(.93,.82,.64,1),j=1.5); p.line([(x-62*s,gy-215*s),(x-6,gy-352*s),(x+52*s,gy-215*s)],10,close=True,fill=(.62,.50,.42,1),j=1.5)
    p.line([(-30,gy),(350,gy-10),(720,gy+5),(1120,gy-6),(1120,gy+900),(-30,gy+900)],10,close=True,fill=(.90,.80,.58,1))
def kuyu(p,x,y,s=1):
    with at(p,x,y,s):
        for q in(-1,1): p.seg((q*118,-60),(q*118,-330),14,WOOD[:3])
        p.line([(-160,-320),(0,-420),(160,-320)],11,close=True,fill=(*RED,1),j=1); box(p,-135,-110,270,130,STONE); p.seg((-130,-46),(130,-46),6); p.seg((-50,-104),(-50,-50),6); p.seg((44,-42),(44,14),6); p.circ(0,-112,132,9,fill=(*DK,1),ry=26)
def icduvar(p,x=560):
    rect(p,(.95,.88,.76),0,0,W,1500); 
    for r in range(9):
        for c in range(4):
            X=x+c*150-(r%2)*75; box(p,max(x,X),620+r*98,min(150,X+150-x) if X<x else 150,98,STONE if (r+c)%3 else (.74,.69,.60),8,1.2)
    rect(p,(.70,.55,.40),0,1500,W,500); p.seg((-10,1500),(W+10,1500),13); 
    for i in range(5): p.seg((-10,1570+i*80),(W+10,1570+i*80),5,(.58,.44,.32))
def cekic(p,x,y,r):
    with at(p,x,y,1,r): p.seg((0,60),(0,-210),15,WOOD[:3]); box(p,-62,-262,124,74,(.55,.57,.62))
def s0(p,t,s):
    H0=s.D*.50; q=t-H0; sh=24*math.exp(-6*q)*sin(q*80) if q>0 else 0; p.c.save(); p.c.translate(sh,0); icduvar(p)
    if q>0:
        k=ss(0,.12,q); P=[(810+235*k*(1+.16*cos(i*2.7))*cos(i*pi/7),1070+330*k*(1+.12*sin(i*3.1))*sin(i*pi/7)) for i in range(14)]
        p.line(P,14,close=True,fill=(*DK,1)); c=p.c; c.save(); c.new_path(); [c.line_to(*z) for z in P]; c.close_path(); c.clip(); c.translate(570,730); c.scale(.46,.46); sehir(p,t,40,8); c.restore(); p.line(P,14,close=True)
        for i in range(14): g=random.Random(i); X=790+q*g.uniform(-700,260); Y=1050+g.uniform(-240,240)+q*g.uniform(-500,60)+1100*q*q; box(p,X,min(Y,1510+i*14),46,36,STONE,7) if q<1.4 else 0
        if q<.9: big(p.c,"GÜÜM!",700,150,RED,x=430,sc=.7+.3*ss(0,.1,q),rot=-.08)
    a=-1.05+ (1.75*ss(H0-.16,H0,t) if t>H0-.3 else .12*sin(t*5)); hx,hy=(330+70*sin(a),1090-40*cos(a))
    if q<.7: cekic(p,hx+20,hy,a)
    with at(p,300,1060,1.28): amca(p,'angry' if q<0 else 'scream',t,(((hx-290)/1.28,(hy-1040)/1.28),((hx-265)/1.28,(hy-1015)/1.28)) if q<.7 else ((-95,-40),(110,-30)))
    p.c.restore()
def s1(p,t,s):
    icduvar(p); big(p.c,"1963",640,150,RED,ss(.15,.3,t),x=285,rot=-.05); p.line([(770,1500),(745,1390),(790,1330),(850,1345),(875,1420),(850,1500)],11,close=True,fill=(*DK,1))
    for i in range(3):
        a=s.D*(.36+.17*i); q=t-a
        x=60+q*620 if q>0 else 60
        if q>0 and x<800:
            c=p.c; c.save(); c.rectangle(0,0,812,H); c.clip()
            with at(p,x+60,1432-abs(sin(t*12+i))*14,.95): tavuk(p,t+i)
            c.restore()
    with at(p,300,1090,1.2): amca(p,'meh',t,((-60,215),(74,20) if sin(t*3)>0 else (84,30)))
    q=ss(s.D*.6,s.D*.64,t); big(p.c,"?",890,170,RED,q,x=470,rot=.1*sin(t*6))
def s2(p,t,s):
    rect(p,ROCK,0,0,W,H); k=t/s.D; v=t*330
    c=p.c; c.save(); c.translate(-v*.75,-v*.62)
    P=[(-200,270),(2600,2585),(2600,3300),(-200,985)]; poly(p,P,DK,12)
    for i in range(34): x=-120+i*80; y=1050+(x+120)*.827; p.seg((x,y),(x+80,y),9,(.70,.57,.42),1); p.seg((x+80,y),(x+80,y+66),9,(.70,.57,.42),1)
    for i in range(7): lamba(p,160+i*330,690+i*273)
    c.restore(); 
    glow(p,620,1100,420,.4)
    with at(p,470,1130-abs(sin(t*7))*12,1.12): amca(p,'scream' if k>.6 else 'meh',t,((-70,170),(120,40)),((-32+30*sin(t*7),335),(32-30*sin(t*7),345)))
    p.c.save(); p.c.translate(0,120); p.seg((605,1070),(605,985),14,WOOD[:3]); p.line([(580,985),(605,900+14*sin(t*20)),(632,985)],8,close=True,fill=(1,.62,.22,1),j=4); p.c.restore()
    with at(p,770,1690-abs(sin(t*13))*18,.9): tavuk(p,t)
def s3(p,t,s):
    k=ss(.0,1,t/(s.D*.93)); LH=250; oy=900-k*(LH*18-900+60); rect(p,(.78,.89,.94),0,0,W,H)
    if oy>-600: 
        p.c.save(); p.c.translate(0,oy-900); koy(p,t,790); p.c.restore()
    sehir(p,t,oy); 
    if oy>-600: kuyu(p,540,oy-92,.8)
    n=min(18,max(1,int((1180-oy)/LH)+1)); box(p,170,1590,740,150,(1,1,1),10,1.5); big(p.c,f"{n}. kat   {round(85*n/18)} m",1692,92,RED,out=False)
def s4(p,t,s):
    rect(p,ROCK,0,0,W,H); T=s.D
    for i,(n,a) in enumerate((("AHIR",.16),("KİLER",.36),("KİLİSE",.56))):
        y=520+i*405; box(p,90,y,900,350,DK,12,2.5); lamba(p,905,y+90); lamba(p,175,y+90); f=y+350
        if t<T*a-.1: continue
        z=ss(T*a-.1,T*a+.08,t)
        with at(p,540,f,z):
            if i==0: 
                for j in(-1,1): 
                    with at(p,j*150-20,-118,1.12): cow(p,t*.3+j)
            elif i==1: 
                for j in range(4): p.circ(-230+j*110,-70,50,9,fill=(*WOOD[:3],1),ry=64); p.seg((-278+j*110,-85),(-182+j*110,-85),6); p.seg((-278+j*110,-52),(-182+j*110,-52),6)
                box(p,200,-112,96,110,(.90,.82,.62))
            else:
                p.line([(-170,-4),(-170,-190),(-90,-265),(90,-265),(170,-190),(170,-4)],10,close=True,fill=(.45,.34,.27,1),j=1); p.seg((0,-20),(0,-220),15,STONE); p.seg((-55,-160),(55,-160),15,STONE)
        big(p.c,n,y+82,72,(1,1,1) if 0 else RED,z,x=540)
def kisi(p,i,t,face='meh'):
    g=random.Random(i); col=(g.uniform(.4,.9),g.uniform(.35,.75),g.uniform(.3,.7),1)
    if i%3==0: kadin(p,face,t,((-70,200),(70,200)),col)
    elif i%3==1: amca(p,face,t,body=col)
    else: person(p,face,t,body=col,skin=(.97,.80,.62,1),who='x'); p.line([(-60,-20),(-46,-62),(0,-76),(46,-62),(60,-20),(0,-46)],8,close=True,fill=(.25,.18,.14,1),j=1)
def s5(p,t,s):
    rect(p,DK,0,0,W,H); 
    for x in(120,540,960): glow(p,x,620,360,.55)
    p.line([(-20,520),(200,560),(540,500),(880,560),(1100,520),(1100,-20),(-20,-20)],12,close=True,fill=(*ROCK,1)); 
    for r in range(6):
        for i in range(7):
            k=r*7+i; a=.1+((k*7)%42)/42*s.D*.45
            if t<a: continue
            sc=.36+r*.085; x=40+i*170+(r%2)*70; y=760+r*165-60*sc+6*sin(t*5+k)
            with at(p,x,y+60*(1-ss(a,a+.12,t)),sc):
                if k in(17,30): 
                    with at(p,0,150,1.9): cow(p,t*.3)
                elif k in(11,38): 
                    with at(p,0,200,1.7): tavuk(p,t,.4)
                else: kisi(p,k,t)
    big(p.c,"20.000 KİŞİ",640,130,RED,ss(.25,.4,t),sc=1+.03*sin(t*6))
def s6(p,t,s):
    e=s.D*.52; rect(p,ROCK,0,0,W,H); box(p,-40,620,1160,900,DK,13,2.5); rect(p,(.62,.49,.36),0,1500,W,30); 
    q=ss(s.D*.18,e,t); X=870-330*q; glow(p,170,800,380,.6); lamba(p,140,800)
    if t<e: 
        for i in range(2):
            with at(p,960-i*150*ss(0,e,t)+20,1160-abs(sin(t*9+i))*14,1): person(p,'angry',t,((-90,60),(80,60)),((-32+34*sin(t*9+i),335),(32-34*sin(t*9+i),335)),(.55,.57,.64,1),(.97,.80,.62,1),'x'); p.line([(-68,-14),(-60,-66),(0,-104),(60,-66),(68,-14)],9,close=True,fill=(.62,.64,.70,1),j=1); p.seg((0,-100),(0,-140),12,RED)
    rect(p,ROCK,640,630,420,200) if 0 else None
    with at(p,X+30,1190,1,-(1-q)*-2.6): p.circ(0,0,310,14,fill=(*STONE,1)); p.circ(0,0,46,11,fill=(*DK,1)); [p.seg((120*cos(a),120*sin(a)),(230*cos(a+.2),230*sin(a+.2)),7,(.60,.56,.50)) for a in(.4,1.9,3.3,4.7,5.6)]
    with at(p,150,1130,1.12): amca(p,'angry' if t<e else 'meh',t,((95,110),(130,70)) if t<e else ((-60,215),(60,215)))
    if q>=1 and t<e+.3: big(p.c,"GÜM!",590,130,RED,x=640,rot=.06)
    z=s.D*.66; bub(p,690,700,"Kimse yok mu?",ss(z,z+.12,t),1,RED); bub(p,330,890,"YOK!",ss(z+.75,z+.87,t),-1)
def s7(p,t,s):
    koy(p,t,1240); kuyu(p,860,1330,1.0); 
    for i in range(5):
        x=760-i*210-t*0+ (t*170) -200*(0); x=-60-i*190+t*330
        with at(p,x,1150-abs(sin(t*7+i))*14,1.0): kisi(p,i+3,t); box(p,60,200,110,80,(*WOOD[:3],),8); p.line([(95,200),(100,176),(130,176),(135,200)],7,j=.8)
    big(p.c,"1923",690,160,RED,ss(s.D*.42,s.D*.46,t),rot=-.04)
def s8(p,t,s):
    koy(p,t,1240); kuyu(p,640,1480,1.35); b=(sin(t*2.2)*.5+.5); y=1330-250*b
    p.seg((640,945),(640,y-70),7,WOOD[:3]); box(p,590,y-70,100,82,(.60,.66,.72),8) if y<1322 else 0; 
    if y<1322: p.line([(596,y-62),(640,y-50),(684,y-62)],8,(.35,.62,.80))
    box(p,505,1332,270,36,STONE,8)
    with at(p,300,1130,1.15): kadin(p,'meh',t,((130,60-50*b),(150,110-50*b)))
    if t>s.D*.5:
        with at(p,900,1640,.9): tavuk(p,t,.4)
def s9(p,t,s):
    a=s.D*.2; k=ss(a,s.D*.62,t); oy=1560-k*1010; rect(p,(.78,.89,.94),0,0,W,H)
    p.c.save(); p.c.translate(0,oy-1560); koy(p,t,1440); p.c.restore()
    sehir(p,t,oy,9,3); kuyu(p,540,oy-92,1.0)
    with at(p,280,oy-450+20,.9): kadin(p,'meh',t,((130,90),(150,130)))
    for i in range(4): q=(t*.7+i/4)%1; p.line([(520+k2*18,oy+1000-q*1050+20*sin(k2*2+t*6)) for k2 in range(3)],7,(.85,.90,.94),1) if k>.2 else 0
    z=ss(s.D*.70,s.D*.74,t)
    if z>0:
        p.c.set_source_rgba(1,1,1,.0); y=1420
        box(p,150,1150,780,480,DK,14,2.5); lamba(p,250,1290); lamba(p,830,1290)
        with at(p,540,1500,1.5*z): p.line([(-150,60),(-160,-60),(-120,-110),(120,-110),(160,-60),(150,60)],10,close=True,fill=(.50,.62,.45,1)); tavuk(p,t,0); p.line([(-165,30),(165,30),(160,85),(-160,85)],10,close=True,fill=(.42,.54,.38,1))
        for i in range(2): p.circ(300+i*480,1580,24,7,fill=(1,.96,.88,1),ry=31)
    if t>s.D*.84: big(p.c,"MEĞERSE!",700,165,RED,sc=.6+.4*ss(s.D*.84,s.D*.84+.15,t),rot=-.04)
X=lambda tr:[('N',tr,tr)]
S=[
 Scene(X("Bunu biliyor muydunuz? Bir adam evinin duvarını yıktı, arkasından koca bir şehir çıktı."),s0,gap=.35,music='bounce'),
 Scene(X("Yıl bin dokuz yüz altmış üç, Nevşehir. Anlatılana göre adamın tavukları evde kaybolup duruyormuş."),s1,music='bounce'),
 Scene(X("Duvarı kırınca bir tünel buluyor. İniyor. Sonra biraz daha iniyor."),s2,music='chase'),
 Scene(X("Tam on sekiz kat! Yerin seksen beş metre altına kadar."),s3,gap=.5,music='chase'),
 Scene(X("İçeride ahırlar var, kilerler var, kiliseler bile var."),s4,music='bounce'),
 Scene(X("Yirmi bin kişi, hayvanlarıyla birlikte burada saklanabiliyordu."),s5,music='bounce'),
 Scene(X("Düşman gelince dev taş kapıları yuvarlayıp, şehri içeriden kapatıyorlardı."),s6,gap=1.0,music='chase'),
 Scene(X("Peki koca şehir nasıl unutuldu? Onu bilenler, bin dokuz yüz yirmi üç mübadelesinde göç etti."),s7,music='calm'),
 Scene(X("Yeni gelenler ise yıllarca, köydeki derin kuyulardan su çekti."),s8,music='calm'),
 Scene(X("Meğerse o kuyuların bazıları, alttaki şehrin havalandırma bacasıymış."),s9,gap=1.0,music='bounce')]
F=lambda k:(lambda s:s.D*k)
Episode(101,S,[(0,F(.50),'crash'),(0,F(.50),'thud'),(1,.15,'pop'),(1,F(.6),'pop'),(2,0,'whoosh'),(3,0,'wind'),(4,F(.16),'pop'),(4,F(.36),'pop'),(4,F(.56),'pop'),(5,.25,'ding'),(6,F(.2),'wind'),(6,F(.52),'thud'),(6,F(.66),'pop'),(6,lambda s:s.D*.66+.75,'pop'),(7,F(.42),'pop'),(8,F(.35),'splash'),(9,F(.22),'whoosh'),(9,F(.70),'pop'),(9,F(.84),'ding')],work='/tmp/megerse').main()
