"""Episode 7: Dave falls into a black hole.
Sources: NASA "What happens when something gets too close to a black hole" and Astronomy.com (feet pulled harder than the head, spaghettification, worse at small black holes);
PBS NOVA and Physics FAQ / Baez (at a supermassive one you cross the edge without any special feeling); NASA and PBS NOVA (nothing gets out, not even light);
NASA visualization and Astronomy.com (from outside he seems to slow down, redden and freeze just before the edge)."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','kit'))
from stil2 import *
T_=lambda s,e,t:e if s.lang=='en' else t
R=random.Random; SU=(1,.94,.76); OR=(.96,.46,.20); RO=(.50,.40,.48)
def poly(p,P,col,lw=9):
    c=p.c; c.new_path(); [c.line_to(*q) for q in P]; c.close_path(); c.set_source_rgba(*(col if len(col)==4 else (*col,1))); c.fill_preserve()
    if lw: c.set_source_rgb(*INK); c.set_line_width(lw); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    c.new_path()
# ---------- space ----------
def kozmos(p,t,a=(.05,.04,.16),b=(.26,.10,.42),n1=(.90,.30,.62),n2=(.20,.62,.86),v=0):
    c=p.c; c.rectangle(-1400,-1400,4000,5000); lg(c,0,-200,0,2200,(0,a),(.55,b),(1,a)); c.fill()
    for i in range(9):
        g=R(i+11); x,y,r=g.uniform(-400,1500),g.uniform(-100,2100),g.uniform(260,560); cl=n1 if i%2 else n2; rg(c,x,y,r,(0,(*cl,.26)),(1,(*cl,0))); c.arc(x,y,r,0,7); c.fill()
    for i in range(190):
        g=R(i+70); r=g.uniform(2,7)*(.65+.35*sin(t*4+i)); x=g.uniform(-500,1580); y=(g.uniform(-300,2300)-t*v*g.uniform(.4,1))%2600-300
        if v>500: p.c.set_source_rgba(1,1,.9,.7); p.c.set_line_width(r); p.c.move_to(x,y); p.c.line_to(x,y+v*.07); p.c.stroke()
        else: ell(p,x,y,r,r,(1,1,.9,g.uniform(.45,1)))
def halka(p,x,y,r,t,low,cols):
    """one half of the glowing disc"""
    c=p.c; c.save(); c.rectangle(x-r*4,y if low else y-r*3,r*8,r*3); c.clip()
    if low:
        c.new_path(); c.rectangle(x-r*4,y-r,r*8,r*4); c.save(); c.translate(x,y); c.scale(1,.24); c.new_sub_path(); c.arc(0,0,r*1.10,0,2*pi); c.restore(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.clip(); c.set_fill_rule(cairo.FILL_RULE_WINDING)
    for i in range(10):
        q=1-i/10; rx=r*(1.15+1.55*q); cl=[lerp(u,v,1-q) for u,v in zip(*cols)]; ell(p,x,y,rx,rx*.24,(*cl,.95 if i else .6))
    for i in range(26):
        g=R(i); rx=r*g.uniform(1.2,2.6); a=g.uniform(0,7)+t*(3.6-rx/r); c.save(); c.translate(x,y); c.scale(1,.24); c.new_path(); c.arc(0,0,rx,a,a+g.uniform(.25,.7)); c.restore(); c.set_source_rgba(1,1,.86,.75); c.set_line_width(r*.022); c.stroke()
    c.restore()
WA=((.86,.20,.16),(1,.90,.42)); CO=((.30,.34,.90),(.72,.95,1))
def delik(p,t,x,y,r,f='ac',look=(0,0),o=.6,cols=WA,front=True,back_=True):
    """black hole with a face. f: ac (hungry) | nazik (gentle); o: mouth open"""
    c=p.c; A,B=cols; dy=.52*r
    if back_:
        rg(c,x,y,r*3.1,(.2,(*B,.75)),(.5,(*A,.34)),(1,(*A,0))); c.arc(x,y,r*3.1,0,7); c.fill()
        halka(p,x,y+dy,r,t,False,cols)
        for k,(z,al) in enumerate(((1.20,.35),(1.13,.7),(1.07,1))): ell(p,x,y,r*z,r*z,(*[lerp(u,v,k/2) for u,v in zip(A,(1,.97,.80) if cols is WA else (.92,1,1))],al))
        ell(p,x,y,r,r,(.035,.02,.07)); rg(c,x,y,r,(.72,(0,0,0,0)),(1,(*A,.45))); c.arc(x,y,r,0,7); c.fill()
        with at(p,x,y-.12*r,r/200):
            for s in(-1,1):
                X=s*70
                if f=='nazik': p.line([(X-34,-34),(X,-14),(X+34,-34)],13,(.92,1,1),.5); ell(p,s*112,18,24,14,(1,.55,.75,.6))
                else:
                    ell(p,X,-50,38,42,(1,1,.95)); ell(p,X+look[0]*15,-50+look[1]*17,17,19,(.10,.02,.10)); ell(p,X+look[0]*15+6,-58+look[1]*17,5,5,(1,1,1)); p.line([(X-s*42,-88),(X,-98),(X+s*42,-122)],16,B,.8)
            if f=='nazik': p.line([(-34,30),(0,50),(34,30)],12,(.92,1,1),.5)
            else:
                h=16+96*o; M=[(-92,16),(0,4),(92,16),(78,16+h*.7),(0,16+h),(-78,16+h*.7)]; c.save(); path(c,M); c.set_source_rgb(.66,.10,.22); c.fill_preserve(); c.clip(); ell(p,0,16+h,56,h*.38,(1,.50,.56))
                for i in range(-4,5): poly(p,[(i*22-11,0),(i*22+11,0),(i*22,34)],(1,1,.94),0)
                c.restore(); path(c,M); c.set_source_rgb(*B); c.set_line_width(8); c.stroke()
    if front: halka(p,x,y+dy,r,t,True,cols)
def kaya(p,x,y,s=1,sd=0,rot=0):
    g=R(sd); P=[(120*cos(i*pi/5)*g.uniform(.82,1.15),84*sin(i*pi/5)*g.uniform(.82,1.15)) for i in range(10)]
    with at(p,x,y,s,rot): shape(p,P,RO,10,.34); [ell(p,a,b,r_,r_*.66,(.36,.28,.36)) for a,b,r_ in((-44,-16,22),(30,22,28),(40,-34,13))]
# ---------- Dave in a space suit: a body along a curve, so that he can become a noodle ----------
def uz_(P,n=40):
    L=[0]; [L.append(L[-1]+math.hypot(b[0]-a[0],b[1]-a[1])) for a,b in zip(P,P[1:])]; o=[]; j=0
    for i in range(n+1):
        d=L[-1]*i/n
        while j<len(P)-2 and L[j+1]<d: j+=1
        q=(d-L[j])/max(1e-6,L[j+1]-L[j]); o.append((lerp(P[j][0],P[j+1][0],q),lerp(P[j][1],P[j+1][1],q)))
    return o
def nor(P,i):
    a,b=P[max(0,i-1)],P[min(len(P)-1,i+1)]; d=math.hypot(b[0]-a[0],b[1]-a[1]) or 1; return (-(b[1]-a[1])/d,(b[0]-a[0])/d)
def boru(p,P,wf,col,lw=9,st=None,sh=.22):
    n=len(P)-1; A,B=[],[]
    for i,(x,y) in enumerate(P): nx,ny=nor(P,i); k=wf(i/n); A.append((x+nx*k,y+ny*k)); B.append((x-nx*k,y-ny*k))
    c=p.c; path(c,A+B[::-1]); c.set_source_rgb(*INK); c.set_line_width(lw*2); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve(); c.set_source_rgb(*col); c.fill()
    for i in st or (): i=min(n-1,max(1,int(i))); c.move_to(*A[i]); c.line_to(*B[i]); c.set_source_rgb(*OR); c.set_line_width(13); c.set_line_cap(cairo.LINE_CAP_BUTT); c.stroke()
    c.move_to(*[lerp(a,b,.80) for a,b in zip(A[1],B[1])]); [c.line_to(*[lerp(a,b,.80) for a,b in zip(u,v)]) for u,v in zip(A[1:-1],B[1:-1])]; c.set_source_rgba(.45,.18,.10,sh); c.set_line_width(wf(.5)*.34); c.stroke()
def bot(p,x,y,a,s=1):
    with at(p,x,y,s,a): shape(p,[(-26,-30),(26,-30),(32,8),(56,16),(58,40),(-28,40)],OR,9,.25); p.seg((-26,-20),(26,-20),8,(1,.9,.7),0)
def astro(p,t,P,W_=84,hs=1,f='bagir',look=(0,0),hands=((-210,60),(210,60)),wet=0,hr=0,spread=46,k=2,boots=True,legs=.52,helmet=True):
    """P: curve neck -> ankles; W_ half width of the body; hs head scale; hands relative to the head centre"""
    Q=uz_(P); n=len(Q)-1; m=int(n*legs); hx,hy=Q[0]; d=(Q[2][0]-Q[0][0],Q[2][1]-Q[0][1]); z=math.hypot(*d) or 1; d=(d[0]/z,d[1]/z); H_=(hx-d[0]*112*hs,hy-d[1]*112*hs)
    for s in(-1,1):
        G=[]
        for i in range(m-2,n+1): nx,ny=nor(Q,i); q=W_*.46+(spread-W_*.46)*((i-m+2)/(n-m+2)); G.append((Q[i][0]-s*nx*q,Q[i][1]-s*ny*q))
        boru(p,G,lambda u:W_*.36,SU,8,(len(G)*.5,))
        if boots: e,g=G[-1],G[-4]; bot(p,e[0],e[1],math.atan2(e[1]-g[1],e[0]-g[0])-pi/2,max(.55,min(1,W_/70)))
    boru(p,Q[:m+1],lambda u:W_*(.72+.28*min(1,u*5)),SU,9,(m*.60,m*.72))
    i=max(1,int(m*.30)); b=max(.42,W_/84)
    with at(p,*Q[i],b,hr): ell(p,0,0,36,36,OR,7); big(p.c,'D',18,50,(1,1,1),x=0,out=False)
    sx,sy=Q[1]; nx,ny=nor(Q,1)
    for s,h in zip((-1,1),hands): a=(sx-s*nx*W_*.72,sy-s*ny*W_*.72+12*hs); e=(H_[0]+h[0]*hs,H_[1]+h[1]*hs); limb(p,[a,((a[0]+e[0])/2+s*14*hs,(a[1]+e[1])/2+24*hs),e],SU,34*hs); ell(p,*e,27*hs,26*hs,OR,8)
    with at(p,*H_,hs,hr):
        if helmet: ell(p,0,0,142,140,(.70,.90,1,.30),0)
        shape(p,[(-74,104),(74,104),(84,134),(-84,134)],OR,9,.25) if helmet else None
        davebas(p,t,DSK,f,look,wet,False,k)
        if helmet:
            c=p.c; rg(c,-50,-60,190,(0,(1,1,1,.22)),(.6,(1,1,1,.02)),(1,(.5,.8,1,.25))); c.arc(0,0,140,0,7); c.fill(); c.new_path(); c.arc(0,0,141,0,7); c.set_source_rgb(*INK); c.set_line_width(10); c.stroke(); c.arc(0,0,134,0,7); c.set_source_rgba(1,1,1,.55); c.set_line_width(6); c.stroke()
            p.line([(-112,-34),(-98,-72),(-66,-102)],14,(1,1,1),0); ell(p,-116,0,7,8,(1,1,1))
    return H_
def duz(x,y,h=390,l=0): return [(x+l*(i/6)**2,y+112+h*i/6) for i in range(7)]
def dav(p,t,x,y,sc=1,rot=0,f='smile',**k):
    with at(p,x,y,sc,rot): astro(p,t,duz(0,0),f=f,**k)
# ---------- the cat cooks ----------
def asci(p,x,y,s=1,r=0):
    with at(p,x,y,s,r): shape(p,[(-62,0),(-96,-44),(-72,-98),(-26,-96),(0,-122),(30,-96),(76,-98),(96,-42),(62,0)],(1,1,1),9,.18); shape(p,[(-64,-10),(64,-10),(66,32),(-66,32)],(.94,.94,.98),9,.15)
def catal(p,x,y,s=1,r=0):
    """fork, tips up, tips at y-190"""
    S_=(.84,.88,.94)
    with at(p,x,y,s,r):
        p.seg((0,-40),(0,230),30,INK,0); p.seg((0,-40),(0,230),14,S_,0)
        for q in(-1,0,1): p.seg((q*34,-80),(q*34,-190),26,INK,0)
        p.line([(-34,-90),(-26,-52),(0,-40),(26,-52),(34,-90)],30,INK,0); p.line([(-34,-90),(-26,-52),(0,-40),(26,-52),(34,-90)],14,S_,0)
        for q in(-1,0,1): p.seg((q*34,-74),(q*34,-188),11,S_,0)
def tencere(p,t,x,y,sc=1,flip=1,fork=True,look=(0,0),steam=True,fr=.35):
    """the cat travels in a cooking pot"""
    with at(p,x,y+9*sin(t*2.6),sc,.04*sin(t*2)):
        p.c.scale(flip,1)
        if steam:
            for i in range(7): u=(t*.9+i/7)%1; ell(p,-150-130*u+14*sin(i*3+t*3),100+90*u,16+26*u,16+26*u,(1,1,1,.75*(1-u)))
        if fork: catal(p,120,-150,.95,fr)
        kedi(p,t,0,-190,.95,arms=((-96,186),(104,150)),legs=False,look=look); asci(p,0,-262,.95,-.06)
        shape(p,[(-170,-30),(170,-30),(156,150),(110,180),(-110,180),(-156,150)],(.88,.24,.24),11,.34); poly(p,[(-186,-52),(186,-52),(186,-16),(-186,-16)],(.98,.42,.38),10)
        for s in(-1,1): p.line([(s*168,20),(s*214,24),(s*214,64),(s*164,68)],18); 
        for a,b in((-80,60),(0,86),(80,60)): ell(p,a,b,19,19,(1,.86,.55))
        p.seg((-132,20),(-124,96),12,(1,.70,.66),0)
def dalga_(a,b,n,amp,fq,t,ph=0):
    """wavy line from a to b"""
    dx,dy=b[0]-a[0],b[1]-a[1]; L_=math.hypot(dx,dy); o=[]
    for i in range(n+1): q=i/n; k=amp*sin(q*fq+t+ph)*min(1,q*4); o.append((a[0]+dx*q-dy/L_*k,a[1]+dy*q+dx/L_*k))
    return o
def ok_(p,x,y,h,w_,col,a=1):
    if a>0:
        with at(p,x,y,back(a)): poly(p,[(-w_*.42,-h),(w_*.42,-h),(w_*.42,-w_*.9),(w_,-w_*.9),(0,0),(-w_,-w_*.9),(-w_*.42,-w_*.9)],col,11)
# ---------- scenes ----------
def s0(p,t,s):
    A=w(s,T_(s,'Feet','Hem'))-.06
    if t<A:
        q=t/A
        with cam(p,540,1040,lerp(1.0,1.13,q),.03*sin(t*3),7,t):
            kozmos(p,t,v=900); delik(p,t,540,1500,265,o=.55+.35*abs(sin(t*7)),look=(0,-1),front=False)
            a=.12*sin(t*5); P=[(540+70*sin(q_*2.4+t*6)*q_,930+640*q_) for q_ in [i/12 for i in range(13)]]
            with at(p,0,0): astro(p,t,P,W_=118,hs=1.50,f='bagir',look=(.1,.8),hands=((-236,30+40*sin(t*25)),(236,30-40*sin(t*25))),wet=3,hr=a,spread=40,legs=.45)
            delik(p,t,540,1500,265,front=True,back_=False)
            tencere(p,t,lerp(980,890,q),lerp(1290,1240,q),.44,-1)
    else:
        q=(t-A)/(s.D-A)
        with cam(p,540,1100,lerp(1.0,1.16,q),0,6,t):
            kozmos(p,t,v=900); delik(p,t,540,1210,400,o=1,look=(0,-.9) if t<A+.5 else (.9*sin(t*9),-.6),front=False)
            y=lerp(860,1130,ss(0,.8,q)); P=[(540,-260+(y+260)*i/10) for i in range(11)]; c=p.c
            astro(p,t,[(x+14*sin(t*22+i),yy) for i,(x,yy) in enumerate(P)],W_=92,hs=.01,spread=72+20*sin(t*16),legs=.15)
            for i in range(14): g=R(i); u=(t*1.9+g.random())%1; a=g.uniform(0,7); ell(p,540+cos(a)*560*(1-u),1230+sin(a)*560*(1-u),10*(1-u)+3,10*(1-u)+3,(1,.95,.7))
            delik(p,t,540,1210,400,front=True,back_=False)
        yazi(p,T_(s,"SLUUURP!","HÜÜÜP!"),540,1640,170,(t-A-.12)/.15,rot=-.06)
    vig(p,.35)
def pota(p,x,y,s=1):
    with at(p,x,y,s):
        p.seg((230,40),(230,900),26,(.45,.50,.62)); poly(p,[(60,-260),(390,-260),(390,40),(60,40)],(.96,.97,1),11); poly(p,[(150,-150),(300,-150),(300,-20),(150,-20)],(0,0,0,0),9)
        for i in range(6): p.seg((-130+i*36,20),(-100+i*24,150),6,(1,1,1),0)
        for i in range(4): p.seg((40-i*30,20),(-96+i*30,150),6,(1,1,1),0)
        ell(p,-40,16,98,20,(0,0,0,0),0); p.c.save(); p.c.translate(-40,16); p.c.scale(1,.2); p.c.new_path(); p.c.arc(0,0,100,0,7); p.c.restore(); p.c.set_source_rgb(*OR); p.c.set_line_width(20); p.c.stroke()
def top(p,x,y,r,a): 
    with at(p,x,y,r/60,a): ell(p,0,0,60,60,(.95,.52,.20),9); p.seg((-60,0),(60,0),6); p.seg((0,-60),(0,60),6); p.line([(-42,-42),(-14,0),(-42,42)],6); p.line([(42,-42),(14,0),(42,42)],6)
def s1(p,t,s):
    A=w(s,T_(s,'So','O'))-.06; B=s.at[1]-.14; F=w(s,T_(s,'feet','ayaklarını')); K=w(s,T_(s,'head','başından'))
    if t<A:
        q=t/A
        with cam(p,540,1060,lerp(1.0,1.07,q),0,3 if t>F else 0,t):
            kozmos(p,t,(.03,.08,.20),(.08,.24,.46)); delik(p,t,540,1700,250,o=.3,look=(0,-1))
            dav(p,t,540,830+8*sin(t*4),.96,.03*sin(t*5),'sok' if t>F else 'ne',look=(0,1),hands=((-190,120),(190,120)),wet=1)
            e=(t-F)/.16; d=22*abs(sin(t*9))
            for z in(-1,1): ok_(p,540+z*215,1530+d,250,84,(1,.34,.26),e)
            if t>K-.02:
                for z in(-1,1): ok_(p,540+z*250,880+d*.3,120,42,(.50,.86,1),(t-K)/.16)
            kaya(p,120,1130,.7,2,t*.3); kaya(p,970,1060,.5,5,-t*.4)
        yazi(p,T_(s,"x 1","x 1"),880,800,80,(t-K-.1)/.15,(.6,.9,1)) if 0 else None
    elif t<B:
        q=(t-A)/(B-A); e=back(min(1,q*1.5))
        with cam(p,540,1060,lerp(1.05,.93,q),0,5,t):
            kozmos(p,t,(.03,.08,.20),(.08,.24,.46)); delik(p,t,540,1760,230,o=.9,look=(0,-1),front=False)
            y=lerp(1180,800,e); P=[(540+26*sin(i*.7+t*14)*(i/12),y+112+(1620-y-112)*i/12) for i in range(13)]
            astro(p,t,P,W_=lerp(84,52,e),f='sok' if q<.5 else 'ne',look=(0,1),hands=((-190,110),(190,110)),spread=34,wet=2)
            delik(p,t,540,1760,230,front=True,back_=False); tencere(p,t,lerp(1240,900,ss(0,1,q)),1130,.5,-1)
            for i in range(5): z=(-1)**i; yy=980+i*120; p.line([(540+z*120,yy),(540+z*146,yy+16),(540+z*120,yy+34)],8,(1,1,1),.6)
    else:
        q=t-B; z=q/(s.D-B); e=back(min(1,q/.28))
        with cam(p,560,1090,lerp(1.0,1.08,z),0,8*max(0,1-abs(q-.3)*5),t):
            kozmos(p,t,(.10,.04,.20),(.50,.16,.38)); pota(p,690,960,.92); kaya(p,930,1800,2.0,4); kaya(p,300,1860,2.5,7)
            y=lerp(1250,830,e); P=[(330-26*sin(i/12*pi)*3*(1-.3*sin(t*3)),y+112+(1680-y-112)*i/12) for i in range(13)]
            astro(p,t,P,W_=50,f='talk' if t<s.at[1]+s.du[1] else 'smile',look=(.8,-.1),hands=((-150,60),(228,20 if q>.2 else 60)),spread=52,k=1)
            u=min(1,max(0,(q-.26)/.5)); top(p,lerp(620,656,u),lerp(840,1240,u*u),54,t*5)
            tencere(p,t,830,1500,.60,-1,fork=False)
        yazi(p,T_(s,"DUNK!","SMAÇ!"),T_(s,760,760),590,T_(s,140,140),(q-.25)/.15,rot=.08)
    vig(p,.34)
def spl(X):
    o=[]
    for a,b_,c_,d in zip([X[0]]+X,X,X[1:],X[2:]+[X[-1]]):
        for k in range(6): u=k/6; o.append(tuple(.5*((2*b_[z])+(-a[z]+c_[z])*u+(2*a[z]-5*b_[z]+4*c_[z]-d[z])*u*u+(-a[z]+3*b_[z]-3*c_[z]+d[z])*u**3) for z in(0,1)))
    return o
def s2(p,t,s):
    A=w(s,T_(s,'Scientists','Bilim'))-.06; B=w(s,T_(s,'Really','Gerçekten'))-.06; K=w(s,T_(s,'spaghettification','spagettileşme'))-.05; c=p.c
    if t<A:
        q=t/A
        with cam(p,540,1060,lerp(1.14,.90,ss(0,1,q)),0,4,t):
            kozmos(p,t,(.03,.10,.16),(.06,.34,.40),(.3,.9,.6),(.9,.7,.3)); delik(p,t,860,1700,230,o=1,look=(-.5,-1),front=False)
            X=[(300,920),(500,1010),(790,1010),(900,1130),(760,1250),(360,1240),(190,1360),(330,1490),(620,1470),(800,1560),(856,1690)]
            o=spl(X)
            o=[(x+14*sin(t*6+i*.25),y+14*cos(t*5+i*.3)) for i,(x,y) in enumerate(o)]; Q=uz_(o,90)
            # one long noodle body
            boru(p,Q[40:],lambda u:20,SU,8,(8,18,28,38)); boru(p,Q[:46],lambda u:lerp(40,20,u),SU,9,(14,26,36))
            bot(p,Q[-1][0]-22,Q[-1][1]+6,-.2,.6); bot(p,Q[-1][0]+26,Q[-1][1]+10,.1,.6)
            H_=(250,812+8*sin(t*5)); limb(p,[(318,930),(380,870),(420,800+30*sin(t*12))],SU,30); ell(p,420,800+30*sin(t*12),25,24,OR,8); limb(p,[(290,950),(190,1020),(120,980)],SU,30); ell(p,120,980,25,24,OR,8)
            with at(p,*H_,1.1,-.5): 
                ell(p,0,0,142,140,(.7,.9,1,.3)); shape(p,[(-74,104),(74,104),(84,134),(-84,134)],OR,9,.25); davebas(p,t,DSK,'sok',(.6,1),2,False,2); c.new_path(); c.arc(0,0,141,0,7); c.set_source_rgb(*INK); c.set_line_width(10); c.stroke(); c.arc(0,0,134,0,7); c.set_source_rgba(1,1,1,.55); c.set_line_width(6); c.stroke(); p.line([(-112,-34),(-98,-72),(-66,-102)],14,(1,1,1),0)
            delik(p,t,860,1700,230,front=True,back_=False)
    elif t<B:
        q=(t-A)/(B-A)
        with cam(p,540,1060,lerp(1.0,1.08,q)):
            c.rectangle(-1200,-1200,3500,4600); lg(c,0,0,0,1900,(0,(.56,.36,.24)),(1,(.34,.20,.15))); c.fill(); rg(c,540,900,900,(0,(1,.85,.55,.45)),(1,(1,.8,.5,0))); c.paint()
            for i in range(9): p.seg((-300+i*210,1540),(-300+i*210,2300),6,(.26,.14,.10),0)
            p.seg((-900,1540),(2000,1540),12); poly(p,[(60,560),(1020,560),(1020,1290),(60,1290)],(.74,.52,.30),12); poly(p,[(92,592),(988,592),(988,1258),(92,1258)],(.12,.30,.26),9)
            CH=(.95,.97,.92); o=min(1,max(0,(t-A-.1)/.35))
            p.circ(230,900,42,9,col=CH); p.seg((230,942),(230,1060),10,CH); p.seg((230,980),(180,1020),9,CH); p.seg((230,980),(280,1020),9,CH); p.seg((230,1060),(196,1140),9,CH); p.seg((230,1060),(264,1140),9,CH)
            if o>0: p.seg((340,1010),(340+130*o,1010),12,CH); o>.9 and p.line([(430,974),(474,1010),(430,1046)],12,CH)
            if q>.3:
                p.circ(590,850,42,9,col=CH); p.line([(590,892),(640,930),(540,970),(640,1010),(540,1050),(640,1090),(550,1130),(600,1165)],10,CH,1); p.line([(572,844),(576,846)],9,CH); p.line([(608,844),(612,846)],9,CH); p.circ(590,866,7,6,col=CH)
            kedi(p,t,800,1220,1.20,arms=((-130,60+20*sin(t*9)),(84,190)),flip=1); asci(p,800,1124,1.16,.06)
            p.seg((640,1290+24*sin(t*9)),(470,1180+24*sin(t*9)),14,(.95,.80,.50))
            shape(p,[(120,1420),(420,1420),(400,1560),(140,1560)],(.88,.24,.24),11,.3); poly(p,[(104,1398),(436,1398),(436,1430),(104,1430)],(.98,.42,.38),9); [p.line([(170+i*70,1390-j*40+10*sin(t*4+j)) if j%2 else (190+i*70,1390-j*40) for j in range(5)],9,(1,1,1),.6) for i in range(3)]
        balon(p,856,728,[T_(s,"Yum.","Nefis.")],(t-K-.25)/.15,-20,80)
    else:
        q=(t-B)/(s.D-B)
        with cam(p,540,1060,lerp(1.05,1.22,q)):
            kozmos(p,t,(.03,.10,.16),(.06,.34,.40),(.3,.9,.6),(.9,.7,.3))
            P=[(540+40*sin(i*.8+t*4)*min(1,i/3),1290+i*80) for i in range(12)]; astro(p,t,P,W_=34,hs=1.65,f='ne',look=(0,0),hands=((-230,60),(230,60)),legs=.9,boots=False)
    vig(p,.34)
def makarna(p,t,x,y,r,n=26,sd=3):
    """heap of noodles"""
    g=R(sd); ell(p,x,y,r*1.02,r*.52,(.86,.62,.30),9)
    for i in range(n):
        a=g.uniform(0,7); q=g.uniform(.1,.72); cx,cy=x+r*q*cos(a),y+r*.42*q*sin(a)-r*.10; rr=r*g.uniform(.2,.34); ph=g.uniform(0,6); P=[(cx+rr*cos(ph+u*.9),cy+rr*.55*sin(ph+u*.9)) for u in range(6)]; p.line(P,34,INK,0); p.line(P,20,SU if i%4 else (1,.88,.60),0)
        if i%3==0: p.line(P[2:4],20,OR,0)
def s3(p,t,s):
    B=s.at[1]-.14; c=p.c
    if t<B:
        q=t/B
        with cam(p,540,1060,lerp(1.0,1.1,q),0,4,t):
            kozmos(p,t,(.10,.04,.20),(.46,.14,.40)); delik(p,t,240,1660,210,o=1,look=(1,-.6),front=False)
            fx,fy=640,930; rt=t*11
            P=dalga_((240,1660),(fx,fy+40),26,60*(1-q*.6),9,t*7); Q=uz_(P,40); boru(p,Q,lambda u:20,SU,8,(8,16,24,32)); bot(p,240,1650,.6,.6)
            catal(p,fx,fy+150,1.5,.30); 
            for i in range(int(4+q*6)): yy=fy+70-i*15; X=fx+40+(i-4)*5; d=80-abs(i-4)*9; P=[(X-d,yy+8*sin(rt+i)),(X,yy+24),(X+d,yy-8*sin(rt+i))]; p.line(P,40,INK,0); p.line(P,25,SU if i%3 else OR,0)
            hx,hy=fx-235+20*sin(rt*.5),fy-60+20*cos(rt*.5); p.line([(fx-10,fy+20),(fx-100,fy+70),(hx+20,hy+110)],54,INK,0); p.line([(fx-10,fy+20),(fx-100,fy+70),(hx+20,hy+110)],36,SU,0)
            with at(p,hx,hy,1.0,.25*sin(rt*.5)): 
                ell(p,0,0,142,140,(.7,.9,1,.3)); shape(p,[(-74,104),(74,104),(84,134),(-84,134)],OR,9,.25); davebas(p,t,DSK,'sok' if sin(t*8)>-.3 else 'sik',(sin(rt),cos(rt)),2,False,2); c.new_path(); c.arc(0,0,141,0,7); c.set_source_rgb(*INK); c.set_line_width(10); c.stroke(); c.arc(0,0,134,0,7); c.set_source_rgba(1,1,1,.55); c.set_line_width(6); c.stroke(); p.line([(-112,-34),(-98,-72),(-66,-102)],14,(1,1,1),0)
            delik(p,t,240,1660,210,front=True,back_=False); tencere(p,t,820,1500,.98,-1,fork=False)
    else:
        q=t-B; z=q/(s.D-B)
        with cam(p,540,1080,lerp(1.02,1.14,z),0,6*max(0,1-q*4),t):
            kozmos(p,t,(.10,.04,.20),(.46,.14,.40)); delik(p,t,170,760,80,o=.2,look=(.8,.8))
            kedi(p,t,800,980,1.1,arms=((-120,120+30*sin(t*16)),(90,200)),flip=1,legs=False); asci(p,800,894,1.08,.06)
            with at(p,620,1060+28*sin(t*16),1,-.25): poly(p,[(-46,-90),(46,-90),(62,90),(-62,90)],(.80,.84,.90),9); [ell(p,-26+i*26,-50+j*40,6,9,INK) for i in range(3) for j in range(4)]; p.line([(-34,-92),(-20,-134),(20,-134),(34,-92)],13)
            kaya(p,540,2120,5.0,3); shape(p,[(-60,1440),(1140,1440),(1260,1600),(-180,1600)],(.97,.96,.95),11,.1)
            c.save(); c.new_path(); c.move_to(-60,1446); c.line_to(1140,1446); c.line_to(1254,1594); c.line_to(-174,1594); c.close_path(); c.clip()
            for i in range(14):
                for j in range(3):
                    if (i+j)%2: a,b=-60+i*100-j*28,1440+j*53; poly(p,[(a,b),(a+100,b),(a+98,b+53),(a-10,b+53)],(.90,.26,.26),0)
            c.restore(); P=[(-180,1600),(1260,1600),(1260,1700)]+[(1260-i*90,1700+(40 if i%2 else 0)) for i in range(17)]; poly(p,P,(.86,.22,.24),10)
            p.seg((970,1500),(970,1360),38,INK,0); p.seg((970,1500),(970,1360),22,(1,.97,.9),0); ell(p,970,1310+4*sin(t*15),15,30,(1,.75,.25),6); rg(c,970,1310,200,(0,(1,.85,.4,.6)),(1,(1,.8,.3,0))); c.arc(970,1310,200,0,7); c.fill()
            ell(p,400,1500,350,92,(1,1,1),11); ell(p,400,1492,280,66,(.90,.92,.97),5); makarna(p,t,400,1420,250)
            for a,b in((210,1440),(590,1450),(470,1510)): ell(p,a,b,44,40,(.52,.26,.16),9); ell(p,a-12,b-14,12,8,(.78,.48,.34))
            hx,hy=400,1150+10*sin(t*9); limb(p,[(330,1330),(230,1290),(170,1180+40*sin(t*17))],SU,32); ell(p,170,1180+40*sin(t*17),27,26,OR,8); limb(p,[(470,1330),(560,1310),(590,1250-30*sin(t*17))],SU,32); ell(p,590,1250-30*sin(t*17),27,26,OR,8)
            boru(p,[(400,1260),(400,1310),(400,1380)],lambda u:56,SU,9); astro_h=at(p,hx,hy,1.05,.05*sin(t*8))
            with astro_h: davebas(p,t,DSK,'bagir' if t<s.at[1]+s.du[1] else 'kotu',(.8,-.3),2,False,2); [ell(p,a,b,20,9,(1,.95,.62),4) for a,b in((-30,-94),(24,-98),(58,-80))]
            for i in range(16): g=R(i); u=(t*1.5+g.random())%1; 
            for i in range(18): g=R(i+5); u=(t*1.4+g.random())%1; ell(p,lerp(600,430,u)+g.uniform(-60,60),1150+330*u*u-60*u,12,6,(1,.93,.55),3)
    vig(p,.34)
def tabela(p,x,y,txt,size,col,s=1,r=0):
    with at(p,x,y,s,r): font(p.c,size); w_=p.c.text_extents(txt)[4]/2+34; poly(p,[(-w_,-size*.72),(w_,-size*.72),(w_,size*.72),(-w_,size*.72)],col,10); big(p.c,txt,size*.35,size,(1,1,1),x=0,out=False)
def s4(p,t,s):
    A=w(s,T_(s,"It's",'O'))-.06; B=w(s,T_(s,'Crossing','Kenarı'))-.06; E=s.at[1]-.12
    K=dict(a=(.02,.06,.16),b=(.06,.22,.42),n1=(.3,.5,1),n2=(.4,.95,.9))
    if t<A:
        q=t/A
        with cam(p,540,1060,lerp(.90,1.0,q),0,3,t):
            kozmos(p,t,**K); delik(p,t,640,1560,560,'nazik',cols=CO,front=False); delik(p,t,130,690,62,o=.7,look=(1,.4))
            u=ss(0,1,q); x,y=lerp(170,560,u),lerp(1000,1040,u)-330*sin(u*pi)*.5; n=10; a=1.0+.3*sin(t*3)
            P=[(x-i*26*cos(.2)-20*sin(i*1.9+t*18)*(1-u),y-60-i*16+30*sin(i*1.9+t*18)*(1-u)) for i in range(n)]
            with at(p,x,y,.80,2.2-.3*q): astro(p,t,duz(0,0,390+120*abs(sin(t*9))*(1-q)),f='bagir',look=(0,-.6),hands=((-130,-180),(130,-180)),spread=60)
            delik(p,t,640,1560,560,front=True,back_=False,cols=CO)
    elif t<B:
        q=(t-A)/(B-A)
        with cam(p,540,1000,lerp(1.05,1.2,q)):
            kozmos(p,t,**K); delik(p,t,540,1120,420,'nazik',cols=CO)
            for i in range(5): u=(t*.5+i/5)%1; yy=900-420*u; x=850+60*sin(i*2+t); p.line([(x,yy),(x-22,yy-26),(x-38,yy-6),(x,yy+34),(x+38,yy-6),(x+22,yy-26),(x,yy)],7,(1,.55,.75),.4,True,(1,.60,.78,1-u))
            dav(p,t,178,640,.44,-.10+.05*sin(t*7),'ne',look=(1,1),hands=((-190,90),(200,60+40*sin(t*9))))
    else:
        q=(t-B)/(s.D-B); c=p.c
        with cam(p,540,1060,lerp(1.0,1.1,q)):
            kozmos(p,t,**K); rg(c,540,2300,1500,(.55,(0,.0,.03,1)),(.74,(.02,.02,.08,1)),(.76,(.9,1,1,1)),(.80,(.35,.6,1,.7)),(1,(.3,.5,1,0))); c.rectangle(-1400,300,4000,3000); c.fill()
            for i in range(13): a=-pi*.5+(i-6)*.10; x,y=540+1140*cos(a),2300+1140*sin(a); p.seg((x,y),(x+44,y+(i-6)*4),14,(1,.86,.25),0)
            p.seg((868,980),(868,1206),16,(.75,.85,.95)); tabela(p,868,950,T_(s,"THE EDGE","KENAR"),50,(.20,.45,.80),1,.05)
            with at(p,600,1690+8*sin(t*2),2.3):
                for z in(-1,1): p.line([(z*70-34,-34),(z*70,-14),(z*70+34,-34)],13,(.92,1,1),.3); ell(p,z*112,18,24,14,(1,.55,.75,.6))
                p.line([(-34,30),(0,50),(34,30)],12,(.92,1,1),.3)
            y=lerp(860,1210,ss(0,.95,q)); x=385
            shape(p,[(x-330,y+120),(x-250,y+50),(x+10,y+110),(x+330,y+96),(x+350,y+180),(x,y+220),(x-280,y+200)],(.98,.45,.60),11,.3); [p.seg((x-240+i*130,y+90),(x-236+i*130,y+196),16,(1,.85,.9),0) for i in range(5)]
            with at(p,x-210,y-20,.86,-1.12): astro(p,t,[(0,112),(20,220),(50,330),(60,420),(40,520)],f='talk' if E<t<s.at[1]+s.du[1] else 'smile',look=(.5,-.2),hands=((-150,40),(190,150)),spread=40,k=.6)
            hx,hy=x-20,y-90; poly(p,[(hx-30,hy-60),(hx+40,hy-60),(hx+28,hy+40),(hx-18,hy+40)],(1,.70,.30),8); p.seg((hx+8,hy-60),(hx+40,hy-130),9,(.95,.3,.4),0); ell(p,hx+34,hy-62,22,22,(1,.9,.35),6)
    vig(p,.32)
def s5(p,t,s):
    A=w(s,T_(s,'even','Işık'))-.22; c=p.c
    def ic(): 
        c.rectangle(-1400,-1400,4000,5000); rg(c,540,1060,1300,(0,(.01,0,.03)),(.4,(.08,.03,.20)),(.75,(.20,.08,.42)),(1,(.06,.03,.16))); c.fill()
        for i in range(44):
            g=R(i); a=g.uniform(0,7); u=(g.random()-t*.5)%1; r=180+1050*u; c.new_path(); c.arc(540,1060,r,a-t*.8,a-t*.8+g.uniform(.15,.5)); c.set_source_rgba(.62,.60,1,.15+.6*u); c.set_line_width(4+9*u); c.stroke()
    if t<A:
        q=t/A
        with cam(p,540,1060,lerp(1.0,1.1,q),.06*sin(t*2),4,t):
            ic(); z=lerp(1.0,.50,q)
            with at(p,770,900,z,.1*sin(t*3)):
                rg(c,0,0,330,(0,(.7,1,.8,.6)),(1,(.5,1,.7,0))); c.arc(0,0,330,0,7); c.fill(); poly(p,[(-110,-170),(110,-170),(110,210),(-110,210)],(.30,.72,.48),12); ell(p,74,30,13,13,(1,.9,.4),6); tabela(p,0,-236,T_(s,"EXIT","ÇIKIŞ"),76,(.12,.60,.34))
            x=lerp(430,330,q); r=t*15
            dav(p,t,x,1120+12*abs(sin(r)),.92,.28,'bagir',look=(1,-.4),hands=((-150+90*sin(r),190),(190-60*sin(r),40)),spread=100*sin(r)+10,wet=3)
            for i in range(6): yy=1250+i*80; p.seg((90-20*(i%2)+30*sin(t*20+i),yy),(220+30*sin(t*20+i),yy-30),8,(.8,.8,1),0)
    else:
        q=(t-A)/(s.D-A); g=ss(0,.45,q)
        with cam(p,540,1060,lerp(1.0,1.12,q)):
            ic(); B=[]
            for i in range(41):
                u=i/40; a=-.1-u*pi*1.72; B.append((590+310*cos(a+.35)-(0 if u<.5 else (u-.5)*260),1000+330*sin(a+.35)*(1)))
            B=[(560,1230),(700,1190),(860,1080),(930,900),(860,720),(680,640),(480,670),(390,780),(365,890)]; Q=uz_(spl(B),60); n=max(3,int(60*g))
            for wd,al in((110,.18),(70,.35),(34,.9)):
                c.new_path(); c.move_to(*Q[0]); [c.line_to(*k) for k in Q[1:n+1]]; c.set_source_rgba(1,.95,.55,al); c.set_line_width(wd); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
            hit=g>.97
            dav(p,t,330,1030,1.0,.03*sin(t*4),'sik' if hit else 'sok',look=(1,-.4),hands=((-150,70) if not hit else (-120,-30),(170,190)),wet=2 if hit else 0)
            with at(p,520,1236,1,-.25): poly(p,[(-70,-26),(20,-26),(54,-48),(54,48),(20,26),(-70,26)],(.90,.26,.28),9); ell(p,56,0,12,46,(1,.98,.75),7)
            if hit: rg(c,340,930,300,(0,(1,1,.8,.85)),(1,(1,1,.6,0))); c.arc(340,930,300,0,7); c.fill()
        yazi(p,T_(s,"OW!","AH!"),800,1420,170,(q-.5)/.1,rot=.08)
    vig(p,.4)
def kirmizi(p,a,fn):
    c=p.c; c.push_group(); fn(); g=c.pop_group(); c.set_source(g); c.paint(); c.set_source_rgba(.90,.06,.08,a); c.mask(g); c.new_path()
def cati(p,t):
    c=p.c; c.rectangle(-1200,-1200,3500,4600); lg(c,0,0,0,1500,(0,(.05,.07,.22)),(.6,(.24,.20,.48)),(1,(.72,.40,.50))); c.fill()
    for i in range(90): g=R(i+9); r=g.uniform(2,6)*(.7+.3*sin(t*3+i)); ell(p,g.uniform(-200,1300),g.uniform(-100,1100),r,r,(1,1,.9,.85))
def sehir(p):
    for k,(cl,b) in enumerate((((.24,.18,.38),0),((.14,.11,.26),90))):
        for i in range(-2,11): g=R(i+k*40); x=i*130+k*50; h=g.uniform(200,460)-b; poly(p,[(x,1560),(x,1560-h),(x+124,1560-h),(x+124,1560)],cl,6); [rect(p,(1,.84,.45,.9),x+22+a*46,1590-h+b_*62,24,30) for a in range(2) for b_ in range(int(h//66)) if g.random()<.5]
def s6(p,t,s):
    R_=w(s,T_(s,'turn','kızarır'))-.04; Z=w(s,T_(s,'freeze','donmuş')); B=s.at[1]-.14; c=p.c
    if t<B:
        q=t/B; m=ss(0,1,min(1,t/Z)); red=ss(R_-.1,R_+.6,t); sl=1-m
        with cam(p,540,1060,lerp(.96,1.22,ss(0,1,q))):
            kozmos(p,t,(.02,.06,.16),(.06,.22,.42),(.3,.5,1),(.4,.95,.9)); delik(p,t,540,1560,430,'nazik',cols=CO,front=False)
            y=lerp(600,800,1-(1-m)**2.4); tt=3*(1-(1-m)**2)
            kirmizi(p,.66*red,lambda:dav(p,min(tt,.9*2.6),540,y,.60,.35*(1-m)*sin(tt*6)+.10,'sok',look=(0,.6),hands=((-200,-40+70*sin(tt*9)),(200,-40-70*sin(tt*9))),spread=90))
            delik(p,t,540,1560,430,front=True,back_=False,cols=CO)
            # slowing clock
            with at(p,860,800,.9*back(min(1,t/.3))): ell(p,0,0,96,96,(1,1,.96),12); [p.seg((76*cos(i*pi/6),76*sin(i*pi/6)),(86*cos(i*pi/6),86*sin(i*pi/6)),7,j=0) for i in range(12)]; a=tt*5; p.seg((0,0),(66*cos(a),66*sin(a)),9,(.85,.2,.2),0); p.seg((0,0),(40*cos(a/12),40*sin(a/12)),12,j=0); ell(p,0,0,9,9,INK)
            tencere(p,t,lerp(1300,880,ss(.5,.9,q)),1420,.5,-1)
    else:
        q=t-B; z=q/(s.D-B)
        with cam(p,540,1060,lerp(1.02,1.12,z),0,5*max(0,1-q*4),t):
            cati(p,t); delik(p,t,330,965,165,'nazik',cols=CO,front=False); kirmizi(p,.72,lambda:dav(p,2.34,330,650,.30,.1,'sok',look=(0,.6),hands=((-200,-60),(200,20)),spread=90)); delik(p,t,330,965,165,front=True,back_=False,cols=CO); sehir(p)
            c.rectangle(-1200,1540,3500,1500); lg(c,0,1540,0,2000,(0,(.50,.30,.32)),(1,(.24,.14,.20))); c.fill(); p.seg((-1200,1540),(2300,1540),14); [p.line([(-200+i*120+(j%2)*60,1600+j*80),(-140+i*120+(j%2)*60,1628+j*80),(-80+i*120+(j%2)*60,1600+j*80)],7,(.24,.13,.18),0) for i in range(13) for j in range(5)]
            komsu(p,t,740,1180,1.05,'bagir',(-1,-.7),-1)
            with at(p,300,1330,1,-.62): poly(p,[(-60,-44),(190,-62),(190,62),(-60,44)],(.90,.72,.30),11); poly(p,[(190,-76),(226,-76),(226,76),(190,76)],(.62,.44,.20),9); poly(p,[(-110,-26),(-60,-26),(-60,26),(-110,26)],(.35,.35,.45),8)
            for d in(-90,0,90): p.seg((290,1370),(290+d,1620),15,(.35,.25,.25),0)
    vig(p,.34)
def s7(p,t,s):
    B=w(s,T_(s,'Poor','Zavallı')); c=p.c; q=t/s.D
    with cam(p,540,1060,lerp(1.06,1.0,ss(0,.4,q))):
        kozmos(p,t,(.02,.06,.16),(.06,.22,.42),(.3,.5,1),(.4,.95,.9)); delik(p,t,540,1960,520,'nazik',cols=CO,front=False)
        bl=int(t*2.2)%2; kirmizi(p,.60,lambda:dav(p,1.0+(.62 if .9<t%1.6<1.0 else 0),330,1010,.92,.10,'sok' if t<B else 'uz',look=(.9,.2) if t>.35 else (0,0),hands=((-210,-60),(200,20)),spread=90))
        delik(p,t,540,1960,520,front=True,back_=False,cols=CO)
        x=lerp(1300,800,back(min(1,t/.4))); tencere(p,t,x,1240,1.0,-1,fork=False); 
        catal(p,x-180,1210+18*abs(sin(t*6)),.9,-.2)
        with at(p,x+20,1330,.72): p.seg((0,0),(0,1),1) 
        for i in range(3): u=(t*.8+i/3)%1; p.line([(x-60+i*60,1180-120*u),(x-45+i*60,1160-120*u),(x-60+i*60,1140-120*u)],8,(1,1,1),.5) if 0 else None
    yazi(p,T_(s,"POOR DAVE","ZAVALLI DAVE"),540,620,T_(s,165,122),(t-B)/.2,(1,.86,.25),-.04)
    vig(p,.34)
N=lambda e,t:('N',e,t)
S=[Scene([N("Dave is falling into a black hole. Feet first.","Dave bir kara deliğe düşüyor. Hem de ayakları önde.")],s0,gap=.3,music='chase'),
 Scene([N("A small one pulls his feet much harder than his head. So he stretches.","Küçük kara delik, ayaklarını başından çok daha güçlü çeker. O da uzar."),('DAVE',"I'm so tall!","Boyum uzadı!")],s1,gap=.45,music='bounce'),
 Scene([N("And stretches. Scientists call it spaghettification. Really.","Uzadıkça uzar. Bilimde adı spagettileşme. Gerçekten.")],s2,gap=.35,music='bounce'),
 Scene([N("Luckily, someone loves spaghetti.","Neyse ki spagetti seven biri var."),('DAVE',"I'm not dinner!","Ben yemek değilim!")],s3,gap=.35,music='chase'),
 Scene([N("So he jumps into a giant one. It's gentler. Crossing the edge, he feels nothing.","Kaçıp dev bir tanesine atlar. O daha naziktir. Kenarını hissetmez bile."),('DAVE',"Oh, nice!","Oh, ne güzel!")],s4,gap=.3,music='calm'),
 Scene([N("But nothing gets back out. Not even light.","Ama oradan hiçbir şey çıkamaz. Işık bile.")],s5,gap=.55,music='chase'),
 Scene([N("From outside, he seems to slow down, turn red, and freeze.","Dışarıdan bakınca yavaşlar, kızarır ve donmuş gibi görünür."),('NEIGHBOR',"Dave! You're blocking my view!","Dave! Manzaramı kapatıyorsun!")],s6,gap=.3,music='calm'),
 Scene([N("And dinner's getting cold. Poor Dave.","Yemek de soğuyor. Zavallı Dave.")],s7,gap=.9,music='bounce')]
if __name__=='__main__':
    Ep(7,S,[(0,0,'wind'),(0,0,'whoosh'),(0,LL('Feet','Hem'),'thud'),(0,LL('Feet','Hem',.1),'whoosh'),(1,LL('feet','ayaklarını'),'thud'),(1,LL('head','başından'),'pop'),(1,LL('So','O'),'whoosh'),(1,lambda s:s.at[1]+.12,'thud'),
     (2,0,'whoosh'),(2,LL('Scientists','Bilim'),'pop'),(2,LL('spaghettification','spagettileşme'),'ding'),(2,LL('Really','Gerçekten'),'thud'),(3,.1,'whoosh'),(3,.8,'whoosh'),(3,lambda s:s.at[1]-.14,'thud'),(3,lambda s:s.at[1]+.3,'pop'),
     (4,.05,'whoosh'),(4,LL("It's",'O'),'ding'),(4,LL('Crossing','Kenarı'),'pop'),(5,.05,'alarm'),(5,LL('even','Işık',-.2),'pop'),(5,LL('even','Işık',.4),'thud'),(6,LL('turn','kızarır'),'pop'),(6,LL('freeze','donmuş'),'ding'),(6,lambda s:s.at[1]-.14,'thud'),
     (7,.1,'whoosh'),(7,LL('Poor','Zavallı'),'thud'),(7,LL('Poor','Zavallı'),'ding')]).main()
