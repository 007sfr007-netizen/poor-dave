const W=1080,H=1920,OL='#2a1c1a';
const C=document.getElementById('c'),_g=C.getContext('2d');let g=_g;
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lerp=(a,b,t)=>a+(b-a)*t;
const ease=t=>{t=cl(t);return t*t*(3-2*t)},pr=(t,a,b)=>ease((t-a)/(b-a));
function rr(x,y,w,h,r,f,s,lw=5){g.beginPath();g.roundRect(x,y,w,h,r);if(f){g.fillStyle=f;g.fill()}if(s){g.strokeStyle=s;g.lineWidth=lw;g.stroke()}}
function el(x,y,a,b,f,s,lw=5,rot=0){g.beginPath();g.ellipse(x,y,a,b,rot,0,7);if(f){g.fillStyle=f;g.fill()}if(s){g.strokeStyle=s;g.lineWidth=lw;g.stroke()}}
function pa(d,f,s,lw=5){const p=new Path2D(d);if(f){g.fillStyle=f;g.fill(p)}if(s){g.strokeStyle=s;g.lineWidth=lw;g.lineJoin='round';g.lineCap='round';g.stroke(p)}return p}
function limb(d,w,c,o=OL){const p=new Path2D(d);g.lineCap='round';g.lineJoin='round';g.strokeStyle=o;g.lineWidth=w+10;g.stroke(p);g.strokeStyle=c;g.lineWidth=w;g.stroke(p)}
function gr(x0,y0,x1,y1,...s){const q=g.createLinearGradient(x0,y0,x1,y1);s.forEach((c,i)=>q.addColorStop(i/(s.length-1),c));return q}
function glow(x,y,r,c,a=1,m='screen'){g.save();g.globalCompositeOperation=m;g.globalAlpha=a;const q=g.createRadialGradient(x,y,0,x,y,r);q.addColorStop(0,c);q.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=q;g.fillRect(x-r,y-r,2*r,2*r);g.restore()}
function tint(c,a,m='multiply'){g.save();g.setTransform(1,0,0,1,0,0);g.globalCompositeOperation=m;g.globalAlpha=a;g.fillStyle=c;g.fillRect(0,0,W,H);g.restore()}
function vig(a=.55){g.save();g.setTransform(1,0,0,1,0,0);const q=g.createRadialGradient(540,860,500,540,900,1250);q.addColorStop(0,'rgba(0,0,0,0)');q.addColorStop(1,`rgba(8,4,12,${a})`);g.fillStyle=q;g.fillRect(0,0,W,H);g.restore()}
function cam(x,y,z){g.translate(540,860);g.scale(z,z);g.translate(-x,-y)}
function clip(p,fn){g.save();g.clip(p);fn();g.restore()}

/* ---- head: local units, face ~170 wide, origin = face centre ---- */
function head(o){
 const {old=false,look=[0,0],blink=0,sad=0,mouth=0,smile=0,tear=0,tilt=0,fem=0,kid=0,veil=0,joy=0}=o;
 const sk=old?'#e3ab86':'#e6ae88',sh=old?'#c98a68':'#cc8c69',hc=o.hc?o.hc:old?'#c9c6c4':fem?'#7a3f22':'#2e211f',hs=o.hs?o.hs:old?'#a19d9d':'#1b1214';
 g.save();g.rotate(tilt);
 if(fem&&!veil)pa('M-104 -20 C-130 -170 130 -170 104 -20 C112 70 120 130 96 176 L-96 176 C-120 130 -112 70 -104 -20Z',hc,OL);
 // neck
 pa('M-42 60 L-46 150 L46 150 L42 60Z',sh,OL);
 // ears
 for(const s of[-1,1]){el(s*90,8,20,30,sk,OL);el(s*92,8,9,16,sh)}
 // back hair
 if(!old)pa('M-94 0 C-108 -120 -50 -150 5 -148 C70 -150 108 -105 94 0Z',hc,OL);
 else pa('M-94 20 C-112 -60 -84 -104 -52 -112 L52 -112 C84 -104 112 -60 94 20Z',hc,OL);
 // face
 const f=pa(old?'M-86 -40 C-84 -118 -40 -132 0 -132 C40 -132 84 -118 86 -40 C90 40 78 82 44 106 C20 120 -20 120 -44 106 C-78 82 -90 40 -86 -40Z':'M-86 -50 C-80 -110 -40 -118 0 -118 C40 -118 80 -110 86 -50 C90 34 74 82 42 108 C20 122 -20 122 -42 108 C-74 82 -90 34 -86 -50Z',sk,OL);
 clip(f,()=>{ // shade side
  g.globalAlpha=.55;pa('M30 -140 C70 -60 60 60 10 130 L120 130 L120 -140Z',sh);g.globalAlpha=1;
  if(!old&&!fem&&!kid){pa('M-96 8 C-74 20 -66 44 -54 50 C-34 34 34 34 54 50 C66 44 74 20 96 8 L96 140 L-96 140Z',hc);
   pa('M-34 56 C-16 48 16 48 34 56 C30 76 -30 76 -34 56Z',sk);}
  else if(old){g.globalAlpha=.5;for(const s of[-1,1]){pa(`M${s*50} 26 Q${s*66} 46 ${s*54} 70`,null,sh,5);}pa('M-40 -86 Q0 -94 40 -86 M-34 -70 Q0 -77 34 -70',null,sh,4);g.globalAlpha=1;}
  el(-50,30,20,12,'rgba(225,110,90,.28)');el(50,30,20,12,'rgba(225,110,90,.28)');
 });
 // hair front
 if(!old){pa('M-90 -30 C-96 -78 -80 -96 -62 -92 C-30 -70 30 -72 60 -94 C82 -90 96 -70 90 -30 C104 -70 104 -128 58 -146 C20 -164 -40 -160 -66 -138 C-104 -120 -104 -70 -90 -30Z',hc,OL);
  pa('M-52 -128 C-20 -146 30 -146 58 -124',null,'rgba(255,255,255,.13)',9);}
 else{for(const s of[-1,1])pa(`M${s*86} -4 C${s*104} -50 ${s*92} -98 ${s*62} -114 C${s*74} -84 ${s*74} -50 ${s*86} -4Z`,hc,OL);
  pa('M-60 -108 C-30 -132 10 -136 60 -110 C20 -118 -20 -118 -60 -108Z',hc,OL,4);}
 // eyes
 for(const s of[-1,1]){const x=s*36,y=-14;
  if(joy&&blink<.6){pa(`M${x-20} ${y+7} Q${x} ${y-21} ${x+20} ${y+7}`,null,OL,8);pa(`M${x-22} ${y-36} Q${x} ${y-48} ${x+22} ${y-36}`,null,hs,11);continue}
  const e=new Path2D();e.ellipse(x,y,20,17*(1-blink*.93)+.6,0,0,7);g.fillStyle='#fff';g.fill(e);
  clip(e,()=>{el(x+look[0]*8,y+look[1]*8,11,12,'#4a2c1c');el(x+look[0]*8,y+look[1]*8,5.5,6,'#120808');el(x+look[0]*8-4,y+look[1]*8-5,3.4,3.4,'#fff');
   if(tear>0)el(x,y+17,20,5+4*tear,'rgba(190,225,255,.75)');});
  const lid=17*(1-blink*1.0);g.strokeStyle=OL;g.lineWidth=6;g.lineCap='round';g.beginPath();g.ellipse(x,y+(blink>.5?4:0),21,Math.max(3,lid),0,blink>.5?0:Math.PI,blink>.5?Math.PI:0);g.stroke();
  // brow: sad raises inner ends
  const in_=-46-sad*13,out=-46+sad*7;pa(`M${x-s*22} ${in_+2} Q${x} ${(in_+out)/2-7} ${x+s*24} ${out}`,null,old?'#8d8887':hs,old?10:12);
 }
 pa('M4 -8 C10 10 18 20 8 27 C2 31 -6 30 -9 26',null,sh,6);
 if(old){ // glasses + moustache
  for(const s of[-1,1])rr(s*37-29,-38,58,50,20,'rgba(255,255,255,.10)','#4b3a34',5);
  pa('M-8 -18 Q0 -25 8 -18 M-66 -20 L-88 -14 M66 -20 L88 -14',null,'#4b3a34',5);
  if(mouth>.05)el(0,70,16,4+13*mouth,'#6b2523',OL,4);else pa(`M-20 ${70-smile*3} Q0 ${72+smile*13} 20 ${70-smile*3}`,null,'#7a3b30',5);
  pa('M0 38 C-18 32 -46 42 -56 62 C-34 60 -12 66 0 56 C12 66 34 60 56 62 C46 42 18 32 0 38Z',hc,OL,4);
 }else{ if(joy){pa('M-27 58 Q0 66 27 58 Q24 90 0 92 Q-24 90 -27 58Z','#6b2523',OL,4);pa('M-22 61 Q0 68 22 61 L20 70 Q0 75 -20 70Z','#fff')}else if(mouth>.05)el(0,64,17,3+12*mouth,'#6b2523',OL,4);else pa(`M-20 ${64+sad*4} Q0 ${66-sad*9+smile*10} 20 ${64+sad*4}`,null,'#7a3b30',6);
  if(!fem&&!kid&&!joy)pa('M-34 51 C-18 40 -6 40 0 44 C6 40 18 40 34 51 C18 48 8 50 0 50 C-8 50 -18 48 -34 51Z',hc);}
 if(tear>.25){const q=cl((tear-.25)/.75);g.globalAlpha=.85;const ty=lerp(6,86,q);pa(`M-48 4 Q-54 ${ty/2} -52 ${ty}`,null,'rgba(200,230,255,.6)',5);pa(`M-52 ${ty-12} C-62 ${ty+6} -58 ${ty+14} -52 ${ty+14} C-46 ${ty+14} -42 ${ty+6} -52 ${ty-12}Z`,'#cfeaff','#7fa9c9',2);g.globalAlpha=1;}
 g.restore();
}
function hand(x,y,r,rot=0,old){g.save();g.translate(x,y);g.rotate(rot);const sk=old?'#e3ab86':'#e6ae88';rr(-r,-r*.8,r*2,r*1.7,r*.75,sk,OL);for(let i=0;i<3;i++)pa(`M${-r*.45+i*r*.45} ${r*.15} L${-r*.45+i*r*.45} ${r*.8}`,null,'#b97a5a',4);g.restore()}

/* ---- father's living room ---- */
function room(t,o={}){
 const {hour=20,min=0,lamp=1,note=true,tea=true,sec=t}=o;
 g.fillStyle=gr(0,0,0,1340,'#c79a6c','#d9b083');g.fillRect(-300,-300,1700,1660);
 g.globalAlpha=.16;g.fillStyle='#8a5a3a';for(let x=-280;x<1400;x+=90){g.fillRect(x,-300,34,1650)}g.globalAlpha=.3;
 for(let y=-200;y<1300;y+=130)for(let x=-263;x<1400;x+=90)el(x+45,y+((x/90|0)%2)*65,7,11,'#9c6844');g.globalAlpha=1;
 g.fillStyle='#7d4c30';g.fillRect(-300,1290,1700,44);g.fillStyle='#5e3622';g.fillRect(-300,1326,1700,12);
 g.fillStyle=gr(0,1338,0,2200,'#8d5a38','#5a3422');g.fillRect(-300,1338,1700,1000);
 g.strokeStyle='rgba(50,25,15,.35)';g.lineWidth=4;for(let i=0;i<6;i++){g.beginPath();g.moveTo(-300,1400+i*i*22+i*30);g.lineTo(1400,1400+i*i*22+i*30);g.stroke()}
 // window
 rr(60,330,350,520,10,'#6d412a',OL,7);const wp=new Path2D();wp.rect(84,354,302,472);
 clip(wp,()=>{g.fillStyle=gr(0,354,0,826,'#141d45','#3b3a72','#c26b5e');g.fillRect(60,330,360,520);
  for(let i=0;i<18;i++){g.globalAlpha=.4+.5*Math.abs(Math.sin(t*.9+i*2));el(95+(i*83)%285,370+(i*47)%190,2.4,2.4,'#fff')}g.globalAlpha=1;
  el(320,420,26,26,'#f6ecc8');el(332,412,23,23,'#1c2450');
  const b=[[80,690,60],[136,640,56],[190,712,70],[256,660,50],[304,700,90]];b.forEach(([x,y,w],k)=>{g.fillStyle=k%2?'#1b1c3d':'#23234a';g.fillRect(x,y,w,200);for(let r=0;r<4;r++)for(let q=0;q<2;q++)if((k*3+r*5+q*2)%3){g.fillStyle='#ffce7a';g.globalAlpha=.8;g.fillRect(x+10+q*(w/2-4),y+16+r*34,12,16);g.globalAlpha=1}});
  g.fillStyle='#15162f';g.fillRect(290,570,12,180);pa('M286 572 L296 520 L306 572Z','#15162f');});
 g.fillStyle='#6d412a';g.fillRect(228,350,14,480);g.fillRect(84,570,302,12);
 for(const s of[0,1]){g.save();if(s){g.translate(470,0);g.scale(-1,1)}const sw=Math.sin(t*.8+s)*4;pa(`M10 300 L118 300 C${112+sw} 480 ${96+sw} 620 ${52+sw} 740 C${74+sw} 800 ${84+sw} 860 ${80+sw} 900 L6 900Z`,'#a63f3a',OL);pa(`M38 310 C40 500 34 640 ${30+sw} 740 M74 310 C74 480 66 620 ${42+sw} 730`,null,'#7e2b2b',5);rr(28+sw/2,728,40,20,8,'#e0b25a',OL,4);g.restore()}
 rr(-10,284,490,20,10,'#54301f',OL);
 // clock
 el(800,420,104,104,'#5d3320',OL,7);el(800,420,84,84,'#fbf1da',OL,4);
 for(let i=0;i<12;i++){const a=i*Math.PI/6;g.strokeStyle='#4a2c1f';g.lineWidth=i%3?4:8;g.beginPath();g.moveTo(800+Math.sin(a)*66,420-Math.cos(a)*66);g.lineTo(800+Math.sin(a)*76,420-Math.cos(a)*76);g.stroke()}
 const ch=(a,l,w,c)=>{g.strokeStyle=c;g.lineWidth=w;g.lineCap='round';g.beginPath();g.moveTo(800,420);g.lineTo(800+Math.sin(a)*l,420-Math.cos(a)*l);g.stroke()};
 ch((hour%12+min/60)*Math.PI/6,42,10,'#2a1c1a');ch(min*Math.PI/30,62,7,'#2a1c1a');ch(Math.floor(sec)*Math.PI/30+Math.PI*0+ease((sec%1)*8)*Math.PI/30,66,3,'#b5352c');el(800,420,7,7,'#b5352c');
 // photo frame: father & boy
 g.save();g.translate(585,425);g.rotate(-.02);rr(-72,-88,144,176,6,'#b98336',OL,6);rr(-54,-70,108,140,2,'#b9d3cf',OL,3);
 const pf=new Path2D();pf.rect(-54,-70,108,140);clip(pf,()=>{g.fillStyle='#8fb58a';g.fillRect(-54,20,108,60);g.save();g.translate(-14,-14);g.scale(.24,.24);pa('M-120 380 L-120 200 C-110 140 110 140 120 200 L120 380Z','#4f6f8c',OL,10);head({old:false,smile:1});g.restore();g.save();g.translate(26,26);g.scale(.2,.2);pa('M-100 300 L-100 180 C-90 130 90 130 100 180 L100 300Z','#d6553f',OL,10);el(0,0,88,92,'#eab893',OL,10);pa('M-92 -10 C-100 -110 100 -110 92 -10 C60 -60 -40 -60 -92 -10Z','#2e211f',OL,8);el(-32,4,9,12,OL);el(32,4,9,12,OL);pa('M-30 40 Q0 66 30 40',null,OL,8);g.restore()});g.restore();
 // floor lamp
 rr(966,700,14,620,4,'#4b3226',OL,4);el(973,1322,70,16,'#4b3226',OL);pa('M916 720 L1030 720 L1078 566 L868 566Z'.replace('M916 720 L1030 720','M868 720 L1078 720').replace('L1078 566 L868 566','L1030 560 L916 560'),lamp>.1?'#ffdf9a':'#b79c78',OL,6);
 // rug
 el(520,1500,560,110,'#8c2f33',OL);el(520,1500,500,88,null,'#e0b25a',7);el(520,1500,430,66,'#6e2430',null);
}
function chair(){ // back + seat
 pa('M262 1290 C240 1000 262 760 330 706 C420 650 620 650 710 706 C778 760 800 1000 778 1290Z','#4f6b5b',OL,7);
 pa('M312 1200 C300 980 320 800 366 752 C440 712 600 712 674 752 C720 800 740 980 728 1200Z','#5f7f6c',null);
 for(const [x,y] of[[430,830],[520,815],[610,830],[474,910],[566,910]])el(x,y,8,8,'#3c5346');
 rr(290,1130,460,130,40,'#6b8d79',OL,7);
 rr(276,1240,488,130,16,'#4f6b5b',OL,7);
 for(const x of[296,712])rr(x,1366,34,54,6,'#4b2c1d',OL,5);
}
function chairArms(){for(const s of[-1,1]){g.save();g.translate(520,0);g.scale(s,1);rr(212,1010,98,350,44,'#5a7966',OL,7);el(261,1056,49,46,'#6b8d79',OL,6);el(261,1056,20,18,null,'#4f6b5b',5);g.restore()}}
function sideTable(o={}){ el(890,1150,120,28,'#7b4a2e',OL,6);rr(878,1170,24,220,6,'#6a3d26',OL,5);pa('M820 1412 Q890 1370 960 1412',null,OL,20);pa('M820 1412 Q890 1370 960 1412',null,'#6a3d26',11);
 el(890,1145,104,21,'#f3ead8',null);
 if(o.note!==false){pa('M812 1140 L900 1128 L926 1146 L836 1160Z','#8b2f2f',OL,5);pa('M812 1140 L836 1160 L836 1168 L812 1148Z','#f7efdc',OL,3)}
 if(o.tea!==false){pa('M934 1092 L974 1092 C968 1110 966 1118 974 1140 L934 1140 C942 1118 940 1110 934 1092Z','rgba(190,60,25,.92)',OL,4);el(954,1144,34,7,'#fff',OL,3);
  g.save();g.globalAlpha=.35;for(let i=0;i<2;i++){const q=(o.t||0)*1.2+i*2;pa(`M${948+i*12} 1080 q${10*Math.sin(q)} -20 0 -40 q${-10*Math.sin(q)} -20 0 -36`,null,'#fff',5)}g.restore()}
}
/* seated person in the armchair */
function sitter(o){const old=o.old,top=old?'#7a4a3c':'#23232c',topS=old?'#60382e':'#17171e',pant=old?'#4a4a55':'#2d3140';
 const br=Math.sin((o.t||0)*1.7)*3;
 // legs
 for(const s of[-1,1]){limb(`M${520+s*62} 1180 L${520+s*92} 1250 L${520+s*88} 1470`,92,pant);pa(`M${520+s*88-50} 1500 q50 -50 100 0 l0 22 l-100 0Z`,old?'#8a5b3d':'#1c1514',OL)}
 // torso
 pa(`M396 1210 C384 1080 380 ${980+br} 408 ${946+br} C440 ${914+br} 480 ${906+br} 520 ${906+br} C560 ${906+br} 600 ${914+br} 632 ${946+br} C660 ${980+br} 656 1080 644 1210 C600 1236 440 1236 396 1210Z`,top,OL,6);
 if(old){pa(`M478 ${908+br} L520 ${1010+br} L562 ${908+br}Z`,'#e9e2d2',OL,5);pa(`M520 ${1010+br} L520 1222`,null,topS,6);for(let i=0;i<3;i++)el(534,1050+i*56,7,7,'#e0b25a',OL,3)}
 else{pa(`M470 ${908+br} L520 1060 L570 ${908+br}Z`,'#d9dde2',OL,5);pa(`M470 ${908+br} L452 ${950+br} L516 1090 L520 1060Z M570 ${908+br} L588 ${950+br} L524 1090 L520 1060Z`,topS,OL,4)}
 // left arm rest / writing
 if(o.write){limb(`M420 ${985+br} L372 1110 L470 1160`,66,top);}
 else{limb(`M420 ${985+br} L340 1090 L318 1060`,66,top);hand(306,1050,30,.3,old)}
 g.save();g.translate(520,776+br);head(o);g.restore();
 if(o.write){const wx=Math.sin(o.t*9)*9,wy=Math.sin(o.t*13)*3;limb(`M620 ${985+br} L676 1112 L${586+wx*.5} 1156`,66,top);
  pa('M426 1150 L524 1172 L622 1150 L640 1210 L524 1234 L408 1210Z','#f7efdc',OL,5);pa('M524 1172 L524 1234',null,'#c9b795',5);pa('M446 1172 L506 1184 M442 1188 L506 1201 M546 1184 L596 1174',null,'#6d7fa8',4);
  hand(452,1192,28,.5,old);pa(`M${566+wx} ${1196+wy} L${598+wx} ${1120+wy}`,null,OL,15);pa(`M${566+wx} ${1196+wy} L${598+wx} ${1120+wy}`,null,'#2f5fa8',8);hand(584+wx,1168+wy,28,-.4,old);}
 else if(o.phone){limb(`M622 ${985+br} L704 1060 L640 ${880+br}`,64,top);g.save();g.translate(622,800+br);g.rotate(-.12);rr(-16,-62,32,118,8,old?'#33363d':'#14161c',OL,5);g.restore();hand(634,826+br,30,-.15,old)}
}
