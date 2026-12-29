"""Meğerse 3 (yeni tarz): Efes'in halka açık tuvaleti. Kaynaklar: Smithsonian (tersorium büyük ihtimalle ortak, bölme yok, kanaldan fare),
UNRV (bölme yok, ortak sünger, fareler), PopSci (Martialis: yemek daveti için helada oturan adam), Atlas Obscura + turkisharchaeonews (köleye taş ısıtma rivayeti, Efes, MS 1. yy)."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','kit'))
from davekit import *
import davekit
MAR=(.93,.90,.84); MARD=(.80,.75,.67); OCH=(.72,.30,.22); PLA=(.95,.82,.62); DARK=(.16,.11,.12)
def lerp(a,b,q): return a+(b-a)*q
def back(q): q=min(1,max(0,q)); return 1+2.7*(q-1)**3+1.7*(q-1)**2     # overshoot
def lg(c,x0,y0,x1,y1,*st):
    g=cairo.LinearGradient(x0,y0,x1,y1); [g.add_color_stop_rgba(k,*(v if len(v)==4 else (*v,1))) for k,v in st]; c.set_source(g)
def rg(c,x,y,r,*st):
    g=cairo.RadialGradient(x,y,1,x,y,r); [g.add_color_stop_rgba(k,*(v if len(v)==4 else (*v,1))) for k,v in st]; c.set_source(g)
def rect(p,col,x,y,w,h): p.c.set_source_rgba(*(col if len(col)==4 else (*col,1))); p.c.rectangle(x,y,w,h); p.c.fill()
def path(c,pts,close=True):
    n=len(pts); c.new_path(); c.move_to(*pts[0]); g=lambda k:pts[k%n] if close else pts[min(n-1,max(0,k))]
    for i in range(n if close else n-1):
        a,b,d,e=g(i-1),g(i),g(i+1),g(i+2); c.curve_to(b[0]+(d[0]-a[0])/6,b[1]+(d[1]-a[1])/6,d[0]-(e[0]-b[0])/6,d[1]-(e[1]-b[1])/6,*d)
def shape(p,pts,col,lw=9,shade=None,close=True):
    """smooth filled shape, soft shadow on its right side, ink outline"""
    c=p.c; pts=[(x+p.r.uniform(-1,1),y+p.r.uniform(-1,1)) for x,y in pts]; xs=[q[0] for q in pts]; path(c,pts,close)
    c.set_source_rgb(*col[:3]); c.fill_preserve()
    if shade is not None:
        a,b=min(xs),max(xs); lg(c,a,0,b,0,(0,(1,1,1,.16)),(.35,(1,1,1,0)),(.55,(.2,.05,.15,0)),(1,(.2,.05,.15,shade))); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(lw); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
def ell(p,x,y,rx,ry,col,lw=0):
    c=p.c; c.save(); c.translate(x,y); c.scale(rx,ry); c.new_path(); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgba(*(col if len(col)==4 else (*col,1)))
    if lw: c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
    else: c.fill()
class cam:
    def __init__(s,p,x,y,z,rot=0,sh=0,t=0): s.p,s.v=p,(x+sh*sin(t*71),y+sh*cos(t*83),z,rot)
    def __enter__(s): c=s.p.c; x,y,z,r=s.v; c.save(); c.translate(540,1010); c.rotate(r); c.scale(z,z); c.translate(-x,-y)
    def __exit__(s,*a): s.p.c.restore()
def limb(p,pts,col,w=30): p.line(pts,w+15,INK,1); p.line(pts,w,col,0)
def yuz(p,t,skin,f='smile',look=(0,0),k=0,wet=0):
    """face, head radius 95"""
    bl=(t*.9+k*.37)%2.7<.09; big_=f in('sok','bagir'); er=(27,33) if big_ else (22,26)
    ell(p,-52,34,20,13,(.93,.42,.36,.35)); ell(p,56,34,20,13,(.93,.42,.36,.35))
    for s in(-1,1):
        x=s*36
        if bl or f=='sik': p.line([(x-22,-10),(x,-1 if f!='sik' else -16),(x+22,-10)],8,j=.5)
        else:
            ell(p,x,-12,*er,(1,1,1),6); q=8 if big_ else 12; ell(p,x+look[0]*10,-12+look[1]*12,q,q+1,INK); ell(p,x+look[0]*10+4,-17+look[1]*12,4,4,(1,1,1))
        b={'smile':(-52,-48),'talk':(-56,-50),'sok':(-70,-66),'bagir':(-72,-64),'sik':(-34,-50),'kotu':(-34,-52),'uz':(-56,-44),'ne':(-62 if s>0 else -46,-60 if s>0 else -42)}[f]
        p.line([(x-s*20,b[0]),(x,(b[0]+b[1])/2-5),(x+s*24,b[1])],11,j=.6)
    p.line([(4,2),(16,20),(2,24)],7,j=.5)
    c=p.c; M=(.45,.10,.13)
    if f in('smile',): p.line([(-26,46),(0,60),(30,44)],8,j=.6)
    elif f=='talk': o=abs(sin(t*13+k)); shape(p,[(-26,46),(0,42),(28,46),(18,52+22*o),(0,58+26*o),(-16,52+22*o)],M,7)
    elif f in('sok',): ell(p,2,58,17,22+3*sin(t*22),M,7)
    elif f=='bagir': shape(p,[(-34,42),(0,36),(36,42),(34,74+4*sin(t*40)),(0,90),(-32,74)],M,8); ell(p,2,80,18,8,(.92,.48,.46))
    elif f in('sik','kotu'):
        shape(p,[(-32,46),(0,42),(34,46),(34,68),(0,72),(-32,68)],(1,1,1),7); p.seg((-30,57),(32,57),4,j=.4); [p.seg((x,46),(x,68),4,j=.3) for x in(-14,2,18)]
    else: p.line([(-22,60),(0,50),(26,60)],8,j=.6)
    for i in range(wet):
        q=(t*1.2+i*.43)%1; x=(-84,86,-60,70)[i%4]; ell(p,x*(1+.25*q),-50+130*q,8,13,(.55,.80,.95,1-q*.6),4)
SK=[(.97,.78,.60),(.86,.63,.45),(.99,.84,.70),(.72,.49,.34)]
def bas(p,t,kind=0,skin=0,hc=(.26,.17,.13),**kw):
    """head: 0 curly, 1 bald with laurel and white beard, 2 dark beard, 3 bowl cut"""
    s=SK[skin]
    if kind==2:
        for i in range(9): a=pi*.02+i*pi*.96/8; p.circ(88*cos(a),20+80*sin(a),24,8,fill=(*hc,1))
    for q in(-1,1): ell(p,q*96,2,18,24,s,8)
    shape(p,[(0,-98),(62,-80),(96,-14),(80,56),(40,92),(0,98),(-40,92),(-80,56),(-96,-14),(-62,-80)],s,9,.22)
    if kind==2: shape(p,[(-80,34),(-46,50),(0,34),(48,50),(82,34),(66,84),(0,112),(-64,84)],hc,8,.2)
    if kind==1: shape(p,[(-78,40),(-44,62),(0,72),(46,62),(80,40),(70,96),(30,128),(0,140),(-30,128),(-68,96)],(.93,.92,.90),8,.2)
    yuz(p,t,s,**kw)
    if kind in(0,2):
        for i in (0,7,1,6,2,5,3,4): a=-pi*1.04+i*pi*1.08/7; p.circ(82*cos(a),-34+62*sin(a),29,8,fill=(*hc,1))
        for x in(-40,0,42): ell(p,x,-76,30,24,hc)
    elif kind==3: shape(p,[(-98,-6),(-92,-70),(-40,-108),(40,-108),(92,-70),(98,-6),(78,-40),(30,-52),(-30,-52),(-78,-40)],hc,9,.25)
    elif kind==1:
        for i in range(9):
            a=-pi*1.0+i*pi/8; x,y=90*cos(a),-34+52*sin(a)
            with at(p,x,y,1,a+pi/2+(.6 if i<4 else -.6)): ell(p,0,0,25,11,(.45,.62,.30),6)
def oturan(p,t,x=0,y=0,sc=1,kind=0,skin=0,toga=(.95,.93,.88),sash=OCH,hands=((-60,300),(60,300)),dy=0,tilt=0,hc=(.26,.17,.13),**kw):
    """seated: head centre at x,y; seat 330 below"""
    b=5*sin(t*3+x)
    with at(p,x,y+dy,sc):
        s=SK[skin]
        for q in(-1,1): limb(p,[(q*62,400),(q*66,470),(q*64,520)],s,34); shape(p,[(q*64-34,512),(q*64+30,512),(q*64+38,548),(q*64-40,548)],(.55,.35,.22),7)
        shape(p,[(-40,88+b),(-96,130+b),(-112,240),(-150,350),(-142,440),(-60,462),(0,440),(60,462),(142,440),(150,350),(112,240),(96,130+b),(40,88+b)],toga,10,.30)
        for q in(-1,1): p.line([(q*40,300),(q*70,370),(q*78,440)],6,tuple(v*.72 for v in toga[:3]),.6)
        p.line([(0,330),(4,380),(0,430)],6,tuple(v*.72 for v in toga[:3]),.6)
        shape(p,[(-98,132+b),(-60,100+b),(20,200),(112,262),(118,318),(40,290),(-50,210)],sash,8,.25)
        for q,h in zip((-1,1),hands):
            e=((q*92+h[0])/2+q*34,(150+h[1])/2+24); limb(p,[(q*84,146+b),e,h],s,30); ell(p,h[0],h[1],24,23,s,8)
        with at(p,0,b,1,tilt+.03*sin(t*2.1+x)): bas(p,t,kind,skin,hc,k=x,**kw)
def kolon(p,x,y0=-1500,y1=1240,w=120):
    c=p.c; c.rectangle(x-w/2,y0,w,y1-y0); lg(c,x-w/2,0,x+w/2,0,(0,MARD),(.3,(1,.98,.94)),(1,(.62,.56,.52))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
    for k in(-.25,0,.25): p.seg((x+k*w,y0),(x+k*w,y1-50),5,(.66,.60,.55),.5)
    rect(p,MAR,x-w*.75,y1-50,w*1.5,50); c.rectangle(x-w*.75,y1-50,w*1.5,50); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
SEAT=1230
def salon(p,t,x0=-1700,x1=2300,cold=0):
    """the latrine: fresco wall, columns, marble bench with holes, running gutter, mosaic floor"""
    c=p.c; w=x1-x0
    c.rectangle(x0,-1500,w,2800); lg(c,0,-700,0,1230,(0,(.99,.90,.72)),(1,(.90,.68,.46))); c.fill()
    c.rectangle(x0,760,w,480); lg(c,0,760,0,1240,(0,(.78,.33,.24)),(1,(.55,.20,.17))); c.fill()
    rect(p,(.98,.86,.55),x0,742,w,22); rect(p,INK,x0,736,w,7); rect(p,INK,x0,764,w,7); rect(p,(.30,.42,.45),x0,560,w,60)
    for i in range(int(w/90)):
        x=x0+i*90; p.line([(x,612),(x+22,570),(x+45,612),(x+67,570),(x+90,612)],7,(.98,.86,.55),0)
    for i in range(int(w/600)+1):          # painted panels with vases
        x=x0+150+i*600; c.rectangle(x,-40,300,480); c.set_source_rgb(.80,.42,.30); c.fill_preserve(); c.set_source_rgb(.98,.86,.55); c.set_line_width(14); c.stroke()
        with at(p,x+150,230,1.2): shape(p,[(-22,-90),(22,-90),(18,-50),(62,0),(40,70),(20,96),(-20,96),(-40,70),(-62,0),(-18,-50)],(.25,.18,.17),7); p.line([(-54,-4),(0,8),(54,-4)],9,(.98,.72,.38),0)
    for i in range(int(w/600)+1): kolon(p,x0+i*600-0)
    rect(p,(.45,.29,.20),x0,-330,w,90); rect(p,INK,x0,-336,w,8); rect(p,INK,x0,-240,w,8)
    for i in range(int(w/200)): rect(p,(.36,.22,.16),x0+i*200,-420,60,190)
    for i in range(4):                      # light shafts
        x=x0+500+i*900; c.move_to(x,-900); c.line_to(x+190,-900); c.line_to(x-330,1500); c.line_to(x-720,1500); c.close_path(); lg(c,0,-600,0,1500,(0,(1,.95,.72,.34)),(1,(1,.95,.72,0))); c.fill()
    # bench
    c.rectangle(x0,SEAT-46,w,66); lg(c,0,SEAT-46,0,SEAT+20,(0,(1,.99,.96)),(1,(.86,.82,.75))); c.fill()
    for i in range(int(w/300)): x=round((x0+i*300)/300)*300; ell(p,x,SEAT-14,74,20,DARK,7)
    c.rectangle(x0,SEAT+20,w,250); lg(c,0,SEAT+20,0,SEAT+270,(0,(.90,.86,.80)),(1,(.66,.60,.56))); c.fill()
    rect(p,INK,x0,SEAT-50,w,8); rect(p,INK,x0,SEAT+16,w,7); rect(p,INK,x0,SEAT+266,w,9)
    for i in range(int(w/300)+1):
        x=round((x0+i*300)/300)*300; p.seg((x+150,SEAT+20),(x+150,SEAT+268),6,(.60,.54,.50),.5)
        c.new_path(); c.arc(x,SEAT+80,50,pi,0); c.line_to(x+34,SEAT+190); c.line_to(x-34,SEAT+190); c.close_path(); c.set_source_rgb(*DARK); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    # floor and gutter
    c.rectangle(x0,SEAT+274,w,1600); lg(c,0,SEAT+274,0,SEAT+1000,(0,(.86,.74,.58)),(1,(.60,.44,.36))); c.fill()
    for j in range(9):
        y=SEAT+520+j*74+j*j*5; h=66+j*9
        for i in range(int(w/(90))):
            if (i+j)%2==0: rect(p,[(.36,.42,.46,.85),(.72,.32,.24,.85),(.96,.90,.78,.9)][(i//2+j)%3],x0+i*90,y,84,h)
    c.rectangle(x0,SEAT+350,w,110); lg(c,0,SEAT+350,0,SEAT+460,(0,(.22,.45,.55)),(1,(.45,.74,.82))); c.fill(); rect(p,INK,x0,SEAT+346,w,8); rect(p,INK,x0,SEAT+458,w,8); rect(p,MAR,x0,SEAT+466,w,26); rect(p,INK,x0,SEAT+490,w,6)
    for i in range(int(w/170)): x=x0+(i*170+t*260)%w; y=SEAT+374+(i*37)%70; p.line([(x,y),(x+34,y-7),(x+72,y)],7,(.86,.96,.98),.6)
    if cold: rect(p,(.35,.60,.95,.30*cold),x0,-1500,w,4300)
def vig(p,a=.42):
    c=p.c; rg(c,540,960,1250,(.45,(.1,.03,.08,0)),(1,(.1,.03,.08,a))); c.paint()
def sunger(p,rot=0,sc=1,drip=0,t=0,x=0,y=0):
    with at(p,x,y,sc,rot):
        limb(p,[(0,0),(0,130),(0,270)],(.66,.44,.26),20)
        shape(p,[(66*cos(k*pi/6)*(1+.10*cos(k*3)),-40+58*sin(k*pi/6)*(1+.10*sin(k*4))) for k in range(12)],(.93,.74,.34),9,.3)
        for a,b,r in((-26,-60,9),(12,-70,7),(30,-36,10),(-8,-34,8),(-36,-24,7),(10,-8,8)): ell(p,a,b,r,r*.8,(.66,.46,.18))
        if drip:
            for i in range(3): q=(t*1.4+i/3)%1; ell(p,-30+i*30,20+q*190,9,15,(.62,.72,.34,1-q),4)
def fare(p,t,sc=1,x=0,y=0,talk=0):
    G=(.56,.52,.56)
    with at(p,x,y,sc,.05*sin(t*9)):
        for s in(-1,1): ell(p,s*54,-66,36,36,G,8); ell(p,s*54,-64,20,20,(.95,.66,.66))
        shape(p,[(-46,40),(-70,130),(-56,210),(56,210),(70,130),(46,40)],G,9,.3); ell(p,0,150,34,46,(.80,.76,.78))
        shape(p,[(0,-66),(56,-42),(66,10),(30,50),(0,60),(-30,50),(-66,10),(-56,-42)],G,9,.25)
        for s in(-1,1): ell(p,s*24,-16,14,17,(1,1,1),5); ell(p,s*24,-13,7,8,INK); p.line([(s*20,30),(s*62,22),(s*96,30)],4,j=1); limb(p,[(s*48,96),(s*66,120),(s*(38),142)],G,14)
        ell(p,0,22,12,9,(.92,.48,.50),5); shape(p,[(-12,38),(12,38),(9,50+12*talk*abs(sin(t*14))),(-9,50+12*talk*abs(sin(t*14)))],(.45,.10,.13),5); rect(p,(1,1,1),-7,38,14,11)
def yazi(p,s,x,y,size,a,col=(1,.86,.25),rot=0):
    """punchy label: thick dark outline"""
    if a<=0: return
    c=p.c; font(c,size); w=c.text_extents(s)[4]
    with at(p,x,y,back(a),rot):
        c.move_to(-w/2,size*.35); c.text_path(s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*INK); c.set_line_width(size*.30); c.stroke_preserve(); c.set_source_rgb(*col); c.fill()
def balon(p,x,y,lines,a,tx=0,size=54):
    if a<=0: return
    c=p.c; font(c,size); w=max(c.text_extents(s)[4] for s in lines)/2+44; h=len(lines)*size*.62+30
    with at(p,x,y,back(a)):
        shape(p,[(tx-24,h-14),(tx+34,h-14),(tx+6,h+66)],(1,1,1),8); shape(p,[(-w,-h*.6),(-w*.6,-h),(w*.6,-h),(w,-h*.6),(w,h*.6),(w*.6,h),(-w*.6,h),(-w,h*.6)],(1,1,1),9); rect(p,(1,1,1),tx-16,h-24,44,14)
        for i,s in enumerate(lines): c.move_to(-c.text_extents(s)[4]/2,(i-(len(lines)-1)/2)*size*1.18+size*.34); c.set_source_rgb(*INK); c.show_text(s)
HERO=dict(kind=0,skin=0,toga=(.96,.94,.89),sash=(.30,.52,.62))
ROW=[(-1200,dict(kind=2,skin=3,toga=(.90,.80,.60),sash=(.55,.30,.45))),(-900,dict(kind=3,skin=2,toga=(.93,.90,.85),sash=(.42,.55,.32),hc=(.72,.46,.22))),(-600,dict(kind=1,skin=0,toga=(.96,.94,.90),sash=(.62,.22,.42))),(-300,dict(kind=2,skin=1,toga=(.86,.88,.80),sash=OCH)),
     (0,HERO),(300,dict(kind=1,skin=1,toga=(.96,.93,.86),sash=(.78,.52,.20))),(600,dict(kind=3,skin=2,toga=(.80,.86,.88),sash=(.24,.36,.52),hc=(.40,.18,.12))),(900,dict(kind=0,skin=3,toga=(.95,.90,.80),sash=(.42,.55,.32))),(1200,dict(kind=2,skin=0,toga=(.92,.92,.88),sash=(.62,.22,.42),hc=(.55,.52,.50)))]
def w(s,word,k=0):
    """start time of the k-th spoken word that begins with `word`"""
    o=[q for g in s.words for a,q in g if a.lower().startswith(word.lower())]; return o[k]
def sira(p,t,ov={},f='talk',skip=()):
    for i,(x,d) in enumerate(ROW):
        if x in skip: continue
        a=dict(d,f=f if (int(t*1.1)+i)%2 else 'smile',look=((1 if i%2 else -1),0)); a.update(ov.get(x,{}));
        if 'hands' not in a and a['f']=='talk': a['hands']=((-60,300),(130,210+30*sin(t*9+i)))
        oturan(p,t,x,900,**a)
def s0(p,t,s):
    A=w(s,'Kapı'); B=w(s,'duvar'); C=w(s,'herkes'); z=lerp(2.55,2.35,t/A) if t<A else lerp(2.35,1.12,ss(A,A+.22,t)) if t<B else lerp(1.12,.92,ss(B,B+.2,t)) if t<C else lerp(.92,.66,back((t-C)/.45))
    with cam(p,0 if t<C else 130*(t-C),lerp(885,1010,ss(A,B,t))-130*ss(C,C+.3,t),z,.0,(3 if t<A else 0),t):
        salon(p,t); h=dict(f='sik' if t<A*.55 else 'sok',look=(sin(t*7),0) if t<B else (-1,0) if t<C else (0,0),wet=4 if t<C else 2,hands=((-70,330),(70,330)))
        if t>=A: h['look']=(1 if t%.9<.45 else -1,0)
        sira(p,t,{0:h,-300:dict(f='talk',look=(1,0),hands=((-60,300),(150,200+20*sin(t*8)))),300:dict(f='talk',look=(-1,0),hands=((-140,190+20*sin(t*7)),(60,300)))})
    vig(p)
def cephe(p,t):
    c=p.c; c.rectangle(-900,-900,2900,3600); lg(c,0,-200,0,1300,(0,(.28,.62,.86)),(1,(.98,.88,.68))); c.fill()
    rg(c,860,330,420,(0,(1,.96,.70,.95)),(.25,(1,.93,.62,.5)),(1,(1,.93,.62,0))); c.paint()
    for i in range(4): cloud(p,(i*420+t*40)%1700-250,430+(i%2)*170,1.1+.3*(i%3),.95)
    shape(p,[(-500,1300),(-300,1050),(0,1120),(300,960),(620,1090),(900,980),(1300,1120),(1500,1400),(-500,1400)],(.52,.62,.38),8,.2)
    for fl,(y,hh,wd) in enumerate(((930,430,760),(560,330,700))):
        x=540-wd/2; c.rectangle(x,y,wd,hh); lg(c,x,0,x+wd,0,(0,(.96,.90,.78)),(1,(.76,.64,.52))); c.fill()
        for k in range(3):
            xx=x+wd*(k+.5)/3; ww=100 if fl==0 else 84; c.rectangle(xx-ww/2,y+hh-(hh*.62),ww,hh*.62); lg(c,0,y,0,y+hh,(0,(.40,.24,.20)),(1,DARK)); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
        for k in range(8): kolon(p,x+30+k*(wd-60)/7,y+10,y+hh,34)
        rect(p,MAR,x-40,y-46,wd+80,52); c.rectangle(x-40,y-46,wd+80,52); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
        for k in range(18): rect(p,(.66,.58,.50),x-30+k*(wd+60)/18,y-14,20,14)
    for k in(0,2): X=540-350+k*350; c.move_to(X-140,514); c.line_to(X,425); c.line_to(X+140,514); c.close_path(); c.set_source_rgb(*MAR); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
    for k in range(4): rect(p,(.93-.05*k,.88-.05*k,.80-.05*k),100-k*50,1360+k*38,880+k*100,40); rect(p,INK,100-k*50,1358+k*38,880+k*100,7)
    c.rectangle(-900,1510,2900,900); lg(c,0,1510,0,2000,(0,(.93,.80,.60)),(1,(.76,.56,.40))); c.fill(); rect(p,INK,-900,1506,2900,8)
    for i in range(26): g=random.Random(i); ell(p,g.uniform(-500,1500),g.uniform(1550,1900),g.uniform(14,46),g.uniform(6,14),(.70,.52,.38,.6))
def kosan(p,t,x,y,sc,f='sik',**kw):
    """hero running with his knees together"""
    with at(p,x,y-abs(sin(t*16))*22,sc,.10):
        s=SK[0]
        for q,ph in((-1,0),(1,pi)): a=sin(t*16+ph); limb(p,[(q*26,300),(q*20+40*a,390),(q*24+88*a-20,450-max(0,-a)*60)],s,32); shape(p,[(q*24+88*a-50,440-max(0,-a)*60),(q*24+88*a+30,440-max(0,-a)*60),(q*24+88*a+40,472-max(0,-a)*60),(q*24+88*a-50,472-max(0,-a)*60)],(.55,.35,.22),7)
        shape(p,[(-40,88),(-92,130),(-104,240),(-110,350),(0,366),(110,350),(104,240),(92,130),(40,88)],HERO['toga'],10,.3); shape(p,[(-94,132),(-60,100),(20,200),(104,262),(108,318),(40,290),(-50,210)],HERO['sash'],8,.25)
        for q in(-1,1): limb(p,[(q*84,146),(q*112,230),(q*20,296)],s,30); ell(p,q*20,296,24,23,s,8)
        bas(p,t,0,0,f=f,look=(1,0),wet=4)
def s1(p,t,s):
    z=lerp(1.0,1.16,ss(0,s.D,t)); B=w(s,'yaklaşık')
    H=w(s,'halk'); X=lerp(30,760,min(1,t/s.D*1.02))
    with (cam(p,540,1020,z) if t<H else cam(p,X+40,1270,lerp(1.75,1.95,(t-H)/(s.D-H)),0,4,t)): cephe(p,t); kosan(p,t,X,1190,.88)
    vig(p,.3)
    if t<H: yazi(p,"EFES",540,640,210,t/.22,(1,1,1)); yazi(p,"2.000 YIL ÖNCE",540,800,92,(t-B)/.2)
def kar(p,t,n=46):
    for i in range(n): g=random.Random(i); y=(g.random()*1500+t*g.uniform(260,520))%1500+450; x=g.uniform(0,1080)+40*sin(t*2+i); ell(p,x,y,*(g.uniform(5,13),)*2,(1,1,1,.92))
def s2(p,t,s):
    A=w(s,'Anlatılana'); B=w(s,'kölesini')
    if t<A:
        J=w(s,'buz'); up=95*abs(sin((t-J)*9))*(t>J)*max(0,1-(t-J)*.7)
        with cam(p,0,900,lerp(1.25,1.42,t/A),0,7 if t>J else 0,t):
            salon(p,t,cold=1); oturan(p,t,0,900,**HERO,dy=-up,f='bagir' if t>J else 'uz',look=(0,1),hands=((-150,80),(150,80)) if t>J else ((-70,330),(70,330)))
            for i in range(9): x=-330+i*83; shape(p,[(x,SEAT+20),(x+36,SEAT+20),(x+18,SEAT+72+(i%3)*28)],(.82,.94,1),6)
        kar(p,t); vig(p); yazi(p,"BRRR!",540,600,190,(t-J)/.18,(.72,.92,1),-.06)
    else:
        q=t-A; O=w(s,'önce'); hot=ss(B,B+.9,t)
        with (cam(p,lerp(120,150,q/2),915,lerp(1.02,1.16,q/(s.D-A))) if t<O else cam(p,60,960,lerp(1.75,1.9,(t-O)/(s.D-O)))):
            salon(p,t,cold=.8*(1-hot));
            for i in range(6):
                u=(t*.7+i/6)%1; p.line([((-190+i*30 if i<3 else 90+i*22)+14*sin(u*9),SEAT-50-u*200),((-175+i*30 if i<3 else 105+i*22)+14*sin(u*9+1),SEAT-100-u*200),((-192+i*30 if i<3 else 88+i*22)+14*sin(u*9+2),SEAT-150-u*200)],10,(1,.55,.30),1) if hot>.3 else 0
            oturan(p,t,0,900,kind=3,skin=2,toga=(.74,.66,.52),sash=(.60,.50,.38),hc=(.45,.28,.16),f='uz',look=(1,-.4),dy=3*sin(t*60)*(1-hot),hands=((-40,250),(40,250)))
            with at(p,330,770,1.08):           # the rich man, waiting
                for k in(-1,1): f=10*max(0,sin(t*14)) if k>0 else 0; limb(p,[(k*40,560),(k*42,650),(k*42,700)],SK[0],34); shape(p,[(k*42-34,696-f),(k*42+40,696-f*2),(k*42+48,730-f),(k*42-38,730)],(.60,.18,.26),7)
                shape(p,[(-46,96),(-120,140),(-140,330),(-128,600),(0,626),(128,600),(140,330),(120,140),(46,96)],(.60,.24,.50),10,.35); shape(p,[(-118,146),(-70,104),(30,240),(140,320),(144,400),(40,360),(-60,250)],(.98,.80,.36),8,.25)
                for k in(-1,1): limb(p,[(k*104,160),(k*150,270),(-k*36,290+k*14)],SK[0],30); ell(p,-k*36,290+k*14,24,23,SK[0],8)
                bas(p,t,1,0,f='ne',look=(-1,.5))
        kar(p,t,int(30*(1-hot))); vig(p); yazi(p,"HADİ, ISIT!",640,585,84,(q-.35)/.2 if t<O else 0,(1,1,1),.04)
def s3(p,t,s):
    A=w(s,'Onun'); B=w(s,'sünger')
    if t<A:
        with cam(p,0,960,lerp(1.5,1.9,ss(.3,A,t)),.04*sin(t*3)): salon(p,t); sira(p,t,skip=(0,)); oturan(p,t,0,900,**HERO,f='ne' if t<A*.6 else 'sok',look=(1 if sin(t*7)>0 else -1,.3),wet=2,hands=((-190-20*sin(t*20),230),(190+20*sin(t*20),230)))
        vig(p); [yazi(p,"?",x,y,190,(t-.25-k*.2)/.2,(1,1,1),r) for k,(x,y,r) in enumerate(((190,720,-.2),(890,650,.2)))]
    else:
        c=p.c; c.set_source_rgb(.55,.16,.20); c.paint(); q=t-A
        for i in range(14):
            a=i*2*pi/14+t*.35; c.move_to(540,1050); [c.line_to(540+1900*cos(v),1050+1900*sin(v)) for v in(a,a+pi/14)]; c.close_path(); c.set_source_rgb(.82,.32,.24); c.fill()
        rg(c,540,1010,620,(0,(1,.95,.60,.95)),(1,(1,.85,.40,0))); c.paint(); u=back((t-A)/.35); z=1.0+.75*back((t-B)/.25) if t>B else 1.0
        sunger(p,.18*sin(t*4),2.0*z*max(.01,u),0,t,540,1040-60*z); vig(p)
        for i in range(7): a=i*.9+t; k=.5+.5*sin(t*7+i*2); p.seg((540+430*cos(a)-24*k,1040+430*sin(a)),(540+430*cos(a)+24*k,1040+430*sin(a)),9,(1,1,.9)); p.seg((540+430*cos(a),1040+430*sin(a)-24*k),(540+430*cos(a),1040+430*sin(a)+24*k),9,(1,1,.9))
def s4(p,t,s):
    A=w(s,'herkes');
    if t<A+.62:
        u=t/(A+.62)*4.6; X=-900+300*u; k=int(u); fr=u-k; e=ss(.15,.85,fr); hx=-900+300*(k+e); hy=1090-150*sin(pi*e)
        with cam(p,hx+40,1010,lerp(.92,1.12,t/(A+.6)),.02*sin(t*4)):
            salon(p,t); ov={}
            for x,_ in ROW:
                d=x-hx; ov[x]=dict(f='smile' if abs(d)>200 else 'talk',look=(max(-1,min(1,-d/200)),.4))
                if abs(d)<190: ov[x]['hands']=((-60,300) if d<0 else (hx-x+4,hy-900+150),(60,300) if d>=0 else (hx-x+4,hy-900+150))
            ov[0]['f']='sok'; ov[0]['wet']=2; sira(p,t,ov); sunger(p,.25*sin(t*9),1.0,1,t,hx,hy-60)
        vig(p)
    else:
        q=t-A-.62
        with cam(p,30,865,lerp(1.8,2.1,ss(0,.8,q)),0,6,t): salon(p,t); sira(p,t,skip=(0,)); oturan(p,t,0,900,**HERO,f='bagir',look=(.9,.4),wet=4,hands=((-120,150),(-60,170)))
        sunger(p,-.75+.08*sin(t*12),1.9,1,t,lerp(1200,850,back(q/.25)),1130); vig(p); yazi(p,"ORTAK!",540,620,190,(q-.05)/.18,(1,.45,.35),-.05)
def s5(p,t,s):
    A=w(s,'fareler')
    if t<A:
        with cam(p,0,SEAT+110,lerp(1.5,3.6,ss(0,A,t)**1.4),0,2,t):
            salon(p,t); sira(p,t,skip=(0,)); oturan(p,t,0,900,**HERO,f='uz',hands=((-70,330),(70,330)))
            # the opening under the seat, in front of the hem
            c=p.c; c.new_path(); c.arc(0,SEAT+130,70,pi,0); c.line_to(56,SEAT+235); c.line_to(-56,SEAT+235); c.close_path(); c.set_source_rgb(.05,.03,.05); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
            if t>.45 and not .95<t<1.03:
                for r,(x,y) in enumerate(((-26,SEAT+128),(26,SEAT+128),(-34,SEAT+186),(-6,SEAT+186),(22,SEAT+200),(44,SEAT+200))):
                    if t>.45+.22*(r//2): ell(p,x,y,(9,6,5)[r//2],(11,7,6)[r//2],(1,.86,.25))
        vig(p,.6)
    else:
        q=t-A; up=260*back(q/.3)
        with cam(p,130,930,lerp(1.5,1.18,ss(0,.25,q)),.03*sin(q*30)*max(0,1-q*1.6),10*max(0,1-q),t):
            salon(p,t); sira(p,t,{300:dict(f='bagir',look=(-1,0),hands=((-150,60),(150,60)),dy=-60*abs(sin(q*12)))},skip=(0,));
            oturan(p,t,-50,900,**HERO,f='bagir',look=(1,0),dy=-290*back(q/.25)+30*sin(t*30),wet=4,hands=((-160,40),(170,40)),tilt=-.15); c=p.c; c.save(); c.rectangle(-900,-2000,1800,2000+SEAT-2); c.clip(); fare(p,t,1.05,20,SEAT+60-up,1); c.restore()
        vig(p); yazi(p,"CİYK!",800,640,140,(q-.1)/.15,(1,1,1),.1)
def s6(p,t,s):
    A=w(s,'Sohbet'); B=w(s,'Meğerse'); C=w(s,'yeriymiş')
    if t<A:
        N=w(s,'Hayır')
        with cam(p,0,900,lerp(1.9,2.2,t/N) if t<N else lerp(2.2,1.25,ss(N,N+.22,t))): salon(p,t); sira(p,t,skip=(0,)); oturan(p,t,0,900,**HERO,f='ne' if t<N else 'sok',look=(1 if t%1.1<.55 else -1,0),hands=((-70,330),(70,330)),wet=2)
        vig(p)
    else:
        z=lerp(.98,.84,ss(A,C,t));
        with cam(p,lerp(0,150,ss(A,C,t)),850,z):
            salon(p,t); g=ss(B,B+.3,t); sira(p,t,{0:dict(f='smile' if t<B else 'talk',look=(1,0)),300:dict(look=(-1,0),f='talk')},skip=(600,));
            fare(p,t,1.25,600,SEAT-290,1)
        vig(p,.3)
        if t<B: balon(p,330,690,["Akşama yemek","var mı?"],(t-A-.05)/.2,60)
        else: balon(p,350,730,["Bize gel!"],(t-B-.1)/.2 if t<C else 0,130); balon(p,800,790,["Ben de","gelirim!"],(t-B-.7)/.2 if t<C else 0,90,50)
        yazi(p,"MEĞERSE!",540,650,185,(t-C)/.2,(1,.86,.25),-.05)
X=lambda *a:[('N',q,q) for q in a]
S=[Scene(X("Burası bir tuvalet. Kapı yok, duvar yok, herkes yan yana!"),s0,gap=.25,music='bounce'),
 Scene(X("Efes'te, yaklaşık iki bin yıl önce, halk tuvaleti böyleydi."),s1,gap=.1,music='chase'),
 Scene(X("Kışın taş, buz gibi. Anlatılana göre zenginler, önce kölesini oturtup taşı ısıtıyordu."),s2,gap=.15,music='bounce'),
 Scene(X("Tuvalet kâğıdı da yok. Onun yerine, çubuğa takılı bir sünger var."),s3,gap=.3,music='bounce'),
 Scene(X("Ve o süngeri, büyük ihtimalle herkes ortak kullanıyordu!"),s4,gap=.35,music='chase'),
 Scene(X("Aşağıdaki kanalda ise, fareler geziyordu."),s5,gap=.45,music='chase'),
 Scene(X("Peki kimse utanmıyor muydu? Hayır. Sohbet ediyorlardı! Meğerse tuvalet, buluşma yeriymiş."),s6,gap=.7,music='bounce')]
L=lambda word,d=0:(lambda s:w(s,word)+d)
_sp=davekit.speak; davekit.speak=lambda a,b,l,speed=1.12:_sp(a,b,l,speed)
class Ep(Episode):
    """captions of the new style: two or three big white words with a dark outline, the spoken one yellow, a small pop"""
    def time(s,l):
        super().time(l)
        for c in s.sc:
            o=[]
            for g in c.words:
                cur=[]
                for q in g:
                    if cur and sum(len(z[0])+1 for z in cur)+len(q[0])>15: o.append(cur); cur=[]
                    cur.append(q)
                o.append(cur)
            c.words=o
    def frame(s,i,f):
        c0=s.sc[i]; k=c0.cap; c0.cap=False; im=super().frame(i,f); c0.cap=k; t=f/FPS; ch=[x for x in c0.words if x[0][1]<=t+.06]
        if ch:
            c=cairo.Context(im); cur=ch[-1]; font(c,112); T=[a for a,_ in cur]; sp=34; ws=[c.text_extents(a)[4] for a in T]; tot=sum(ws)+sp*(len(ws)-1); z=min(1,930/tot)*(.86+.14*back((t-cur[0][1]+.06)/.14))
            c.translate(540,430); c.scale(z,z); x=-tot/2; on=max([n for n,(a,q) in enumerate(cur) if q<=t+.03] or [0]); c.set_line_join(cairo.LINE_JOIN_ROUND)
            for n,a in enumerate(T):
                c.move_to(x,0); c.text_path(a); c.set_source_rgb(*INK); c.set_line_width(34); c.stroke(); c.move_to(x,0); c.text_path(a); c.set_source_rgb(*((1,.86,.25) if n==on else (1,1,1))); c.fill(); x+=ws[n]+sp
        return im
if __name__=='__main__':
    Ep(103,S,[(0,L('Kapı'),'whoosh'),(0,L('Kapı',.1),'pop'),(0,L('duvar'),'pop'),(0,L('herkes'),'whoosh'),(1,0,'thud'),(1,L('yaklaşık'),'pop'),(2,0,'wind'),(2,L('buz'),'ding'),(2,L('Anlatılana',.35),'pop'),(3,.25,'pop'),(3,.45,'pop'),(3,L('Onun'),'whoosh'),(3,L('sünger'),'ding'),
     (4,.1,'whoosh'),(4,L('herkes',.62),'splash'),(4,L('herkes',.67),'thud'),(5,L('fareler'),'crash'),(5,L('fareler'),'screech'),(6,L('Sohbet'),'pop'),(6,L('Meğerse',.1),'pop'),(6,L('Meğerse',.7),'pop'),(6,L('yeriymiş'),'ding'),(6,L('yeriymiş'),'thud')],work='/tmp/megerse').main()
