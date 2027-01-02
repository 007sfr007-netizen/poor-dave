const UI='Montserrat';let T={},E={},D=60,CH=[],SC=[],LN={};
const blk=(t,o=0)=>{const x=(t+.7+o)%3.3;return x<.16?Math.sin(x/.16*Math.PI):0};
const tk=(t,k)=>{const x=t-T[k];return x>0&&t<E[k]?.3+.7*Math.abs(Math.sin(x*12)*Math.cos(x*4.7)):0};
const hash=i=>{const s=Math.sin(i*127.1+3.7)*43758.5;return s-Math.floor(s)};
const W2=(k,w,n=0)=>{const o=LN[k].w.filter(x=>x[2].toLocaleLowerCase('tr').startsWith(w.toLocaleLowerCase('tr')));return LN[k].s+o[Math.min(n,o.length-1)][0]};
/* ---------- light: everything is painted in day colours, then multiplied by a light map ---------- */
const lm=document.createElement('canvas');lm.width=W/2;lm.height=H/2;const lx=lm.getContext('2d');
function dark(amb,L){const m=g.getTransform(),z=Math.hypot(m.a,m.b);lx.globalCompositeOperation='source-over';lx.globalAlpha=1;lx.fillStyle=amb;lx.fillRect(0,0,W,H);lx.globalCompositeOperation='lighter';
 for(const[x,y,r,c,a]of L){if(a<=0)continue;const X=(m.a*x+m.c*y+m.e)/2,Y=(m.b*x+m.d*y+m.f)/2,R=r*z/2,q=lx.createRadialGradient(X,Y,0,X,Y,R);q.addColorStop(0,c);q.addColorStop(.35,c);q.addColorStop(1,'rgba(0,0,0,0)');lx.globalAlpha=Math.min(1,a);lx.fillStyle=q;lx.fillRect(X-R,Y-R,2*R,2*R)}
 g.save();g.setTransform(1,0,0,1,0,0);g.globalCompositeOperation='multiply';g.drawImage(lm,0,0,W,H);g.restore()}
const WARM='rgb(255,205,130)';
const R_='#e8392f',G_='#2fc46b',Y_='#ffc42e',B_='#fff6dc';
const GLOW={[R_]:'rgba(255,70,50,.95)',[G_]:'rgba(60,235,130,.9)',[Y_]:'rgba(255,200,60,.9)',[B_]:'rgba(255,244,205,.95)'};
function yaz(s,x,y,fs,c='#fff',al='center',lw=.16){g.save();g.font=`400 ${fs}px Anton`;g.textAlign=al;g.textBaseline='middle';g.lineJoin='round';g.strokeStyle='#140d12';g.lineWidth=fs*lw;g.strokeText(s,x,y);g.fillStyle=c;g.fillText(s,x,y);g.restore()}
const pop=(t,a)=>{const x=cl((t-a)/.28);return x<=0?0:1+Math.sin(x*Math.PI)*.18*(1-x*.3)-(1-x)*(1-x)};
/* ---------- people ---------- */
function ik(hx,hy,fx,fy,l,dir){const dx=fx-hx,dy=fy-hy,d=Math.min(Math.hypot(dx,dy),2*l-1)||1,a=Math.atan2(dy,dx),h=Math.sqrt(Math.max(0,l*l-d*d/4));return[hx+Math.cos(a)*d/2-Math.sin(a)*h*dir,hy+Math.sin(a)*d/2+Math.cos(a)*h*dir]}
function kol(sx,sy,hx,hy,w,c,l,dir,r){const[ex,ey]=ik(sx,sy,hx,hy,l,dir);limb(`M${sx} ${sy} L${ex} ${ey} L${hx} ${hy}`,w,c);hand(hx,hy,r||w*.52,0)}
const biyik=(c='#2e211f')=>pa('M0 40 C-14 31 -44 38 -60 56 C-36 61 -12 62 0 53 C12 62 36 61 60 56 C44 38 14 31 0 40Z',c,OL,4);
const gozluk=(c='#4b3a34')=>{for(const s of[-1,1])el(s*37,-13,30,28,'rgba(255,255,255,.12)',c,6);pa('M-8 -16 Q0 -23 8 -16 M-67 -18 L-88 -14 M67 -18 L88 -14',null,c,6)};
function sapka(k,c,b='#f3e6c8'){if(k=='can'){pa('M-106 -34 C-122 -196 122 -196 106 -34 C60 -66 -60 -66 -106 -34Z',c,OL,7);pa('M-108 -60 C-60 -96 60 -96 108 -60 L106 -34 C60 -66 -60 -66 -106 -34Z',b,OL,5);for(let i=0;i<5;i++){const a=i*1.257;el(76+Math.cos(a)*14,-84+Math.sin(a)*14,11,11,'#fff',OL,3)}el(76,-84,8,8,'#ffd24a',OL,3)}
 else if(k=='fot'){el(0,-88,142,26,c,OL,7);pa('M-88 -90 C-96 -196 -44 -208 0 -186 C44 -208 96 -196 88 -90 C40 -74 -40 -74 -88 -90Z',c,OL,7);pa('M-90 -112 C-40 -94 40 -94 90 -112 L88 -90 C40 -74 -40 -74 -88 -90Z',b,OL,4)}
 else if(k=='kas'){pa('M-112 -66 C-120 -150 -60 -184 0 -184 C70 -184 124 -146 112 -66 C60 -92 -60 -92 -112 -66Z',c,OL,7);pa('M-104 -66 C-60 -44 60 -44 104 -66 C60 -94 -60 -94 -104 -66Z',b,OL,6)}
 else if(k=='topuz'){el(0,-158,52,44,c,OL,7)}}
function kafa(o){if(o.hat=='topuz')sapka('topuz',o.hc);head(o);if(o.biy)biyik(o.hc);if(o.goz)gozluk();if(o.hat&&o.hat!='topuz')sapka(o.hat,o.hatc,o.hatb)}
/* bust: face centre at x,y */
function bust(x,y,s,o){const{t=0,top='#3d6a72',ts='#2b4f56',yaka='v'}=o;g.save();g.translate(x,y);g.scale(s,s);const b=Math.sin(t*1.8)*3;if(o.arka)o.arka();
 const wd=o.genis||1;pa(`M${-176*wd} 980 C${-190*wd} 330 ${-176*wd} ${220+b} ${-100*wd} ${186+b} C-50 ${168+b} 50 ${168+b} ${100*wd} ${186+b} C${176*wd} ${220+b} ${190*wd} 330 ${176*wd} 980Z`,top,OL,8);
 if(yaka=='v'){pa(`M-58 ${176+b} L0 ${262+b} L58 ${176+b} C30 ${166+b} -30 ${166+b} -58 ${176+b}Z`,'#e6ae88',OL,6);pa(`M-62 ${174+b} L0 ${262+b} L62 ${174+b}`,null,ts,14)}
 else if(yaka=='takim'){rr(-44,130,88,70,0,'#cc8c69');pa(`M-44 130 L-44 ${176+b} M44 130 L44 ${176+b}`,null,OL,5);pa(`M-66 ${172+b} L0 ${420+b} L66 ${172+b}Z`,'#f4efe2',OL,6);if(o.papyon)pa(`M0 ${196+b} L-46 ${172+b} L-46 ${222+b}Z M0 ${196+b} L46 ${172+b} L46 ${222+b}Z`,o.papyon,OL,6);else pa(`M-14 ${190+b} L14 ${190+b} L22 ${330+b} L0 ${372+b} L-22 ${330+b}Z`,o.krv||'#8e2f2a',OL,5);for(const q of[-1,1])pa(`M${q*66} ${170+b} L${q*104} ${214+b} L${q*60} ${262+b} L0 ${424+b}Z`,ts,OL,6);for(let i=0;i<3;i++)el(0,470+i*80,10,10,'#d9b45a',OL,4)}
 else if(yaka=='kaz')pa('M-44 130 L-44 200 L44 200 L44 130Z','#cc8c69',OL,5),pa(`M-70 ${176+b} C-40 ${214+b} 40 ${214+b} 70 ${176+b} L62 ${158+b} C30 ${188+b} -30 ${188+b} -62 ${158+b}Z`,ts,OL,6);
 if(o.onluk){pa(`M-96 ${330+b} L96 ${330+b} L130 980 L-130 980Z`,'#f4efe2',OL,7);pa(`M-90 ${334+b} L-104 ${196+b} M90 ${334+b} L104 ${196+b}`,null,OL,26);pa(`M-90 ${334+b} L-104 ${196+b} M90 ${334+b} L104 ${196+b}`,null,'#f4efe2',14)}
 kafa(o);if(o.on)o.on(b);g.restore()}
/* whole figure, feet at x,y, about 720 high at s=1; arms: [[hx,hy],[hx,hy]] in own units, null = hangs */
function kisi(x,y,s,o){const{t=0,ph=null,top='#3d6a72',ts='#2b4f56',pant='#3a3f52',etek=0,f=1,arms=[null,null]}=o;const w=ph!==null,bb=w?-Math.abs(Math.sin(ph))*9:Math.sin(t*2)*2;g.save();g.translate(x,y);g.scale(s*f,s);el(0,4,130,18,'rgba(30,16,20,.28)');
 const kl=(i,back)=>{if(arms[i]=='yok')return;const sx=i?70:-70,h=arms[i]||[sx*1.35+(w?Math.sin(ph+(i?0:Math.PI))*46:0),-250+bb];kol(sx,-452+bb,h[0],h[1],40,top,118,i?(o.dirs||[1,-1])[1]:(o.dirs||[1,-1])[0],22)};
 if(o.arkaKol)kl(0);
 for(const i of[1,0]){const q=w?Math.sin(ph+i*Math.PI):0,lf=w?Math.max(0,Math.cos(ph+i*Math.PI))*34:0,X=(i?26:-26)*(w?.5:1),fx=X+q*72,fy=-24-lf;const[kx,ky]=ik(X,-250,fx,fy,118,-1);limb(`M${X} ${-250+bb} L${kx} ${ky} L${fx} ${fy}`,etek?26:46,etek?'#e0a47e':pant);pa(`M${fx-22} ${fy+26} C${fx-24} ${fy-6} ${fx+14} ${fy-8} ${fx+48} ${fy+12} L${fx+50} ${fy+26}Z`,etek?ts:'#33221d',OL,5)}
 pa(etek?`M-84 ${-470+bb} C-40 ${-498+bb} 40 ${-498+bb} 84 ${-470+bb} C78 -400 62 -360 60 ${-320+bb} L112 -130 C50 -108 -50 -108 -112 -130 L-60 ${-320+bb} C-62 -360 -78 -400 -84 ${-470+bb}Z`:`M-86 ${-470+bb} C-40 ${-498+bb} 40 ${-498+bb} 86 ${-470+bb} C88 -380 80 -300 76 ${-220+bb} C40 ${-206+bb} -40 ${-206+bb} -76 ${-220+bb} C-80 -300 -88 -380 -86 ${-470+bb}Z`,top,OL,6);
 if(etek){pa(`M-60 ${-322+bb} L60 ${-322+bb}`,null,OL,22);pa(`M-60 ${-322+bb} L60 ${-322+bb}`,null,ts,12)}else{pa(`M-34 ${-490+bb} L0 ${-380+bb} L34 ${-490+bb}Z`,'#f4efe2',OL,5);pa(`M0 ${-474+bb} L0 ${-392+bb}`,null,o.krv||'#8e2f2a',13);for(let i=0;i<2;i++)el(0,-340+i*50+bb,6,6,'#d9b45a',OL,3)}
 g.save();g.translate(o.kx||0,-618+bb);g.scale(.72,.72);kafa(o);g.restore();
 if(!o.arkaKol)kl(0);kl(1);if(o.elde)o.elde(bb);g.restore()}
function balon(s,x,y,fs,tx,ty,p=1,c='#fff',tc='#1d1420'){if(p<=0)return;g.save();g.translate(x,y);g.scale(p,p);g.font=`800 ${fs}px ${UI}`;const w=g.measureText(s).width+fs*1.1,h=fs*1.75;pa(`M${-26} ${h/2-12} L${tx-x} ${ty-y} L${30} ${h/2-12}Z`,c,OL,9);rr(-w/2,-h/2,w,h,h*.42,c,OL,9);pa(`M${-21} ${h/2-7} L${(tx-x)*.9} ${(ty-y)*.9} L${25} ${h/2-7}Z`,c);g.fillStyle=tc;g.textAlign='center';g.textBaseline='middle';g.fillText(s,0,4);g.restore()}
const ter=(x,y,t,n=3,s=1)=>{for(let i=0;i<n;i++){const q=(t*1.3+i/n)%1;g.globalAlpha=1-q;const X=x+(i%2?1:-1)*(18+q*70)*s,Y=y-Math.sin(q*3.1)*46*s+q*40*s;pa(`M${X} ${Y-16*s} C${X-12*s} ${Y} ${X-10*s} ${Y+12*s} ${X} ${Y+12*s} C${X+10*s} ${Y+12*s} ${X+12*s} ${Y} ${X} ${Y-16*s}Z`,'#bfe4ff',OL,3)}g.globalAlpha=1};
/* ---------- 017: grocery store, 1937 ---------- */
const MC=['#d6453b','#2f8f83','#e9a93a','#4a78b0','#8a5aa0','#5f9a48','#e07a4a'];
function urunR(x,y,i){const k=Math.floor(hash(i)*4),c=MC[Math.floor(hash(i+30)*7)],d=MC[Math.floor(hash(i+60)*7)];
 if(k==0){rr(x-25,y-84,50,84,7,'#cfd3dc',OL,5);rr(x-25,y-68,50,50,0,c,OL,4);el(x,y-43,13,13,'#fff6e0')}
 else if(k==1){rr(x-29,y-108,58,108,4,c,OL,5);rr(x-20,y-92,40,26,3,'#fff6e0');el(x,y-38,16,16,d)}
 else if(k==2){pa(`M${x-20} ${y} L${x-20} ${y-62} C${x-20} ${y-82} ${x-10} ${y-84} ${x-10} ${y-112} L${x+10} ${y-112} C${x+10} ${y-84} ${x+20} ${y-82} ${x+20} ${y-62} L${x+20} ${y}Z`,i%2?'#eef3f2':'#6fae8a',OL,5);rr(x-20,y-52,40,28,0,d);rr(x-11,y-122,22,14,3,c,OL,4)}
 else{rr(x-27,y-70,54,70,12,d,OL,5);rr(x-24,y-86,48,18,4,'#fff6e0',OL,4);rr(x-17,y-52,34,28,4,'#fff6e0')}}
function market(t,sc=0,o={}){g.fillStyle=gr(0,-200,0,1240,'#f3dcae','#f0cf98');g.fillRect(-900,-900,3000,2200);
 g.fillStyle='#b84a3c';g.fillRect(-900,-900,3000,1110);g.fillStyle='#e9d9b0';for(let i=0;i<34;i++){const x=i*92-900;g.fillRect(x,-900,46,1080);}rr(-920,176,3040,30,4,'#7d2f28',OL,7);
 const B=640;for(let b=-1;b<4;b++){const x=(((b*B-sc)%(4*B))+4*B)%(4*B)-B-120;const n=Math.floor((x+sc+5)/B);
  rr(x,330,600,900,10,'#8a5632',OL,9);rr(x+22,352,556,856,4,'#5c3822',OL,5);for(let r=0;r<4;r++){const y=540+r*205;for(let k=0;k<7;k++)urunR(x+70+k*77,y,(b+1)*40+r*9+k);rr(x+10,y,580,24,4,'#b57a48',OL,6);for(let k=0;k<4;k++)rr(x+60+k*136,y+3,54,18,2,'#fff6e0',OL,3)}
  rr(x+130,262,340,104,14,'#2f6f66',OL,8);yaz(['EKMEK','KONSERVE','MEYVE','SÜT'][(b+5)%4],x+300,316,60,'#fff3d0','center',.1)}
 g.fillStyle=gr(0,1225,0,2000,'#d9c6a0','#a98a66');g.fillRect(-900,1225,3000,1500);g.save();g.beginPath();g.rect(-900,1228,3000,1500);g.clip();
 const Y=i=>1228+Math.pow(i/9,1.7)*820;for(let r=0;r<9;r++){const y0=Y(r),y1=Y(r+1),s0=.42+y0*0+r*.13,s1=.42+(r+1)*.13;for(let k=-14;k<15;k++){if((k+r)&1)continue;const o_=((sc/150)%2);const X=(u,s)=>540+(u-o_)*150*s;pa(`M${X(k,s0)} ${y0} L${X(k+1,s0)} ${y0} L${X(k+1,s1)} ${y1} L${X(k,s1)} ${y1}Z`,'rgba(150,60,48,.42)')}}g.restore();pa('M-900 1228 L2100 1228',null,OL,8);
 for(let i=-1;i<4;i++){const x=(((i*430-sc*.8)%1720)+1720)%1720-300,w=Math.sin(t*1.1+i)*5;pa(`M${x} -900 L${x+w} 96`,null,OL,8);pa(`M${x+w-66} 150 C${x+w-60} 96 ${x+w+60} 96 ${x+w+66} 150Z`,'#2f6f66',OL,7);el(x+w,152,34,17,'#fff3c0',OL,4);glow(x+w,165,300,'rgba(255,226,150,.8)',.38)}
 if(o.koyu){g.fillStyle=`rgba(40,14,18,${o.koyu})`;g.fillRect(-900,-900,3000,3600)}}
/* groceries sticking out of something; origin = rim centre */
function yigin(n,w,t=0){const L=[[-.55,0,0],[.5,1,.12],[-.05,2,-.08],[-.8,3,-.2],[.82,4,.16],[.22,0,.1],[-.34,1,-.1],[.6,3,0]];for(let i=Math.min(n,8)-1;i>=0;i--){const[x,k,r]=L[i],up=i>4?-70:0;g.save();g.translate(x*w,up);g.rotate(r+Math.sin(t*6+i)*.015);
 if(k==0){pa('M-22 30 L-22 -84 C-22 -112 22 -112 22 -84 L22 30Z','#e0a055',OL,6);for(let q=0;q<3;q++)pa(`M-12 ${-76+q*28} L12 ${-88+q*28}`,null,'#a86a2e',6)}
 else if(k==1){pa('M-20 30 L-20 -40 C-20 -62 -10 -66 -10 -92 L10 -92 C10 -66 20 -62 20 -40 L20 30Z','#f6f8f6',OL,6);rr(-12,-104,24,16,4,'#4a78b0',OL,4)}
 else if(k==2){for(let q=-2;q<3;q++)pa(`M0 20 Q${q*20} -40 ${q*26} -92 Q${q*12} -60 0 20`,'#5f9a48',OL,5)}
 else if(k==3){el(0,-8,30,29,'#d6453b',OL,6);pa('M0 -34 Q4 -50 14 -54',null,OL,6);el(-10,-16,8,6,'rgba(255,255,255,.5)')}
 else{rr(-24,-56,48,80,6,'#cfd3dc',OL,6);rr(-24,-40,48,44,0,'#e9a93a',OL,4)}g.restore()}}
function sepet(x,y,s,n,t=0,r=0){g.save();g.translate(x,y);g.rotate(r);g.scale(s,s);pa('M-128 6 C-120 -190 120 -190 128 6',null,OL,26);pa('M-128 6 C-120 -190 120 -190 128 6',null,'#b9783c',14);g.save();g.translate(0,4);yigin(n,104,t);g.restore();
 pa('M-142 0 L142 0 L112 132 C60 148 -60 148 -112 132Z','#c98a48',OL,8);const p=new Path2D('M-142 0 L142 0 L112 132 C60 148 -60 148 -112 132Z');clip(p,()=>{for(let r_=0;r_<5;r_++)for(let k=-5;k<6;k++)if((k+r_)&1)rr(k*29-14,r_*28,29,28,5,'#a86a2e')});pa('M-142 0 L142 0 L112 132 C60 148 -60 148 -112 132Z',null,OL,8);rr(-152,-14,304,30,14,'#d99a55',OL,7);g.restore()}
/* folding wooden chair, feet at 0; w wheels 0..1, b basket 0..1 */
function tel(x,y,w,h,w2,c='#c3c8d4'){const d=`M${x} ${y} L${x+w} ${y} L${x+w-w2} ${y+h} L${x+w2} ${y+h}Z`;pa(d,'rgba(230,236,245,.16)');const p=new Path2D(d);clip(p,()=>{for(let i=1;i<9;i++)pa(`M${x+w*i/9} ${y} L${x+w2+(w-2*w2)*i/9} ${y+h}`,null,c,6);for(let i=1;i<4;i++)pa(`M${x} ${y+h*i/4} L${x+w} ${y+h*i/4}`,null,c,6)});pa(d,null,OL,15);pa(d,null,c,7)}
function teker(x,y,r,a=0){el(x,y,r,r,'#2b2b33',OL,6);el(x,y,r*.55,r*.55,'#c3c8d4',OL,4);pa(`M${x-Math.cos(a)*r*.5} ${y-Math.sin(a)*r*.5} L${x+Math.cos(a)*r*.5} ${y+Math.sin(a)*r*.5}`,null,OL,5)}
function sandalye(x,y,s,o={}){const{w=0,b=0,a=0,n=0,t=0}=o;g.save();g.translate(x,y-30*(w>0?1:0)*Math.min(1,w));g.scale(s,s);const L=(d,c='#b9783c')=>{pa(d,null,OL,30);pa(d,null,c,18)};
 L('M120 0 L-96 -330 L-96 -470');L('M-120 0 L120 -270','#a5662f');rr(-112,-282,250,34,10,'#d99a55',OL,7);rr(-120,-470,40,110,8,'#d99a55',OL,7);
 if(w>0)for(const q of[-120,120])teker(q,14,30*w,a);if(b>0){g.save();g.translate(14,-290);g.scale(b,b);yigin(n,90,t);tel(-130,-130,270,128,16);g.restore()}g.restore()}
/* Goldman's cart 1937: faces right, wheels on y; handle at (-178,-400)*s */
function gcart(x,y,s,o={}){const{n=5,a=0,t=0,m=4}=o;g.save();g.translate(x,y);g.scale(s,s);el(0,4,190,18,'rgba(30,16,20,.28)');const L=(d,c='#8f97a8',k=1)=>{pa(d,null,OL,20*k);pa(d,null,c,10*k)};
 L('M-118 -30 L-118 -330 L-178 -400');L('M122 -30 L122 -330');L('M-118 -60 L122 -60');
 g.save();g.translate(4,-118);yigin(m,84,t);g.restore();tel(-112,-172,228,108,12);g.save();g.translate(4,-318);yigin(n,100,t);g.restore();tel(-134,-344,278,142,18);
 pa('M-208 -402 L-150 -402',null,OL,30);pa('M-208 -402 L-150 -402',null,'#d6453b',18);for(const q of[-118,122])teker(q,-26,27,a);g.restore()}
/* modern cart */
function ycart(x,y,s,o={}){const{n=7,a=0,t=0}=o;g.save();g.translate(x,y);g.scale(s,s);el(0,4,220,18,'rgba(30,30,50,.25)');const L=(d,c='#9aa3b5')=>{pa(d,null,OL,20);pa(d,null,c,10)};
 L('M-150 -210 L-170 -60 L150 -60');L('M-150 -210 L-230 -400');g.save();g.translate(20,-380);yigin(n,140,t);g.restore();tel(-206,-400,430,210,46,'#b9c0cf');pa('M-262 -402 L-190 -402',null,OL,34);pa('M-262 -402 L-190 -402',null,'#2fa35f',21);for(const q of[-150,140])teker(q,-28,29,a);g.restore()}
const GO={kid:1,hc:'#3b2a22',goz:1};
const gold=(x,y,s,t,o={})=>bust(x,y,s,{t,...GO,top:'#4a4f6a',ts:'#363a52',yaka:'takim',papyon:'#d6453b',blink:blk(t),...o});
const MU=[{top:'#c0507a',ts:'#8e2f55',etek:1,fem:1,hat:'can',hatc:'#8e2f55'},{top:'#3f7f8a',ts:'#2b5a63',pant:'#2f3a4a',kid:1,biy:1,hat:'fot',hatc:'#5a4636',hc:'#2e211f'},{top:'#e0a63a',ts:'#9a6a1e',etek:1,fem:1,hc:'#2e211f',hat:'can',hatc:'#9a6a1e'},{top:'#6a8a4a',ts:'#4a6a32',etek:1,fem:1,hc:'#c98a3a',hat:'can',hatc:'#4a6a32'}];
/* somebody pushing a cart to the right */
function iten(x,y,s,i,t,o={}){const M=MU[i],ph=o.dur?null:t*7+i*1.7;const K={...M,t,ph,arkaKol:1,look:[.6,.1],blink:blk(t,i),arms:[[150,-372],[165,-384]],dirs:[-1,-1],...(o.k||{})};kisi(x,y,s,K);gcart(x+355*s,y+6,s*.95,{t,n:o.n??6,m:o.m??4,a:t*9*(o.dur?0:1)});g.save();g.translate(x,y);g.scale(s,s);hand(168,-388,22);g.restore()}
/* ---- scenes ---- */
function s1(t){const k=W2('a','ağırlaşınca')-.1,d=W2('a','biterdi')-.05,n=Math.min(8,3+Math.floor((t-.1)/.55)),h=t>k?1:0;const sh=t>d?Math.max(0,1-(t-d)/.4)*20:0;g.save();cam(540+Math.sin(t*75)*sh,lerp(880,900,cl(t/4)),lerp(1.0,1.12,ease(t/4.5)));market(t,0);
 const tr=h*Math.sin(t*38)*5,sag=ease((t-k)/1.0)*80,fall=t>d?Math.pow(cl((t-d)/.25),2)*360:0;
 bust(540+tr*.4,690+sag*.35,1.62,{t,fem:1,hc:'#a5532a',hat:'can',hatc:'#2f6f66',top:'#e9a93a',ts:'#b5781e',look:[0,t>k?.7:.5],sad:h*.9,mouth:t>k?.35+.25*Math.sin(t*9):0,smile:.5,blink:t>d?0:blk(t)});
 if(t>k)ter(540,500,t,5,1.7);const by=1210+sag+fall;sepet(540+tr,by,1.75,n,t,tr*.004);if(t<d+.05)for(const q of[-1,1]){limb(`M${540+q*250} ${1060+sag*.5} L${540+q*330} ${1250+sag*.5} L${540+q*225} ${by-40}`,92,'#e9a93a');hand(540+q*222+tr,by-50,48,0)}else for(const q of[-1,1]){limb(`M${540+q*250} 1090 L${540+q*350} 1290 L${540+q*340} 1480`,92,'#e9a93a')}
 if(t>d+.2)for(let i=0;i<5;i++){const q=cl((t-d-.2)/.7),x=540+(i-2)*150*(.5+q),y=1400-Math.sin(q*3)*190*(.3+1.1*hash(i+3))+q*(60+120*hash(i));el(x,y,42,41,'#d6453b',OL,7)}
 g.restore();vig(.35)}
function s2(t){const u=t-SC[1][0],L=SC[2][0]-SC[1][0];g.save();cam(540,lerp(900,880,ease(u/L)),lerp(1.02,1.12,ease(u/L)));market(t,520);
 [[0,1],[1,-1]].forEach(([i,f])=>{const x=f>0?lerp(-60,210,u/L):lerp(1120,880,u/L);kisi(x,1290,.68,{...MU[i+1],t,ph:t*6+i,f,sad:.8,look:[.2,.6],arms:[null,[84,-262]],elde:()=>sepet(92,-216,.62,7,t)})});
 gold(540,760,1.5,t,{look:[Math.sin(t*1.6)*.8,.1],sad:.8,onluk:0,tilt:-.05});limb('M790 1180 L850 1330 L640 1010',92,'#4a4f6a');hand(618,985,48,-.5);
 const p=pop(t,W2('b','bin')+.1);if(p>0){g.save();g.translate(540,390);g.scale(p,p);rr(-190,-88,380,176,22,'#f6e7bf',OL,12);yaz('1936',0,4,140,'#d6453b');g.restore()}g.restore();vig(.38)}
function ofis(t){g.fillStyle=gr(0,-200,0,1240,'#3f5a5c','#567a76');g.fillRect(-900,-900,3000,2200);g.globalAlpha=.25;for(let i=0;i<34;i++)rr(i*90-900,-900,40,2130,0,'#2b4244');g.globalAlpha=1;
 rr(90,270,380,500,8,'#6d412a',OL,9);rr(116,296,328,448,2,'#1d2650',OL,5);for(let i=0;i<16;i++)el(130+hash(i)*300,310+hash(i+9)*300,3,3,'#fff');for(let i=0;i<5;i++)rr(120+i*66,600-hash(i+2)*120,60,300,0,'#2f3768');for(let i=0;i<12;i++)rr(130+hash(i)*290,620+hash(i+5)*100,12,16,0,'#ffd98a');rr(70,744,420,44,4,'#8a5632',OL,7);pa('M280 296 L280 744 M116 520 L444 520',null,'#6d412a',14);
 rr(640,330,330,240,6,'#e9d9b0',OL,9);for(let i=0;i<5;i++)pa(`M670 ${380+i*36} L${900+hash(i)*40} ${380+i*36}`,null,'#a98a66',7);rr(-900,1180,3000,40,0,'#6d412a',OL,7);g.fillStyle=gr(0,1220,0,2000,'#8a5632','#50301c');g.fillRect(-900,1220,3000,1600);for(let i=0;i<7;i++)pa(`M-900 ${1260+i*i*18+i*30} L2100 ${1260+i*i*18+i*30}`,null,'rgba(40,18,10,.4)',5)}
function s3(t){const a=W2('c','altına')-.15,b=W2('c','üstüne')-.1,c=W2('c','taktırdı')+.25,u=t-SC[2][0];g.save();
 if(t<a){const q=ease(u/(a-SC[2][0]));cam(lerp(560,620,q),lerp(900,960,q),lerp(1.0,1.16,q));ofis(t);sandalye(740,1400,1.15);const id=t>W2('c','baktı')-.1;gold(270,830,1.18,t,{look:[.9,.5],sad:id?0:.3,mouth:id?.45:0,smile:.6,joy:0});dark('#8b86a8',[[740,1100,620,'rgb(255,215,150)',1],[300,820,420,'rgb(220,180,130)',.7]]);
  if(id){const p=pop(t,W2('c','baktı')-.1);yaz('!',330,500,230*p,'#ffd23c')}}
 else{const v=t-a;cam(540,lerp(960,930,ease(v/2)),lerp(1.08,1.0,ease(v/2)));ofis(t);glow(540,950,760,'rgba(255,220,140,.8)',.75);for(let i=0;i<12;i++){const r=i*.5236+t*.25;g.globalAlpha=.16;pa(`M540 950 L${540+Math.cos(r)*1300} ${950+Math.sin(r)*1300} L${540+Math.cos(r+.2)*1300} ${950+Math.sin(r+.2)*1300}Z`,'#ffe7a0')}g.globalAlpha=1;
  const mv=t>c?Math.sin((t-c)*5)*30:0;sandalye(540+mv,1370,1.75,{w:pop(t,a+.1),b:pop(t,b),n:t>b+.35?Math.min(6,Math.floor((t-b-.3)/.12)):0,a:(t-a)*6,t})}g.restore();vig(.45)}
function s4(t){const a=W2('d','ama')-.2,u=t-SC[3][0];g.save();if(t<a){cam(lerp(430,620,ease(u/1.8)),900,1.06);market(t,0);for(let i=0;i<4;i++){const p=pop(t,SC[3][0]+.15+i*.25);if(p>0)gcart(230+i*250,1400,.78*p,{n:0,m:0})}const q=pop(t,SC[3][0]+.5);if(q>0){g.save();g.translate(540,520);g.rotate(-.04);g.scale(q,q);rr(-250,-110,500,220,20,'#d6453b',OL,13);yaz('YENİ!',0,6,170,'#fff');g.restore()}}
 else{const v=t-a;cam(540,lerp(880,910,ease(v/2.4)),lerp(1.0,1.1,ease(v/2.4)));market(t,300);kisi(900,1270,.74,{...GO,t,top:'#4a4f6a',pant:'#363a52',sad:1,look:[-.6,.3],blink:blk(t)});for(let i=0;i<3;i++)gcart(330+i*190,1330,.66,{n:0,m:0});
  [[2,-120],[1,-560],[3,-980]].forEach(([i,x0],k)=>kisi(x0+v*560,1500,.92,{...MU[i],t,ph:t*8+k,look:[.9,-.5],blink:k==0?.95:0,arms:[null,[92,-262]],elde:()=>sepet(100,-210,.66,7,t)}))}g.restore();vig(.38)}
function pram(x,y,s,t){g.save();g.translate(x,y);g.rotate(Math.sin(t*6)*.05);g.scale(s,s);pa('M-130 -150 L-200 -230',null,OL,22);pa('M-130 -150 L-200 -230',null,'#8f97a8',11);pa('M-130 -140 L130 -140 C130 -30 60 -20 0 -20 C-60 -20 -130 -30 -130 -140Z','#4a78b0',OL,9);pa('M0 -140 L0 -270 C90 -270 134 -210 130 -140Z','#35598a',OL,9);pa('M0 -140 L60 -258 M0 -140 L112 -214',null,OL,6);el(-46,-158,36,34,'#eab893',OL,6);el(-58,-162,4,5,OL);el(-36,-162,4,5,OL);el(-47,-146,8,10,'#7c2523',OL,3);for(const q of[-76,76])teker(q,20,42,t*3);g.restore()}
function s5(t){const u=t-T.e;g.save();cam(540,lerp(890,870,ease(u/2.4)),lerp(1.03,1.13,ease(u/2.4)));market(t,900,{koyu:.16});
 const p=pop(t,T.e+.25);if(p>0){g.save();g.translate(775,520);g.scale(p*.9,p*.9);for(const[x,y,r]of[[0,0,200],[-150,60,110],[150,50,120],[-60,-110,120],[90,-100,120]])el(x,y,r,r*.82,'#fff',OL,16);for(const[x,y,r]of[[0,0,200],[-150,60,110],[150,50,120],[-60,-110,120],[90,-100,120]])el(x,y,r-6,r*.82-6,'#fff');pram(10,110,.82,t);g.restore();el(590,690,26,20,'#fff',OL,7);el(540,740,14,11,'#fff',OL,6)}
 bust(390,880,1.55,{t,fem:1,hc:'#2e211f',hat:'can',hatc:'#5b3f7a',top:'#8a68b0',ts:'#5b3f7a',look:[.5,-.3],sad:-1.1,mouth:tk(t,'e'),tilt:-.06+Math.sin(t*7)*.04,blink:blk(t)});
 const w=Math.sin(t*9)*40;limb(`M620 1230 L800 1330 L${820+w} 1090`,88,'#8a68b0');hand(822+w,1060,52,.1+w*.006);limb('M160 1240 L70 1420 L230 1480',88,'#8a68b0');g.restore();vig(.42)}
function s6(t){const u=t-T.f,fx=ease((t-T.f-.15)/.3),bu=1+Math.max(0,Math.sin((t-T.f)*6))*.1;g.save();cam(540,lerp(890,860,ease(u/3)),lerp(1.02,1.12,ease(u/3)));market(t,1500,{koyu:.12});
 bust(520,760,1.62,{t,genis:1.16,hat:'kas',hatc:'#7a5a3a',hatb:'#5a3f28',top:'#a33a2e',ts:'#7d2a22',yaka:'kaz',look:[.6,-.2],sad:-.9,mouth:tk(t,'f'),smile:.5,blink:blk(t)});
 const ax=lerp(880,930,fx),ay=lerp(1400,780,fx);limb(`M790 1130 L950 1170 L${ax} ${ay}`,112,'#a33a2e');el(872,1110,92*bu,74*bu,'#a33a2e',OL,8,.1);pa(`M820 1076 Q872 ${1030-bu*10} 920 1080`,null,'rgba(255,255,255,.25)',12);hand(ax,ay-30,66,0);
 limb('M240 1140 L130 1290 L250 1400',108,'#a33a2e');sepet(290,1480,1.05,7,t,Math.sin(t*20)*.02);hand(286,1338,52);if(t>W2('f','ihtiyacım')-.2)ter(520,540,t,3,1.5);g.restore();vig(.42)}
function kulis(t){g.fillStyle=gr(0,-200,0,1300,'#3a2a44','#6a3f55');g.fillRect(-900,-900,3000,2300);for(let i=0;i<20;i++){const x=i*120-700,w=Math.sin(t+i)*6;pa(`M${x} -400 L${x+120} -400 L${x+110+w} 1260 L${x+14+w} 1260Z`,i%2?'#8e2f35':'#a33a40',OL,5)}g.fillStyle=gr(0,1250,0,2000,'#7a5036','#4a2e20');g.fillRect(-900,1250,3000,1500);pa('M-900 1250 L2100 1250',null,OL,8)}
function s7(t){const a=W2('g','para')-.2,u=t-SC[6][0];g.save();if(t<a){cam(540,870,lerp(1.05,1.18,ease(u/1.3)));market(t,200,{koyu:.25});const id=t>W2('g','vazgeçmedi')-.05;gold(540,780,1.65,t,{look:[id?.7:-.3,-.3],smile:1,sad:id?-.8:.2,tilt:id?.06:0});if(id){const p=pop(t,W2('g','vazgeçmedi'));glow(800,440,300,'rgba(255,220,90,.9)',.8*p);yaz('!',800,440,260*p,'#ffd23c')}}
 else{const v=t-a,m=W2('g','birkaç')-.2;cam(540,lerp(930,950,ease(v/1.6)),lerp(1.0,1.07,ease(v/1.6)));kulis(t);[[1,480],[0,695],[2,905]].forEach(([i,x],k)=>{const p=pop(t,m+k*.16);if(p<=0)return;glow(x,1000,330,'rgba(255,225,150,.8)',.55);kisi(x,1400,.9*p,{...MU[i],t:t+k,look:[-.5,0],smile:1,blink:blk(t,k),arms:[k==0?null:[-88,-300],[96,-300]],dirs:[1,-1]})});
  kisi(185,1410,.96,{...GO,t,top:'#4a4f6a',pant:'#363a52',look:[.8,0],smile:1,arms:[null,[165+Math.sin(t*6)*6,-430]],dirs:[1,-1],elde:()=>{for(let i=0;i<4;i++){g.save();g.translate(182+Math.sin(t*6)*6,-456);g.rotate(-.5+i*.24);rr(-30,-104,60,104,6,'#8fc08a',OL,5);el(0,-54,17,17,'#e6f2d8',OL,3);g.restore()}hand(170+Math.sin(t*6)*6,-436,24)}})}g.restore();vig(.45)}
function s8(t){const u=t-SC[7][0],sc=u*260;g.save();cam(540,lerp(930,900,ease(u/3.3)),lerp(1.12,1.0,ease(u/3.3)));market(t,sc);const b=W2('h','arabalarla')-.3;
 if(t<b){iten(lerp(150,330,u/2),1440,1.28,0,t,{k:{smile:1,blink:t>W2('h','gibi')&&t<W2('h','gibi')+.35?0:blk(t),look:[t>W2('h','gibi')?0:.6,0]}})}
 else{const v=t-b;iten(lerp(560,700,v/1.5),1310,.78,2,t+1,{k:{smile:1}});iten(lerp(40,240,v/1.5),1330,.82,1,t+2,{k:{smile:1}});iten(lerp(200,420,v/1.5),1500,1.08,0,t,{k:{smile:1}})}g.restore();vig(.36)}
function s9(t){const k=W2('i','ben')-.15,u=t-T.i;g.save();if(t<k){cam(540,lerp(880,860,ease(u/1.7)),lerp(1.02,1.14,ease(u/1.7)));market(t,700);iten(lerp(560,800,cl(u/1.9)),1330,.74,1,t,{k:{smile:1}});bust(360,850,1.55,{t,fem:1,hc:'#c98a3a',hat:'can',hatc:'#4a6a32',top:'#6a8a4a',ts:'#4a6a32',look:[.95,.1],sad:.4,mouth:tk(t,'i'),smile:.6})}
 else{const v=t-k;cam(540,920,lerp(1.12,1.04,ease(v/1)));market(t,700+v*200);iten(lerp(120,330,ease(v/1.1)),1470,1.3,3,t,{n:0,m:0,k:{joy:1,mouth:tk(t,'i')}})}g.restore();vig(.38)}
const KAS={hat:'kas',hatc:'#7a5a3a',hatb:'#5a3f28',top:'#a33a2e',ts:'#7d2a22',pant:'#4a4038'};MU.push({...KAS,kid:0,fem:0});
function s10(t){const u=t-SC[9][0],b=W2('j','arabaları')-.25;g.save();if(t<b){cam(lerp(500,580,u/2),910,1.03);market(t,300+u*200);[[3,-60,1300,.74],[2,430,1310,.76],[0,820,1290,.72],[1,-250,1490,1.02],[3,340,1510,1.06]].forEach(([i,x,y,s],k)=>{iten(x+u*110,y,s,i,t+k*.7,{k:{smile:1}})})}
 else{const v=t-b;cam(540,lerp(930,900,ease(v)),lerp(1.14,1.04,ease(v/1.3)));market(t,900+v*260);iten(lerp(900,820,v),1310,.7,2,t+1,{k:{smile:1}});iten(lerp(170,310,v/1.4),1480,1.3,4,t,{k:{look:[t>b+.5?0:.7,.1],sad:.5,smile:.9}});if(v>.35)ter(lerp(170,310,v/1.4)+20,560,t,2,1.2)}g.restore();vig(.36)}
function PARA(t,m){for(let i=0;i<14;i++){const q=(t-m)*1.1-i*.06;if(q<0)continue;const x=540+(hash(i)-.5)*900,y=300+q*700+hash(i+4)*200;g.save();g.translate(x,y);g.rotate(Math.sin(q*6+i)*.7);rr(-52,-28,104,56,6,'#8fc08a',OL,5);el(0,0,15,15,'#e6f2d8',OL,3);g.restore()}}
function s11(t){const k=W2('k','müşteri')-.15,m=W2('k','mankenlermiş')-.1,u=t-SC[10][0];g.save();cam(540,lerp(920,880,ease(u/4.6)),lerp(1.0,1.1,ease(u/4.6)));market(t,1200,{koyu:.14});
 if(t>k)glow(540,800,900,'rgba(255,225,140,.8)',.5*cl((t-k)*3));const wk=t>m+.15&&t<m+.55;
 if(t>m)PARA(t,m);bust(540,770,1.45,{t,fem:1,hat:'can',hatc:'#8e2f55',top:'#c0507a',ts:'#8e2f55',look:[t>k?0:.6,0],smile:1,joy:t>m?1:0,blink:blk(t),tilt:t>m?.07:0});
 gcart(560,1790,1.5,{n:7,m:3,t});for(const q of[-1,1]){}
 const fl=cl((t-m)/.3),sx=Math.abs(Math.cos(fl*Math.PI)),on=fl>.5;if(t>k){const p=pop(t,k);g.save();g.translate(540,400);g.scale(p*Math.max(.04,sx),p);rr(-300,-92,600,184,24,on?'#d6453b':'#2f8f83',OL,13);yaz(on?'MANKEN':'MÜŞTERİ',0,5,140,'#fff');g.restore()}
g.restore();vig(.42)}
function yeniM(t,sc){g.fillStyle='#e9f1f2';g.fillRect(-900,-900,3000,2300);g.fillStyle='#cfdde0';g.fillRect(-900,-900,3000,1080);for(let i=-1;i<5;i++){const x=(((i*380-sc*.7)%1900)+1900)%1900-380;rr(x,70,260,34,8,'#fff',OL,6);glow(x+130,100,260,'rgba(255,255,255,.9)',.5)}
 const B=640;for(let b=0;b<4;b++){const x=(((b*B-sc)%(4*B))+4*B)%(4*B)-B-60;rr(x,300,600,930,14,'#f7fafb',OL,9);rr(x,300,600,92,14,['#2fa35f','#e07a2f','#3f7fc0','#c0507a'][b],OL,8);yaz(['MEYVE','EKMEK','SÜT','KAHVE'][b],x+300,348,62,'#fff','center',.1);for(let r=0;r<4;r++){const y=562+r*200;for(let k=0;k<7;k++)urunR(x+70+k*77,y,b*50+r*11+k+300);rr(x+10,y,580,22,4,'#c9d3da',OL,6)}}
 g.fillStyle=gr(0,1230,0,2000,'#dfe6ea','#a9b7c2');g.fillRect(-900,1230,3000,1500);pa('M-900 1230 L2100 1230',null,OL,8);for(let i=0;i<14;i++){const x=(((i*240-sc*1.2)%3360)+3360)%3360-900;pa(`M${x} 1234 L${x-260} 2000`,null,'rgba(90,110,130,.25)',6)}}
function s12(t){const k=W2('l','bu')-.2,o=W2('l','küçük')-.2,u=t-SC[11][0],L=D-SC[11][0];g.save();const sc=u*230;cam(540,lerp(930,905,ease(u/L)),lerp(1.1,1.0,ease(u/L)));yeniM(t,sc);
 if(t>o-.2){const q=pop(t,o-.1);glow(770,800,620,'rgba(255,205,100,.95)',.9*cl(q));if(q>0)kisi(775,1330,1.12*q,{...GO,t,top:'#4a4f6a',pant:'#363a52',smile:1,look:[-.6,.1],joy:t>W2('l','oyunla')-.1?1:0,arms:['yok',[165+Math.sin(t*11)*22,-610]],dirs:[1,1]})}
 const X=250;kisi(X,1480,1.22,{t,ph:t*6.5,fem:1,hc:'#3b2a22',top:'#3f7fc0',ts:'#2b5a8a',pant:'#3a4256',arkaKol:1,smile:.9,look:[t>o?.7:.4,t>o?-.5:0],blink:blk(t),arms:[[150,-380],[165,-392]],dirs:[-1,-1],krv:'#f4efe2'});
 ycart(X+515,1486,1.2,{t,a:t*8});g.save();g.translate(X,1480);g.scale(1.22,1.22);hand(182,-396,22);g.restore();g.restore();vig(.34)}
const XF=[1,2,3,7,10,11];
function init(d){D=d.D;for(const l of d.L){T[l.k]=l.s;E[l.k]=l.s+l.end;LN[l.k]=l}
 SC=[[0,s1],[T.b-.15,s2],[T.c-.15,s3],[T.d-.15,s4],[T.e-.1,s5],[T.f-.1,s6],[T.g-.18,s7],[T.h-.15,s8],[T.i-.1,s9],[T.j-.12,s10],[T.k-.2,s11],[T.l-.2,s12],[D,null]];
 for(const l of d.L){let cur=[];const fl=()=>{if(cur.length)CH.push(cur);cur=[]};l.w.forEach(([a,dd,w],i)=>{cur.push([l.s+a,l.s+a+dd,w]);const len=cur.reduce((s,x)=>s+x[2].length+1,0),nx=l.w[i+1];if(/[.!?:]$/.test(w)||/,$/.test(w)&&(len>7||!nx)||nx&&len+nx[2].length>17)fl()});fl()}
 CH.forEach((c,i)=>{c.s=c[0][0]-.05;c.e=Math.min(c[c.length-1][1]+.35,CH[i+1]?CH[i+1][0][0]-.05:99)})}
function drawCap(t){const c=CH.find(c=>t>=c.s&&t<c.e);if(!c)return;g.save();g.setTransform(1,0,0,1,0,0);let fs=86;g.font=`800 ${fs}px ${UI}`;const W_=c.map((x,i)=>i==c.length-1?x[2].replace(/[,]$/,''):x[2]);const sp=22,tw=()=>W_.reduce((s,w)=>s+g.measureText(w).width,0)+sp*(W_.length-1);while(tw()>960){fs-=2;g.font=`800 ${fs}px ${UI}`}
 const pop=1+.08*(1-pr(t,c.s,c.s+.13));g.translate(540,1560);g.scale(pop,pop);let x=-tw()/2;g.textAlign='left';g.lineJoin='round';W_.forEach((w,i)=>{const act=t>=c[i][0]-.03&&(i==c.length-1||t<c[i+1][0]-.03);g.shadowColor='rgba(0,0,0,.55)';g.shadowBlur=14;g.shadowOffsetY=6;g.strokeStyle='#120b10';g.lineWidth=18;g.strokeText(w,x,0);g.shadowColor='transparent';g.fillStyle=act?'#ffd23c':'#fff';g.fillText(w,x,0);x+=g.measureText(w).width+sp});g.restore()}
function scene(i,t){g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='source-over';g.fillStyle='#000';g.fillRect(0,0,W,H);SC[i][1](t)}
const buf=document.createElement('canvas');buf.width=W;buf.height=H;
function draw(t){let i=0;while(i<SC.length-2&&t>=SC[i+1][0])i++;const X=.35,k=(t-SC[i][0])/X;
 if(i>0&&XF.includes(i)&&k<1){scene(i-1,Math.min(t,SC[i][0]));buf.getContext('2d').drawImage(C,0,0);scene(i,t);g.save();g.setTransform(1,0,0,1,0,0);g.globalAlpha=1-ease(k);g.drawImage(buf,0,0);g.restore()}else scene(i,t);drawCap(t)}
function cover(){draw(1.6)}
