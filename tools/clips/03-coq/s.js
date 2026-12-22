const IV="#F7F0E1",JT="#D8CBB2",BL="#2F63B0",RD="#C8372D",OR="#E3A32B",BK="#2B2A33",SK="#E9B48C",OL="#7E9A4B",WH="#FFFFFF",TE="#5FA8A6";
Object.assign(CAP,{ff:"Q",col:"#2B2A33",ac:RD,z:84,w:880});
// mosaïque : le dessin est échantillonné, puis posé tesselle par tesselle
const NX=60,NY=58,CZ=16.2,X0=54,Y0=262,cv=document.createElement("canvas"),lo=document.createElement("canvas");cv.width=1080;cv.height=1300;cv.style.cssText="position:absolute;left:0;top:0";document.body.prepend(cv);
lo.width=NX*4;lo.height=NY*4;const G=cv.getContext("2d"),q=lo.getContext("2d",{willReadFrequently:true});
const U=(x,y,s,r,f)=>{q.save();q.translate(x,y);q.rotate(r*PI/180);Array.isArray(s)?q.scale(...s):q.scale(s,s);f();q.restore()},B=(d,f)=>{q.fillStyle=f;q.fill(new Path2D(d))},Z=(d,s,w)=>{q.strokeStyle=s;q.lineWidth=w;q.lineCap="round";q.lineJoin="round";q.stroke(new Path2D(d))};
const coq=(x,y,s,{sad=0,up=0,cr=0,body=OR,open=0}={})=>U(x,y,s,0,()=>{
 [["M120 60Q210 -250 60 -330Q330 -330 300 -40Q290 60 190 130Z",BL],["M150 90Q330 -170 250 -300Q440 -190 360 20Q320 110 190 150Z",RD],["M150 110Q340 0 370 -110Q460 40 350 120Q270 170 170 160Z",BL]].forEach(([d,f])=>B(d,f));
 Z("M-30 210V330M60 210V330",OR,24);Z("M-80 336H-10M10 336H80",OR,22);
 B("M-190 -20Q-200 160 -40 220Q130 250 220 70Q230 20 190 10Q90 60 30 -60L-10 -200L-150 -190Z",WH==body?WH:body);B("M-160 -190Q-210 -40 -190 60Q-120 100 -70 40Q-20 20 20 -30L-6 -210Z",RD);
 B("M-40 60Q40 20 150 70Q110 180 10 170Q-50 150 -40 60Z",BL);
 U(-80,-230,1,up,()=>{U(0,-60,[1,1-sad*.45],sad*14,()=>B("M-70 0Q-100 -90 -50 -90Q-40 -140 0 -110Q30 -160 56 -100Q100 -100 70 0Z",RD));B(el(0,0,84,84),body);B(`M-70 -26L-150 ${-4-open*22}L-74 14Z`,BK);if(open)B(`M-72 6L-140 ${30+open*20}L-60 34Z`,BK);B("M-70 40Q-100 110 -56 124Q-20 100 -36 44Z",RD);B(el(-22,-10,24+sad*8,24+sad*8),WH);B(el(-26,-8+sad*6,12),BK);
  if(cr)B("M-80 -70L-100 -170L-46 -120L0 -190L46 -120L100 -170L80 -70Z","#2F63B0");if(cr)B(el(0,-92,13),"#F2C230")})});
const romain=(x,y,s,t,o_)=>U(x,y,s,0,()=>{B("M-230 420Q-220 230 -40 220L110 220Q260 240 270 420Z",WH);B("M-60 230L200 420H60L-130 260Z",RD);B("M-60 120H90V260Q20 300 -60 250Z","#D99E76");B("M-130 -200Q-160 -60 -190 -20Q-230 20 -170 30L-160 70Q-150 150 -40 160Q130 140 150 -60Q150 -270 0 -280Q-110 -270 -130 -200Z",SK);B("M-120 -210Q-60 -330 70 -290Q210 -230 160 -40Q150 40 96 40Q110 -60 60 -110Q-20 -110 -120 -170Z",BK);
 [...Array(7)].forEach((_,i)=>U(-110+i*42,-196-S(i/6*PI)*50+i*8,1,-40+i*16,()=>B("M-28 0Q0 -30 34 0Q0 26 -28 0Z",i%2?OL:"#5F7E36")));B(el(-92,-60,15),BK);Z("M-124 -96Q-96 -116 -66 -98",BK,16);B(`M-168 56Q-130 ${50} -92 60Q-120 ${70+o_*46} -160 ${68+o_*26}Z`,"#8E2B22")});
const gaulois=(x,y,s,{cr=0,sad=0}={})=>U(x,y,s,0,()=>{B("M-250 440Q-240 230 -90 210H90Q240 230 250 440Z",TE);B("M-110 214Q0 300 110 214L90 250Q0 340 -90 250Z",OR);B("M-170 -120Q-210 60 -170 190L-120 200L-96 -40ZM170 -120Q210 60 170 190L120 200L96 -40Z","#C96A2B");B(el(0,-20,132,160),SK);B("M-140 -40Q-160 -230 0 -230Q160 -230 140 -40Q100 -130 0 -140Q-100 -130 -140 -40Z","#C96A2B");
 B(el(-52,-30,16,18+sad*5),BK);B(el(52,-30,16,18+sad*5),BK);B("M0 -20L-22 34H22Z","#D08E66");B("M0 44Q-40 30 -120 60Q-140 130 -110 150Q-80 90 0 80Q80 90 110 150Q140 130 120 60Q40 30 0 44Z","#A9521D");
 if(cr>0)U(0,-216,[cr,cr],0,()=>B("M-110 20Q-150 -90 -70 -100Q-50 -170 0 -120Q50 -180 76 -104Q150 -90 110 20Z",RD))});
const napo=(x,y,s)=>U(x,y,s,0,()=>{B("M-240 440Q-230 190 -80 180H80Q230 190 240 440Z",BL);B("M-60 180L0 330L60 180Z",WH);B("M-200 260h70v30h-70zM130 260h70v30h-70z",OR);B(el(0,20,108,130),SK);B("M-104 20Q-110 -70 0 -70T104 20Q70 -30 0 -30T-104 20Z",BK);B("M-270 -20Q-230 -80 -190 -100Q-90 -230 0 -230T190 -100Q230 -80 270 -20Q0 -110 -270 -20Z",BK);B(el(0,-140,30),RD);B(el(0,-140,18),WH);B(el(0,-140,9),BL);B(el(-42,30,13),BK);B(el(42,30,13),BK);Z("M-70 0L-24 12M70 0L24 12",BK,14);B("M0 36L-20 80H20Z","#D08E66");Z("M-34 112H34","#9A3B2C",14);B("M-20 320Q90 280 120 340Q60 380 -20 360Z",SK)});
const aigle=(x,y,s,f)=>U(x,y,s,0,()=>{const a="#C8912A";[1,-1].forEach(m=>U(0,0,[m,1],0,()=>{B(`M30 -60Q160 ${-230-f*50} 380 ${-250-f*70}Q360 -160 330 -130Q350 -70 290 -50Q300 20 230 20Q220 80 150 70L60 120Z`,a);B(`M60 -20Q170 ${-120-f*30} 300 ${-170-f*50}Q260 -60 90 60Z`,OR)}));B("M-80 -80Q-110 120 0 240Q110 120 80 -80Z",a);B("M-60 200L-90 330H90L60 200Z",OR);B(el(0,-140,66,70),"#F0DDB2");B("M-20 -150Q-120 -160 -104 -84Q-60 -116 -20 -110Z",BK);B(el(-10,-160,13),BK)});
const maillot=(x,y,s,cq,t)=>U(x,y,s,0,()=>{B("M-150 -330L-380 -200L-310 -20L-210 -70V360H210V-70L310 -20L380 -200L150 -330Q0 -230 -150 -330Z",BL);B("M-150 -330Q0 -230 150 -330L110 -344Q0 -270 -110 -344Z",WH);B("M-346 -74L-310 -20L-262 -44L-300 -104ZM346 -74L310 -20L262 -44L300 -104Z",RD)});
const ha=(n,t,a)=>{};
const D_=[
[-9,t=>coq(520,585,.96,{sad:o(p(t,W(0,.72),.3)),up:S(t*4)*3+o(p(t,W(0,.72),.3))*-8,open:t<1.4&&S(t*9)>0?1:0})],
[A(1)-.2,t=>romain(560,480,1.1,t,S(t*14)>0&&t>A(1)&&t<E(1)?1:0)],
[A(2)-.2,t=>gaulois(540,450,1.02)],
[A(3)-.2,t=>coq(520,520,.86,{up:S(t*4)*3,open:S(t*8)>.2?1:0})],
[A(4)-.2,t=>gaulois(540,520,.94,{cr:back(p(t,A(4)+.3,.4)),sad:1})],
[A(5)-.2,t=>coq(520,600,.94,{cr:1,sad:o(p(t,W(5,.7),.3)),up:S(t*4)*3})],
[A(6)-.2,t=>{const k=o(p(t,A(6)+.1,.8));for(let i=0;i<18;i++)U(520,480,1,i*20+t*8,()=>{B(`M0 0L-46 ${-760*k}H46Z`,"#F6CF6A")});coq(520,570,.95,{up:14*o(p(t,A(6)+.4,.4)),open:t>W(6,.6)?1:0})}],
[A(7)-.2,t=>{napo(540,470,1.04)}],
[A(8)-.2,t=>aigle(540,480,1.12,S(t*5))],
[A(10)-.2,t=>{maillot(540,515,1.0);if(t>A(10)+.25)coq(635,400,.31,{body:WH})}],
[A(11)-.2,t=>{if(t<A(12)-.1){maillot(540,515,1.0);U(-10,55,1,0,()=>{B(el(640,340,86),WH);Z("M612 318Q616 282 644 284Q678 290 664 326Q644 344 642 364",RD,20);B(el(642,396,12),RD)})}else{const k=back(p(t,A(12)-.1,.5));for(let i=0;i<18;i++)U(520,480,1,i*20+t*10,()=>{B(`M0 0L-46 ${-760*k}H46Z`,"#F6CF6A")});coq(520,L(430,570,k),L(.31,.95,k),{open:S(t*13)>0?1:0,up:S(t*7)*7,body:OR})}}]];
const buf=(f,t)=>{q.setTransform(1,0,0,1,0,0);q.fillStyle=IV;q.fillRect(0,0,lo.width,lo.height);q.setTransform(4/CZ,0,0,4/CZ,-X0*4/CZ,-Y0*4/CZ+180*4/CZ);f(t);return q.getImageData(0,0,lo.width,lo.height).data};
const rr=[...Array(NX*NY)].map((_,i)=>[R(i),R(i+9e3),R(i+18e3),R(i+27e3)]);
const mos=t=>{G.setTransform(1,0,0,1,0,0);G.clearRect(0,0,1080,1300);let n=0;D_.forEach((d,i)=>{if(t>=d[0])n=i});const k=n?p(t,D_[n][0],.62):1,a=buf(D_[n][1],t),a0=k<1?buf(D_[n-1][1],t):null;
 G.fillStyle="#2a1a08";G.globalAlpha=.1;G.beginPath();G.roundRect(X0-14,Y0-2,NX*CZ+28,NY*CZ+28,26);G.fill();G.globalAlpha=1;G.fillStyle=JT;G.beginPath();G.roundRect(X0-14,Y0-14,NX*CZ+28,NY*CZ+28,26);G.fill();
 const fall=t>A(9)-.05&&t<A(10)+.1,sw=((t*.55)%2.2)*2400-600;
 for(let j=0;j<NY;j++)for(let i=0;i<NX;i++){const m=j*NX+i,r_=rr[m],edge=i<1||j<1||i>=NX-1||j>=NY-1,e2=i==2||j==2||i==NX-3||j==NY-3;let u=1,src=a;if(k<1){const dl=Math.hypot(i-NX/2,j-NY/2)/42*.6+r_[3]*.12;u=c((k-dl)/.28);if(u<.5)src=a0}
  const z=((j*4+2)*lo.width+i*4+2)*4;let R0=src[z],G0=src[z+1],B0=src[z+2];const bgc=R0==247&&G0==240&&B0==225;if(edge){R0=47;G0=99;B0=176}else if(e2&&bgc){R0=227;G0=163;B0=43}
  let y=Y0+j*CZ+CZ/2,x=X0+i*CZ+CZ/2,s=Math.abs(Co(u*PI))*.12+.88;if(u<1)s*=Math.abs(1-2*u)*.8+.2;let ang=(r_[0]-.5)*.13,f=(r_[1]-.5)*(bgc&&!edge&&!e2?.07:.2);
  if(fall&&!bgc&&!edge&&!e2){const v=Math.max(0,t-A(9)-r_[2]*.5-(NY-j)*.006);y+=v*v*2600;ang+=v*(r_[0]-.5)*9;if(y>Y0+NY*CZ-30)continue}
  const gl=Math.exp(-(((x+y*.6-sw)/70)**2))*.22;f+=gl;const l=v=>Math.round(f>0?v+(255-v)*f:v*(1+f));
  G.setTransform(Co(ang)*s,S(ang)*s,-S(ang)*s,Co(ang)*s,x,y);const h=CZ*.44;G.fillStyle=`rgb(${l(R0)},${l(G0)},${l(B0)})`;G.beginPath();G.roundRect(-h,-h,h*2,h*2,2.5);G.fill();G.fillStyle="rgba(255,255,255,.17)";G.fillRect(-h,-h,h*2,2)}
 G.setTransform(1,0,0,1,0,0)};
const plq=(s,k,y=1150,z=104)=>{const w=tw(s,z,"C")+110;return k>0?g(540,y,[k,k],P(rc(-w/2,-84,w,152,10),"#FFFDF7")+K(rc(-w/2+12,-72,w-24,128,4),RD,4)+T_(0,28,z,s,"#2B2A33","C")):""};
const HA=(t,a,l)=>l.map(([x,y,r,z],i)=>{const k=back(p(t,a+i*.13,.25));return k?g(x,y,k,T_(0,0,z,"HA !",RD,"C","middle",'stroke="#FFFDF7" stroke-width="18" paint-order="stroke" stroke-linejoin="round"'),r+S(t*14+i*2)*5):""}).join("");
const over=t=>{let s="";if(t<A(1)-.2)s+=HA(t,W(0,.76),[[225,400,-14,110],[830,450,12,120],[230,1080,8,120]]);
 if(t>=A(1)-.1&&t<A(2)-.2)s+=plq("LATINVM",back(p(t,W(1,.6),.35)));if(t>=A(2)&&t<A(4)-.2)s+=plq("GALLVS",back(p(t,W(2,.55),.3))*(t<A(3)?1:1)+(t>W(3,.5)?.12*S(p(t,W(3,.5),.35)*PI):0));
 if(t>=A(4)&&t<A(5)-.2)s+=HA(t,A(4)+.6,[[225,420,-14,110],[850,440,12,110],[190,1000,8,110],[850,990,-10,110]]);
 if(t>=A(5)&&t<A(6)-.2)s+=HA(t,W(5,.66),[[220,420,-14,120],[850,500,12,110]]);
 if(t>=A(7)&&t<A(8)-.2)s+=plq("NON.",back(p(t,W(7,.27),.3)));if(t>=A(12)&&t<OUT)s+=plq("COCORICO",back(p(t,W(12,.4),.4))+.05*S(t*12)*(t>W(12,.4)));return s};
run([[0,()=>""]],{bg:t=>{mos(t);return ""},over});
const d0=window.draw;window.draw=t=>{cv.style.display=t>=OUT?"none":"block";document.body.style.background=t>=OUT?"#fff":"#FFFCF5";d0(t)};
