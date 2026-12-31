"""Meğerse 5: Vombat neden küp kaka yapar. Kaynaklar: Smithsonian (günde 100'e kadar küp, 10 m bağırsak, sert ve esnek bölgeler), RSC / Soft Matter 2021 (yaklaşık 10 m, iki sert iki esnek bölge,
taş ve kütük üstüne bırakıp haberleşme), The Conversation (gecede 80-100 küp, popo kare DEĞİL, düz yüzler yuvarlanmayı önler, bölge işareti), Physics World (yuvarlanmama), National Geographic (kare popo fikri yanlış çıktı)."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','kit'))
from stil2 import *
BR=(.58,.42,.33); BRD=(.45,.31,.25); KOY=(.46,.28,.16); GRI=(.66,.67,.73); PEM=(.97,.62,.64)
def kup(p,x,y,s,rot=0,t=0,koku=0,f=None,col=KOY):
    """a brown cube, half width s"""
    c=p.c
    with at(p,x,y,s/60,rot):
        for P,k in(([(-60,-26),(0,2),(0,72),(-60,42)],1.0),([(0,2),(60,-26),(60,42),(0,72)],.70),([(-60,-26),(0,-54),(60,-26),(0,2)],1.45)):
            c.new_path(); c.move_to(*P[0]); [c.line_to(*q) for q in P[1:]]; c.close_path(); c.set_source_rgb(*(min(1,v*k) for v in col)); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
        for a,b in((-42,8),(-22,34),(-16,8),(-44,30)): ell(p,a,b,4,4,(.32,.18,.10))
        p.line([(-34,-28),(-6,-40)],5,(.92,.74,.54),0)
        if koku:
            for i in(-1,0,1): p.line([(i*34+9*sin(t*6+i+k_),-66-k_*26) for k_ in range(4)],6,(.62,.80,.30),0)
def agac(p,x,y,sc,t):
    with at(p,x,y,sc):
        shape(p,[(-26,0),(-16,-200),(-60,-360),(-34,-372),(0,-260),(40,-400),(66,-390),(22,-200),(34,0)],(.90,.82,.76),9,.35)
        for a,b in((-14,-60),(8,-130),(-6,-190)): p.line([(a,b),(a+22,b+6)],6,(.62,.50,.48),0)
        for i,(a,b,r) in enumerate(((-90,-410,92),(70,-450,104),(-10,-500,110),(130,-380,64))): shape(p,[(a+r*cos(k*pi/5)*(1+.1*(k%2))+5*sin(t*2+i),b+r*.68*sin(k*pi/5)*(1+.1*(k%2))) for k in range(10)],(.36,.55,.42),9,.3)
def kir(p,t,night=0):
    """red outback at dusk"""
    c=p.c; a=lambda d,n: tuple(lerp(u,v,night) for u,v in zip(d,n))
    c.rectangle(-1500,-1200,4600,2500); lg(c,0,-300,0,1150,(0,a((.44,.36,.68),(.08,.10,.28))),(.55,a((.96,.55,.50),(.22,.22,.48))),(1,a((1,.84,.52),(.46,.36,.58)))); c.fill()
    if night>.3:
        for i in range(90): g=random.Random(i); r=g.uniform(2,5)*(.7+.3*sin(t*3+i)); ell(p,g.uniform(-1000,2300),g.uniform(-500,800),r,r,(1,1,.9,night*g.uniform(.4,1)))
    rg(c,800,560,420,(0,(1,.97,.80,.75)),(.35,(1,.93,.70,.25)),(1,(1,.9,.6,0))); c.paint(); ell(p,800,560,105,105,a((1,.93,.66),(.98,.97,.88))); ell(p,770,530,20,17,(.90,.84,.62,.6)); ell(p,832,592,28,22,(.90,.84,.62,.6))
    for x0,w_,h,col in((-900,1100,250,(.70,.34,.34)),(40,900,330,(.78,.37,.31)),(1200,900,220,(.70,.34,.34))): shape(p,[(x0,1160),(x0+50,1160-h*.7),(x0+w_*.2,1160-h),(x0+w_*.75,1160-h*.96),(x0+w_-60,1160-h*.62),(x0+w_,1160)],a(col,(.34,.20,.36)),9,.35)
    for x,s in((-420,1.0),(60,.95),(1130,1.2),(1650,1.0)): agac(p,x,1190,s,t)
    c.rectangle(-1500,1130,4600,1800); lg(c,0,1130,0,1950,(0,a((.90,.50,.32),(.52,.32,.38))),(1,a((.56,.24,.20),(.24,.13,.24)))); c.fill(); rect(p,INK,-1500,1126,4600,8)
    for i in range(80):
        g=random.Random(i); x,y=g.uniform(-1400,2500),g.uniform(1160,1900)
        if i%3: ell(p,x,y,g.uniform(10,44),g.uniform(4,12),(.40,.16,.16,.35))
        else: [p.line([(x+d*8,y),(x+d*16,y-34),(x+d*26+4*sin(t*2+i),y-52)],8,a((.80,.70,.36),(.42,.44,.44)),.4) for d in(-1,0,1)]
def vbas(p,t,f='smile',look=(0,0),wet=0,k=1,col=BR):
    """wombat head, about 125 wide each side"""
    for q in(-1,1): shape(p,[(q*62,-70),(q*70,-134),(q*108,-140),(q*122,-96),(q*104,-46)],col,10,.25); shape(p,[(q*78,-76),(q*82,-112),(q*104,-112),(q*104,-78)],PEM,.1)
    shape(p,[(0,-104),(72,-90),(120,-24),(122,46),(72,100),(0,112),(-72,100),(-122,46),(-120,-24),(-72,-90)],col,11,.28)
    ell(p,0,54,74,48,(.74,.58,.46)); yuz(p,t,None,f,look,k,wet)
    shape(p,[(-36,8),(0,-6),(36,8),(28,32),(0,42),(-28,32)],(.22,.15,.16),8); ell(p,-12,8,11,5,(1,1,1,.55))
def vombat(p,t,x,y,sc=1,f='smile',look=(0,0),flip=1,run=0,wet=0,sq=0,col=BR,hx=0,hy=0):
    """side view, head left facing us, rear right; soles 205 below"""
    with at(p,x,y,sc):
        p.c.scale(flip*(1-.06*sq),1+.08*sq)
        for q,(a,far) in enumerate(((-120,1),(190,1),(-60,0),(130,0))):
            d=36*sin(t*15+q*1.7)*run; limb(p,[(a,90),(a+d*.5,150),(a+d,185-abs(d)*.3)],BRD if far else col,52); ell(p,a+d-6,192-abs(d)*.3,38,20,BRD if far else col,9)
        shape(p,[(-190,40),(-170,-110),(-30,-176),(130,-160),(250,-86),(282,20),(236,122),(90,150),(-70,146),(-160,110)],col,12,.36)
        for a,b in((-30,-110),(60,-128),(150,-90),(10,-50),(110,-30),(190,-10),(60,40),(150,60)): p.line([(a,b),(a+16,b+10),(a+34,b+4)],7,BRD,.8)
        ell(p,274,-14,22,17,(.80,.64,.52),8)
        with at(p,-206+hx,-46+hy,1.12,.05*sin(t*3)): p.c.scale(flip,1); vbas(p,t,f,look,wet)
def koala(p,t,x,y,sc=1,f='smile',look=(0,0),hands=((-120,240),(120,240)),wet=0,tint=0,apron=None):
    """head centre at x,y"""
    G=tuple(lerp(a,b,tint) for a,b in zip(GRI,(.52,.76,.34)))
    with at(p,x,y,sc):
        shape(p,[(-50,90),(-104,170),(-120,330),(-60,420),(60,420),(120,330),(104,170),(50,90)],G,11,.3); ell(p,0,270,66,110,(.93,.93,.95))
        for q in(-1,1): shape(p,[(q*(130+62*cos(k*pi/5)*(1+.12*(k%2))),-70+60*sin(k*pi/5)*(1+.12*(k%2))) for k in range(10)],G,10,.2); ell(p,q*132,-66,32,30,(.97,.80,.82))
        shape(p,[(0,-106),(80,-86),(120,-14),(104,62),(50,100),(0,106),(-50,100),(-104,62),(-120,-14),(-80,-86)],G,11,.25); yuz(p,t,None,f,look,3,wet)
        shape(p,[(0,-34),(24,-16),(26,24),(0,38),(-26,24),(-24,-16)],(.20,.17,.20),8); ell(p,-8,-8,7,12,(1,1,1,.5))
        for q,h in zip((-1,1),hands): limb(p,[(q*92,170),((q*110+h[0])/2+q*26,(190+h[1])/2+20),h],G,34); ell(p,h[0],h[1],27,25,G,9)
def cay(p,x,y,sc=1,t=0,kasik=0,yesil=0):
    """tulip shaped tea glass on its saucer; y is the saucer"""
    with at(p,x,y,sc):
        ell(p,0,6,88,20,(.97,.95,.92),8); ell(p,0,2,56,11,(.86,.34,.30))
        P=[(-44,-172),(-38,-120),(-26,-86),(-40,-40),(-30,-4),(30,-4),(40,-40),(26,-86),(38,-120),(44,-172)]
        T=tuple(lerp(a,b,yesil) for a,b in zip((.80,.24,.10),(.40,.46,.12))); c=p.c; path(c,P); c.set_source_rgba(.92,.97,1,.9); c.fill(); path(c,[(-40,-146),(-38,-120),(-26,-86),(-40,-40),(-30,-6),(30,-6),(40,-40),(26,-86),(38,-120),(40,-146)]); c.set_source_rgb(*T); c.fill(); ell(p,0,-146,40,8,tuple(min(1,v*1.35) for v in T))
        if kasik: a=16*sin(t*14); p.line([(a*.5,-70),(a+20,-230)],14,INK,0); p.line([(a*.5,-70),(a+20,-230)],7,(.86,.88,.92),0)
        path(c,P); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke(); p.line([(-26,-150),(-24,-118)],6,(1,1,1),0)
        for i in(-1,1): p.line([(i*16+10*sin(t*4+k+i),-196-k*30) for k in range(4)],7,(1,1,1),0) if not kasik else 0
def masa(p,x,y,w=330):
    limb(p,[(x-w+60,y+20),(x-w+40,y+330)],(.55,.34,.22),32); limb(p,[(x+w-60,y+20),(x+w-40,y+330)],(.55,.34,.22),32)
    shape(p,[(x-w,y-16),(x+w,y-16),(x+w+10,y+30),(x-w-10,y+30)],(.78,.52,.32),11,.25); shape(p,[(x-110,y-18),(x+110,y-18),(x+96,y+90),(x,y+140),(x-96,y+90)],(.90,.32,.30),9,.2); [ell(p,x+d,y+44,12,12,(1,.92,.80)) for d in(-54,0,54)]
def isin(p,t,a=(.98,.66,.30),b=(1,.80,.42)):
    c=p.c; c.set_source_rgb(*a); c.paint()
    for i in range(14):
        q=i*2*pi/14+t*.4; c.new_path(); c.move_to(540,1040); c.line_to(540+2000*cos(q),1040+2000*sin(q)); c.line_to(540+2000*cos(q+pi/14),1040+2000*sin(q+pi/14)); c.close_path(); c.set_source_rgb(*b); c.fill()
    rg(c,540,1040,700,(0,(1,.98,.80,.9)),(1,(1,.9,.5,0))); c.paint()
def s0(p,t,s):
    A=w(s,'küp'); B=w(s,'Evet')
    if t<A:
        with cam(p,350,1150,lerp(2.1,2.45,t/A),.03*sin(t*22),7,t): kir(p,t); vombat(p,t,560,1180,1.05,'sik',(0,.2),wet=4,sq=abs(sin(t*11)))
        vig(p)
    elif t<B:
        q=t-A
        with cam(p,lerp(520,555,q/(B-A)),1090,lerp(1.25,.95,back(q/.3)),0,9*max(0,1-q*2),t):
            kir(p,t); v=q/.42; n=int(v)
            for i in range(min(n+1,7)):
                u=min(1,v-i); X=lerp(655,(800,900,1000,850,950,900,1050)[i],u); Y=lerp(1130,(1330,1330,1330,1236,1236,1142,1330)[i],u*u)-150*sin(pi*u)*(1-u*.3); kup(p,X,Y,50,.0 if u>=1 else u*6,t,u>=1)
            vombat(p,t,360,1140,1.05,'sok' if v%1<.5 else 'sik',(1,.2),sq=max(0,1-(v%1)*3))
        vig(p); yazi(p,"PLOP!",400,680,170,(q%.84)/.12 if q%.84<.62 else 0,(1,.86,.25),-.08 if int(q/.84)%2 else .06)
    else:
        q=t-B; isin(p,t); kup(p,540,1010,lerp(120,300,back(q/.28)),.12*sin(t*5),t,1)
        for i in range(7): a=i*.9+t; k=.5+.5*sin(t*7+i*2); [p.seg((540+430*cos(a)-dx*24*k,1030+450*sin(a)-dy*24*k),(540+430*cos(a)+dx*24*k,1030+450*sin(a)+dy*24*k),9,(1,1,.95)) for dx,dy in((1,0),(0,1))]
        vig(p,.3)
def s1(p,t,s):
    A=w(s,'Bir'); B=w(s,'yüze')
    if t<A:
        with cam(p,lerp(430,400,t/A),1080,lerp(1.5,1.62,t/A)): kir(p,t); vombat(p,t,560,1180,1.0,'smile' if t<.9 else 'talk',(0,0))
        vig(p,.35); yazi(p,"VOMBAT",540,640,170,(t-.12)/.2,(1,1,1),-.03); yazi(p,"AVUSTRALYA",540,1610,100,(t-w(s,'Avustralya'))/.2)
    else:
        q=t-A; u=q/(s.D-A); X=lerp(560,-160,u**1.9)
        with cam(p,X+lerp(230,140,min(1,u*3)),1090,lerp(1.0,1.04,u)):
            kir(p,t,ss(0,.35,q))
            koala(p,t,985,1040,.72,'smile' if t<B+.5 else 'sok',(-1,.6),((-150,250),(110,190+16*sin(t*4)))); cay(p,1066,1170,.42,t); balon(p,865,845,['Küp şeker!'],(q-.3)/.2,70,56)
            for i in range(18):
                x=1130-i*98
                if x>X+280: kup(p,x,1392-(i%2)*30,36,0,t,i%4==0)
            vombat(p,t,X,1210-abs(sin(t*15))*12,1.0,'smile',(-.6,.2),run=1)
        vig(p,.35); n=int(lerp(1,97,min(1,q/(s.D-A-.5)))); yazi(p,f"{n}",300,615,190,q/.2,(1,.86,.25),-.05); kup(p,500,600,56,.0,t)
def popo(p,t,x,y,sc,up=0):
    """wombat from behind, looking back"""
    with at(p,x,y,sc):
        for q in(-1,1): ell(p,q*130,250,66,34,BRD,10)
        shape(p,[(0,-210),(130,-180),(224,-60),(238,90),(170,214),(0,246),(-170,214),(-238,90),(-224,-60),(-130,-180)],BR,13,.34)
        for i in range(12): a=i*pi/6; p.line([(150*cos(a),20+150*sin(a)),(172*cos(a),20+170*sin(a))],8,BRD,1)
        ell(p,0,70,46,46,(.80,.62,.50),10); [p.seg((16*cos(a),70+16*sin(a)),(30*cos(a),70+30*sin(a)),6,(.50,.34,.28),.4) for a in(0,1.05,2.1,3.14,4.2,5.2)]
        with at(p,0,-230,1.1,.05*sin(t*3)): vbas(p,t,'sok' if up<1 else 'kotu',(.9,.2),2 if up<1 else 0)
def bilim(p,t,x,y,sc,f,look,hands):
    with at(p,x,y,sc):
        shape(p,[(-44,86),(-126,140),(-150,420),(-140,620),(140,620),(150,420),(126,140),(44,86)],(.97,.97,.98),11,.28); shape(p,[(-26,92),(26,92),(0,190)],(.36,.62,.72),7); p.seg((0,190),(0,610),7)
        shape(p,[(-104,40),(-118,-60),(-60,-130),(20,-138),(96,-100),(118,-10),(108,70),(60,90),(-60,90)],(.52,.24,.16),10,.3)
        shape(p,[(0,-98),(62,-80),(96,-14),(80,56),(40,92),(0,98),(-40,92),(-80,56),(-96,-14),(-62,-80)],SK[2],10,.22); yuz(p,t,None,f,look,4)
        for q in(-1,1): p.circ(q*36,-12,34,7,col=(.22,.22,.30))
        p.seg((-6,-14),(6,-14),7,(.22,.22,.30)); shape(p,[(-98,-10),(-86,-78),(-20,-116),(60,-104),(98,-30),(50,-66),(-20,-70),(-70,-52)],(.52,.24,.16),9,.2)
        for q,h in zip((-1,1),hands): limb(p,[(q*116,180),((q*140+h[0])/2+q*30,(200+h[1])/2+20),h],(.97,.97,.98),36); ell(p,h[0],h[1],27,26,SK[2],9)
def s2(p,t,s):
    A=w(s,'Hayır')
    with cam(p,lerp(520,560,ss(A-.05,A+.2,t)),1060,lerp(1.02,1.1,t/A) if t<A else lerp(1.1,1.2,back((t-A)/.3)),0,8*max(0,1-abs(t-A-.15)*4),t):
        kir(p,t,.25); popo(p,t,400,1150,1.05,1 if t>A else 0)
        if t<A:
            bilim(p,t,880,900,.9,'ne' if t<A*.6 else 'talk',(-1,.4),((-250,330+10*sin(t*8)),(110,360)))
            c=p.c
            with at(p,560+24*sin(t*3),1210,1,-.06): # square ruler
                c.new_path(); c.move_to(-150,-150); c.line_to(120,-150); c.line_to(120,150); c.line_to(76,150); c.line_to(76,-106); c.line_to(-150,-106); c.close_path(); c.set_source_rgb(1,.84,.30); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke(); [p.seg((-130+i*28,-150),(-130+i*28,-128),5) for i in range(9)]; [p.seg((120,-110+i*28),(98,-110+i*28),5) for i in range(9)]
        else: bilim(p,t,860,985,.8,'sok',(-1,0),((-130,80),(130,80)))
    vig(p); yazi(p,"AYIP!",790,640,150,(t-A-.1)/.18,(1,.45,.35),.08)
YOL=[(250,700),(840,700),(890,790),(820,880),(270,880),(210,970),(280,1060),(820,1060),(880,1150),(810,1240),(270,1240),(200,1330),(270,1420),(900,1420)]
def nokta(u):
    L_=[math.dist(YOL[i],YOL[i+1]) for i in range(len(YOL)-1)]; d=min(.9999,max(0,u))*sum(L_)
    for i,l in enumerate(L_):
        if d<=l: return tuple(lerp(YOL[i][k],YOL[i+1][k],d/l) for k in(0,1))
        d-=l
    return YOL[-1]
def s3(p,t,s):
    A=w(s,'Duvarı'); B=w(s,'Sıka'); c=p.c
    if t<A:
        c.rectangle(0,0,W,H); lg(c,0,0,0,H,(0,(.52,.16,.26)),(1,(.30,.08,.20))); c.fill()
        for i in range(40): g=random.Random(i); ell(p,g.uniform(0,W),g.uniform(500,H),g.uniform(20,70),g.uniform(16,50),(.66,.24,.32,.35))
        with cam(p,540,lerp(1020,1090,t/A),lerp(1.0,1.12,t/A)):
            p.line(YOL,136,INK,0); p.line(YOL,114,(.95,.56,.58),0); p.line([(x,y-22) for x,y in YOL],20,(1,.76,.76),0)
            for i in range(9):
                u=(i/9+t*.09)%1; x,y=nokta(u)
                if u<.55: ell(p,x,y,44,40,KOY,8); ell(p,x-12,y-12,10,8,(.70,.48,.32))
                else: kup(p,x,y-4,40,0,t)
        vig(p); yazi(p,"10 METRE",540,1610,150,(t-w(s,'on'))/.2)
    else:
        q=t-A; k=ss(B-.1,B+1.0,t); c.rectangle(0,0,W,H); lg(c,0,0,0,H,(0,(.98,.72,.70)),(1,(.80,.36,.42))); c.fill(); d=lerp(0,1,k); pu=16*sin(t*13)*(t>B); R=lerp(420,330,k)+pu
        with cam(p,540,1060,lerp(.80,.86,k),0,5*(t>B)*(1-k*.6),t):
            for i in range(24): a=i*pi/12; p.line([(540+620*cos(a),1080+620*sin(a)),(540+760*cos(a+.05),1080+760*sin(a+.05))],16,(.72,.28,.36),2)
            def kose(r,e): # circle to square
                o=[]
                for i in range(48): a=i*pi/24+pi/4; m=1/max(abs(cos(a)),abs(sin(a))); rr=r*lerp(1,m*.93,e); o.append((540+rr*cos(a),1080+rr*sin(a)))
                return o
            shape(p,kose(R+110,d),(.95,.52,.56),14); shape(p,kose(R,d),(.36,.10,.18),10)
            r=lerp(250,R-14,ss(0,.5,k)); shape(p,kose(r,d),KOY,13,.35); [ell(p,540+a*r/250,1080+b*r/250,13,10,(.32,.18,.10)) for a,b in((-150,-90),(140,-120),(170,90),(-160,110),(0,-180),(30,190))]
            with at(p,540,1080,1.7): yuz(p,t,None,'uz' if t<A+.4 else 'sok' if t<B else 'sik',(sin(t*5),0),2,4 if t>B else 0)
            for a in(0,pi/2,pi,3*pi/2): # stiff walls press
                with at(p,540,1080,1,a): z=(R+165)*lerp(1,.99,d); [p.line([(z+90+pu,b),(z+10+pu,b)],24,INK,0) or p.line([(z+90+pu,b),(z+10+pu,b)],12,(1,1,1),0) or shape(p,[(z-14+pu,b),(z+36+pu,b-34),(z+36+pu,b+34)],(1,1,1),8) for b in(0,)] if t>B else 0
        vig(p); yazi(p,"SERT",540,655,100,(t-w(s,'sert'))/.18 if t<B+.5 else 0,(1,1,1)); yazi(p,"ESNEK",815,1390,100,(t-w(s,'esnek'))/.18 if t<B+.5 else 0)
def kaya(p,x,y,sc=1): 
    with at(p,x,y,sc): shape(p,[(-330,260),(-300,90),(-210,10),(-60,-14),(120,-10),(240,30),(320,120),(350,260)],(.66,.62,.66),12,.4); [p.line(z,8,(.44,.40,.46),1) for z in([(-200,90),(-150,130),(-160,180)],[(120,60),(170,110),(150,170)],[(-20,120),(30,150)])]
def s4(p,t,s):
    A=w(s,'Yani'); B=w(s,'Burası'); q=t-A
    with cam(p,lerp(480,540,t/s.D),lerp(1090,1040,ss(A,A+.3,t)),lerp(1.32,1.2,t/A) if t<A else lerp(1.2,1.0,ss(0,.3,q)),0,8*max(0,1-abs(t-B-.1)*3),t):
        kir(p,t,.55); kaya(p,560,1290,1.1); n=t/(A/6)
        for i,(x,y) in enumerate(((470,1215),(560,1215),(650,1215),(515,1127),(605,1127),(560,1039))):
            u=min(1,max(0,n-i)); u>0 and kup(p,x,y-160*(1-back(u)),46,0,t,i==5)
        if t<A: vombat(p,t,160,1330,.95,'smile',(1,-.5),flip=-1)
        else:
            vombat(p,t,170,1330,.95,'kotu' if t<B else 'bagir',(1,-.2),flip=-1); vombat(p,t,1000+50*ss(B,B+.4,t),1350,.76,'ne' if t<B else 'sok',(-1,-.4),wet=0 if t<B else 2,col=(.66,.58,.50))
            p.line([(560,1000),(560,800)],16,INK,0); p.line([(560,1000),(560,800)],8,(.80,.60,.40),0); shape(p,[(430,700),(690,690),(696,820),(436,830)],(1,.96,.86),10,.12); c=p.c; font(c,84); c.set_source_rgb(.80,.24,.20); wd=c.text_extents("TAPU")[4]; c.move_to(563-wd/2,790); c.show_text("TAPU")
    vig(p)
def s5(p,t,s):
    A=w(s,'yuvarlanıp')
    with cam(p,lerp(500,600,t/s.D),1080,lerp(1.0,1.1,t/s.D),0,4*(t>A),t):
        kir(p,t,.35); shape(p,[(-500,1500),(-200,1090),(200,1040),(560,1060),(800,1270),(1300,1480),(1300,2100),(-500,2100)],(.66,.62,.66),12,.35)
        for z in ([(60,1180),(130,1230),(110,1300)],[(420,1240),(500,1290),(480,1370),(540,1420)],[(760,1480),(840,1500),(860,1570)],[(200,1500),(270,1530),(350,1510)],[(560,1620),(620,1660),(610,1720)]): p.line(z,9,(.44,.40,.46),1)
        for x,y in((330,1420),(700,1660),(120,1640),(930,1640)): [p.line([(x+d*10,y),(x+d*20,y-40),(x+d*32+4*sin(t*2+x),y-60)],9,(.62,.58,.34),.4) for d in(-1,0,1)]
        for i in range(7):
            q=max(0,t-A+.3-(3-i%4)*.16-(i<4)*.09); x0=350+(i%4)*92+(46 if i>3 else 0); y0=(996,996,1000,1040)[i%4]-(80 if i>3 else 0); x=x0+420*q+330*q*q; g=1002 if x<600 else lerp(1010,1430,min(1.3,(x-600)/620)); y=y0 if q==0 else max(y0,g)-abs(sin(q*9))*60*min(1,q*4)
            with at(p,x,y,1,q*9): ell(p,0,0,46,46,KOY,9); ell(p,-14,-14,12,9,(.72,.50,.34)); ell(p,16,14,7,7,(.30,.17,.10))
        vombat(p,t,30+lerp(0,460,ss(A+.2,s.D,t)),lerp(885,1040,ss(A+.4,s.D,t)),.8,'smile' if t<A else 'bagir',(1,.4),flip=-1,run=t>A+.2,wet=0 if t<A else 4)
    vig(p); yazi(p,"DURUN!",690,640,140,(t-A-.25)/.18,(1,1,1),-.06)
def s6(p,t,s):
    A=w(s,'şeker'); K=.75; c=p.c
    if t<A:
        with cam(p,lerp(600,560,t/A),lerp(1130,1080,t/A),lerp(1.45,1.62,t/A)):
            kir(p,t,.3); koala(p,t,540,960,1.0,'smile',(.5,1),((-120,250),(150,150-(20*sin(t*14) if t>K else 0)))); masa(p,540,1300); u=ss(.15,K,t)
            t<K and kup(p,700,lerp(860,1150,u*u),42,u*3,t); cay(p,690,1284,1.0,t,t>K,ss(K,A,t)*.6)
            for i in range(8): t>K and t<K+.4 and ell(p,690+(i-3.5)*110*(t-K),1110-(300+90*(i*5%4))*(t-K)+1300*(t-K)**2,8+i%3*3,10+i%3*3,(.80,.24,.10),4)
            kup(p,330,1246,30,0,t,1); kup(p,400,1252,30,0,t,0); kup(p,365,1206,30,0,t,0)
        vig(p,.35)
    else:
        q=t-A; g=ss(.15,.6,q)
        with cam(p,560,1030,lerp(1.8,1.12,back(q/.3)),0,10*max(0,1-q),t):
            kir(p,t,.3); vombat(p,t,315,1060,.58,'smile',(1,.2),flip=1); koala(p,t,640,930,1.05,'bagir',(-.6,.2),((-160,90),(160,90)),4,g); masa(p,640,1290); cay(p,790,1274,1.0,t,0,1); kup(p,430,1236,30,0,t,1); kup(p,500,1242,30,0,t,0)
            for i in range(14): u=(t*2+i/14)%1; r=random.Random(i); q<1.1 and ell(p,640+r.uniform(-90,90)*u*2.4,1010+60*u+260*u*u,13,16,(.50,.48,.14),5)
        vig(p,.3); yazi(p,"MEĞERSE!",540,610,175,(q-.1)/.2,(1,.86,.25),-.05)
N=lambda q:('Arda',q,q); P=lambda ses,q:(ses,q,q)
S=[Scene([N("Bu hayvan, küp şeklinde kaka yapıyor! Evet, küp!")],s0,gap=.3,music='bounce'),
 Scene([N("Adı vombat. Avustralya'da yaşıyor. Bir gecede, yüze yakın küp bırakıyor.")],s1,gap=.3,music='bounce'),
 Scene([P("Zeynep","Peki poposu kare mi?"),N("Hayır, gayet yuvarlak!")],s2,gap=.35,music='calm'),
 Scene([N("Sır, on metrelik bağırsağında. Duvarı bir yerde sert, bir yerde esnek. Sıka sıka, küp yapıyor.")],s3,gap=.4,music='chase'),
 Scene([N("Sonra küpleri taşın üstüne koyuyor. Yani diyor ki:"),P("Volkan","Burası benim!")],s4,gap=.4,music='bounce'),
 Scene([N("Yuvarlak olsaydı, yuvarlanıp giderdi.")],s5,gap=.45,music='chase'),
 Scene([N("Meğerse her küp, şeker değilmiş!")],s6,gap=1.0,music='bounce')]
if __name__=='__main__':
    Ep(105,S,[(0,L('küp'),'pop'),(0,L('küp',.42),'pop'),(0,L('küp',.84),'pop'),(0,L('Evet'),'ding'),(1,.12,'thud'),(1,L('Avustralya'),'pop'),(1,L('Bir'),'whoosh'),(2,L('Hayır'),'thud'),(3,0,'whoosh'),(3,L('on'),'pop'),(3,L('sert'),'thud'),(3,L('esnek'),'pop'),(3,L('Sıka'),'screech'),
     (4,.1,'pop'),(4,.5,'pop'),(4,L('Burası'),'crash'),(5,L('yuvarlanıp'),'whoosh'),(5,L('yuvarlanıp',.3),'thud'),(6,.75,'splash'),(6,L('şeker'),'crash'),(6,L('şeker',.1),'splash')],work='/tmp/megerse').main()
