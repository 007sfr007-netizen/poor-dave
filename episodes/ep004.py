"""Episode 4: the Sun vanishes. First episode in the new style.
Sources: Live Science (8 min 20 s, then blackout; planets fly off straight; geothermal refuge), Popular Science (below 0 F within a week, about -100 F after a year, Iceland's volcanic heat)."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','kit'))
from stil2 import *
T_=lambda s,e,t:e if s.lang=='en' else t
def gunes(p,t,x,y,r,f='smile'):
    c=p.c; rg(c,x,y,r*2.6,(0,(1,.85,.35,.9)),(.4,(1,.60,.20,.45)),(1,(1,.5,.2,0))); c.paint()
    for i in range(14):
        a=i*2*pi/14+t*.5; q=r*(1.32+.08*sin(t*6+i*2)); shape(p,[(x+r*1.02*cos(a-.13),y+r*1.02*sin(a-.13)),(x+q*cos(a),y+q*sin(a)),(x+r*1.02*cos(a+.13),y+r*1.02*sin(a+.13))],(1,.66,.20),8)
    ell(p,x,y,r,r,(1,.84,.30),12); rg(c,x-r*.3,y-r*.35,r*1.5,(0,(1,1,.8,.6)),(1,(1,.55,.15,.25))); c.new_path(); c.arc(x,y,r-6,0,7); c.fill()
    with at(p,x,y,r/125): yuz(p,t,None,f,(0,0),2)
def kumsal(p,t,n=0,ice=0):
    """beach; n: night 0..1, ice: frozen 0..1"""
    c=p.c; m=lambda a,b:tuple(lerp(x,y,n) for x,y in zip(a,b))
    c.rectangle(-900,-900,2900,2000); lg(c,0,-200,0,1000,(0,m((.25,.66,.93),(.03,.04,.14))),(1,m((.80,.94,.96),(.20,.26,.55)))); c.fill()
    if n>.5: [ell(p,g.uniform(-800,1900),g.uniform(-700,900),*(g.uniform(2,6),)*2,(1,1,.9,.9)) for g in map(random.Random,range(130))]
    else: [cloud(p,(i*520+t*46)%2100-500,330+(i%2)*190,1.2+.3*(i%3),.95) for i in range(4)]
    c.rectangle(-900,960,2900,330); lg(c,0,960,0,1290,(0,m((.10,.48,.72),(.10,.16,.38)) if not ice else (.62,.76,.90)),(1,m((.35,.80,.84),(.16,.26,.48)) if not ice else (.80,.90,.98))); c.fill()
    for i in range(22):
        g=random.Random(i); x=(g.uniform(0,2700)+t*(0 if ice else 60))%2700-800; y=g.uniform(985,1260)
        if ice: p.line([(x,y),(x+50,y+16),(x+80,y-6),(x+140,y+12)],6,(.45,.62,.80),0)
        else: p.line([(x,y),(x+34,y-9),(x+70,y)],7,m((.88,.98,1),(.4,.5,.7)),.6)
    c.rectangle(-900,1280,2900,1100); lg(c,0,1280,0,2000,(0,m((.99,.90,.66),(.30,.30,.44)) if not ice else (.86,.92,.99)),(1,m((.92,.74,.46),(.20,.20,.34)) if not ice else (.62,.74,.90))); c.fill(); p.line([(-900+i*90,1282+7*sin(i+t*(0 if ice else 2))) for i in range(33)],10,(1,1,1) if n<.5 or ice else (.5,.55,.7),0)
    for i in range(40): g=random.Random(i+90); ell(p,g.uniform(-600,1700),g.uniform(1330,1950),g.uniform(6,16),g.uniform(3,7),(.4,.3,.3,.22))
def palmiye(p,t,x,y,ice=0,sc=1):
    with at(p,x,y,sc):
        for i in range(9): u=i/9; shape(p,[(-34+u*70+u*u*50,-i*84),(34+u*70+u*u*50,-i*84),(44+(u+.1)*70+u*u*60,-i*84-92),(-40+(u+.1)*70+u*u*60,-i*84-92)],(.66,.46,.30) if not ice else (.52,.50,.60),8,.3)
        for a in(-2.9,-2.4,-1.7,-1.0,-.5,.05,3.5):
            z=.05*sin(t*2+a)*(1-ice); X,Y=150,-800; q=[(X+330*u*cos(a+z),Y+330*u*sin(a+z)*.75+210*u*u) for u in(0,.35,.7,1)]
            up=[(a_,b_-44*sin(pi*u)) for (a_,b_),u in zip(q,(0,.35,.7,1))]; dn=[(a_,b_+30*sin(pi*u)) for (a_,b_),u in zip(q,(0,.35,.7,1))]
            shape(p,up+dn[::-1][1:-1],(.30,.66,.32) if not ice else (.66,.82,.90),9,.25)
            if ice: [shape(p,[(q[k][0]-14,q[k][1]),(q[k][0]+14,q[k][1]),(q[k][0],q[k][1]+80)],(.86,.95,1),6) for k in(1,2,3)]
def sezlong(p):
    for x in(-230,210): limb(p,[(x,20),(x-24,130)],(.70,.48,.30),18); limb(p,[(x+40,20),(x+64,130)],(.70,.48,.30),18)
    shape(p,[(-330,-196),(-290,-216),(-150,-6),(300,-6),(300,34),(-176,34)],(.96,.45,.38),10,.2)
    for i in range(5): p.seg((-120+i*90,-2),(-120+i*90,30),16,(1,.95,.86),0)
def yatan(p,t,x,y,sc,f='smile',shades=True,wear='shorts',drink=True):
    with at(p,x,y,sc):
        sezlong(p)
        with at(p,-196,-190,.80,-.95): dave(p,t,0,0,1,f,hands=((-128,250),(150,200)),feet=((-10,470),(56,500)),wear=wear,shades=shades)
        if drink: 
            with at(p,60,-150,.8): shape(p,[(-40,-50),(40,-50),(28,60),(-28,60)],(1,.62,.30),8,.25); p.line([(6,-40),(24,-110),(56,-122)],10,(.9,.25,.3),0); ell(p,-34,-56,24,24,(.99,.86,.35),7)
def buz(p,x,y,w,h,a=.42):
    c=p.c; P=[(x-w,y-h),(x+w,y-h+14),(x+w-8,y+h),(x-w+10,y+h-6)]; c.new_path(); [c.line_to(*q) for q in P]; c.close_path(); lg(c,x-w,y-h,x+w,y+h,(0,(.90,.98,1,a+.2)),(.5,(.55,.82,.98,a)),(1,(.40,.66,.95,a+.12))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(10); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    for d in(0,60): p.seg((x-w+50+d,y-h+150),(x-w+150+d*1.4,y-h+40),13 if d else 20,(1,1,1),0)
def s0(p,t,s):
    A=w(s,T_(s,'vanished','yok')); B=s.words and w(s,T_(s,'Dave','Dave'))
    if t<B:
        q=t-A; uzay(p,t); r=330*(1+.03*sin(t*9)) if q<0 else 330*max(0,1+.25*sin(min(1,q/.10)*pi)-ss(.08,.22,q))
        with cam(p,540,960,lerp(1.12,1.0,t/B),0,4 if 0<q<.4 else 0,t):
            if r>4: gunes(p,t,540,1010,r,'smile' if q<-.12 else 'sok')
            if q>.15:
                for i in range(10): a=i*.628; d=120+520*(1-math.exp(-(q-.15)*5)); z=max(0,1-(q-.15)*1.5); ell(p,540+d*cos(a),1010+d*sin(a),70*z+1,70*z+1,(1,.9,.6,.8*z))
            gezegen(p,t,860,1420,120,t,'smile' if q<.15 else 'sok',(-1,-1))
        yazi(p,T_(s,"POP!","PUF!"),540,960,230,(q-.12)/.15,rot=-.06)
    else:
        with cam(p,540,1040,lerp(1.30,1.12,ss(B,s.D,t))): kumsal(p,t); palmiye(p,t,860,1330); yatan(p,t,480,1440,1.15)
    vig(p,.3)
def s1(p,t,s):
    u=min(1,t/(s.D-.15)); left=int(500*(1-u**1.4)); C=lerp(1500,-300,ss(.1,.95,u))
    with cam(p,lerp(540,470,u),1050,lerp(1.05,1.25,u)):
        kumsal(p,t*6); palmiye(p,t,900,1330); 
        kedi(p,t,C,1010-abs(sin(t*13))*16,.95,arms=((-70,200),(96,196)),flip=-1,hat=True)
        with at(p,C-96,1290-abs(sin(t*13))*16,.9): shape(p,[(-90,-70),(90,-70),(96,60),(-96,60)],(.62,.36,.24),10,.3); p.line([(-34,-70),(-30,-104),(30,-104),(34,-70)],13); [rect(p,(.95,.75,.35),x,-70,14,130) for x in(-54,40)]
        yatan(p,t,480,1470,1.15)
    vig(p,.3); yazi(p,f"{left//60}:{left%60:02d}",540,640,210,t/.2,(1,1,1) if left>60 else (1,.45,.35))
def s2(p,t,s):
    A=s.at[1]-.18
    if t<A:
        n=T_(s,('Three','Two','One'),('Üç','İki','Bir')); k=max([i for i,q in enumerate(n) if w(s,q)<=t+.05] or [0]); a=w(s,n[k])
        with cam(p,300,1190,1.75+.12*k,.02*sin(t*8)): kumsal(p,t); yatan(p,t,480,1440,1.15,shades=True)
        vig(p,.35+.12*k); yazi(p,"321"[k],820,760,330,(t-a+.05)/.14,(1,1,1) if k<2 else (1,.45,.35))
    else:
        rect(p,(.02,.02,.06),0,0,W,H); q=t-A
        if q>.28 and not 1.0<q<1.08:                      # only eyes in the dark
            for z in(-1,1): ell(p,470+z*92,1040,66,76,(1,1,1)); ell(p,470+z*92+26*sin(t*6),1044,22,24,(.02,.02,.06))
        if q>.75 and not 1.5<q<1.58: [ell(p,x,1390,22,26,(.98,.90,.40)) or ell(p,x,1390,6,20,(.02,.02,.06)) for x in(800,862)]
def s3(p,t,s):
    uzay(p,t); A=s.D*.30; c=p.c
    with cam(p,540,960,1,0,3 if t>A else 0,t):
        c.set_dash([26,26]); c.new_path(); c.arc(300,1160,430,0,7); c.set_source_rgba(1,1,1,.35); c.set_line_width(8); c.stroke(); c.set_dash([])
        big(c,"?",1220,170,(1,.86,.25),.8,x=300,out=False)
        if t<A: a=-1.15+t/A*.75; x,y=300+430*cos(a),1160+430*sin(a)
        else: a=-.40; q=(t-A)/(s.D-A); x,y=300+430*cos(a)+q*160,1160+430*sin(a)+q*380*1.0-520*q*q*0
        if t>=A:
            for i in range(9): g=random.Random(i); d=g.uniform(0,900); yy=(d-t*2600)%2300-200; p.seg((g.uniform(0,W),yy),(g.uniform(0,W)*0+g.uniform(0,W),yy),1,(0,0,0),0) if 0 else p.seg((60+i*120,yy),(60+i*120+30,yy+230),8,(.75,.82,1),0)
        z=1 if t<A else lerp(1,2.0,ss(0,1,(t-A)/(s.D-A)))
        if t>=A: x,y=lerp(x,520,ss(0,.5,(t-A)/(s.D-A))),lerp(y,1080,ss(0,.5,(t-A)/(s.D-A)))
        mx,my=(x+190,y-120) if t<A else (x+330,y-390+20*sin(t*9)); ell(p,mx,my,62,62,(.82,.82,.86),9); ell(p,mx-20,my-16,14,12,(.66,.66,.72)); ell(p,mx+22,my+20,10,9,(.66,.66,.72))
        [ell(p,mx+k*20,my,8,11,INK) for k in(-1,1)]; ell(p,mx,my+30,9,12,INK) if t>=A else p.line([(mx-12,my+24),(mx,my+30),(mx+12,my+24)],6,j=.4)
        gezegen(p,t,x,y,125*z,t*(1.2 if t<A else 4),'smile' if t<A else 'bagir',(0,1) if t>A else (1,0))
        if t>=A: balon(p,mx-120,my-160,[T_(s,"Wait for me!","Beni bekle!")],(t-A-.35)/.2,70,50)
    vig(p,.35)
def s4(p,t,s):
    with cam(p,500,lerp(960,1000,t/s.D),lerp(1.0,1.22,t/s.D)):
        kumsal(p,t,1,1); palmiye(p,t,900,1330,1); j=7*sin(t*70)
        ell(p,480,1640,190,34,(.2,.25,.45,.4)); dave(p,t,480+j,1010,1.12,'kotu',(.2,.1),((-20,230),(30,250)),((-30,520),(30,520)),'shorts',tint=(.50,.80,1,.80))
        for i in range(3): q=(t*.9+i/3)%1; ell(p,600+q*150,1050-q*70,18+46*q,14+34*q,(1,1,1,.55*(1-q)))
        for x in(-70,-30,34,72): shape(p,[(480+j+x-12,1090),(480+j+x+12,1090),(480+j+x,1132)],(.88,.97,1),5) if 0 else None
    kar(p,t,60); vig(p); yazi(p,T_(s,"1 WEEK","1 HAFTA"),540,570,96,t/.2,(1,1,1)); yazi(p,T_(s,"0°F","-18°C"),540,690,150,(t-.35)/.2,(.62,.88,1))
def s5(p,t,s):
    A=s.at[1]-.35; q=t-A
    with cam(p,540 if q<0 else lerp(520,650,ss(0,.3,q)),1090 if q>0 else 1000,lerp(1.12,1.2,t/A) if q<0 else 1.0,0,8*max(0,1-abs(q-.3)*5),t):
        kumsal(p,t,1,1); palmiye(p,t,60 if q>0 else 960,1330,1)
        X=480 if q<0 else 400; dave(p,0,X,1010,1.05,'kotu' if q<0 else 'ne',(1 if q>0 else .4*sin(t*4),0),((-60,240),(64,250)),((-34,520),(34,520)),'shorts',tint=(.50,.80,1,.85)); buz(p,X,1240,210,400)
        if q>0: x=lerp(1700,940,back(q/.4)); komsu(p,t,x,1130,1.0,'bagir' if t>s.at[1] else 'kotu',(-1,0),-1,tint=(.60,.80,1,.6)); buz(p,x,1290,270,430,.30)
    kar(p,t,70); vig(p)
    if q<0: yazi(p,T_(s,"1 YEAR","1 YIL"),540,570,96,t/.2,(1,1,1)); yazi(p,T_(s,"-100°F","-73°C"),540,690,150,(t-.35)/.2,(.62,.88,1))
def kaplica(p,t):
    """volcano with a hot spring"""
    c=p.c; c.rectangle(-900,-900,2900,2300); lg(c,0,-100,0,1300,(0,(.04,.05,.16)),(1,(.35,.16,.28))); c.fill(); [ell(p,g.uniform(-600,1700),g.uniform(-500,800),*(g.uniform(2,6),)*2,(1,1,.9,.9)) for g in map(random.Random,range(110))]
    rg(c,540,640,620,(0,(1,.55,.20,.75)),(1,(1,.4,.1,0))); c.paint()
    shape(p,[(-300,1330),(60,1010),(330,700),(400,640),(680,640),(750,700),(1020,1010),(1400,1330)],(.34,.24,.30),12,.35)
    shape(p,[(400,640),(440,664),(540,650),(640,664),(680,640),(650,760),(690,900),(610,860),(590,1040),(530,860),(470,960),(460,780)],(1,.55,.18),9); shape(p,[(450,650),(540,660),(630,650),(600,730),(540,800),(500,730)],(1,.84,.36),.1)
    for i in range(9): u=(t*.7+i/9)%1; g=random.Random(i); ell(p,540+(g.uniform(-1,1)*360)*u,640-520*u+560*u*u,15,15,(1,.62+.25*(i%2),.22),6)
    c.rectangle(-900,1300,2900,900); lg(c,0,1300,0,2000,(0,(.88,.93,1)),(1,(.60,.70,.90))); c.fill(); p.seg((-900,1300),(2000,1300),10)
def havuz(p,t,x=540,y=1500,cat=True):
    for i in range(12): a=pi+i*pi/11; ell(p,x+350*cos(a),y+96*sin(a),58,44,(.52,.50,.58),9)
    ell(p,x,y,340,92,(.30,.74,.80),10); [p.line([(x-200+i*110,y+(i%2)*26-10),(x-170+i*110,y-18+(i%2)*26),(x-138+i*110,y+(i%2)*26-10)],7,(.85,.98,1),.6) for i in range(4)]
    if cat:
        c=p.c; c.save(); c.rectangle(x-500,-500,1000,y+500-4); c.clip(); kedi(p,t,x,y-196,1.12,arms=((-150,130),(120,70)),legs=False); c.restore(); p.line([(x-130,y),(x-60,y+16),(x+50,y+16),(x+130,y)],8,(.85,.98,1),.6)
        with at(p,x+138,y-140,.62): shape(p,[(-40,-50),(40,-50),(28,60),(-28,60)],(1,.62,.30),8,.25); p.line([(6,-40),(24,-110),(56,-122)],10,(.9,.25,.3),0)
    for i in range(12): a=i*pi/11; ell(p,x+350*cos(a),y+96*sin(a)+16,60,46,(.62,.60,.68),9)
    for i in range(7): u=(t*.45+i/7)%1; ell(p,x-270+i*90+26*sin(t*2+i),y-60-420*u,34+44*u,28+36*u,(1,1,1,.38*(1-u)))
def s6(p,t,s):
    A=s.D*.52
    if t<A:
        with cam(p,540,lerp(980,1040,t/A),lerp(1.0,1.12,t/A),0,3,t): kaplica(p,t); havuz(p,t,cat=False)
    else:
        with cam(p,560,1370,lerp(1.75,1.62,(t-A)/(s.D-A))): kaplica(p,t); havuz(p,t)
    vig(p)
def s7(p,t,s):
    B=w(s,T_(s,'Poor','Zavallı')); z=lerp(1.45,.98,ss(.0,.45,t)); 
    with cam(p,lerp(600,560,ss(0,.45,t)),lerp(1340,1125,ss(0,.45,t)),z):
        kaplica(p,t); havuz(p,t,760,1500)
        limb(p,[(400,1560),(400,1330)],(.60,.42,.28),20); shape(p,[(290,1230),(510,1220),(514,1340),(286,1348)],(.92,.80,.58),10,.2); big(p.c,T_(s,"FULL","DOLU"),1312,68,RED,x=400,out=False)
        dave(p,0,150,1120,.86,'uz',(1,.2),((-60,240),(64,250)),((-34,520),(34,520)),'shorts',tint=(.50,.80,1,.85)); buz(p,150,1310,175,330)
        for i in range(1): q=(t*.7)%1; ell(p,196,1140+150*q,8,13,(.7,.9,1,1-q),4)
    kar(p,t,40); vig(p,.35); yazi(p,T_(s,"POOR DAVE","ZAVALLI DAVE"),540,640,T_(s,165,135),(t-B)/.2,(1,.86,.25),-.04)
N=lambda e,t:('N',e,t)
S=[Scene([N("The Sun just vanished. And Dave has no idea.","Güneş az önce yok oldu. Dave'in haberi yok.")],s0,gap=.3,music='bounce'),
 Scene([N("Its last light takes eight minutes to get here.","Son ışığının buraya gelmesi, sekiz dakika sürer.")],s1,gap=.25,music='chase'),
 Scene([N("Three. Two. One.","Üç. İki. Bir."),('DAVE',"Hey! Who turned that off?!","Hey! Kim kapattı bunu?!")],s2,gap=.35,music=None),
 Scene([N("With no Sun to hold it, Earth flies off in a straight line.","Güneş tutmayınca, Dünya dümdüz uçup gider.")],s3,gap=.35,music='chase'),
 Scene([N("After one week, the whole world is a freezer.","Bir hafta sonra, bütün dünya buzluğa döner.")],s4,gap=.25,music='calm'),
 Scene([N("After one year? Way worse.","Bir yıl sonra? Çok daha beter."),('NEIGHBOR',"Dave! Was this you?!","Dave! Bunu sen mi yaptın?!")],s5,gap=.35,music='bounce'),
 Scene([N("But volcanoes still keep a few places warm.","Ama yanardağlar, bazı yerleri hâlâ ısıtır.")],s6,gap=.3,music='bounce'),
 Scene([N("And the cat booked early. Poor Dave.","Kedi de erken yer ayırtmış. Zavallı Dave.")],s7,gap=.9,music='bounce')]
if __name__=='__main__':
    Ep(4,S,[(0,LL('vanished','yok',.1),'thud'),(0,LL('vanished','yok',.12),'pop'),(0,LL('Dave','Dave'),'splash'),(1,0,'whoosh'),(1,lambda s:s.D-.5,'alarm'),(2,LL('Three','Üç'),'ding'),(2,LL('Two','İki'),'ding'),(2,LL('One','Bir'),'ding'),(2,lambda s:s.at[1]-.18,'thud'),
     (3,lambda s:s.D*.30,'whoosh'),(3,lambda s:s.D*.30,'wind'),(4,0,'wind'),(4,.35,'pop'),(5,.35,'pop'),(5,lambda s:s.at[1]-.1,'crash'),(6,0,'thud'),(6,lambda s:s.D*.52,'splash'),(7,0,'whoosh'),(7,LL('Poor','Zavallı'),'thud'),(7,LL('Poor','Zavallı'),'ding')]).main()
