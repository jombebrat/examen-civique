"""Illustrations tirées des clips (tools/clips) : mêmes dessins que les vidéos."""
import io,sys,pathlib
from PIL import Image
from playwright.sync_api import sync_playwright
C=pathlib.Path("/home/claude/clips");out=pathlib.Path(__file__).resolve().parents[2]/"assets/illustrations"
svg=lambda h:"document.body.style.background='none';document.getElementById('a').innerHTML=`<svg viewBox='-400 -250 800 500' style='width:800px;height:500px'>`+"+h+"+`</svg>`"
bg=lambda c:f"F(rc(-400,-250,800,500),'{c}')"
J=[("joconde","01-joconde",svg(bg("#CFE3DD")+"+F(rc(-400,176,800,24),'#B4CFC7')+F(rc(-400,200,800,60),'#E3C79A')+g(0,-34,.8,lisa(0))+gens(-270,50,.92,TL,1)+gens(270,50,.92,RD,2)")),
("outre-mer","02-fuseaux",svg(bg("#EDF2F6")+"+`<g transform='translate(-400 -540) scale(.74)'>`+carte(9,-9,0)+'</g>'")),
("baker","04-baker",svg(bg("#FBF6EA")+"+`<g transform='translate(0 60)'>`+even(0,190,380,25,1,'#EBD9AE')+'</g>'+g(0,90,.68,jo(1))")),
("notre-dame","05-notre-dame",svg(bg("#E4F0F6")+"+F(rc(-400,190,800,60),'#A9BF86')+g(0,196,.48,nd())")),
("victor-hugo","05-notre-dame",svg(bg("#E4F0F6")+"+F(rc(-400,190,800,60),'#D6C7A8')+g(-70,196,.66,hugo())+g(190,196,.36,nd())+plume(60,150,8).replace('scale(1)','scale(.9)')")),
("mont-saint-michel","06-mont",svg(bg("#FCE4CC")+"+F(el(260,-150,44),'#F7B98C')+nuag(-280,-150,.7)+`<g transform='translate(0 160) scale(.95)'>`+mer(1,0)+'</g>'+F('M-400 190Q-160 150 0 154T400 190V170Q160 130 0 134T-400 170Z',SAB)+g(0,162,.46,mont())")),
("badinter","07-guillotine",svg(bg("#FBEFD9")+"+arcs(0,10,235,0,.98)+g(0,60,.54,bad(1))")),
("resistance","08-manouchian",svg(bg("#FAF7F0")+"+`<g transform='translate(-400 -470) scale(.741)'>`+toits()+'</g>'+[[-250,-120,-14,1],[-90,-170,10,0],[60,-90,-8,1],[210,-160,16,1],[320,-60,-12,0],[-330,-10,12,1],[-40,-40,20,1]].map(([x,y,r,w])=>g(x,y,.8,P(rc(-46,-60,92,120,4),w?WH:RD,4,8,.12)+[0,1,2,3].map(j=>K(`M-28 ${-34+j*22}H${j==3?4:28}`,w?IK:WH,5)).join(''),r)).join('')")),
("panthéon".replace("é","e"),"08-manouchian",svg(bg("#FAF7F0")+"+`<g transform='translate(-324 -430) scale(.6)'>`+pant(1)+'</g>'+fleur(-300,210,.7)+fleur(300,210,.7)")),
("marseillaise","09-marseillaise",svg(bg("#FCF9F1")+"+`<g transform='translate(-400 -420) scale(.741)'>`+por(560,{gap:56,w:1200})+clef(110,560,1)+note(300,560+56,1.1,BL)+note(820,560-28,1.1,RD)+note(980,560+28,1.1,IK)+'</g>'+g(0,30,.92,pn(0,0,1,{hat:'bic',m:1,mouth:1,arm:[-60,-90]},1))")),
("liberation","10-nueve",svg(bg("#F7F2E6")+"+`<g transform='translate(-324 -436) scale(.6)'>`+hdv(1)+'</g>'+F(rc(-400,212,800,10),IK)+cloch(-290,-130,.62,.2,0)+cloch(290,-130,.62,.2,2)+g(0,186,.36,ht('',0,0))"))]
CR=[("coq","03-coq",1.0),("napoleon","03-coq",19.2),("maillot","03-coq",27.6)]
with sync_playwright() as p:
    b=p.chromium.launch(args=["--allow-file-access-from-files"])
    for n,c,js in J:
        g=b.new_page(viewport={"width":800,"height":500},device_scale_factor=1.2);g.on("pageerror",lambda e:print(n,"ERR",e));g.goto(f"file://{C}/{c}/f.html");g.evaluate("prep()");g.evaluate("()=>{"+js+"}");g.add_style_tag(content="svg{width:800px!important;height:500px!important}body{width:800px;height:500px}")
        Image.open(io.BytesIO(g.screenshot())).convert("RGB").save(out/f"{n}.webp",quality=80,method=6);g.close()
    for n,c,t in CR:
        g=b.new_page(viewport={"width":1080,"height":1920});g.goto(f"file://{C}/{c}/f.html");g.evaluate("prep()");g.evaluate(f"draw({t})")
        im=Image.open(io.BytesIO(g.screenshot(clip=dict(x=54+66,y=262+66,width=972-132,height=940-132)))).convert("RGB");h=600;w=round(im.width*h/im.height);im=im.resize((w,h),Image.LANCZOS);bgc=(231,221,202);o=Image.new("RGB",(960,600),bgc)
        # prolonge le fond de mosaïque de chaque côté
        s=im.crop((0,0,24,h))
        x=(960-w)//2
        while x>0:x-=24;o.paste(s,(x,0))
        x=(960-w)//2+w
        while x<960:o.paste(s,(x,0));x+=24
        o.paste(im,((960-w)//2,0));o.save(out/f"{n}.webp",quality=80,method=6);g.close()
    b.close()
