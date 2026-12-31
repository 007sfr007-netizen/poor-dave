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
const WARM='rgb(255,232,160)',NIGHT='#38437c';
/* ---------- forest ---------- */
function pine(x,y,h,c){g.fillStyle=c;for(let i=0;i<4;i++){const w=h*(.17+i*.062),yy=y-h+i*h*.2;g.beginPath();g.moveTo(x,yy);g.quadraticCurveTo(x+w*.35,yy+h*.2,x+w,yy+h*.33);g.quadraticCurveTo(x,yy+h*.38,x-w,yy+h*.33);g.quadraticCurveTo(x-w*.35,yy+h*.2,x,yy);g.fill()}g.beginPath();g.moveTo(x,y-h*.95);g.lineTo(x+h*.33,y+40);g.lineTo(x-h*.33,y+40);g.fill()}
function trunk(x,y,w,i,c='#8f6d50',cs='#6d4f39'){const p=pa(`M${x-w*.5} -900 C${x-w*.42} 200 ${x-w*.5} ${y-400} ${x-w*.62} ${y-120} C${x-w*.75} ${y-30} ${x-w*1.1} ${y} ${x-w*1.35} ${y+26} L${x+w*1.35} ${y+26} C${x+w*1.05} ${y} ${x+w*.75} ${y-40} ${x+w*.6} ${y-140} C${x+w*.48} ${y-420} ${x+w*.4} 200 ${x+w*.52} -900Z`,c,OL,7);
 clip(p,()=>{g.fillStyle=cs;g.globalAlpha=.55;g.beginPath();g.moveTo(x+w*.12,-900);g.bezierCurveTo(x+w*.2,400,x+w*.05,y-300,x+w*.35,y+40);g.lineTo(x+w*2,y+40);g.lineTo(x+w*2,-900);g.fill();g.globalAlpha=1;for(let k=0;k<16;k++){const yy=-300+k*(y+260)/16+hash(k+i)*40,xx=x+(hash(k*3+i)-.5)*w*.7;pa(`M${xx} ${yy} q${8-hash(k)*16} 40 ${2} ${70+hash(k+2)*50}`,null,cs,6)}})}
function tuft(x,y,s,c,t=0){for(let i=-2;i<=2;i++){const q=Math.sin(t*1.4+x)*4;pa(`M${x+i*9*s} ${y} Q${x+i*13*s+q} ${y-34*s} ${x+i*24*s+q*2} ${y-(62-Math.abs(i)*12)*s} Q${x+i*17*s+q} ${y-26*s} ${x+i*9*s+9*s} ${y}Z`,c)}}
function mush(x,y,s,c='#d0483c'){g.save();g.translate(x,y);g.scale(s,s);pa('M-22 0 C-16 -40 -18 -60 -20 -80 L20 -80 C18 -60 16 -40 22 0 Q0 10 -22 0Z','#f3e6cd',OL,6);const p=pa('M-86 -72 C-80 -150 80 -150 86 -72 C50 -54 -50 -54 -86 -72Z',c,OL,6);clip(p,()=>{for(const[a,b,r]of[[-46,-94,14],[-6,-118,17],[40,-96,15],[8,-78,9]])el(a,b,r*1.2,r,'#fff4e0');el(40,-60,70,20,'rgba(60,10,20,.2)')});g.restore()}
function forest(t,sc=0,o={}){g.fillStyle=gr(0,-300,0,1250,'#4a6cb0','#6f9ac4','#a9cfc9');g.fillRect(-900,-900,3000,3200);
 for(let i=0;i<70;i++){g.globalAlpha=.4+.6*Math.abs(Math.sin(t*.8+i*1.7));const r=1.6+hash(i+7)*3;el(hash(i)*1900-400,hash(i+90)*900-350,r,r,'#fff')}g.globalAlpha=1;
 for(let i=0;i<16;i++){const x=((i*150-sc*.12)%2400+2400)%2400-650;pine(x,1225,430+hash(i)*230,'#7aa9a8')}
 for(let i=0;i<13;i++){const x=((i*190+70-sc*.28)%2470+2470)%2470-680;pine(x,1290,540+hash(i+5)*280,'#548a7c')}
 g.fillStyle=gr(0,1200,0,1500,'#6ba06a','#5a8f56');g.beginPath();g.moveTo(-900,2700);for(let x=-900;x<=2100;x+=30)g.lineTo(x,1238+Math.sin((x+sc*.5)*.006)*24);g.lineTo(2100,2700);g.fill();
 if(!o.notrunk)for(let i=0;i<4;i++){const x=((i*700+60-sc*.6)%2800+2800)%2800-800;trunk(x,1340+i%2*30,120+hash(i+3)*46,i)}
 g.fillStyle=gr(0,1330,0,2050,'#6fa85f','#3f7046');g.beginPath();g.moveTo(-900,2800);for(let x=-900;x<=2100;x+=30)g.lineTo(x,1385+Math.sin((x+sc)*.005+1)*22);g.lineTo(2100,2800);g.fill();
 for(let i=0;i<30;i++){const x=((i*131-sc)%2600+2600)%2600-750,y=1410+hash(i)*500;tuft(x,y,.7+(y-1400)/600,i%2?'#4f8a4c':'#86bb6c',t)}
 for(let i=0;i<4;i++){const x=((i*640+350-sc)%2560+2560)%2560-700;mush(x,1450+i%2*60,.62,i%2?'#d99a3a':'#c9503f')}}
function leaves(){for(const s of[-1,1]){g.save();g.translate(540,0);g.scale(s,1);for(let i=0;i<7;i++){g.save();g.translate(620-hash(i)*90,-60+i*48);g.rotate(2.3+hash(i+2)*.7);pa('M0 0 C60 -70 190 -70 270 0 C190 70 60 70 0 0Z',i%2?'#3f7a4e':'#569a5c',OL,6);pa('M10 0 L240 0',null,'#2f5c3c',5);g.restore()}g.restore()}}
/* ---------- eyes ---------- */
function eyes(d,y,rx,ry,o){const{look=[0,0],blink=0,mood=0,ir='#3a2014',tear=0,lid=0}=o;for(const s of[-1,1]){const x=s*d,e=new Path2D();e.ellipse(x,y,rx,ry*(1-blink*.93)+.6,0,0,7);g.fillStyle='#fff';g.fill(e);g.strokeStyle=OL;g.lineWidth=5;g.stroke(e);
 clip(e,()=>{const X=x+look[0]*rx*.36,Y=y+look[1]*ry*.36;el(X,Y,rx*.68,ry*.7,ir);el(X,Y,rx*.4,ry*.42,'#100808');el(X-rx*.24,Y-ry*.28,rx*.2,ry*.2,'#fff');el(X+rx*.2,Y+ry*.24,rx*.1,ry*.1,'#fff');if(tear)el(x,y+ry,rx,ry*(.22+.18*tear),'rgba(190,225,255,.85)');if(lid){g.fillStyle=o.lc||'#8a5a44';g.fillRect(x-rx*1.2,y-ry*1.2,rx*2.4,ry*lid*1.6)}});
 // mood: -1 angry, +1 sad
 pa(`M${x-s*rx*.95} ${y-ry-14-mood*13} Q${x} ${y-ry-22} ${x+s*rx} ${y-ry-14+mood*11}`,null,o.bc||'#3a2420',10)}}
function mouthD(y,w,m,sm=0){if(m>.05){pa(`M${-w} ${y} Q0 ${y+w*.2} ${w} ${y} Q${w*.85} ${y+w*(.45+m)} 0 ${y+w*(.5+1.05*m)} Q${-w*.85} ${y+w*(.45+m)} ${-w} ${y}Z`,'#6b2523',OL,5);el(0,y+w*(.34+.75*m),w*.45,w*.24*m,'#e0736a')}else pa(`M${-w*.8} ${y} Q0 ${y+w*.75*sm} ${w*.8} ${y}`,null,OL,6)}
function drop(x,y,r){pa(`M${x} ${y-r*1.6} C${x-r} ${y} ${x-r*.8} ${y+r} ${x} ${y+r} C${x+r*.8} ${y+r} ${x+r} ${y} ${x} ${y-r*1.6}Z`,'#d6eeff','#7fa9c9',2)}
/* ---------- firefly, origin = head centre ---------- */
function bocek(o){const{t=0,lum=1,look=[0,0],blink=0,mood=.2,mouth=0,sm=.3,tear=0,fly=1,tilt=0,sweat=0,arms=0,lid=0}=o;g.save();g.rotate(tilt);
 const f=fly?Math.sin(t*46)*.32:-.25;for(const s of[-1,1]){g.save();g.translate(s*36,96);g.rotate(s*(-.15+f));g.globalAlpha=.62;pa(`M0 0 C${s*70} -120 ${s*230} -130 ${s*236} -46 C${s*230} 24 ${s*80} 44 0 0Z`,'#dff3f5',OL,5);pa(`M${s*20} -10 C${s*90} -60 ${s*160} -70 ${s*205} -50`,null,'#9fc4cc',4);g.restore()}
 for(const s of[-1,1]){g.save();g.translate(s*30,100);g.rotate(s*(fly?-.52:-.12));pa(`M0 -10 C${s*66} 6 ${s*74} 130 ${s*22} 190 C${s*-10} 150 ${s*-14} 50 0 -10Z`,'#a8412f',OL,6);pa(`M${s*18} 20 C${s*44} 50 ${s*46} 110 ${s*24} 150`,null,'#cf6a50',7);g.restore()}
 // abdomen (lamp)
 const c0=[118,104,84],c1=[255,240,120],cc=c0.map((v,i)=>Math.round(lerp(v,c1[i],cl(lum))));const ab=pa('M-50 118 C-72 190 -52 268 0 282 C52 268 72 190 50 118Z',`rgb(${cc})`,OL,6);clip(ab,()=>{for(let i=0;i<3;i++)pa(`M-70 ${166+i*36} Q0 ${186+i*36} 70 ${166+i*36}`,null,lum>.4?'rgba(214,150,30,.7)':'rgba(50,40,40,.45)',7);if(lum>.3)el(-14,190,16,34,`rgba(255,255,240,${.7*lum})`)});
 pa('M-46 84 C-58 130 -40 152 0 152 C40 152 58 130 46 84Z','#6d4636',OL,6);
 for(const s of[-1,1]){const y=arms?lerp(150,104,arms):150;limb(`M${s*42} 104 Q${s*78} ${y-6} ${s*(arms?46:70)} ${y+12}`,13,'#6d4636')}
 for(const s of[-1,1]){const w=Math.sin(t*3+s)*6,dr=(1-cl(lum))*30;pa(`M${s*30} -78 C${s*40} -130 ${s*70} ${-160+dr} ${s*96+w} ${-160+dr*1.6}`,null,OL,14);pa(`M${s*30} -78 C${s*40} -130 ${s*70} ${-160+dr} ${s*96+w} ${-160+dr*1.6}`,null,'#6d4636',6);el(s*98+w,-160+dr*1.6,14,14,lum>.4?'#ffe27a':'#8a7360',OL,5)}
 const h=pa('M-104 0 C-108 -74 -58 -104 0 -104 C58 -104 108 -74 104 0 C100 66 52 96 0 96 C-52 96 -100 66 -104 0Z','#8a5a44',OL,7);clip(h,()=>{pa('M-86 16 C-90 -56 -40 -70 0 -44 C40 -70 90 -56 86 16 C80 76 40 92 0 92 C-40 92 -80 76 -86 16Z','#f6d3a2');el(-62,44,22,13,'rgba(235,110,90,.4)');el(62,44,22,13,'rgba(235,110,90,.4)');el(-40,-84,40,14,'rgba(255,255,255,.18)',null,1,-.3)});
 eyes(40,0,31,36,{look,blink,mood,tear,lid,lc:'#e4b98a'});mouthD(58,20,mouth,sm);
 if(tear>.25){const q=cl((tear-.25)/.75);drop(-52,lerp(44,92,q),12)}
 if(sweat)for(let i=0;i<3;i++){const q=(t*1.0+i*.33)%1;g.globalAlpha=1-q;drop((i%2?1:-1)*(104+q*36),-50+q*70-i*8,11);g.globalAlpha=1}
 g.restore()}
const LMP=[0,200];
/* ---------- squirrel / owl / hedgehog, origin = feet ---------- */
function sincap(o){const{t=0,look=[0,0],blink=0,mood=0,mouth=0,back=0,sm=.4,arm=0,nut=0,tilt=0}=o;const b=Math.sin(t*3)*4+(o.walk?Math.abs(Math.sin(t*9))*16:0);g.save();el(0,4,110,16,'rgba(20,20,40,.35)');g.translate(0,-b);
 const w=Math.sin(t*2.4)*10,tail=()=>{pa(`M30 -40 C190 -10 230 -170 ${170+w} -290 C${140+w} -380 ${40+w} -400 ${40+w} -320 C${60+w} -330 ${96+w} -300 80 -240 C70 -190 30 -170 30 -40Z`,'#c9642c',OL,7);pa(`M70 -70 C170 -70 170 -190 ${130+w} -280 C${116+w} -322 ${90+w} -340 ${66+w} -340`,null,'#e8965a',18)};if(!back)tail();
 for(const s of[-1,1]){limb(`M${s*34} -50 L${s*40} -14`,36,'#b45724');el(s*46,-6,34,15,'#b45724',OL,6)}
 pa('M-70 -50 C-84 -160 -54 -214 0 -214 C54 -214 84 -160 70 -50 C46 -26 -46 -26 -70 -50Z','#d9763a',OL,7);if(!back)pa('M-40 -46 C-50 -130 -28 -178 0 -178 C28 -178 50 -130 40 -46 C22 -34 -22 -34 -40 -46Z','#fbe6c8');
 g.save();g.translate(0,-290);g.rotate(tilt+Math.sin(t*2)*.02);for(const s of[-1,1]){pa(`M${s*30} -70 C${s*34} -140 ${s*70} -160 ${s*84} -170 C${s*96} -130 ${s*96} -80 ${s*78} -44Z`,'#d9763a',OL,7);if(!back)pa(`M${s*48} -78 C${s*52} -116 ${s*70} -132 ${s*78} -140 C${s*84} -110 ${s*82} -84 ${s*72} -64Z`,'#7a3a22')}
 pa('M-102 0 C-104 -76 -56 -98 0 -98 C56 -98 104 -76 102 0 C104 58 60 88 0 88 C-60 88 -104 58 -102 0Z','#d9763a',OL,7);
 if(!back){pa('M-86 30 C-90 -10 -30 -6 0 18 C30 -6 90 -10 86 30 C78 70 40 84 0 84 C-40 84 -78 70 -86 30Z','#fbe6c8');eyes(44,-14,24,29,{look,blink,mood,bc:'#5c2a16'});el(0,22,13,10,OL);mouthD(42,22,mouth,sm);if(mouth>.05)rr(-9,43,18,13,3,'#fff',OL,3)}g.restore();
 if(back)tail();else{if(arm){limb(`M-58 -176 Q-110 -150 -104 ${-210+Math.sin(t*9)*6}`,28,'#d9763a');limb(`M58 -176 L118 -210 L${150+Math.sin(t*11)*6} -270`,28,'#d9763a')}else{limb('M-58 -170 Q-92 -110 -34 -112',28,'#d9763a');limb('M58 -170 Q92 -110 34 -112',28,'#d9763a')}
 if(nut){pa('M-28 -112 C-28 -70 -10 -56 0 -48 C10 -56 28 -70 28 -112Z','#b98146',OL,5);pa('M-34 -110 C-30 -140 30 -140 34 -110Z','#7a5230',OL,5)}}g.restore()}
function baykus(o){const{t=0,look=[0,0],blink=0,mood=0,mouth=0,back=0,wing=0,tilt=0}=o;const b=Math.sin(t*2.2)*4;g.save();g.translate(0,-b);
 for(const s of[-1,1]){if(wing){const f=Math.sin(t*10)*.5;g.save();g.translate(s*80,-200);g.rotate(s*(-.5+f));pa(`M0 -30 C${s*90} -70 ${s*220} -40 ${s*250} 40 C${s*190} 50 ${s*170} 80 ${s*130} 74 C${s*100} 100 ${s*60} 90 0 60Z`,'#7d624c',OL,7);g.restore()}
 if(!back)for(const k of[-16,0,16])pa(`M${s*44+k} -14 l0 26`,null,OL,20),pa(`M${s*44+k} -14 l0 26`,null,'#e0a03c',11)}
 pa('M-122 -170 C-130 -60 -80 -8 0 -8 C80 -8 130 -60 122 -170 C126 -300 80 -350 0 -350 C-80 -350 -126 -300 -122 -170Z','#8f7159',OL,7);
 if(!back){pa('M-74 -150 C-80 -60 -50 -26 0 -26 C50 -26 80 -60 74 -150Z','#e9d5b5');for(let r=0;r<3;r++)for(let i=-2;i<=2;i++)if(Math.abs(i)+r<4)pa(`M${i*28-11} ${-124+r*32} q11 16 22 0`,null,'#a98663',6)}else for(let r=0;r<5;r++)for(let i=-2;i<=2;i++)pa(`M${i*38-15} ${-280+r*50} q15 20 30 0`,null,'#6d5340',7);
 if(!wing)for(const s of[-1,1])pa(`M${s*108} -230 C${s*156} -160 ${s*140} -70 ${s*84} -36 C${s*96} -100 ${s*92} -160 ${s*108} -230Z`,'#7d624c',OL,7);
 g.save();g.translate(0,-262);g.rotate(tilt);for(const s of[-1,1])pa(`M${s*46} -72 L${s*112} -128 L${s*104} -30Z`,'#7d624c',OL,7);
 if(!back){for(const s of[-1,1])el(s*50,0,60,62,'#e9d5b5',OL,6);eyes(50,0,38,42,{look,blink,mood,ir:'#e8a020',bc:'#4a3426'});const m=mouth*20;pa(`M-17 24 Q0 10 17 24 L0 ${54}Z`,'#e0a03c',OL,5);if(m>1)pa(`M-13 ${40} L0 ${56+m*1.5} L13 ${40} L0 52Z`,'#a8542c',OL,5)}g.restore();g.restore()}
function dal(y){g.save();pa(`M-300 ${y+10} C200 ${y-20} 700 ${y+30} 1400 ${y-20} L1400 ${y+44} C700 ${y+90} 200 ${y+40} -300 ${y+70}Z`,'#8f6d50',OL,7);pa(`M-200 ${y+44} C200 ${y+14} 700 ${y+64} 1300 ${y+20}`,null,'#6d4f39',8);g.restore()}
function kirpi(o){const{t=0,back=0,look=[0,0],blink=0,mood=0,sm=.4}=o;const b=o.walk?Math.abs(Math.sin(t*8+1))*12:Math.sin(t*2.6)*3;g.save();el(0,4,120,16,'rgba(20,20,40,.35)');g.translate(0,-b);for(const s of[-1,1])el(s*44,-6,30,14,'#c79a72',OL,6);
 let d='';const n=26;for(let i=0;i<=n;i++){const a=Math.PI*(1.12-i/n*1.24*1)-0,A=-Math.PI*1.16+i/n*Math.PI*1.32,r=i%2?172:128;d+=(i?'L':'M')+(Math.cos(A)*r*.94)+' '+(-128+Math.sin(A)*r)}pa(d+'Z','#6d4f42',OL,7);pa('M-108 -120 C-116 -30 -60 -10 0 -10 C60 -10 116 -30 108 -120Z',back?'#6d4f42':'#e3bd94',OL,7);
 if(back)for(let i=0;i<22;i++){const x=(hash(i)-.5)*190,y=-40-hash(i+9)*190;pa(`M${x} ${y} l-7 -26 M${x+4} ${y} l12 -24`,null,'#4a342c',6)}
 else{pa('M-92 -110 C-90 -190 -30 -196 0 -170 C30 -196 90 -190 92 -110 C88 -50 40 -40 0 -40 C-40 -40 -88 -50 -92 -110Z','#f0d0a8',OL,6);g.save();g.translate(0,-112);eyes(38,-12,20,24,{look,blink,mood,bc:'#4a342c'});el(0,16,15,12,OL);mouthD(34,17,o.mouth||0,sm);g.restore()}g.restore()}
/* ---------- mole, origin = feet (or hole edge) ---------- */
function kostebek(o){const{t=0,mouth=0,sm=.5,tilt=0,reach=0,nose=0}=o;const F='#8c7f8c',FS='#565169',P='#f0a9a4';const b=Math.sin(t*2)*4;g.save();g.translate(0,-b);
 for(const s of[-1,1])el(s*50,-4,40,16,P,OL,6);
 pa('M-116 -20 C-140 -170 -110 -290 0 -290 C110 -290 140 -170 116 -20 C70 8 -70 8 -116 -20Z',F,OL,7);
 // vest
 pa('M-118 -30 C-134 -130 -116 -206 -86 -230 L-34 -200 L-26 -4 C-70 2 -100 -6 -118 -30Z','#a5603a',OL,6);pa('M118 -30 C134 -130 116 -206 86 -230 L34 -200 L26 -4 C70 2 100 -6 118 -30Z','#a5603a',OL,6);for(const y of[-140,-84])el(44,y,8,8,'#f0c860',OL,3);
 g.save();g.translate(0,-330);g.rotate(tilt);
 pa('M-124 10 C-128 -90 -66 -126 0 -126 C66 -126 128 -90 124 10 C118 84 56 108 0 108 C-56 108 -118 84 -124 10Z',F,OL,7);el(-46,-84,44,16,'rgba(255,255,255,.14)',null,1,-.4);
 for(const s of[-1,1]){pa(`M${s*30} -26 Q${s*52} -6 ${s*76} -22`,null,OL,9);pa(`M${s*26} -58 Q${s*52} -76 ${s*82} -54`,null,'#d9d5e6',14);pa(`M${s*26} -58 Q${s*52} -76 ${s*82} -54`,null,'#f4f1fa',8);el(s*80,28,24,14,'rgba(240,130,130,.35)')}
 // muzzle
 pa('M-62 34 C-66 -8 -30 -20 0 -20 C30 -20 66 -8 62 34 C56 74 26 84 0 84 C-26 84 -56 74 -62 34Z','#c3b5bb',OL,6);
 g.save();g.translate(0,62);mouthD(0,24,mouth,sm);g.restore();
 for(const s of[-1,1])for(let i=0;i<3;i++)pa(`M${s*46} ${22+i*12} L${s*112} ${10+i*20}`,null,'rgba(240,240,250,.7)',3);
 const n=Math.sin(t*15)*4*nose;el(n,2,30,24,P,OL,6);el(n-9,-6,8,5,'#fff');g.restore();
 // big digging hands
 const hd=(x,y,r,s)=>{g.save();g.translate(x,y);g.rotate(r);for(let i=-2;i<=2;i++)pa(`M${i*13} -20 L${i*19} -56`,null,OL,20),pa(`M${i*13} -20 L${i*19} -56`,null,'#fff0e4',10);el(0,0,38,34,P,OL,6);g.restore()};
 for(const s of[-1,1]){const R=s<0?0:reach;const X=lerp(s*128,s*210,R),Y=lerp(-96,-260,R);limb(`M${s*96} -196 Q${s*146} -160 ${X-s*8} ${Y}`,46,F);hd(X,Y,lerp(s*2.6,1.2,R),s)}
 g.restore()}
function mound(x,y,p,t,s=1){if(p<=0)return;g.save();g.translate(x,y);g.scale(s,s);const h=150*p;pa(`M-250 20 C-190 ${-h*.4} -130 ${-h} 0 ${-h} C130 ${-h} 190 ${-h*.4} 250 20 C120 50 -120 50 -250 20Z`,'#8a6244',OL,7);for(let i=0;i<14;i++){const a=(hash(i)-.5)*380,b=-h*(1-Math.pow(Math.abs(a)/230,1.6))*hash(i+4);el(a,b+10,14+hash(i+2)*14,10+hash(i)*8,i%2?'#6b4830':'#a87c58',OL,4)}g.restore()}
function clods(x,y,q){if(q<=0||q>=1)return;for(let i=0;i<18;i++){const a=-Math.PI*(.12+.76*hash(i)),v=420+420*hash(i+5);el(x+Math.cos(a)*v*q,y+Math.sin(a)*v*q+900*q*q,10+hash(i+2)*18,8+hash(i+3)*14,i%2?'#8a6244':'#6b4830',OL,4)}}
const spark=(x,y,t,n,r,a=1)=>{for(let i=0;i<n;i++){const k=(t*.5+hash(i))%1;g.globalAlpha=Math.sin(k*Math.PI)*a;el(x+(hash(i+3)-.5)*r*2,y+(hash(i+8)-.5)*r*1.4+k*70,3+hash(i)*4,3+hash(i)*4,'#fff3b0')}g.globalAlpha=1};
/* bug with its light: painted in-place */
function lit(x,y,s,o,extra=[],amb=NIGHT,R=760){const L=o.lum;dark(amb,[[x,y+150*s,R*(.5+.5*L),WARM,L],...extra]);}
function lamp(x,y,s,L,t){if(L<=0)return;glow(x,y+200*s,330*s+60,'rgba(255,225,110,.95)',.75*L);glow(x,y+200*s,900*s+100,'rgba(255,190,70,.5)',.42*L);spark(x,y+160*s,t,16,260*s+60,L)}
/* ---------- scenes ---------- */
function s1(t){const off=W2('a','söndü')+.1,hk=W2('a','herkes')-.1;let L=t<off?1-.32*Math.pow(Math.abs(Math.sin(t*9)),6)-.25*cl(t/off):Math.max(0,.5*(1-(t-off)/.3)*(Math.sin(t*60)>0?1:.4));const q=ease(t/5.2),af=pr(t,hk,hk+.35);
 g.save();cam(540,lerp(880,900,q),lerp(1.12,1.0,q)-0*af);forest(t,120,{notrunk:0});const y=700+Math.sin(t*2.2)*14+30*pr(t,off,off+.6);
 if(af>0){for(const[k,x,yy,s,ph]of[[0,175,1490,1.3,0],[1,905,1490,1.2,1],[2,545,1505,1.15,2]]){g.save();g.translate(x,lerp(yy+420,yy,af));g.scale(s,s);const o={t:t+ph,look:[(540-x)/500,-.95],mood:-1,blink:blk(t,ph),sm:-.6};[sincap,baykus,kirpi][k](o);g.restore()}}
 g.save();g.translate(540,y);g.scale(1.75,1.75);bocek({t,lum:L,look:af>.5?[Math.sin(t*4)*.7,.8]:[0,t<off?.1:.8],mood:1,sm:-.7,blink:blk(t),tilt:Math.sin(t*2)*.03,arms:af});g.restore();
 dark('#3d4884',[[540,y+330,900,WARM,L],[540,900,900,'#4a5188',.7*(1-L)]]);lamp(540,y,1.75,L,t);g.restore();vig(.6)}
function s2(t){const u=t-SC[1][0],L=1,sc=u*230;g.save();cam(540,900,lerp(.98,1.06,ease(u/4)));forest(t,sc);const x=620+Math.sin(u*1.7)*50,y=640+Math.sin(u*3.1)*34;
 [[kirpi,150,1490,.95,0],[sincap,420,1480,1.0,1]].forEach(([f,a,b,s,p])=>{g.save();g.translate(a+u*14,b);g.scale(s,s);f({t:t+p,walk:1,look:[.7,-.8],blink:blk(t,p),mood:.2,sm:.7});g.restore()});
 g.save();g.translate(x,y);g.scale(1.15,1.15);bocek({t,lum:1,look:[-.6,.5],mood:.1,sm:.9,blink:blk(t),tilt:.12});g.restore();
 dark(NIGHT,[[x,y+230,1050,WARM,1],[x-100,1500,700,'#a08a50',.8]]);
 g.save();g.globalCompositeOperation='screen';for(let i=1;i<26;i++){const p=u-i*.05;const X=x-i*26,Y=y+230+Math.sin(p*3.1)*34+Math.sin(i*.6+t*3)*14;g.globalAlpha=.6*(1-i/26);el(X,Y,9*(1-i/30),9*(1-i/30),'#ffe88a')}g.restore();lamp(x,y,1.15,1,t);g.restore();vig(.5)}
function s3(t){const o=t>=T.c2-.1,u=o?t-T.c2:t-T.c1;g.save();cam(540,900,lerp(1.0,1.07,cl(u/1.9)));if(!o){forest(t,900);const x=250+Math.sin(t*3)*16,y=430+Math.sin(t*4)*14;g.save();g.translate(640,1880);g.scale(2.35,2.35);sincap({t,mouth:tk(t,'c1'),look:[-.8,-.7],mood:-.5,blink:blk(t),arm:1,tilt:-.05});g.restore();g.save();g.translate(x,y);g.scale(.95,.95);bocek({t,lum:1,look:[.7,.7],mood:.7,sm:0,blink:blk(t,1)});g.restore();dark(NIGHT,[[x+60,y+190,1300,WARM,1]]);lamp(x,y,.95,1,t)}
 else{forest(t,2100,{notrunk:1});trunk(1010,1500,190,2);dal(1500);const x=860+Math.sin(t*3)*16,y=400+Math.sin(t*4)*14;g.save();g.translate(440,1520);g.scale(2.35,2.35);baykus({t,mouth:tk(t,'c2'),look:[.7,-.5],mood:-.7,blink:blk(t),tilt:Math.sin(t*4)*.05});g.restore();g.save();g.translate(x,y);g.scale(.95,.95);bocek({t,lum:1,look:[-.7,.7],mood:.9,sm:-.3,sweat:1});g.restore();dark(NIGHT,[[x-60,y+190,1300,WARM,1]]);lamp(x,y,.95,1,t)}g.restore();vig(.5)}
function s4(t){const cut=W2('d','Yorulduğunu')-.15,u=t-SC[3][0];g.save();if(t<cut){const L=cut-SC[3][0],P=[[190,820],[540,470],[880,800],[520,900]];const p=cl(u/L)*3,i=Math.min(2,Math.floor(p)),q=ease(p-i);const x=lerp(P[i][0],P[i+1][0],q),y=lerp(P[i][1],P[i+1][1],q)-Math.sin(q*Math.PI)*110;cam(540,920,1.0);forest(t,1500,{notrunk:1});trunk(-40,1420,170,1);trunk(1110,1420,170,3);
  dal(960);g.save();g.translate(540,970);g.scale(.95,.95);baykus({t,look:[(x-540)/400,(y-700)/400],mood:-.3,blink:blk(t)});g.restore();[[sincap,180,1490,1.15,0],[kirpi,880,1490,1.2,1]].forEach(([f,a,b,s,k])=>{g.save();g.translate(a,b);g.scale(s,s);f({t:t+k,look:[(x-a)/500,-.8],mood:-.3,arm:1,blink:blk(t,k)});g.restore()});
  g.save();g.translate(x,y);g.scale(.8,.8);bocek({t,lum:1,look:[0,.7],mood:.7,sm:0,sweat:1,tilt:(P[i+1][0]-P[i][0])/2600});g.restore();dark(NIGHT,[[x,y+160,980,WARM,1]]);lamp(x,y,.8,1,t)}
 else{const q=ease((t-cut)/2.8);cam(540,860,lerp(1.02,1.14,q));forest(t,1900);const y=700+Math.sin(t*1.8)*22,L=.72-.2*Math.pow(Math.abs(Math.sin(t*5)),8);g.save();g.translate(540,y);g.scale(1.9,1.9);bocek({t,lum:L,look:[.1,.6],mood:1,sm:-.2,sweat:1,lid:.34,blink:blk(t),tilt:Math.sin(t*1.8)*.05});g.restore();dark('#333d74',[[540,y+360,880,WARM,L]]);lamp(540,y,1.9,L,t)}g.restore();vig(.55)}
function s5(t){const u=t-SC[4][0],a=W2('e','ışığı')-.1,b=W2('e','söndü')+.05,L=t<a?.62:t<b?.55*(.35+.65*Math.abs(Math.sin((t-a)*5.2)))*(1-.35*(t-a)/(b-a)):Math.max(0,.3*(1-(t-b)/.7)),q=ease(u/6.5);g.save();cam(540,lerp(980,930,q),lerp(1.0,1.3,q));forest(t,2500);mush(540,1560,3.0,'#c9503f');const land=pr(t,SC[4][0],SC[4][0]+1.0),y=lerp(560,830,land);g.save();g.translate(540,y);g.scale(1.25,1.25);bocek({t,lum:L,fly:land<1,look:[0,t>b?.9:.5],mood:1,sm:-.6,lid:t<b?.35:.1,blink:t>a&&t<b?Math.max(0,Math.sin(t*5))*.5:blk(t),tilt:Math.sin(t*(t<b?9:1))*.03,arms:1});g.restore();
 dark(t<b?'#38437c':'#46528f',[[540,y+250,820,WARM,L],[540,900,820,'#4a5188',.5*pr(t,b,b+1)]]);lamp(540,y,1.25,L,t);
 if(t>b){const k=(t-b)/2;g.globalAlpha=.4*Math.max(0,1-k);for(let i=0;i<3;i++)el(540+Math.sin(t*2+i)*14,y+190-k*300-i*40,20+k*40,16+k*30,'#b9c2dd');g.globalAlpha=1}g.restore();vig(.62)}
function s6(t){const o=t>=T.f2-.08,u=o?t-T.f2:t-T.f1;g.save();cam(540,900,lerp(1.0,1.08,cl(u/2.2)));forest(t,o?900:2100,{notrunk:!o});if(!o){trunk(1010,1500,190,2);dal(1500);g.save();g.translate(480,1520);g.scale(2.45,2.45);baykus({t,mouth:tk(t,'f1'),look:[.3,.7],mood:-1,blink:blk(t),tilt:.07});g.restore()}else{const turn=u>1.55;g.save();g.translate(480,1880);g.scale(2.4,2.4);sincap({t,mouth:tk(t,'f2'),look:[.8,-.2],mood:-.6,blink:u>.3&&u<1.1?.55:0,arm:1,tilt:.08,back:0});g.restore()}
 dark('#4a5796',[[540,850,900,'#4a5188',.7]]);g.restore();vig(.6)}
function s7(t){const u=t-SC[6][0],L=SC[7][0]-SC[6][0],q=ease(u/L);g.save();cam(540,lerp(900,960,q),lerp(1.0,1.12,q));forest(t,300,{notrunk:1});trunk(-60,1420,170,1);trunk(1130,1420,180,3);glow(790,1130,480,'rgba(210,230,255,.6)',.6);
 const k=u/L;[[sincap,430,.62,0],[kirpi,640,.6,1]].forEach(([f,x,s,p])=>{const z=lerp(1.25,.45,Math.pow(cl(k*1.05),.7));g.save();g.translate(lerp(x+190,760+(x-540)*.35,k),lerp(1560,1270,Math.pow(k,.7)));g.scale(s*z*1.3,s*z*1.3);f({t:t+p,back:1,walk:1});g.restore()});g.save();g.translate(lerp(760,800,k),lerp(880,740,k));g.scale(lerp(.9,.3,k),lerp(.9,.3,k));baykus({t,back:1,wing:1});g.restore();
 mush(270,1950,3.2,'#c9503f');g.save();g.translate(270,1200);g.scale(1.1,1.1);bocek({t,lum:0,fly:0,look:[.85,-.15],mood:1,sm:-.7,blink:blk(t),tear:.15,arms:1});g.restore();
 dark('#46528f',[[790,1080,560,'#6b7ab0',.75],[270,1300,560,'#565c92',.8]]);g.restore();vig(.66)}
function s8(t){const u=t-SC[7][0],a=W2('h','toprak')-.2,b=W2('h','yaşlı')-.1,p=pr(t,a,b),up=ease(cl((t-b)/.6)),sh=t>a&&t<b+.3?7:0;g.save();const q=ease(u/5);cam(540+Math.sin(t*60)*sh,lerp(1000,930,q)+Math.cos(t*67)*sh,lerp(1.12,1.0,q));forest(t,300,{notrunk:1});trunk(1130,1420,180,3);
 mush(250,1690,2.3,'#c9503f');g.save();g.translate(250,1150);g.scale(.85,.85);bocek({t,lum:0,fly:0,look:t<a?[0,.8]:[.95,.4],mood:t<a?1:.6,sm:t<a?-.6:.05,blink:blk(t),mouth:t>a&&t<b+1?.35:0,arms:t<b?1:.4});g.restore();
 if(up>0){const cp=new Path2D();cp.rect(300,-200,900,1700);clip(cp,()=>{g.save();g.translate(730,lerp(2050,1565,up));g.scale(1.5,1.5);kostebek({t,nose:1,sm:.7,tilt:Math.sin(t*2.5)*.06});g.restore()})}
 mound(730,1580,p*.95,t,1.25);clods(730,1450,(t-b+.05)/.95);dark('#4d5a9c',[[640,1100,900,'#565c92',.75]]);g.restore();vig(.58)}
function s9(t){const u=t-SC[8][0],q=ease(u/3.9);g.save();cam(540,lerp(880,860,q),lerp(1.05,1.2,q));forest(t,300);mush(540,1950,3.9,'#c9503f');g.save();g.translate(540,820+Math.sin(t*2)*4);g.scale(2.0,2.0);bocek({t,lum:0,fly:0,look:[.7,lerp(-.3,.6,pr(t,W2('i','artık'),W2('i','artık')+.4))],mood:1,sm:-.6,mouth:tk(t,'i')*.6,blink:blk(t),tear:.2+.8*cl(u/3.2),arms:1});g.restore();dark('#4d5a9c',[[540,830,820,'#59609a',.8]]);g.restore();vig(.62)}
function s10(t){const w=W2('j','ben',1)-.25,u=t-SC[9][0];g.save();if(t<w){const q=ease(u/4.5);cam(540,900,lerp(1.0,1.1,q));forest(t,900);g.save();g.translate(540,1900);g.scale(2.5,2.5);kostebek({t,mouth:tk(t,'j')*.8,sm:.5,tilt:Math.sin(t*1.7)*.05,nose:.4});g.restore();dark('#4a5796',[[540,900,900,'#6a6a9c',.75]])}
 else{const q=ease((t-w)/3.2),L=.75*pr(t,E.j-.5,E.j+.9);cam(520,lerp(960,930,q),lerp(1.05,1.18,q));forest(t,300,{notrunk:1});trunk(1130,1420,180,3);mush(280,1700,2.5,'#c9503f');g.save();g.translate(740,1640);g.scale(1.62,1.62);g.scale(-1,1);kostebek({t,mouth:tk(t,'j')*.8,sm:1,reach:.62,tilt:.1});g.restore();const y=1090;g.save();g.translate(280,y);g.scale(1.05,1.05);bocek({t,lum:L,fly:0,look:[.9,-.1],mood:.8,sm:lerp(-.2,1,pr(t,E.j-.5,E.j)),blink:blk(t),tear:.2,arms:.6,tilt:.08});g.restore();
 dark('#4a5796',[[280,y+200,1100,WARM,L],[560,1000,900,'#6a6a9c',.7]]);lamp(280,y,1.05,L,t)}g.restore();vig(.55)}
/* ---------- today ---------- */
function oda(t,m){g.fillStyle=gr(0,0,0,1300,'#8fa7c4','#b9c4d4');g.fillRect(-300,-300,1700,1700);g.fillStyle='#8a5f45';g.fillRect(-300,1300,1700,1300);g.fillStyle='#6d4833';g.fillRect(-300,1290,1700,24);
 rr(80,250,340,450,10,'#6d412a',OL,7);g.fillStyle=gr(0,260,0,680,'#4a63a8','#b98aa8');g.fillRect(104,274,292,402);for(let i=0;i<14;i++)el(120+hash(i)*260,290+hash(i+4)*200,3,3,'#fff');for(let i=0;i<5;i++){g.fillStyle='#3a4272';g.fillRect(104+i*60,560-hash(i)*90,54,130+hash(i)*90);g.fillStyle='#ffcf80';g.fillRect(118+i*60,600,10,12);g.fillRect(136+i*60,632,10,12)}g.fillStyle='#6d412a';g.fillRect(243,274,14,402)}
function govde(o){const b=Math.sin(o.t*1.8)*3,top=o.top,ts=o.ts;pa(`M-300 1800 L-290 1000 C-280 330 -262 ${232+b} -170 ${196+b} C-110 ${176+b} -60 ${166+b} 0 ${166+b} C60 ${166+b} 110 ${176+b} 170 ${196+b} C262 ${232+b} 280 330 290 1000 L300 1800Z`,top,OL,6);pa(`M-62 ${160+b} Q0 ${226+b} 62 ${160+b}`,null,ts,16);head(o)}
const MSG=['Bana para lazım 🙏','Şu işi halleder misin?','Acil, arabanı alabilir miyim?','Bir iyilik istesem?'];
function s11(t){const u=t-SC[10][0];g.save();cam(540,880,lerp(1.0,1.08,ease(u/3.4)));oda(t);g.save();g.translate(540,900);g.scale(1.3,1.3);govde({t,top:'#4a5f8c',ts:'#33456b',look:[0,.9],sad:.7,blink:blk(t),tilt:.03});limb('M262 1000 L112 384',80,'#4a5f8c');g.save();g.translate(56,330);g.rotate(-.08);rr(-62,-112,124,212,18,'#23262f',OL,6);rr(-50,-98,100,184,10,'#cfe4ff');g.restore();hand(106,362,40,-.3);g.restore();
 dark('#4a5490',[[600,1330,760,'#b8c8ff',.85],[540,900,900,'#4a5080',.6]]);glow(610,1400,330,'rgba(170,200,255,.7)',.5);g.restore();vig(.5);
 MSG.forEach((m,i)=>{const a=T.k+.1+i*.62,p=pr(t,a,a+.22);if(!p)return;const y=170+i*112,left=i%2==0;g.save();g.globalAlpha=p;g.font=`700 42px ${UI}`;const w=g.measureText(m).width+64,x=left?70:1010-w;g.translate(x+w/2,y+42+(1-p)*50);g.scale(.8+.2*p,.8+.2*p);rr(-w/2,-44,w,88,34,i%2?'#e9f0ff':'#fff','#1b1c30',6);g.fillStyle='#1b1c30';g.textAlign='center';g.textBaseline='middle';g.fillText(m,0,3);g.textBaseline='alphabetic';el(w/2-6,-38,17,17,'#e0392f','#1b1c30',4);g.restore()})}
function insan(i,o){const P=[['#c9803a','#9c5f26',1],['#5a8a6a','#416a50',0],['#a85a6a','#83424f',1],['#4a6f9a','#345475',0]][i%4];govde(Object.assign({top:P[0],ts:P[1],fem:P[2]},o))}
function s12(t){const c=W2('l','söndüğü')-.2,u=t-SC[11][0];g.save();if(t<c){const q=ease(u/2.8);cam(540,900,lerp(1.1,1.0,q));oda(t);[[0,150,760,.92],[3,930,770,.92],[2,350,650,.8],[1,740,650,.8]].forEach(([i,x,y,s],k)=>{g.save();g.translate(x,y);g.scale(s,s);insan(i,{t:t+k,joy:1,mouth:Math.max(0,Math.sin(t*7+k*2))*.8+.15,look:[(540-x)/400,.2],blink:blk(t,k),sad:.25,tilt:Math.sin(t*3+k)*.05});g.restore()});g.save();g.translate(540,960);g.scale(1.25,1.25);govde({t,top:'#4a5f8c',ts:'#33456b',joy:t>SC[11][0]+.9?1:0,smile:1,look:[Math.sin(t*2)*.6,0],blink:blk(t),sad:.3});g.restore();dark('#a89a90',[[540,600,1100,WARM,.9]]);glow(540,250,800,'rgba(255,215,130,.8)',.5)}
 else{const op=pr(t,W2('l','kim')-.15,W2('l','kim')+.75),q=ease((t-c)/5);cam(540,lerp(920,900,q),lerp(1.0,1.1,q));oda(t);
  // door (right)
  rr(640,360,380,960,8,'#5a3a28',OL,8);g.fillStyle=gr(0,380,0,1300,'#fff0c0','#ffcf80');g.fillRect(668,388,324,916);
  const dw=lerp(324,56,op);if(op>.05){const cp=new Path2D();cp.rect(668,388,324,916);clip(cp,()=>{g.save();g.translate(lerp(560,832,op),850);g.scale(.8,.8);insan(1,{t,joy:op>.9?1:0,smile:1,look:[-.8,.4],blink:blk(t,1),sad:.4});limb('M-190 300 L-270 420 L-170 470',60,'#5a8a6a');hand(-160,470,32,0);cay(-160,430,1.15,t);g.restore()})}
  pa(`M992 388 L${992-dw} ${388+op*30} L${992-dw} ${1304+op*34} L992 1304Z`,'#a5714c',OL,7);if(op<.9)el(992-dw+34,860,13,13,'#e8c060',OL,4);
  // man on floor
  g.save();g.translate(330,1500);el(0,30,270,34,'rgba(20,20,40,.4)');limb('M60 -30 L190 -190 L230 0',84,'#39405c');limb('M-60 -30 L-190 -190 L-230 0',84,'#39405c');for(const s of[-1,1])pa(`M${s*230-52} 24 q52 -56 104 0 l0 16 l-104 0Z`,'#1c1514',OL);pa('M-130 0 C-150 -200 -130 -330 -80 -352 C-40 -366 40 -366 80 -352 C130 -330 150 -200 130 0Z','#4a5f8c',OL,7);for(const s of[-1,1]){limb(`M${s*108} -300 L${s*176} -190 L${s*60} -150`,58,'#4a5f8c');hand(s*52,-148,28,s*.4)}g.save();g.translate(0,-466);g.scale(1.05,1.05);const h=pr(t,W2('l','kim')+.5,W2('l','kim')+1.1);head({joy:t>E.l+.25?1:0,sad:lerp(1,.4,h),smile:h,look:[lerp(0,.95,h),lerp(.9,-.3,h)],blink:blk(t),tilt:lerp(.08,.0,h)});g.restore();g.restore();
  dark('#465090',[[850,820,lerp(120,1250,op),WARM,op],[330,1100,600,'#4c5488',.7]]);if(op>0){glow(840,820,900,'rgba(255,210,120,.6)',.5*op);const x=250+Math.sin(t*1.1)*110,y=470+Math.sin(t*1.9)*50;glow(x,y,90,'rgba(255,232,120,.95)',op);el(x,y,8,8,'#fffbd0')}}
 g.restore();vig(.5);const f=pr(t,D-.6,D-.05);if(f)tint('#000',f,'source-over')}
function cay(x,y,s,t){g.save();g.translate(x,y);g.scale(s,s);el(0,40,58,13,'#fff',OL,5);pa('M-26 -44 L26 -44 C18 -20 16 -6 24 32 L-24 32 C-16 -6 -18 -20 -26 -44Z','#c4481c',OL,5);g.globalAlpha=.5;for(let i=0;i<2;i++){const q=t*1.3+i*2;pa(`M${-9+i*18} -56 q${10*Math.sin(q)} -20 0 -40 q${-10*Math.sin(q)} -18 0 -34`,null,'#fff',6)}g.restore()}
function init(d){D=d.D;for(const l of d.L){T[l.k]=l.s;E[l.k]=l.s+l.end;LN[l.k]=l}
 SC=[[0,s1],[T.b-.25,s2],[T.c1-.12,s3],[T.d-.15,s4],[T.e-.3,s5],[T.f1-.12,s6],[T.g-.25,s7],[T.h-.25,s8],[T.i-.25,s9],[T.j-.25,s10],[T.k-.35,s11],[T.l-.3,s12],[D,null]];
 for(const l of d.L){let cur=[];const fl=()=>{if(cur.length)CH.push(cur);cur=[]};l.w.forEach(([a,dd,w],i)=>{cur.push([l.s+a,l.s+a+dd,w]);const len=cur.reduce((s,x)=>s+x[2].length+1,0),nx=l.w[i+1];if(/[,.!?:]$/.test(w)&&(len>7||!nx)||nx&&len+nx[2].length>17)fl()});fl()}
 CH.forEach((c,i)=>{c.s=c[0][0]-.05;c.e=Math.min(c[c.length-1][1]+.35,CH[i+1]?CH[i+1][0][0]-.05:99)})}
function drawCap(t){const c=CH.find(c=>t>=c.s&&t<c.e);if(!c)return;g.save();g.setTransform(1,0,0,1,0,0);let fs=86;g.font=`800 ${fs}px ${UI}`;const W_=c.map(x=>x[2].replace(/[,]$/,''));const sp=22,tw=()=>W_.reduce((s,w)=>s+g.measureText(w).width,0)+sp*(W_.length-1);while(tw()>960){fs-=2;g.font=`800 ${fs}px ${UI}`}
 const pop=1+.08*(1-pr(t,c.s,c.s+.13));g.translate(540,1560);g.scale(pop,pop);let x=-tw()/2;g.textAlign='left';g.lineJoin='round';W_.forEach((w,i)=>{const act=t>=c[i][0]-.03&&(i==c.length-1||t<c[i+1][0]-.03);g.shadowColor='rgba(0,0,0,.55)';g.shadowBlur=14;g.shadowOffsetY=6;g.strokeStyle='#120b10';g.lineWidth=18;g.strokeText(w,x,0);g.shadowColor='transparent';g.fillStyle=act?'#ffd23c':'#fff';g.fillText(w,x,0);x+=g.measureText(w).width+sp});g.restore()}
function scene(i,t){g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='source-over';g.fillStyle='#000';g.fillRect(0,0,W,H);SC[i][1](t)}
const buf=document.createElement('canvas');buf.width=W;buf.height=H;
function draw(t){let i=0;while(i<SC.length-2&&t>=SC[i+1][0])i++;const X=.35,k=(t-SC[i][0])/X;
 if(i>0&&[1,4,6,7,10,11].includes(i)&&k<1){scene(i-1,Math.min(t,SC[i][0]));buf.getContext('2d').drawImage(C,0,0);scene(i,t);g.save();g.setTransform(1,0,0,1,0,0);g.globalAlpha=1-ease(k);g.drawImage(buf,0,0);g.restore()}else scene(i,t);drawCap(t)}
function cover(){draw(.6)}
