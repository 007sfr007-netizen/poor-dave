"""New style kit for both channels (stil2): shaded shapes, camera, big captions, heads, Dave, cat, neighbor, Earth.
See GUIDE.md and megerse/GUIDE.md. Models: megerse/m003.py (own characters), episodes/ep004.py (Dave)."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import json,os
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
def vig(p,a=.42):
    c=p.c; rg(c,540,960,1250,(.45,(.1,.03,.08,0)),(1,(.1,.03,.08,a))); c.paint()
def fare(p,t,sc=1,x=0,y=0,talk=0):
    G=(.56,.52,.56)
    with at(p,x,y,sc,.05*sin(t*9)):
        for s in(-1,1): ell(p,s*54,-66,36,36,G,8); ell(p,s*54,-64,20,20,(.95,.66,.66))
        shape(p,[(-46,40),(-70,130),(-56,210),(56,210),(70,130),(46,40)],G,9,.3); ell(p,0,150,34,46,(.80,.76,.78))
        shape(p,[(0,-66),(56,-42),(66,10),(30,50),(0,60),(-30,50),(-66,10),(-56,-42)],G,9,.25)
        for s in(-1,1): ell(p,s*24,-16,14,17,(1,1,1),5); ell(p,s*24,-13,7,8,INK); p.line([(s*20,30),(s*62,22),(s*96,30)],4,j=1); limb(p,[(s*48,96),(s*66,120),(s*(38),142)],G,14)
        ell(p,0,22,12,9,(.92,.48,.50),5); shape(p,[(-12,38),(12,38),(9,50+12*talk*abs(sin(t*14))),(-9,50+12*talk*abs(sin(t*14)))],(.45,.10,.13),5); rect(p,(1,1,1),-7,38,14,11)
def kar(p,t,n=46):
    for i in range(n): g=random.Random(i); y=(g.random()*1500+t*g.uniform(260,520))%1500+450; x=g.uniform(0,1080)+40*sin(t*2+i); ell(p,x,y,*(g.uniform(5,13),)*2,(1,1,1,.92))

# ---------- Poor Dave, new look ----------
DSK=(.99,.84,.36); FUR=(.56,.57,.64)
def ayak(p,x,y,col,q=1): shape(p,[(x-26*q,y-18),(x+34*q,y-18),(x+44*q,y+16),(x-28*q,y+16)],col,8,.25)
def dave(p,t,x=0,y=0,sc=1,f='smile',look=(0,0),hands=((-120,300),(120,300)),feet=((-48,520),(48,520)),wear='pajama',wet=0,rot=0,tint=None,shades=False,shoes=(.99,.84,.36),k=0):
    """Dave standing. Head centre 0,0 (radius 95), hips 340, soles 535. wear: pajama | shorts | coat | tee"""
    s=DSK if tint is None else tuple(lerp(a,b,tint[3]) for a,b in zip(DSK,tint)); BL=(.42,.62,.90); b=4*sin(t*3+k)
    with at(p,x,y,sc,rot):
        for q,g in zip((-1,1),feet):
            m=((q*40+g[0])/2+q*10,(330+g[1])/2); limb(p,[(q*40,320),m,g],s if wear=='shorts' else BL if wear=='pajama' else (.30,.40,.62) if wear=='tee' else (.35,.33,.42),34); ayak(p,g[0],g[1]+4,shoes)
        T=[(-40,86+b),(-88,124+b),(-96,240),(-92,352),(0,364),(92,352),(96,240),(88,124+b),(40,86+b)]
        shape(p,T,{'pajama':BL,'shorts':s,'coat':(.86,.32,.26),'tee':(.24,.66,.60)}[wear],10,.30)
        c=p.c; c.save(); path(c,T); c.clip()
        if wear=='pajama': [p.line([(-110,yy),(0,yy+14),(110,yy)],13,(.80,.89,.99),0) for yy in(150,205,260,315)]
        elif wear=='shorts':
            c.rectangle(-120,268,240,120); lg(c,-100,0,100,0,(0,(.95,.42,.34)),(1,(.70,.20,.24))); c.fill(); p.seg((-110,268),(110,268),9); [ell(p,xx,yy,13,13,(1,.9,.5)) for xx,yy in((-60,302),(-6,328),(48,300),(80,336),(-86,340))]; ell(p,4,238,6,7,INK)
        elif wear=='tee': rect(p,(.30,.40,.62),-120,300,240,90); p.seg((-110,300),(110,300),9); ell(p,0,205,46,46,(1,.86,.30),7); big(c,'D',228,66,INK,x=0,out=False)
        c.restore(); path(c,T); c.set_source_rgb(*INK); c.set_line_width(10); c.stroke()
        for q,h in zip((-1,1),hands): limb(p,[(q*78,138+b),((q*84+h[0])/2+q*24,(140+h[1])/2+22),h],BL if wear=='pajama' else (.86,.32,.26) if wear=='coat' else s,30); ell(p,h[0],h[1],25,24,s,8)
        with at(p,0,b,1,.03*sin(t*2.1+k)): davebas(p,t,s,f,look,wet,shades,k,INK if tint is None else (.90,.97,1))
def davebas(p,t,s=DSK,f='smile',look=(0,0),wet=0,shades=False,k=0,hc=INK):
    for q in(-1,1): ell(p,q*95,4,17,22,s,8)
    for a,h,l in((-34,-150,-1),(0,-168,0),(34,-150,1)): w_=6*sin(t*5+a); H_=[(a*.6,-78),(a*.9,-118),(a+l*10+w_,h)]; p.line(H_,13 if hc==INK else 24,j=1.2); hc==INK or p.line(H_,11,hc,0)
    shape(p,[(0,-98),(62,-80),(96,-14),(82,54),(42,90),(0,97),(-42,90),(-82,54),(-96,-14),(-62,-80)],s,10,.24)
    yuz(p,t,s,f,look,k,wet)
    if shades: gozluk(p)
def gozluk(p,y=-12,s=1):
    for q in(-1,1): shape(p,[(q*40-36*s,y-22*s),(q*40+36*s,y-22*s),(q*40+28*s,y+24*s),(q*40-28*s,y+24*s)],(.12,.12,.18),7); p.seg((q*40-18*s,y-10*s),(q*40+4*s,y-12*s),7,(.75,.85,.95),0)
    p.seg((-10,y-10),(10,y-10),9)
def kedi(p,t,x=0,y=0,sc=1,f='cool',look=(0,0),arms=((-70,170),(70,170)),flip=1,legs=True,hat=False):
    """the cat, upright and always fine. Head centre 0,0, soles 330"""
    with at(p,x,y,sc):
        p.c.scale(flip,1); G=FUR
        limb(p,[(60,240),(130,250),(158,190+16*sin(t*2)),(140,130+22*sin(t*2))],G,22)
        if legs: [limb(p,[(q*34,240),(q*36,310)],G,30) or ell(p,q*40,318,32,17,G,8) for q in(-1,1)]
        shape(p,[(-40,70),(-70,150),(-72,240),(0,282),(72,240),(70,150),(40,70)],G,10,.30); ell(p,0,190,40,58,(.86,.86,.90))
        for q,h in zip((-1,1),arms): limb(p,[(q*56,120),((q*60+h[0])/2+q*20,(130+h[1])/2+10),h],G,24); ell(p,h[0],h[1],20,18,(.90,.90,.94),7)
        for q in(-1,1): shape(p,[(q*84,-30),(q*86,-118),(q*28,-74)],G,9,.2); shape(p,[(q*72,-50),(q*76,-92),(q*46,-70)],(.95,.66,.68),0.1)
        shape(p,[(0,-78),(62,-66),(96,-8),(80,48),(38,74),(0,78),(-38,74),(-80,48),(-96,-8),(-62,-66)],G,10,.25)
        for q in(-1,0,1): p.seg((q*20,-72),(q*16,-48),8,(.36,.37,.44),.5)
        if f=='cool': gozluk(p,-6)
        else: [ell(p,q*36,-6,20,23,(.98,.90,.45),6) or ell(p,q*36+look[0]*8,-6+look[1]*8,7,16,INK) for q in(-1,1)]
        shape(p,[(-11,26),(11,26),(0,38)],(.95,.55,.58),5); p.line([(-24,46),(-12,54),(0,42),(12,54),(24,46)],7,j=.5)
        for q in(-1,1): [p.seg((q*50,34+e*8),(q*108,26+e*16),4,j=.8) for e in(0,1)]
        if hat: shape(p,[(-86,-40),(-70,-108),(0,-134),(70,-108),(86,-40),(0,-58)],(.80,.28,.30),9,.25); shape(p,[(-94,-34),(0,-54),(94,-34),(90,-6),(0,-26),(-90,-6)],(1,1,1),8); ell(p,0,-142,26,26,(1,1,1),8)
def komsu(p,t,x=0,y=0,sc=1,f='talk',look=(0,0),point=1,tint=None):
    """the angry neighbor in his armchair. Head centre 0,0; chair floor 440"""
    G=(.46,.62,.42); s=(.96,.68,.58) if tint is None else tuple(lerp(a,b,tint[3]) for a,b in zip((.96,.68,.58),tint))
    with at(p,x,y,sc,.03*sin(t*5)):
        shape(p,[(-150,380),(-164,40),(-120,-70),(0,-104),(120,-70),(164,40),(150,380)],G,11,.3); [ell(p,xx,yy,9,9,(.30,.44,.28)) for xx,yy in((-70,10),(0,-40),(70,10))]
        shape(p,[(-60,86),(-100,140),(-108,300),(108,300),(100,140),(60,86)],(.95,.92,.84),10,.28); [p.line([(q*46,92),(q*50,200)],14,(.62,.30,.24),0) for q in(-1,1)]
        shape(p,[(-140,290),(140,290),(148,372),(-148,372)],G,10,.25)
        for q in(-1,1): limb(p,[(q*56,330),(q*60,430)],(.42,.40,.52),42); ayak(p,q*60,440,(.50,.30,.22)); shape(p,[(q*122,220),(q*196,214),(q*200,400),(q*126,404)],(.38,.53,.35),10,.25)
        limb(p,[(-90,150),(-150,210),(-160,250)],s,30); limb(p,[(90,150),(150*point,170),(230*point,100+22*sin(t*15))],s,30); ell(p,230*point,100+22*sin(t*15),25,24,s,8)
        for q in(-1,1): ell(p,q*92,4,17,22,s,8); shape(p,[(q*70,-60),(q*104,-20),(q*96,24),(q*78,-6)],(.62,.62,.66),7)
        shape(p,[(0,-94),(62,-78),(94,-14),(82,60),(44,96),(0,104),(-44,96),(-82,60),(-94,-14),(-62,-78)],s,10,.24); yuz(p,t,s,f,look,3)
        for q in(-1,1): p.line([(q*14,-34),(q*58,-58)],17,(.45,.30,.24),.5)
        shape(p,[(-52,44),(-22,20),(0,30),(22,20),(52,44),(24,46),(0,38),(-24,46)],(.42,.28,.22),7)
def gezegen(p,t,x,y,r,rot,f='smile',look=(0,0)):
    """Earth with a face"""
    c=p.c; ell(p,x,y,r,r,(.30,.62,.86)); c.save(); c.arc(x,y,r,0,7); c.clip()
    for i,(lo,la,s) in enumerate(BL):
        l=(lo-rot+pi)%(2*pi)-pi
        if abs(l)<1.75:
            k=max(.12,cos(l*.88)); g=random.Random(i); xx=x+r*sin(max(-1.57,min(1.57,l)))*1.02*cos(la)*(1+max(0,abs(l)-1.4))
            shape(p,[(xx+r*s*k*g.uniform(.75,1.15)*cos(q*pi/5),y-r*la*1.25+r*s*.8*g.uniform(.7,1.15)*sin(q*pi/5)) for q in range(10)],(.45,.74,.38),r*.03)
    rg(c,x-r*.35,y-r*.4,r*1.75,(0,(1,1,1,.25)),(.45,(1,1,1,0)),(1,(.02,.03,.20,.75))); c.arc(x,y,r,0,7); c.fill(); c.restore()
    c.new_path(); c.arc(x,y,r,0,7); c.set_source_rgb(*INK); c.set_line_width(max(6,r*.05)); c.stroke()
    with at(p,x,y,r/130): yuz(p,t,None,f,look,1)
def uzay(p,t,n=120):
    c=p.c; c.rectangle(0,0,W,H); lg(c,0,0,W,H,(0,(.05,.05,.16)),(.5,(.13,.08,.28)),(1,(.04,.05,.14))); c.fill()
    for i in range(n): g=random.Random(i); r=g.uniform(2,6)*(.7+.3*sin(t*3+i)); ell(p,g.uniform(0,W),g.uniform(0,H),r,r,(1,1,.9,g.uniform(.4,1)))
def w(s,word,k=0):
    """start time of the k-th spoken word that begins with `word`"""
    o=[q for g in s.words for a,q in g if a.lower().startswith(word.lower())]; return o[k]
L=lambda word,d=0:(lambda s:w(s,word)+d)     # cue time: when a word is spoken
def LL(en,tr,d=0): return lambda s:w(s,en if s.lang=='en' else tr)+d
# slightly faster voice
_sp=davekit.speak; davekit.speak=lambda a,b,l,speed=1.12:_sp(a,b,l,speed)
class Ep(Episode):
    """captions of the new style: two or three big white words with a dark outline, the spoken one yellow, a small pop"""
    def time(s,l):
        super().time(l)
        for i,c in enumerate(s.sc):
            z=[]  # real word times next to the wav (kit/ses_al.py), if there are any
            for k,ln in enumerate(c.lines):
                j=s.wav(l,i,k)+'.json'; z+=[c.at[k]+q for q in json.load(open(j))] if os.path.exists(j) else [None]*len(ln[1 if l=='en' else 2].split())
            z=iter(z); c.words=[[(a,(lambda r: b if r is None else r)(next(z))) for a,b in g] for g in c.words]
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
