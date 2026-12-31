const UI='Montserrat';const X=.3;let T={},E={},D=60,CH=[],SC=[];
const blk=(t,o=0)=>{const x=(t+.7+o)%3.3;return x<.16?Math.sin(x/.16*Math.PI):0};
const tk=(t,k)=>{const x=t-T[k];return x>0&&t<E[k]?.3+.7*Math.abs(Math.sin(x*12)*Math.cos(x*4.7)):0};
const hash=i=>{const s=Math.sin(i*127.1+3.7)*43758.5;return s-Math.floor(s)};
/* ---------- desert ---------- */
const SKY={day:['#5fb4d8','#bfe3e0','#ffe2a8'],dusk:['#3b2a63','#c2556a','#ffb066'],dark:['#1b1c3c','#54385f','#a85a5c']};
const GR={day:['#f0c078','#dda055','#c98842'],dusk:['#c98060','#a3604f','#7f4640'],dark:['#6e4a55','#573a48','#40293a']};
function desert(m,sc=0,t=0){const s=SKY[m],d=GR[m];g.fillStyle=gr(0,-200,0,1150,...s);g.fillRect(-700,-700,2600,2000);
 const sy=m=='day'?330:m=='dusk'?860:960;glow(760,sy,520,m=='day'?'rgba(255,250,210,.9)':'rgba(255,170,90,.8)',.8);el(760,sy,m=='day'?82:120,m=='day'?82:120,m=='day'?'#fff6cf':'#ffd08a');
 g.globalAlpha=m=='day'?.85:.35;for(let i=0;i<4;i++){const x=((i*430-sc*.08+t*6)%1900+1900)%1900-400,y=190+i%3*120;for(const[a,b,r]of[[0,0,54],[56,-20,62],[118,2,48],[60,18,70]])el(x+a,y+b,r*1.25,r*.62,m=='day'?'#fff':'#d98a8a')}g.globalAlpha=1;
 // far pyramids of rock
 g.fillStyle=m=='day'?'#d9a878':m=='dusk'?'#8d4a5c':'#4a3150';for(let i=0;i<7;i++){const x=((i*330-sc*.15)%2310+2310)%2310-600;g.beginPath();g.moveTo(x-190,1120);g.lineTo(x-60,890-hash(i)*90);g.lineTo(x+40,900-hash(i+5)*60);g.lineTo(x+200,1120);g.fill()}
 const dune=(y,a,k,c,sp)=>{g.fillStyle=c;g.beginPath();g.moveTo(-700,2600);for(let x=-700;x<=1900;x+=20){const u=x+sc*sp;g.lineTo(x,y+Math.sin(u*.0042+k)*a+Math.sin(u*.0098+k*2)*a*.3)}g.lineTo(1900,2600);g.fill()};
 dune(1080,46,1,d[0],.3);dune(1190,40,3.4,d[1],.55);
 // cacti / tents
 for(let i=0;i<4;i++){const x=((i*620+180-sc*.55)%2480+2480)%2480-600,y=1190+Math.sin((x+sc*.55)*.0042+3.4)*40;if(i%2){pa(`M${x-110} ${y+30} L${x} ${y-120} L${x+110} ${y+30}Z`,m=='day'?'#c4533f':'#6b2f3c',OL);pa(`M${x-22} ${y+30} L${x} ${y-60} L${x+22} ${y+30}Z`,'#3d2026',OL,4)}else{limb(`M${x} ${y+30} L${x} ${y-110}`,28,m=='day'?'#5f9a63':'#3f5550');limb(`M${x} ${y-30} L${x+42} ${y-40} L${x+42} ${y-86}`,20,m=='day'?'#5f9a63':'#3f5550')}}
 g.fillStyle=gr(0,1290,0,2100,d[1],d[2]);g.beginPath();g.rect(-700,1330,2600,1300);g.fill();dune(1318,10,5,d[1],1);
 for(let i=0;i<34;i++){const x=((i*173-sc)%2400+2400)%2400-650,y=1370+hash(i)*560;g.globalAlpha=.4;el(x,y,8+hash(i+9)*16,4+hash(i+2)*4,d[2]);g.globalAlpha=1}}
/* ---------- stone ---------- */
const SC_=['#9aa0a8','#8a8f99','#a79f95','#7f8791'];
function stone(x,y,r,i,rot=0,lab){g.save();g.translate(x,y);g.rotate(rot);const n=9;const P=[];for(let k=0;k<n;k++){const a=k/n*6.283,q=r*(.86+hash(i*9+k)*.24);P.push([Math.cos(a)*q*1.18,Math.sin(a)*q*.86])}const d='M'+P.map(p=>p.join(' ')).join('L')+'Z';const c=SC_[i%4];const p=pa(d,c,OL,6);clip(p,()=>{g.fillStyle='rgba(30,30,50,.24)';g.beginPath();g.ellipse(r*.25,r*.62,r*1.5,r*.7,-.2,0,7);g.fill();el(-r*.35,-r*.42,r*.6,r*.26,'rgba(255,255,255,.26)',null,1,-.3)});pa(`M${-r*.3} ${r*.1} l${r*.2} ${r*.18} l${r*.06} ${r*.2}`,null,'rgba(40,40,55,.5)',4);
 if(lab){g.rotate(-rot);g.font=`800 ${Math.min(r*.52,r*2.0/lab.length*1.5)}px ${UI}`;g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';g.strokeStyle='#2a2430';g.lineWidth=9;g.strokeText(lab,0,2);g.fillStyle='#fff';g.fillText(lab,0,2);g.textBaseline='alphabetic'}g.restore()}
// stack slots over board (relative)
const SL=[[-86,-50,56],[30,-52,60],[-30,-140,58],[80,-134,46],[-6,-226,50],[-92,-128,40],[44,-296,42],[-34,-306,36]];
/* ---------- camel facing right; origin ground under body ---------- */
function ik(hx,hy,fx,fy,l,dir){const dx=fx-hx,dy=fy-hy,d=Math.min(Math.hypot(dx,dy),2*l-1),a=Math.atan2(dy,dx),h=Math.sqrt(l*l-d*d/4);return[hx+Math.cos(a)*d/2-Math.sin(a)*h*dir,hy+Math.sin(a)*d/2+Math.cos(a)*h*dir]}
const CM='#d9a35f',CMd='#b98146',CMl='#ecc48a';
function camel(o){const{t=0,walk=0,down=0,sad=.3,look=[.4,.2],blink=0,mouth=0,n=0,shake=0,tear=0,neck=0,ph=0,drop=null,feather=0,sweat=0}=o;
 const by=lerp(-330,-128,down)+Math.sin(t*2)*3*(1-walk)+Math.abs(Math.sin(ph))*-7*walk+Math.sin(t*47)*shake*4,L=150;
 g.save();el(20,6,300,30,'rgba(50,20,20,.28)');
 const leg=(hx,dir,p,back)=>{const s=Math.sin(ph+p),lift=Math.max(0,Math.cos(ph+p))*36*walk;const fx=hx+s*62*walk+(down*(dir>0?-40:46))+Math.sin(t*53+p)*shake*3,fy=-12-lift;const hy=by+50;const k=ik(hx,hy,fx,fy,L,dir);limb(`M${hx} ${hy} L${k[0]} ${k[1]} L${fx} ${fy}`,back?40:46,back?CMd:CM);el(k[0],k[1],back?21:25,back?21:25,back?CMd:CM);el(fx+8,fy+2,30,16,back?'#7a5230':'#8d6238',OL,5)};
 leg(-150,-1,0,1);leg(150,1,Math.PI,1);
 // tail
 pa(`M-218 ${by-20} C-262 ${by+20} -246 ${by+70} ${-250+Math.sin(t*3)*12} ${by+118}`,null,OL,20);pa(`M-218 ${by-20} C-262 ${by+20} -246 ${by+70} ${-250+Math.sin(t*3)*12} ${by+118}`,null,CMd,11);el(-250+Math.sin(t*3)*12,by+126,13,22,'#6b4526',OL,4);
 // neck+head position
 const nd=down*150+neck,hx=lerp(330,372,down)+Math.sin(ph)*8*walk,hy=by-236+nd*1.05+Math.sin(t*2.1)*4;
 const nk=`M168 ${by-10} C250 ${by+66} 292 ${by-20} ${hx-34} ${hy+16}`;g.lineCap='round';pa(nk,null,OL,98);pa(nk,null,CM,86);
 g.save();g.globalAlpha=.5;pa(`M196 ${by+34} C262 ${by+74} 312 ${by-10} ${hx-20} ${hy+44}`,null,CMd,18);g.restore();
 // body with hump
 const bp=pa(`M-232 ${by+6} C-236 ${by-78} -150 ${by-96} -104 ${by-104} C-66 ${by-190} 58 ${by-194} 92 ${by-104} C150 ${by-98} 226 ${by-70} 228 ${by+8} C226 ${by+92} 120 ${by+104} 0 ${by+104} C-130 ${by+104} -226 ${by+90} -232 ${by+6}Z`,CM,OL,7);
 clip(bp,()=>{el(0,by+112,260,60,CMd);el(-30,by-150,90,34,CMl)});
 leg(-172,-1,Math.PI,0);leg(128,1,0,0);
 // thigh joins
 el(-172,by+44,54,62,CM);el(128,by+44,46,56,CM);pa(`M-222 ${by+58} Q-190 ${by+118} -128 ${by+92}`,null,CMd,5);
 // kilim
 const kp=pa(`M-128 ${by-98} C-70 ${by-196} 62 ${by-200} 116 ${by-98} L130 ${by+54} L-142 ${by+54}Z`,'#b23a3a',OL,6);clip(kp,()=>{for(let i=0;i<3;i++){g.fillStyle=['#f0b740','#2f6f78','#f3e3c0'][i];g.fillRect(-200,by-52+i*38,400,13)}g.fillStyle='#f3e3c0';for(let x=-150;x<150;x+=36){g.beginPath();g.moveTo(x,by+46);g.lineTo(x+18,by+24);g.lineTo(x+36,by+46);g.fill()}});
 for(let x=-138;x<132;x+=18)pa(`M${x} ${by+56} l${Math.sin(t*3+x)*3} 20`,null,'#f0b740',5);
 // board + ropes
 pa(`M-120 ${by-176} L-150 ${by+30} M116 ${by-176} L140 ${by+30}`,null,'#6b4526',8);rr(-150,by-194,300,24,8,'#8d6238',OL,6);
 const wob=Math.sin(t*(shake?21:2.4))*(.008+shake*.02)+Math.sin(ph)*.02*walk;g.save();g.translate(0,by-192);g.rotate(wob);
 for(let i=0;i<n;i++){const q=drop&&drop.i==i?1-Math.pow(1-cl(drop.p),2):1;const[x,y,r]=SL[i];if(o.fall){const f=cl(o.fall*1.5-i*.05);const dir=(i%2?1:-1),gx=x+dir*(230+hash(i)*150),gy=-by+192-by*0-by+0;const ty=(-by+190)-r*.6-2;const bx=lerp(x,gx,f),b=f<.72?lerp(y,ty,Math.pow(f/.72,2)):ty-Math.sin((f-.72)/.28*Math.PI)*34;stone(bx,b,r,i,dir*f*3.4)}else stone(x,y-(1-q)*420,r,i,Math.sin(i*5)*.2)}
 g.restore();
 if(feather){const top=n?SL[Math.min(n-1,6)]:[0,0,0];featherD(top[0]+10,by-192+top[1]-top[2]-10,.8,-.2)}
 // head
 g.save();g.translate(hx,hy);g.rotate((o.tilt||0)+down*.1);
 pa('M-40 -36 C-58 -76 -40 -92 -22 -58Z',CMd,OL,6);
 const hp=pa('M-62 20 C-70 -46 -10 -72 40 -52 C70 -42 88 -22 126 -18 C162 -12 166 34 134 48 C96 60 60 54 30 66 C-20 78 -54 66 -62 20Z',CM,OL,7);
 clip(hp,()=>{el(132,14,52,46,CMl);el(0,74,90,22,CMd)});
 pa('M-14 -56 C-30 -92 -58 -88 -54 -60 C-48 -40 -30 -38 -14 -56Z',CM,OL,6);pa('M-54 -48 C-40 -78 0 -86 26 -60 C6 -66 -20 -62 -40 -40Z','#8d6238',OL,5);
 el(140,2,7,5,OL);
 if(mouth>.05){pa(`M70 40 Q108 ${44} 146 26 Q142 ${44+34*mouth} 106 ${52+34*mouth} Q82 ${50+20*mouth} 70 40Z`,'#6b2523',OL,5)}else pa(`M74 ${44+sad*6} Q112 ${40-sad*4} 148 ${26+sad*8}`,null,OL,6);
 // eye
 const e=new Path2D();e.ellipse(38,-16,22,20*(1-blink*.93)+.5,0,0,7);g.fillStyle='#fff';g.fill(e);clip(e,()=>{el(38+look[0]*9,-16+look[1]*9,13,14,'#3a2014');el(33+look[0]*9,-22+look[1]*9,4.5,4.5,'#fff');g.fillStyle=CMd;g.fillRect(10,-40,60,6+sad*11);if(tear)el(38,4,22,7,'rgba(190,225,255,.8)')});
 g.strokeStyle=OL;g.lineWidth=6;g.beginPath();g.ellipse(38,-16,23,Math.max(3,20*(1-blink)),0,Math.PI,2*Math.PI);g.stroke();if(blink>.6)pa('M16 -14 Q38 -4 60 -14',null,OL,6);pa('M58 -26 l14 -9 M61 -18 l16 -3',null,OL,5);pa(`M14 ${-46+sad*4} Q38 ${-54-sad*2} 62 ${-44-sad*14}`,null,'#6b4526',10);
 if(tear>.2){const q=(tear-.2)/.8,ty=lerp(6,70,q);pa(`M34 6 Q30 ${ty/2} 32 ${ty}`,null,'rgba(210,235,255,.7)',5);pa(`M32 ${ty-14} C22 ${ty+4} 24 ${ty+15} 32 ${ty+15} C40 ${ty+15} 42 ${ty+4} 32 ${ty-14}Z`,'#d6eeff','#7fa9c9',2)}
 if(sweat)for(let i=0;i<3;i++){const q=(t*1.1+i*.33)%1;g.globalAlpha=1-q;pa(`M${-30-i*16-q*30} ${-70-i*8+q*60} q-9 14 0 19 q9 -5 0 -19Z`,'#bfe6ff','#5b93b5',3);g.globalAlpha=1}
 g.restore();g.restore()}
function featherD(x,y,s=1,r=0){g.save();g.translate(x,y);g.rotate(r);g.scale(s,s);pa('M-74 14 C-40 -30 30 -44 84 -20 C50 14 -20 34 -74 14Z','#fffdf6',OL,5);pa('M-104 24 C-50 8 20 -6 78 -18',null,'#c9b9a0',5);pa('M-20 2 l14 -20 M10 -5 l14 -18 M-30 5 l10 14 M6 -2 l14 12',null,'#ddd0bb',4);g.restore()}
/* ---------- critters (front, upright) origin = feet ---------- */
const KC={fox:['#e8772e','#c55a1c','#fff3e0'],goat:['#f1ece2','#cfc6b6','#fffaf0'],monkey:['#8b5a3a','#6d4229','#e9b98c']};
function critter(k,o){const[a,b,c]=KC[k],{t=0,mouth=0,laugh=0,look=[0,0],blink=0,hold=-1,arm=0,ph=0}=o;const bob=Math.abs(Math.sin(t*(laugh?11:2.5)+ph))*(laugh?14:4);
 g.save();el(0,4,96,15,'rgba(50,20,20,.28)');g.scale(1,1+bob*.0008);
 if(k=='fox'){const s=Math.sin(t*3)*8;pa(`M54 -60 C150 -40 ${176+s} -140 ${140+s} -216 C${116+s} -170 90 -130 40 -120Z`,a,OL,6);pa(`M${166+s} -150 C${168+s} -190 ${152+s} -206 ${140+s} -216 C${128+s} -190 ${126+s} -178 ${122+s} -168Z`,c,OL,4)}
 if(k=='monkey'){pa(`M50 -50 C150 -20 160 -140 110 -150 C84 -152 84 -118 104 -116`,null,OL,24);pa(`M50 -50 C150 -20 160 -140 110 -150 C84 -152 84 -118 104 -116`,null,a,14)}
 for(const s of[-1,1]){limb(`M${s*34} -70 L${s*38} -16`,38,b);el(s*44,-8,32,15,k=='goat'?'#4b3b36':b,OL,5)}
 pa(`M-74 -60 C-84 -180 -50 -226 0 -226 C50 -226 84 -180 74 -60 C50 -36 -50 -36 -74 -60Z`,a,OL,6);pa('M-40 -56 C-48 -150 -28 -190 0 -190 C28 -190 48 -150 40 -56 C24 -46 -24 -46 -40 -56Z',c);
 // scarf
 pa('M-58 -218 C-30 -190 30 -190 58 -218 L52 -190 C24 -168 -24 -168 -52 -190Z',k=='fox'?'#2f6f78':k=='goat'?'#7a4b9c':'#d9a92e',OL,5);
 g.save();g.translate(0,-292-bob);g.rotate(laugh?Math.sin(t*9+ph)*.09:(o.tilt||0));
 if(k=='fox'){for(const s of[-1,1]){pa(`M${s*30} -66 L${s*92} -138 L${s*96} -34Z`,a,OL,6);pa(`M${s*50} -70 L${s*82} -112 L${s*84} -50Z`,'#4a2a22')}pa('M-100 -20 C-90 -92 90 -92 100 -20 C96 34 44 74 0 78 C-44 74 -96 34 -100 -20Z',a,OL,6);pa('M-96 -4 C-60 4 -30 14 0 40 C30 14 60 4 96 -4 C88 40 40 74 0 76 C-40 74 -88 40 -96 -4Z',c)}
 if(k=='goat'){for(const s of[-1,1]){pa(`M${s*26} -74 C${s*30} -130 ${s*70} -150 ${s*92} -138 C${s*66} -124 ${s*58} -96 ${s*56} -64Z`,'#a08a6a',OL,6);pa(`M${s*78} -26 C${s*130} -40 ${s*150} -8 ${s*138} 6 C${s*112} 12 ${s*92} 4 ${s*78} -6Z`,b,OL,6)}pa('M-84 -30 C-80 -96 80 -96 84 -30 C80 20 56 78 0 82 C-56 78 -80 20 -84 -30Z',a,OL,6);pa('M-20 78 C-16 120 -4 134 0 140 C6 130 18 116 20 78Z',c,OL,5);el(0,44,44,34,'#e8c9b4')}
 if(k=='monkey'){for(const s of[-1,1]){el(s*92,-14,34,36,a,OL,6);el(s*92,-14,19,21,c)}el(0,-10,92,88,a,OL,6);pa('M-66 -26 C-60 -66 -8 -62 0 -40 C8 -62 60 -66 66 -26 C70 6 58 20 58 34 C50 72 -50 72 -58 34 C-58 20 -70 6 -66 -26Z',c)}
 const ey=-16;for(const s of[-1,1]){const x=s*36;if(laugh){pa(`M${x-18} ${ey+6} Q${x} ${ey-18} ${x+18} ${ey+6}`,null,OL,8)}else{const e=new Path2D();e.ellipse(x,ey,18,20*(1-blink*.93)+.5,0,0,7);g.fillStyle='#fff';g.fill(e);g.strokeStyle=OL;g.lineWidth=4;g.stroke(e);clip(e,()=>{el(x+look[0]*7,ey+look[1]*8,11,12,'#2c1a14');el(x+look[0]*7-4,ey+look[1]*8-5,3.6,3.6,'#fff')});pa(`M${x-s*20} ${ey-26} L${x+s*20} ${ey-34}`,null,b=='#cfc6b6'?'#6b5d50':'#3a1f18',9)}}
 if(k=='monkey'){el(-7,14,4,5,OL);el(7,14,4,5,OL)}else el(0,k=='fox'?36:28,k=='fox'?17:15,11,OL);
 const my=k=='goat'?52:k=='fox'?52:34,m=Math.max(mouth,laugh?.75+.25*Math.sin(t*14+ph):0);if(m>.05){pa(`M-28 ${my} Q0 ${my+8} 28 ${my} Q24 ${my+14+30*m} 0 ${my+16+32*m} Q-24 ${my+14+30*m} -28 ${my}Z`,'#6b2523',OL,5);el(0,my+12+22*m,13,7*m,'#e0736a')}else pa(`M-26 ${my} Q0 ${my+18} 28 ${my-4}`,null,OL,6);g.restore();
 // arms
 if(hold>=0){const y=lerp(-150,-400,arm);limb(`M-62 -170 Q-100 ${y+40} -46 ${y+20}`,30,b);limb(`M62 -170 Q100 ${y+40} 46 ${y+20}`,30,b);if(!o.empty)stone(0,y,64,hold)}
 else if(laugh){limb(`M-62 -170 Q-104 -120 -30 -110`,30,b);limb(`M62 -170 L128 -210 L${168+Math.sin(t*12)*5} -226`,30,b)}
 else{limb('M-62 -170 L-86 -96',30,b);limb('M62 -170 L86 -96',30,b)}
 g.restore()}
function dust(x,y,p,s=1){if(p<=0||p>=1)return;g.save();g.globalAlpha=.8*(1-p);for(let i=0;i<14;i++){const d=(i/13-.5)*2;el(x+d*(160+380*p)*s,y-hash(i)*130*p*s,(44+80*p*hash(i+3))*s,(36+60*p*hash(i+3))*s,i%2?'#e8c79a':'#d6ad7c')}g.restore()}
/* ---------- scenes ---------- */
function s1(t){const u=t;g.save();cam(560,lerp(800,780,ease(u/6)),lerp(1.05,1.16,ease(u/6)));desert('dusk',0,t);g.save();g.translate(330,1500);g.scale(1.25,1.25);camel({t,n:7,sad:.7,look:[.2,lerp(-.8,.3,ease(u/3))],blink:blk(t),neck:30,shake:.25});g.restore();
 const p=cl(u/3.3);featherD(720+Math.sin(u*2.4)*150*(1-p*.5),lerp(120,470,p),1.5,Math.sin(u*2.4+1)*.5);glow(700,860,700,'rgba(255,150,80,.35)',.6);vig(.6);g.restore()}
function s2(t){const u=t-SC[1][0];g.save();cam(540,860,lerp(1.0,1.1,ease(u/5)));const sc=u*190;desert('day',sc,t);g.save();g.translate(420,1500);g.scale(1.1,1.1);camel({t,walk:1,ph:u*4.6,n:3,sad:.25,look:[.6,.1],blink:blk(t)});g.restore();
 for(let i=0;i<6;i++){const q=(u*1.3+i/6)%1;g.globalAlpha=.4*(1-q);el(230-q*240-i*10,1500-q*50,26+44*q,18+26*q,'#eed2a4');g.globalAlpha=1}tint('#fff1d0',.2);vig(.4);g.restore()}
function s3(t){const a=SC[2][0],u=t-a,L=SC[3][0]-a;g.save();cam(560,820,1.0);desert('day',900,t);
 const N=[.13,.41,.69].map(x=>x*L);let n=3,dr=null;N.forEach((q,i)=>{if(u>q){n=4+i;dr={i:3+i,p:(u-q)/.32}}});const hit=N.some(q=>u>q+.3&&u<q+.55)?1:0;
 g.save();g.translate(400,1510+hit*7);g.scale(1.12,1.12);camel({t,n,drop:dr,sad:.45+.1*n/3,look:[.5,-.2],blink:blk(t),shake:hit*.8,neck:n*7-20});g.restore();
 ['fox','goat','monkey'].forEach((k,i)=>{const q=u-N[i]+.55;if(q<-.1)return;const x=lerp(1350,860,ease(q/.4)-ease((q-1.0)/.4));if(q>1.45)return;g.save();g.translate(x,1690);g.scale(1.45,1.45);critter(k,{t:t+i,hold:i,arm:ease((q-.25)/.3),empty:q>.55,look:[-.8,-.5]});g.restore()});tint('#fff1d0',.2);vig(.4);g.restore()}
function s4(t){const i=t<T.e2-.1?0:t<T.e3-.1?1:2,k=['fox','goat','monkey'][i],ln=['e1','e2','e3'][i],u=t-T[ln]+.1;g.save();cam(540,860,lerp(1.0,1.07,cl(u/1.4)));desert('day',300+i*700,t);g.save();g.filter='none';g.translate(-170,1700);g.scale(1.7,1.7);g.globalAlpha=1;camel({t,n:4+i,sad:.7,look:[.7,.3],neck:20});g.restore();
 g.save();g.translate(690,1840);g.scale(2.35,2.35);critter(k,{t,mouth:tk(t,ln),look:[-.7,0],blink:blk(t,i),hold:i+1,arm:.03,tilt:Math.sin(t*5)*.05});g.restore();tint('#fff1d0',.2);vig(.45);g.restore()}
function s5(t){const u=t-SC[4][0],L=SC[5][0]-SC[4][0],h=E.f-T.f;g.save();if(u<L*.38){cam(400,1340,lerp(1.5,1.62,u/2));desert('dusk',500,t);g.save();g.translate(400,1560);g.scale(1.25,1.25);camel({t,n:7,sad:.9,shake:1,look:[.3,.8]});g.restore()}else{const q=u-L*.38;cam(690,860,lerp(1.45,1.6,ease(q/3)));desert('dusk',500,t);g.save();g.translate(330,1500);g.scale(1.25,1.25);camel({t,n:7,sad:1,shake:.45,look:[Math.sin(q*1.4)*.9,-.1],blink:blk(t),sweat:1,neck:20});g.restore()}vig(.6);g.restore()}
function s6(t){const land=E.g+.15,col=T.h+.25,u=t-SC[5][0];const c=cl((t-col)/.42),sh=t>col+.3&&t<col+.95?(1-(t-col-.3)/.65)*22:0;g.save();const q=ease(u/(col-SC[5][0]));cam(530+60*ease((t-col)/.6)+Math.sin(t*70)*sh,lerp(760,900,q)+Math.cos(t*83)*sh,lerp(1.0,1.12,q));desert('dusk',500,t);
 const dn=Math.pow(c,2),f=cl((t-col-.1)/1.0);g.save();g.translate(430,1500);g.scale(1.12,1.12);camel({t,n:7,down:dn,sad:1,shake:t<col?.5:0,look:[-.4,t<land?-.9:.5],blink:c>.5?1:t>land?blk(t):0,neck:20,fall:f>0?f:0,feather:t>=land&&t<col});g.restore();
 const top=[430+1.12*54,1500+1.12*(-330-192-226-50-90)];if(t<land){const p=ease(cl((t-SC[5][0])/(land-SC[5][0])));featherD(lerp(820,top[0],p)+Math.sin(p*13)*120*(1-p),lerp(20,top[1]+20,p),.95,Math.sin(p*13+1)*.5*(1-p)-.2*p)}
 if(t>col+.1){const p=cl((t-col-.1)/2);featherD(520+Math.sin(p*9)*130,lerp(560,1080,p),.95,Math.sin(p*9)*.5)}
 dust(430,1510,(t-col-.28)/1.5);vig(.62);g.restore()}
function s7(t){const u=t-SC[6][0],j=t>=T.j1-.1;g.save();if(!j){cam(540,900,lerp(1.0,1.06,u/2));desert('dusk',500,t);g.save();g.translate(430,1480);g.scale(1.05,1.05);camel({t,n:0,down:1,sad:1,look:[.2,.8],blink:blk(t)});g.restore();for(let i=0;i<4;i++)stone([80,240,900,760][i],[1560,1610,1500,1560][i],[56,44,60,40][i],i,i);
  [['fox',170,1690],['monkey',820,1700],['goat',500,1770]].forEach(([k,x,y],i)=>{g.save();g.translate(x,y);g.scale(1.15,1.15);critter(k,{t,laugh:1,ph:i*2});g.restore()})}
 else{const i=t<T.j2-.07?0:t<T.j3-.07?1:2,k=['fox','goat','monkey'][i],ln=['j1','j2','j3'][i],q=t-T[ln];cam(540,860,lerp(1.02,1.12,cl(q/1.3)));desert('dusk',900+i*600,t);[['goat','monkey'],['monkey','fox'],['fox','goat']][i].forEach((z,m)=>{g.save();g.translate(m?930:150,1560);g.scale(1.35,1.35);critter(z,{t:t+m,laugh:1,ph:m*2});g.restore()});g.save();g.translate(530,1930);g.scale(2.6,2.6);critter(k,{t,mouth:tk(t,ln),look:[0,.6],blink:0,tilt:Math.sin(t*6)*.07});g.restore()}vig(.55);g.restore()}
function s8(t){const u=t-SC[7][0],L=SC[8][0]-SC[7][0];g.save();const q=ease(u/L);cam(lerp(640,700,q),lerp(1010,1000,q),lerp(1.35,1.75,q));desert('dark',500,t);
 g.save();g.translate(300,1430);g.scale(1.25,1.25);const up=pr(u,.1,.9);camel({t,n:0,down:1,sad:1,neck:lerp(0,-70,up),mouth:tk(t,'k')*.8,look:[.5,lerp(.8,-.2,up)],blink:blk(t),tear:cl((t-T.k-1.6)/2.6)});g.restore();for(let i=0;i<3;i++)stone([930,120,1000][i],[1450,1500,1540][i],[70,60,48][i],i,i);
 glow(760,960,800,'rgba(255,150,90,.4)',.55);vig(.72);g.restore()}
function room2(t,m){g.fillStyle=gr(0,0,0,1300,m?'#3f5873':'#d8b48c',m?'#6c859c':'#ecd2ac');g.fillRect(-300,-300,1700,1700);g.fillStyle=m?'#33475d':'#b98a62';g.fillRect(-300,1240,1700,1200);
 rr(90,240,330,420,10,'#6d412a',OL,7);g.fillStyle=gr(0,260,0,640,'#1d2550','#b5607a');g.fillRect(112,262,286,376);for(let i=0;i<5;i++){g.fillStyle='#20233f';g.fillRect(112+i*58,520-hash(i)*90,52,120+hash(i)*90);g.fillStyle='#ffcf80';g.fillRect(126+i*58,560,10,12);g.fillRect(142+i*58,590,10,12)}g.fillStyle='#6d412a';g.fillRect(248,262,14,376);
 rr(640,300,330,16,4,'#6d412a',OL,5);[['#b23a3a',90],['#2f6f78',110],['#e0b25a',80],['#5a7966',100],['#7a4b9c',94]].forEach(([c,h],i)=>rr(660+i*36,300-h,32,h,3,c,OL,4));el(900,262,34,40,'#5f9a63',OL,5);rr(872,280,56,22,4,'#b5653f',OL,4)}
function bust(o){const b=Math.sin(o.t*1.8)*3,top=o.top,ts=o.ts;pa(`M-290 1000 C-280 330 -262 ${232+b} -170 ${196+b} C-110 ${176+b} -60 ${166+b} 0 ${166+b} C60 ${166+b} 110 ${176+b} 170 ${196+b} C262 ${232+b} 280 330 290 1000Z`,top,OL,6);pa(`M-62 ${160+b} Q0 ${226+b} 62 ${160+b}`,null,ts,16);pa('M-176 360 Q-160 440 -170 620 M176 360 Q160 440 170 620',null,ts,7);head(o)}
function s9(t){const w=t>=T.m-.12,u=t-SC[8][0];g.save();if(!w){const bo=BO,p=cl((t-bo)/.15),sh=p*Math.max(0,1-(t-bo)/1.2)*12;cam(540+Math.sin(t*75)*sh,860+Math.cos(t*81)*sh,lerp(1.0,1.05,u/3)+p*.16);room2(t,0);g.save();g.translate(540,760);g.scale(1.5,1.5);bust({t,top:'#3d6a72',ts:'#2b4f56',mouth:p?.7+.3*Math.sin(t*22):0,sad:lerp(.55,-.9,p),look:p?[.8,0]:[.1,.7],blink:p?0:blk(t)});g.restore();
  if(p){g.save();g.globalAlpha=p;for(let i=0;i<9;i++){const a=-Math.PI+i*Math.PI/8,r=300+Math.sin(t*20+i)*14;pa(`M${540+Math.cos(a)*r} ${720+Math.sin(a)*r} L${540+Math.cos(a)*(r+80)} ${720+Math.sin(a)*(r+80)}`,null,'#d8412f',12)}g.restore();tint('#ff5a3c',.14*p,'source-over')}}
 else{const q=t-T.m;cam(540,860,lerp(1.02,1.1,q/2));room2(t,1);g.save();g.translate(540,760);g.scale(1.5,1.5);bust({t,fem:1,top:'#c98a3a',ts:'#a06a26',mouth:tk(t,'m'),sad:.35,look:[-.6,0],blink:blk(t),tilt:.06});g.restore()}vig(.5);g.restore()}
const LB=['KİRA','BORÇ','İŞ','AİLE','KAYGI','SUSTUKLARI'];
function street(t,sc=0){g.fillStyle=gr(0,-200,0,1300,'#0f1533','#2f2f5e','#6e4a72');g.fillRect(-400,-400,1900,1800);for(let i=0;i<40;i++){g.globalAlpha=.3+.5*Math.abs(Math.sin(t+i));el(hash(i)*1300-100,hash(i+50)*600-100,2.6,2.6,'#fff')}g.globalAlpha=1;
 for(let i=0;i<8;i++){const x=-200+i*190,h=420+hash(i)*360;g.fillStyle=i%2?'#1c1f44':'#232752';g.fillRect(x,1300-h,176,h);for(let r=0;r<h/80-1;r++)for(let q=0;q<3;q++)if(hash(i*31+r*7+q)>.45){g.fillStyle='#ffcf80';g.globalAlpha=.75;g.fillRect(x+22+q*50,1300-h+30+r*76,26,34);g.globalAlpha=1}}
 g.fillStyle='#3a3558';g.fillRect(-400,1300,1900,900);g.fillStyle='#4c466e';g.fillRect(-400,1300,1900,26);for(const x of[90,990]){limb(`M${x} 1330 L${x} 560`,14,'#2a2745');rr(x-40,520,80,46,12,'#ffdf9a',OL,5);glow(x,545,360,'rgba(255,205,120,.7)',.6)}}
function man(t,o){const b=Math.sin(t*2)*3;const{lift=0,happy=0}=o;const bend=lerp(30,0,lift);
 const S=[[-215,-800,126,0],[215,-795,128,1],[0,-985,130,2],[-215,-985,92,3],[215,-980,94,4],[0,-1185,128,5]];
 S.forEach(([x,y,r,i])=>{const top=i==5,up=top?lift*110:0;stone(x+Math.sin(t*3+i)*3*(1-lift)+(top?lift*240:0),y+bend+b-up,r,i,Math.sin(i*7)*.08,LB[i])});
 el(0,8,190,24,'rgba(0,0,10,.4)');for(const s of[-1,1]){limb(`M${s*46} -330 L${s*(70-lift*14)} -170 L${s*52} -20`,78,'#2d3140');pa(`M${s*56-50} 2 q50 -50 100 0 l0 18 l-100 0Z`,'#1c1514',OL)}
 pa(`M-130 -300 C-146 -520 -140 -600 -96 ${-640+bend+b} C-50 ${-664+bend+b} 50 ${-664+bend+b} 96 ${-640+bend+b} C140 -600 146 -520 130 -300Z`,'#3d6a72',OL,6);for(const s of[-1,1])pa(`M${s*88} ${-640+bend+b} Q${s*70} -500 ${s*96} -380`,null,'#8d6238',20);
 for(const s of[-1,1]){limb(`M${s*112} ${-590+bend} L${s*176} -470 L${s*86} ${-560+bend}`,56,'#3d6a72');hand(s*82,-566+bend,28,s*.4)}
 g.save();g.translate(0,-772+bend*1.6+b);g.scale(1.02,1.02);head({sad:lerp(1,.15,happy),smile:happy,look:[happy*.7,lerp(.8,-.2,happy)],blink:blk(t),tilt:lerp(.09,-.04,happy)});g.restore()}
function s10(t){const u=t-SC[9][0],L=SC[10][0]-SC[9][0];g.save();const q=ease(u/L);cam(540,lerp(1000,900,q),lerp(1.32,.98,q));street(t);g.save();g.translate(540,1640);man(t,{});g.restore();vig(.6);g.restore()}
function s11(t){const u=t-SC[10][0],a=E.o-1.7,li=pr(t,a,a+1.1);g.save();const q=ease(u/6);cam(560,lerp(880,860,q),lerp(1.05,1.15,q));street(t);g.save();g.translate(480,1640);man(t,{lift:li,happy:pr(t,a+.5,a+1.4)});
 // friend's hands taking the top stone
 const hx=lerp(620,260,pr(t,a-.7,a))+0,x=li*240,y=-1185-li*110;if(t>a-.7){const X0=lerp(700,x+118,pr(t,a-.7,a));limb(`M900 ${y+520} L${X0+90} ${y+150} L${X0} ${y+50}`,66,'#c98a3a');hand(X0-6,y+44,36,-.5);limb(`M900 ${y+420} L${X0+130} ${y+20} L${X0-10} ${y-46}`,66,'#c98a3a');hand(X0-16,y-50,36,.4)}
 g.restore();glow(540,820,820,'rgba(255,200,120,.5)',.55*li);vig(lerp(.65,.45,li));g.restore();const f=pr(t,D-.9,D-.1);if(f)tint('#000',f,'source-over')}
let BO=0;function init(d){D=d.D;{const l=d.L.find(x=>x.k=='l');BO=l.s+l.w[l.w.length-1][0]-.05}for(const l of d.L){T[l.k]=l.s;E[l.k]=l.s+l.end}
 SC=[[0,s1],[T.c-.25,s2],[T.d-.1,s3],[T.e1-.12,s4],[T.f-.2,s5],[T.g-.25,s6],[T.i-.15,s7],[T.k-.45,s8],[T.l-.45,s9],[T.n-.2,s10],[T.o-.3,s11],[D,null]];
 for(const l of d.L){let cur=[];const fl=()=>{if(cur.length)CH.push(cur);cur=[]};l.w.forEach(([a,dd,w],i)=>{cur.push([l.s+a,l.s+a+dd,w]);const len=cur.reduce((s,x)=>s+x[2].length+1,0),nx=l.w[i+1];if(/[,.!?:]$/.test(w)&&(len>7||!nx)||nx&&len+nx[2].length>17)fl()});fl()}
 CH.forEach((c,i)=>{c.s=c[0][0]-.05;c.e=Math.min(c[c.length-1][1]+.35,CH[i+1]?CH[i+1][0][0]-.05:99)})}
function drawCap(t){const c=CH.find(c=>t>=c.s&&t<c.e);if(!c)return;g.save();g.setTransform(1,0,0,1,0,0);let fs=86;g.font=`800 ${fs}px ${UI}`;const W_=c.map(x=>x[2].replace(/[,]$/,''));const sp=22,tw=()=>W_.reduce((s,w)=>s+g.measureText(w).width,0)+sp*(W_.length-1);while(tw()>960){fs-=2;g.font=`800 ${fs}px ${UI}`}
 const pop=1+.08*(1-pr(t,c.s,c.s+.13));g.translate(540,1560);g.scale(pop,pop);let x=-tw()/2;g.textAlign='left';g.lineJoin='round';W_.forEach((w,i)=>{const act=t>=c[i][0]-.03&&(i==c.length-1||t<c[i+1][0]-.03);g.shadowColor='rgba(0,0,0,.55)';g.shadowBlur=14;g.shadowOffsetY=6;g.strokeStyle='#120b10';g.lineWidth=18;g.strokeText(w,x,0);g.shadowColor='transparent';g.fillStyle=act?'#ffd23c':'#fff';g.fillText(w,x,0);x+=g.measureText(w).width+sp});g.restore()}
function scene(i,t){g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='source-over';g.fillStyle='#000';g.fillRect(0,0,W,H);SC[i][1](t)}
const buf=document.createElement('canvas');buf.width=W;buf.height=H;
function draw(t){let i=0;while(i<SC.length-2&&t>=SC[i+1][0])i++;const k=(t-SC[i][0])/X;const soft=[1,4,7,8,9,10].includes(i);
 if(soft&&k<1){scene(i-1,Math.min(t,SC[i][0]));buf.getContext('2d').drawImage(C,0,0);scene(i,t);g.save();g.setTransform(1,0,0,1,0,0);g.globalAlpha=1-ease(k);g.drawImage(buf,0,0);g.restore()}else scene(i,t);drawCap(t)}
function cover(){g.setTransform(1,0,0,1,0,0);g.fillStyle='#000';g.fillRect(0,0,W,H);g.save();cam(560,830,1.08);desert('dusk',0,1);g.save();g.translate(340,1420);g.scale(1.3,1.3);camel({t:1,n:7,sad:1,look:[-.6,-.9],neck:50,sweat:1,tear:.5});g.restore();featherD(620,250,1.7,-.3);glow(700,860,700,'rgba(255,150,80,.35)',.6);vig(.55);g.restore();
 const S=(txt,y,fs,bg,fc,r)=>{g.save();g.translate(540,y);g.rotate(r);g.font=`${fs}px Anton`;g.textAlign='center';g.textBaseline='middle';const w=g.measureText(txt).width/2+44,h=fs*.68;pa(`M${-w} ${-h+8} L${-w*.4} ${-h-6} L${w*.5} ${-h+4} L${w+18} ${-h-8} L${w-6} ${-h*.3} L${w+22} ${h*.4} L${w-4} ${h} L0 ${h-8} L${-w-20} ${h+6} L${-w+4} ${h*.2} L${-w-16} ${-h*.3}Z`,bg,'#160a0a',8);g.lineJoin='round';if(fc=='#fff'){g.strokeStyle='#160a0a';g.lineWidth=16;g.strokeText(txt,0,8)}g.fillStyle=fc;g.fillText(txt,0,8);g.restore()};
 S('BİR TÜY',1420,170,'#ffcf24','#1a0d0d',-.025);S('DEVEYİ NASIL YIKTI?',1620,124,'#b3202a','#fff',-.025)}
