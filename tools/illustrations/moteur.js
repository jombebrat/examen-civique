const NV="#1B2A4A";
const R=n=>{const x=Math.sin(n*127.1+3)*43758.5;return x-Math.floor(x)},L=(a,b,k)=>a+(b-a)*k,S=Math.sin,Co=Math.cos,PI=Math.PI,c=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),p=(t,a,d)=>c((t-a)/d),o=x=>1-(1-x)**4,io=x=>x<.5?4*x**3:1-(-2*x+2)**3/2,back=x=>x<=0?0:x>=1?1:1+2.2*(x-1)**3+1.2*(x-1)**2;
const A=i=>M[i][0],E=i=>M[i][1],W=(i,k)=>L(A(i),E(i),k);
const hx=h=>[1,3,5].map(i=>parseInt(h.substr(i,2),16)),mix=(h,h2,k)=>{const a=hx(h),b=hx(h2);return "#"+a.map((v,i)=>Math.round(L(v,b[i],k)).toString(16).padStart(2,"0")).join("")},dk=(h,k)=>mix(h,"#000000",k),lt=(h,k)=>mix(h,"#ffffff",k);
const g=(x,y,s,h,r=0,e="")=>s===0?"":`<g transform="translate(${x} ${y}) rotate(${r}) scale(${Array.isArray(s)?s.join(" "):s})" ${e}>${h}</g>`,op=(k,h)=>k<=0?"":k>=1?h:`<g opacity="${k}">${h}</g>`;
const el=(x,y,a,b=a)=>`M${x-a} ${y}A${a} ${b} 0 1 0 ${x+a} ${y}A${a} ${b} 0 1 0 ${x-a} ${y}Z`,rc=(x,y,w,h,r=0)=>r?`M${x+r} ${y}h${w-2*r}a${r} ${r} 0 0 1 ${r} ${r}v${h-2*r}a${r} ${r} 0 0 1 ${-r} ${r}h${2*r-w}a${r} ${r} 0 0 1 ${-r} ${-r}v${2*r-h}a${r} ${r} 0 0 1 ${r} ${-r}z`:`M${x} ${y}h${w}v${h}h${-w}z`;
const F=(d,f,e="")=>`<path d="${d}" fill="${f}" ${e}/>`,K=(d,s,w,e="")=>`<path d="${d}" fill="none" stroke="${s}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" ${e}/>`;
const P=(d,f,dx=5,dy=9,a=.14)=>`<path d="${d}" transform="translate(${dx} ${dy})" fill="#2a1a08" opacity="${a}"/><path d="${d}" fill="${f}"/>`;
const D=(d,s,w,k,e="")=>k<=0?"":`<path d="${d}" pathLength="100" fill="none" stroke="${s}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="${100*k} 200" ${e}/>`;
const cx=document.createElement("canvas").getContext("2d"),tw=(s,z,ff)=>{cx.font=`100px ${ff}`;return z*cx.measureText(s).width/100},fz=(s,w,ff)=>w/tw(s,1,ff);
const T_=(x,y,z,s,col,ff="N",a="middle",e="")=>`<text x="${x}" y="${y}" font-size="${z}" text-anchor="${a}" fill="${col}" font-family="${ff}" ${e}>${s}</text>`;
const OUT=A(M.length-1)-.3,LQ=typeof QI=="undefined"?M.length-3:QI;
// titres : découpés en lignes équilibrées, un mot en couleur
const CAP={ff:"N",col:NV,ac:"#E4472B",z:76,y:1392,w:900,bg:""};
const lines=(s,ff,z,w)=>{const W0=[];let hot=0;s.split(" ").forEach(q=>{let h0=hot;if(q.startsWith("*")){hot=1;h0=1;q=q.slice(1)}const m=q.match(/^(.*?)\*(.*)$/);if(m){W0.push([m[1],1,m[2]]);hot=0}else W0.push([q,h0,""])});
 for(let i=1;i<W0.length;i++)if(/^[?!:]/.test(W0[i][0])||/^\d*$/.test("x"))if(/^[?!:]+$/.test(W0[i][0]+W0[i][2])){W0[i-1][3]=W0[i];W0.splice(i,1);i--}
 const wd=q=>q[0]+q[2]+(q[3]?" "+q[3][0]+q[3][2]:""),tot=tw(W0.map(wd).join(" "),z,ff),n=Math.ceil(tot/w);let best=null;
 const rec=(i,l,acc)=>{if(l==1){const a=[...acc,W0.slice(i)],m=Math.max(...a.map(q=>tw(q.map(wd).join(" "),z,ff)));if(!best||m<best[0])best=[m,a];return}for(let j=i+1;j<=W0.length-l+1;j++)rec(j,l-1,[...acc,W0.slice(i,j)])};rec(0,Math.min(n,W0.length),[]);return best};
const LC=[];
const cap=t=>{let i=0;for(let j=0;j<M.length-1;j++)if(t>=A(j)-.08)i=j;const{ff,col,ac,z}=CAP;if(!LC[i]){let zz=z,b=lines(C[i],ff,zz,CAP.w);while((b[1].length>2||b[0]>CAP.w+20)&&zz>58){zz-=3;b=lines(C[i],ff,zz,CAP.w)}LC[i]=[zz,b]}
 const [zz,[mw,ls]]=LC[i],k=i?o(p(t,A(i)-.08,.25)):1,h=ls.length*zz*1.16;
 const sp=(q)=>{const f=q[1]?ac:col;return `<tspan fill="${f}">${q[0]}</tspan>${q[2]?`<tspan fill="${col}">${q[2]}</tspan>`:""}${q[3]?`<tspan fill="${q[1]?ac:col}">\u00a0${q[3][0]}${q[3][2]}</tspan>`:""}`};
 return `<g opacity="${k}" transform="translate(0 ${(1-k)*26})">${CAP.bg?CAP.bg(mw,h,CAP.y):""}${ls.map((l,j)=>`<text x="540" y="${CAP.y-h/2+zz*.86+j*zz*1.16}" font-size="${zz}" text-anchor="middle" font-family="${ff}">${l.map(sp).join(" ")}</text>`).join("")}</g>`};
const examTag=(t,col="#1F4E9C")=>{const k=back(p(t,A(LQ)-.15,.4));return k?g(540,262,k,`<rect x="-262" y="-42" width="524" height="84" rx="42" fill="${col}"/>`+T_(0,15,42,"Question de l’examen","#fff")):""};
// fin standard
const OI=[];
const outro=t=>{const f=(x,y,z,s,col,k)=>`<text x="${x}" y="${y+(1-k)*30}" font-size="${z}" text-anchor="middle" fill="${col}" opacity="${k}" font-family="N">${s}</text>`,k=back(p(t,OUT+.5,.45)),n=M.length-1;
 return f(540,1115,60,"Toutes les autres questions sur",NV,o(p(t,OUT+.3,.35)))+(k>0?g(540,1240,k,`<rect x="-430" y="-84" width="860" height="168" rx="84" fill="#1F4E9C"/>`+T_(0,31,92,"coqcivique.com","#fff")):"")+f(540,1412,58,"Gratuit, sans inscription","#14203C",o(p(t,E(n)-.7,.35)))};
document.body.innerHTML='<div id=a></div><img id=ck>';
const css=document.createElement("style");css.textContent=`*{margin:0}body{width:1080px;height:1920px;overflow:hidden;background:#fff}svg{position:absolute;inset:0;width:1080px;height:1920px}#ck{position:absolute;left:140px;top:240px;width:800px;display:none}@font-face{font-family:N;src:url(../../assets/fonts/atkinson-next-800.woff2)}`+(typeof FONTS=="undefined"?{}:FONTS,Object.entries(typeof FONTS=="undefined"?{}:FONTS).map(([k,v])=>`@font-face{font-family:${k};src:url(../fonts/${v}.woff2)}`).join(""));document.head.append(css);
const TR={d:.4,f:(a,b,k)=>`<g transform="translate(${-1100*io(k)} 0)">${a}</g><g transform="translate(${1100*(1-io(k))} 0)">${b}</g>`};
const run=(SC,{bg="",over=()=>"",defs=""}={})=>{const ck=document.getElementById("ck");
 window.draw=t=>{let h="";const fin=t>=OUT;ck.style.display=fin?"block":"none";
  if(fin){ck.src=OI[Math.floor(c((t-OUT)*30,0,OI.length-1))];ck.style.transform=`translateY(${(1-o(p(t,OUT,.4)))*160}px)`;h=outro(t);const w=p(t,OUT,.35);if(w<1)h+=`<rect y="${-1920*io(w)}" width="1080" height="1920" fill="#1F4E9C"/>`}
  else{let n=0;SC.forEach((q,i)=>{if(t>=q[0])n=i});const k=n?p(t,SC[n][0],SC[n][2]??TR.d):1;h=(typeof bg=="function"?bg(t):bg)+(k<1?TR.f(SC[n-1][1](t),SC[n][1](t),k,t):SC[n][1](t))+over(t)+cap(t)+examTag(t);const w=p(t,OUT-.3,.3);if(w>0)h+=`<rect y="${1920*(1-io(w))}" width="1080" height="1920" fill="#1F4E9C"/>`}
  document.getElementById("a").innerHTML=`<svg viewBox="0 0 1080 1920"><defs>${defs}</defs>${h}</svg>`};
 window.prep=async()=>{for(const f of["N",...Object.keys(typeof FONTS=="undefined"?{}:FONTS)])await document.fonts.load("20px "+f);for(let i=1;i<=75;i++){const m=new Image;m.src=`../coq/${String(i).padStart(3,"0")}.jpg`;await m.decode();OI.push(m.src)}}};
