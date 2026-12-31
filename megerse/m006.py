"""Meğerse 6: Hindinin adı. Kaynaklar: National Geographic (turkey, hindi = Hindistan'dan, dinde = poule d'Inde, Portekizce peru, beç tavuğu karışıklığı, anavatan Kuzey Amerika, Meksika'da evcilleşti),
The Week / M. Forsyth ve dil listesi (hindi, Portekizce ve Hintçe peru, Meksika kökeni), Scientific American (dinde, Portekizce ve bazı Hint dillerinde peru), Dictionary.com + VOA (beç tavuğu Afrika'dan, Osmanlı / Türk toprakları üzerinden Avrupa'ya; turkey-cock).
Not: Hintçede 'tarki' de deniyor, bu yüzden videoda 'Peru diyenler var'."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','kit'))
from stil2 import *
TUY=(.46,.27,.20); KAF=(.60,.78,.88); IBI=(.90,.22,.22); TUR=(.98,.68,.22)
def balu(p,x,y,lines,a,tx=0,size=54):
    """bubble whose tail points up"""
    if a<=0: return
    c=p.c; font(c,size); w_=max(c.text_extents(q)[4] for q in lines)/2+44; h=len(lines)*size*.62+30
    with at(p,x,y,back(a)):
        shape(p,[(tx-24,14-h),(tx+34,14-h),(tx+6,-h-66)],(1,1,1),8); shape(p,[(-w_,-h*.6),(-w_*.6,-h),(w_*.6,-h),(w_,-h*.6),(w_,h*.6),(w_*.6,h),(-w_*.6,h),(-w_,h*.6)],(1,1,1),9); rect(p,(1,1,1),tx-16,-h-20,44,16)
        for i,q in enumerate(lines): metin(p,q,0,(i-(len(lines)-1)/2)*size*1.18,size)
def hbas(p,t,f,look=(0,0),wet=0,k=2,biyik=0,bere=0,col=KAF):
    """turkey head, radius about 95, red wattle"""
    shape(p,[(-34,70),(-46,130),(-20,178),(4,150),(26,176),(46,126),(34,70)],IBI,9,.25)
    shape(p,[(0,-98),(62,-80),(96,-14),(80,56),(40,92),(0,98),(-40,92),(-80,56),(-96,-14),(-62,-80)],col,10,.24)
    for a,b,r in((-64,-52,8),(-40,-78,7),(66,-50,8),(74,20,7),(-78,18,7)): ell(p,a,b,r,r,(.84,.40,.44))
    yuz(p,t,None,f,look,k,wet)
    shape(p,[(-26,6),(0,-6),(26,6),(20,30),(0,48),(-20,30)],TUR,8,.2); a=5*sin(t*4)
    if not biyik: shape(p,[(-8,-26),(14,-24),(30,4),(40+a,50),(32+a,82),(16+a,76),(14,40),(2,6)],IBI,8,.2)
    else: shape(p,[(-82,40),(-40,26),(0,42),(40,26),(82,40),(100,20),(76,68),(34,72),(0,56),(-34,72),(-76,68),(-100,20)],(.14,.11,.12),6)
    if bere:
        shape(p,[(-100,-34),(-92,-100),(-30,-150),(30,-150),(92,-100),(100,-34),(0,-58)],(.86,.26,.36),9,.25)
        p.line([(-86,-84),(-52,-108),(-24,-88),(4,-112),(30,-90),(58,-108),(88,-84)],9,(1,.84,.30),0); ell(p,0,-162,24,24,(.28,.66,.70),8)
        for q in(-1,1): shape(p,[(q*84,-40),(q*112,-36),(q*116,50),(q*92,54)],(.86,.26,.36),8,.2); p.line([(q*104,54),(q*106,90)],9,(1,.84,.30),0)
def hindi(p,t,x,y,sc=1,f='smile',look=(0,0),wet=0,hands=((-150,250),(150,250)),bavul=0,rot=0,run=0,fan=1,anne=0,**kw):
    """head centre at x,y; soles 520 below"""
    with at(p,x,y,sc,rot):
        for i in (0,8,1,7,2,6,3,5,4):  # tail
            a=-pi/2+(i-4)*.36*fan; r=300+7*sin(t*3+i)
            with at(p,0,250,1,a+pi/2): shape(p,[(-26,0),(-54,-r*.75),(-40,-r),(0,-r-26),(40,-r),(54,-r*.75),(26,0)],(TUY,(.60,.36,.24))[i%2],9,.3); shape(p,[(-48,-r*.80),(-36,-r+6),(0,-r-16),(36,-r+6),(48,-r*.80),(0,-r*.88)],(.98,.90,.72),5); 
        for q in(-1,1):
            d=40*sin(t*16+q*1.6)*run; p.line([(q*50,390),(q*52+d*.5,450),(q*54+d,505-abs(d)*.4)],24,INK,0); p.line([(q*50,390),(q*52+d*.5,450),(q*54+d,505-abs(d)*.4)],13,TUR,0)
            for e in(-1,0,1): p.line([(q*54+d,505-abs(d)*.4),(q*54+d+e*32,522-abs(d)*.4)],16,INK,0); p.line([(q*54+d,505-abs(d)*.4),(q*54+d+e*32,522-abs(d)*.4)],8,TUR,0)
        shape(p,[(-44,80),(-110,150),(-142,280),(-100,390),(0,420),(100,390),(142,280),(110,150),(44,80)],TUY,11,.34)
        for a,b in((-60,230),(0,220),(60,230),(-34,280),(34,280),(-66,330),(0,330),(66,330)): p.line([(a-18,b),(a,b+16),(a+18,b)],7,(.34,.18,.14),.6)
        for q,h in zip((-1,1),hands):
            m=((q*110+h[0])/2+q*34,(180+h[1])/2+10); shape(p,[(q*92,150),(m[0]+q*14,m[1]-24),(h[0]+q*16,h[1]-14),(h[0]+q*20,h[1]+16),(h[0]-q*16,h[1]+18),(m[0]-q*16,m[1]+30),(q*80,220)],(.60,.36,.24),10,.25)
        if bavul: bx,by=hands[0]; p.line([(bx-34,by+34),(bx-28,by+4),(bx+28,by+4),(bx+34,by+34)],12,INK,0); shape(p,[(bx-84,by+34),(bx+84,by+34),(bx+84,by+150),(bx-84,by+150)],(.26,.58,.62),10,.3); [rect(p,(.90,.72,.36),bx+q*50-9,by+38,18,108) for q in(-1,1)]; ell(p,bx+6,by+92,24,24,(1,.55,.45),6)
        if anne: shape(p,[(-70,190),(70,190),(100,390),(-100,390)],(.98,.94,.88),9,.2); [ell(p,a,b,11,11,IBI) for a,b in((-40,240),(20,260),(56,320),(-56,330),(0,340))]
        with at(p,0,4*sin(t*3),1,.04*sin(t*2.3)):
            if anne: shape(p,[(-108,-6),(-90,-90),(0,-128),(90,-90),(108,-6),(96,90),(-96,90)],(.94,.36,.46),10,.25)
            hbas(p,t,f,look,wet,**kw)
def salon(p,t,poster=1):
    c=p.c; c.rectangle(-900,-900,2900,2300); lg(c,0,0,0,1300,(0,(.20,.30,.50)),(1,(.60,.72,.80))); c.fill()
    for i in range(-2,5): # big windows, snowy night
        x=i*430-60; c.rectangle(x,140,370,1010); lg(c,0,140,0,1150,(0,(.08,.10,.28)),(1,(.40,.36,.62))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(26); c.stroke_preserve(); c.set_source_rgb(.90,.93,.95); c.set_line_width(14); c.stroke()
        for k in range(14): g=random.Random(i*50+k); yy=(g.random()*980+t*g.uniform(60,140))%980+150; ell(p,x+g.uniform(20,350)+8*sin(t+k),yy,5,5,(1,1,1,.85))
    with at(p,(t*50)%2600-700,830,.8,-.04): shape(p,[(-210,0),(-160,-40),(150,-44),(210,-10),(170,24),(-150,26)],(.94,.95,.97),8,.3); shape(p,[(-200,-14),(-240,-110),(-190,-110),(-130,-34)],(.95,.45,.35),8,.2); shape(p,[(-20,0),(60,0),(-40,100),(-80,100)],(.80,.84,.90),8,.2); [ell(p,-90+k*42,-14,9,10,(.36,.60,.82)) for k in range(6)]
    for i in range(30): # lights
        x=-600+i*75; y=560+34*sin(i*1.05); i<29 and p.line([(x,y),(x+75,560+34*sin((i+1)*1.05))],5,INK,0); on=(int(t*3)+i)%3; ell(p,x,y+20,15,20,((1,.82,.28),(.95,.35,.36),(.36,.80,.62))[i%3] if on else (.60,.50,.50),5)
    c.rectangle(-900,1220,2900,1500); lg(c,0,1220,0,2000,(0,(.84,.80,.78)),(1,(.50,.46,.56))); c.fill(); rect(p,INK,-900,1214,2900,9)
    for i in range(-9,14): p.seg((540+(i-1.5)*150,1222),(540+(i-1.5)*420,2100),5,(.66,.62,.66),0)
    for j,y in enumerate((1290,1400,1560,1780)): p.seg((-900,y),(2000,y),5,(.66,.62,.66),0)
    for i in range(-2,5): c.move_to(i*430-40,1224); c.line_to(i*430+290,1224); c.line_to(i*430+200,1500); c.line_to(i*430-160,1500); c.close_path(); c.set_source_rgba(1,1,1,.12); c.fill()
def metin(p,s,x,y,size,col=INK):
    c=p.c; font(c,size); c.set_source_rgb(*col); c.move_to(x-c.text_extents(s)[4]/2,y+size*.35); c.show_text(s)
def afis(p,x,y,sc=1):
    with at(p,x,y,sc,-.04): shape(p,[(-130,-170),(130,-170),(130,170),(-130,170)],(1,.95,.82),10,.1); metin(p,"YILBAŞI",0,-118,52,(.80,.20,.22)); metin(p,"MENÜSÜ",0,-64,46); ell(p,0,86,100,26,(.92,.93,.95),8); shape(p,[(-70,76),(-60,20),(0,-14),(62,20),(72,76),(0,92)],(.84,.52,.24),8,.3); [limb(p,[(q*50,40),(q*92,6)],(.84,.52,.24),18) or ell(p,q*98,0,13,13,(1,1,1),6) for q in(-1,1)]
def memur(p,t,x,y,sc,kim,f,look=(0,0),hands=((-120,240),(120,240))):
    """officer. kim 0 moustache, 1 long black hair, 2 bowl cut"""
    s=SK[(0,3,1)[kim]]; U=((.24,.42,.62),(.92,.52,.22),(.34,.56,.40))[kim]; D=tuple(v*.75 for v in U)
    with at(p,x,y,sc,.02*sin(t*4)):
        if kim==1: shape(p,[(-100,-30),(-60,-100),(60,-100),(100,-30),(116,190),(70,210),(-70,210),(-116,190)],(.16,.12,.14),10,.2)
        shape(p,[(-46,86),(-130,140),(-150,420),(150,420),(130,140),(46,86)],U,11,.3); shape(p,[(-30,92),(30,92),(0,150)],(1,1,1),7); shape(p,[(-12,140),(12,140),(18,250),(0,276),(-18,250)],D,7); ell(p,-76,210,18,20,(1,.84,.32),6)
        for q in(-1,1): ell(p,q*96,2,18,24,s,8)
        shape(p,[(0,-98),(62,-80),(96,-14),(80,56),(40,92),(0,98),(-40,92),(-80,56),(-96,-14),(-62,-80)],s,9,.22); yuz(p,t,None,f,look,kim+3)
        if kim==0: shape(p,[(-66,40),(-30,18),(0,28),(30,18),(66,40),(32,48),(0,38),(-32,48)],(.22,.15,.13),7)
        if kim==1: [ell(p,q*98,34,9,12,(1,.84,.32),5) for q in(-1,1)]
        if kim==2: shape(p,[(-98,0),(-94,-60),(94,-60),(98,0),(78,-40),(-78,-40)],(.16,.12,.14),8)
        shape(p,[(-106,-52),(-112,-104),(-60,-146),(60,-146),(112,-104),(106,-52),(0,-76)],U,10,.25); shape(p,[(-98,-56),(0,-80),(98,-56),(84,-30),(0,-52),(-84,-30)],INK,6); ell(p,0,-102,18,18,(1,.84,.32),6)
        for q,h in zip((-1,1),hands): limb(p,[(q*116,180),((q*140+h[0])/2+q*26,(200+h[1])/2+22),h],U,38); ell(p,h[0],h[1],28,26,s,9)
def gise(p,x,ad,col):
    """counter in front of an officer whose head is at y 900"""
    rect(p,(.80,.86,.90),x-190,1000,14,110); 
    shape(p,[(x-250,1110),(x+250,1110),(x+236,1440),(x-236,1440)],col,12,.35); shape(p,[(x-275,1076),(x+275,1076),(x+275,1128),(x-275,1128)],(.96,.92,.86),10,.15)
    for q in(-1,1): p.line([(x+q*205,1070),(x+q*205,770)],20,INK,0); p.line([(x+q*205,1070),(x+q*205,770)],9,(.82,.86,.90),0)
    shape(p,[(x-255,650),(x+255,650),(x+255,764),(x-255,764)],(1,.97,.88),11,.1); c=p.c; font(c,78); z=min(78,78*440/c.text_extents(ad)[4]); metin(p,ad,x,707,z,tuple(v*.8 for v in col))
def asci(p,t,x,y,sc,f,look=(0,0),hands=((-150,260),(150,200)),tava=1):
    s=SK[2]
    with at(p,x,y,sc,.02*sin(t*5)):
        shape(p,[(-50,86),(-140,140),(-170,340),(-150,560),(150,560),(170,340),(140,140),(50,86)],(.98,.97,.95),11,.28); [ell(p,q*30,z,9,9,INK) for q in(-1,1) for z in(190,250,310)]; shape(p,[(-60,92),(0,116),(60,92),(20,160),(-20,160)],(.86,.24,.28),8,.2)
        for q in(-1,1): ell(p,q*96,2,18,24,s,8)
        shape(p,[(0,-98),(62,-80),(96,-14),(80,56),(40,92),(0,98),(-40,92),(-80,56),(-96,-14),(-62,-80)],s,9,.22); yuz(p,t,None,f,look,1)
        p.line([(-88,22),(-60,40),(-30,28),(0,36),(30,28),(60,40),(88,22)],13,(.30,.18,.12),.4)
        shape(p,[(-92,-54),(-118,-150),(-70,-220),(0,-206),(70,-220),(118,-150),(92,-54),(0,-74)],(1,1,1),10,.18); shape(p,[(-98,-60),(0,-82),(98,-60),(94,-26),(0,-46),(-94,-26)],(.92,.92,.95),8,.1)
        for q,h in zip((-1,1),hands): limb(p,[(q*138,180),((q*160+h[0])/2+q*36,(200+h[1])/2+20),h],(.98,.97,.95),40); ell(p,h[0],h[1],30,28,s,9)
        if tava: hx,hy=hands[0]; p.line([(hx+20,hy-8),(hx-70,hy-34)],26,INK,0); shape(p,[(hx-300,hy-70),(hx-64,hy-70),(hx-86,hy+4),(hx-278,hy+4)],(.36,.37,.44),11,.35); ell(p,hx-182,hy-70,118,20,(.22,.22,.28),8)
def pasaport(p,x,y,sc,t,ad,rot=0,damga=()):
    with at(p,x,y,sc,rot):
        shape(p,[(-330,-230),(330,-230),(330,230),(-330,230)],(.62,.18,.22),13,.2); shape(p,[(-306,-206),(306,-206),(306,206),(-306,206)],(1,.96,.86),7); c=p.c
        for i in range(9): p.line([(-300,-180+i*46),(-100,-190+i*46),(100,-172+i*46),(300,-184+i*46)],4,(.93,.86,.74),0)
        c.rectangle(-280,-170,220,280); c.set_source_rgb(.76,.88,.92); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
        with at(p,-170,-30,.78): hbas(p,t,'uz' if damga else 'smile',(0,0))
        metin(p,"ADI",120,-140,50,(.60,.44,.40)); metin(p,ad,120,-64,92); metin(p,"MEMLEKETİ",120,30,50,(.60,.44,.40)); metin(p,"?",120,112,110,(.80,.24,.22))
        for i,(s,a) in enumerate(damga):
            if a>0:
                z=lerp(2.2,1,min(1,a))
                with at(p,(-150,120,185)[i],(158,28,138)[i],z,(-.16,.12,-.08)[i]): font(c,62); wd=c.text_extents(s)[4]/2+26; c.rectangle(-wd,-46,2*wd,92); c.set_source_rgba(1,.96,.86,.85); c.fill_preserve(); c.set_source_rgb(.86,.16,.18); c.set_line_width(10); c.stroke(); metin(p,s,0,0,62,(.86,.16,.18)); p.seg((-wd,40),(wd,-40),9,(.86,.16,.18),1)
def tuyler(p,t,x,y,n=10,q=0):
    for i in range(n): a=i*2*pi/n; d=60+260*(1-math.exp(-q*4)); q<1 and shape(p,[(x+d*cos(a)-26,y+d*sin(a)+140*q*q),(x+d*cos(a),y+d*sin(a)-12+140*q*q),(x+d*cos(a)+28,y+d*sin(a)+140*q*q),(x+d*cos(a),y+d*sin(a)+12+140*q*q)],(.60,.36,.24),6)
def s0(p,t,s):
    A=w(s,'Türkiye'); B=w(s,'bizden')
    if t<A:
        with cam(p,540,lerp(925,945,t/A),lerp(2.75,2.0,t/A),.02*sin(t*5),0,t): salon(p,t); hindi(p,t,540,900,1.0,'sok' if t<.75 else 'uz',(sin(t*5)*.8,0),wet=2,hands=((-200,190+16*sin(t*12)),(200,190-16*sin(t*12))))
        vig(p)
    else:
        q=t-A
        with (cam(p,540,lerp(960,1030,back(q/.3)),lerp(1.4,.98,back(q/.3)),0,9*max(0,1-q*1.5),t) if t<B else cam(p,770,985,lerp(1.30,1.39,(t-B)/(s.D-B)),0,7*max(0,1-(t-B)*2.5),t)):
            salon(p,t); memur(p,t,790,900,1.0,0,'sok' if q<.45 else 'kotu',(-1,.2),((-130,60),(130,60)) if q>.45 else ((-120,240),(120,240))); gise(p,790,"TÜRKİYE",(.84,.28,.30)); hindi(p,t,285,930,.84,'smile' if q<.7 else 'uz',(1,-.1),bavul=1,hands=((-150,270),(200,190+14*sin(t*14))))
        vig(p,.35); yazi(p,"TURKEY",238,625,98,(q-.05)/.18 if t<B else 0,(1,1,1),-.05); balu(p,560,1480,["Olmaz!"],(t-B-.12)/.2,0,120)
def s1(p,t,s):
    A=w(s,'Yani')
    if t<A:
        isik(p,t); pasaport(p,540,1010,lerp(1.25,1.42,t/A),t,"HİNDİ",.03*sin(t*4)); vig(p,.35)
    else:
        q=t-A; u=min(1,q/.45); X=lerp(-300,290,u); Y=930-260*sin(pi*u)
        with cam(p,540,1030,lerp(1.06,1.0,q),0,8*max(0,1-abs(q-.5)*4),t):
            salon(p,t); memur(p,t,790,900,1.0,1,'sok' if q>.35 else 'smile',(-1,.1),((-120,240),(120,240)) if q<.6 else ((-150,90),(150,90))); gise(p,790,"HİNDİSTAN",(.94,.52,.20)); hindi(p,t,X,Y,.84,'bagir' if u<1 else 'smile',(1,-.1),bavul=1,rot=u*2*pi if u<1 else 0,hands=((-150,270),(200,190+14*sin(t*14)))); u>=1 and tuyler(p,t,290,1200,9,(q-.45)*1.4)
        vig(p,.35); balu(p,790,1310,["Bu da kim?"],(q-.85)/.2,0,76)
def isik(p,t,a=(.20,.50,.58),b=(.28,.62,.68)):
    c=p.c; c.set_source_rgb(*a); c.paint()
    for i in range(14):
        q=i*2*pi/14+t*.4; c.new_path(); c.move_to(540,1040); c.line_to(540+2000*cos(q),1040+2000*sin(q)); c.line_to(540+2000*cos(q+pi/14),1040+2000*sin(q+pi/14)); c.close_path(); c.set_source_rgb(*b); c.fill()
    rg(c,540,1040,760,(0,(1,.98,.80,.7)),(1,(1,.95,.6,0))); c.paint()
def s2(p,t,s):
    A=w(s,'Ama'); B=w(s,'Peru')
    if t<A:
        with cam(p,540,1000,lerp(1.15,1.28,t/A),0,0,t):
            salon(p,t); asci(p,t,760,860,1.0,'talk',(-1,.3),((-120,330),(140,190+16*sin(t*9)))); hindi(p,t,270,930,.82,'sok',(1,0),wet=4,bavul=1,hands=((-150,270),(150,270)))
        vig(p); yazi(p,"DINDE",700,1590,130,(t-.35)/.18,(1,1,1),-.04); yazi(p,"= HİNT'TEN",700,1720,76,(t-.75)/.18)
    elif t<B:
        q=t-A
        with cam(p,lerp(700,760,q/(B-A)),930,lerp(1.5,1.62,q/(B-A))): salon(p,t); memur(p,t,790,900,1.0,1,'ne' if q<.5 else 'talk',(sin(t*4),-.5),((-60,110),(130,240))); shape(p,[(545,1120),(1035,1120),(1020,1480),(560,1480)],(.94,.52,.20),12,.35); shape(p,[(515,1090),(1065,1090),(1065,1142),(515,1142)],(.96,.92,.86),10,.15)
        vig(p); [yazi(p,"?",x,y,170,(q-.15-k*.25)/.2,(1,1,1),r) for k,(x,y,r) in enumerate(((190,800,-.2),(900,640,.2)))]
    else:
        q=t-B; u=ss(.2,.65,q)
        with cam(p,540,1030,1.0,0,8*max(0,1-abs(q-.25)*4),t):
            salon(p,t); memur(p,t,790,900,1.0,1,'bagir',(-1,.2),((-330,40),(130,240))); gise(p,790,"HİNDİSTAN",(.94,.52,.20)); hindi(p,t,290-900*u,930-240*sin(pi*u*.8),.84,'sok' if u<.05 else 'bagir',(1,0) if u<.05 else (-1,0),wet=4,bavul=1,rot=-u*7,hands=((-150,270),(180,190))); tuyler(p,t,290,1150,9,max(0,q-.3)*1.4) if q>.3 else 0
        vig(p); yazi(p,"PERU'YA!",540,1590,170,(q-.05)/.18,(1,.86,.25),-.06)
def s3(p,t,s):
    A=w(s,'Ama')
    if t<A:
        u=min(1,t/.4)
        with cam(p,540,1030,lerp(1.0,1.1,t/A),0,8*max(0,1-abs(t-.42)*5),t):
            salon(p,t); memur(p,t,790,900,1.0,2,'smile' if t<.5 else 'ne',(-1,.2),((-120,240),(150,100+20*sin(t*8)) if t>.9 else (120,240))); gise(p,790,"PERU",(.30,.58,.42)); hindi(p,t,lerp(-300,280,u),930-240*sin(pi*u),.84,'bagir' if u<1 else 'uz',(1,0),wet=4,bavul=1,rot=u*2*pi if u<1 else 0,hands=((-150,270),(150,270)))
        vig(p)
    else:
        q=t-A; isik(p,t,(.52,.20,.30),(.64,.28,.36)); B=w(s,'Perulu')
        with at(p,7*sin(t*60)*(0<(q%.3)<.08),0,1): hindi(p,t,540,790,1.05,'bagir' if t>B else 'uz',(0,.6),wet=4,hands=((-230,150),(230,150))); pasaport(p,540,1390,1.25,t,"HİNDİ",.02*sin(t*5),(("TÜRKİYE",1+q*9),("HİNDİSTAN",(q-.18)*8),("PERU",(t-B)*8)))
        vig(p,.35)
def bec(p,t,x,y,sc=1,f='smile',look=(0,0)):
    """guinea fowl: dark, white dots, bony helmet"""
    G=(.26,.27,.36)
    with at(p,x,y,sc):
        for q in(-1,1): p.line([(q*46,390),(q*50,505)],24,INK,0); p.line([(q*46,390),(q*50,505)],12,(.60,.54,.52),0); [p.line([(q*50,505),(q*50+e*30,522)],12,INK,0) for e in(-1,0,1)]
        shape(p,[(-34,80),(-110,170),(-160,290),(-110,392),(0,424),(110,392),(170,300),(118,160),(34,80)],G,11,.35)
        for i in range(34): g=random.Random(i); a,r=g.uniform(0,6.28),g.uniform(.1,.88)**.6; ell(p,4+128*r*cos(a),285+112*r*sin(a),8,8,(.96,.96,1))
        shape(p,[(-26,-90),(-10,-160),(24,-150),(34,-88)],(.88,.62,.32),9,.25)
        for q in(-1,1): shape(p,[(q*44,60),(q*70,80),(q*66,130),(q*40,116)],IBI,8,.2)
        shape(p,[(0,-98),(62,-80),(92,-14),(76,56),(40,90),(0,96),(-40,90),(-76,56),(-92,-14),(-62,-80)],(.84,.88,.94),10,.24); yuz(p,t,None,f,look,5); shape(p,[(-24,6),(0,-6),(24,6),(18,30),(0,46),(-18,30)],(.90,.46,.30),8,.2)
def liman(p,t):
    c=p.c; c.rectangle(-900,-900,2900,2100); lg(c,0,0,0,1150,(0,(.36,.66,.86)),(1,(1,.88,.68))); c.fill(); [cloud(p,(i*520+t*30)%2100-500,520+(i%2)*110,1.0,.95) for i in range(4)]
    c.rectangle(-900,1090,2900,300); lg(c,0,1090,0,1390,(0,(.26,.60,.70)),(1,(.14,.38,.52))); c.fill(); rect(p,INK,-900,1086,2900,7)
    with at(p,560,1080+8*sin(t*2),1.0,.02*sin(t*1.6)): 
        for x,h in((-130,470),(60,540),(220,420)): p.line([(x,0),(x,-h)],18,(.42,.28,.20),0); shape(p,[(x-92,-h+40),(x+92,-h+40),(x+112+8*sin(t*2),-h+190),(x+84,-h+300),(x-84,-h+300),(x-70,-h+190)],(1,.95,.84),10,.25)
        shape(p,[(-330,-70),(-250,-20),(260,-20),(370,-110),(330,60),(230,110),(-220,110),(-300,50)],(.56,.36,.24),12,.35); p.line([(-290,10),(300,10)],8,(.38,.23,.16),0)
    c.rectangle(-900,1330,2900,900); lg(c,0,1330,0,2000,(0,(.74,.56,.40)),(1,(.44,.30,.24))); c.fill(); rect(p,INK,-900,1324,2900,9)
    for i in range(12): p.line([(-900,1400+i*66+i*i*3),(500,1404+i*66+i*i*3),(2000,1398+i*66+i*i*3)],6,(.50,.34,.26),.5)
def soylu(p,t,x,y,sc,f,look,hands):
    s=SK[2]
    with at(p,x,y,sc):
        shape(p,[(-60,100),(-150,150),(-170,380),(-140,620),(140,620),(170,380),(150,150),(60,100)],(.44,.26,.50),11,.32); [ell(p,0,z,11,11,(1,.84,.32),5) for z in(220,290,360)]
        for i in range(11): a=pi*i/10; ell(p,112*cos(a),92+34*sin(a),30,26,(1,1,1),8)
        shape(p,[(-104,50),(-116,-40),(-60,-110),(60,-110),(116,-40),(104,50)],(.62,.40,.20),9,.2)
        shape(p,[(0,-98),(62,-80),(96,-14),(80,56),(40,92),(0,98),(-40,92),(-80,56),(-96,-14),(-62,-80)],s,9,.22); yuz(p,t,None,f,look,6); p.line([(-40,34),(0,30),(40,34)],9,(.62,.40,.20),.4)
        shape(p,[(-150,-64),(-60,-86),(60,-86),(150,-64),(100,-48),(-100,-48)],(.30,.18,.36),9,.2); shape(p,[(-84,-80),(-76,-160),(76,-160),(84,-80)],(.44,.26,.50),9,.25); shape(p,[(60,-110),(130,-210),(176,-190),(120,-110)],(1,.95,.86),8,.15)
        for q,h in zip((-1,1),hands): limb(p,[(q*136,190),((q*160+h[0])/2+q*30,(210+h[1])/2+20),h],(.44,.26,.50),40); ell(p,h[0],h[1],28,26,s,9)
def s4(p,t,s):
    A=w(s,'karıştırmış'); T=w(s,'Türklerin')
    if t<T-.05:
        with cam(p,540,1010,lerp(1.25,1.36,t/T)): liman(p,t); soylu(p,t,540,900,1.0,'ne',(.8*sin(t*4),.6),((-110,320),(70,140)))
        vig(p,.35)
    elif t<A:
        q=t-T; X=lerp(1150,600,ss(0,.7,q))
        with cam(p,540,1030,lerp(1.08,1.16,q)): liman(p,t); bec(p,t,X,940-abs(sin(t*11))*26*(q<.7),1.0,'smile',(-.6,0))
        vig(p,.35); yazi(p,"BEÇ TAVUĞU",540,640,120,(q-.35)/.18,(1,1,1),-.03)
    else:
        q=t-A
        with cam(p,540,1030,lerp(1.2,1.0,back(q/.3)),0,8*max(0,1-q*2),t): liman(p,t); soylu(p,t,540,910,.8,'smile',(sin(t*6),.6),((-190,330),(190,330))); bec(p,t,230,1040,.78,'sok',(1,0)); hindi(p,t,850,1040,.72,'kotu',(-1,0))
        vig(p,.35); balon(p,540,600,["Aynısı işte!"],(q-.1)/.2,0,84)
def yuva(p,t):
    c=p.c; c.rectangle(-900,-900,2900,2200); lg(c,0,0,0,1200,(0,(.98,.52,.42)),(1,(1,.90,.58))); c.fill(); rg(c,540,760,620,(0,(1,.98,.78,.95)),(.3,(1,.94,.64,.5)),(1,(1,.9,.6,0))); c.paint()
    for i in range(7): z=1-i*.13; rect(p,(.80-.02*i,.56-.02*i,.40),540-420*z,1130-i*58,840*z,58); rect(p,INK,540-420*z,1130-i*58-4,840*z,7)
    rect(p,(.92,.72,.50),490,780,100,350); [rect(p,(.62,.40,.30),490,790+i*26,100,6) for i in range(13)]; rect(p,(.66,.42,.32),470,700,140,84); rect(p,(.24,.14,.14),515,726,50,58)
    c.rectangle(-900,1185,2900,1200); lg(c,0,1185,0,1950,(0,(.64,.66,.32)),(1,(.40,.40,.22))); c.fill(); rect(p,INK,-900,1180,2900,9)
    for x,sc in((-20,1.0),(1090,1.15)):
        with at(p,x,1260,sc): limb(p,[(0,0),(0,-330)],(.36,.62,.36),74); limb(p,[(0,-120),(-90,-130),(-92,-230)],(.36,.62,.36),44); limb(p,[(0,-170),(92,-180),(94,-290)],(.36,.62,.36),44); [p.seg((d,-60-k*60),(d,-84-k*60),5,(.86,.94,.70),0) for d in(-18,16) for k in range(4)]; ell(p,0,-374,24,18,(.95,.40,.56),7)
    for i in range(16): g=random.Random(i); x,y=g.uniform(-200,1300),g.uniform(1420,1900); [p.line([(x,y),(x+d*20,y-40-8*(d==0))],9,(.52,.60,.30),.5) for d in(-1,0,1)]
def civciv(p,t,x,y,k):
    with at(p,x,y-abs(sin(t*9+k))*34,.62): shape(p,[(0,-90),(80,-50),(100,40),(50,100),(-50,100),(-100,40),(-80,-50)],(.94,.76,.46),12,.25); yuz(p,t,None,'smile',(0,-.6),k); shape(p,[(-22,8),(0,-4),(22,8),(0,40)],TUR,8); [p.line([(q*30,100),(q*32,140)],13,TUR,0) for q in(-1,1)]
def s5(p,t,s):
    B=w(s,'Meksika')
    if t<B:
        with cam(p,540,960,lerp(1.5,1.62,t/B)): yuva(p,t); hindi(p,t,540,900,1.0,'uz' if t<B*.5 else 'sok',(.8,-.3),bavul=0,wet=2)
        vig(p,.3)
    else:
        q=t-B; u=ss(0,.6,q)
        with cam(p,540,1050,lerp(1.12,1.0,back(q/.35)),0,0,t):
            yuva(p,t); hindi(p,t,lerp(1200,735,u),930,.9,'smile',(-1,0),wet=2,run=1-u,hands=((-250,170),(150,170)),fan=1); hindi(p,t,310,900,1.0,'bagir' if q<1.6 else 'smile',(1,.1),anne=1,wet=3,hands=((-170,130),(250,170))); [civciv(p,t,x,1520+(k%2)*50,k) for k,x in enumerate((190,430,660,900))]
        vig(p,.3); balon(p,400,635,["EVLADIM!"],(q-.3)/.2,-40,84)
def s6(p,t,s):
    A=w(s,'Hintli')
    if t<A:
        with cam(p,545,1010,lerp(1.02,1.10,t/A)): salon(p,t); afis(p,190,790,.8); asci(p,t,800,970,1.0,'kotu',(-1,.3),((-150,240+14*sin(t*7)),(150,300)))
        with cam(p,545,1010,lerp(1.02,1.10,t/A)): hindi(p,t,260,1110,.72,'sok',(1,-.3),wet=4,hands=((-150,250),(150,250)))
        vig(p,.35); balon(p,690,600,["Hindi sen misin?"],(t-.12)/.2,120,64)
    else:
        q=t-A
        with cam(p,lerp(400,500,back(q/.3)),1020,lerp(1.7,1.06,back(q/.3)),0,7*max(0,1-q*2),t): salon(p,t); asci(p,t,820,960,.95,'ne',(-1,.2),((-120,330),(140,260))); hindi(p,t,310,990,.95,'smile',(sin(t*5)*.9,0),wet=4,biyik=1,bere=1,hands=((-170,170),(170,200)))
        vig(p,.3); yazi(p,"MEĞERSE!",540,590,165,(q-.1)/.2,(1,.86,.25),-.04); balu(p,400,1590,["Yok, ben","Peruluyum!"],(q-.5)/.2,-20,92)
N=lambda q:('Arda',q,q); P=lambda ses,q:(ses,q,q)
S=[Scene([N("Bu kuşun adı, İngilizcede Türkiye! Ama bizden değil.")],s0,gap=.3,music='bounce'),
 Scene([N("Biz ona hindi diyoruz. Yani, Hindistan'dan gelen!")],s1,gap=.35,music='bounce'),
 Scene([N("Fransızlar da öyle sanmış."),P("Aylin","Ama Hindistan'da, ona Peru diyenler var!")],s2,gap=.4,music='chase'),
 Scene([N("Portekizliler de Peru diyor."),P("Volkan","Ama kuş, Perulu da değil!")],s3,gap=.35,music='chase'),
 Scene([N("Avrupalılar onu, Türklerin getirdiği bir Afrika tavuğuyla karıştırmış.")],s4,gap=.45,music='calm'),
 Scene([N("Asıl memleketi ise, Meksika ve Kuzey Amerika.")],s5,gap=.4,music='bounce'),
 Scene([N("Meğerse hindi, hiç Hintli değilmiş!")],s6,gap=1.3,music='bounce')]
if __name__=='__main__':
    Ep(106,S,[(0,L('Türkiye'),'whoosh'),(0,L('Türkiye',.05),'pop'),(0,L('bizden'),'thud'),(1,.05,'pop'),(1,L('Yani'),'whoosh'),(1,L('Yani',.45),'crash'),(2,.35,'pop'),(2,L('Peru',.25),'thud'),(2,L('Peru',.3),'whoosh'),(3,.05,'whoosh'),(3,.42,'crash'),(3,L('Ama',.05),'thud'),(3,L('Ama',.28),'thud'),(3,L('Perulu',.1),'thud'),
     (4,L('Türklerin'),'whoosh'),(4,L('karıştırmış'),'ding'),(5,L('Meksika'),'whoosh'),(5,L('Meksika',.3),'ding'),(6,.12,'pop'),(6,L('Hintli'),'whoosh'),(6,L('Hintli',.5),'pop')],work='/tmp/megerse').main()
