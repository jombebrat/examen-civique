"""Dessine les illustrations du site (assets/illustrations/*.webp). Usage : python3 tools/illustrations/rendre.py [nom ...]"""
import sys,os,io,pathlib
from PIL import Image
from playwright.sync_api import sync_playwright
ici=pathlib.Path(__file__).resolve().parent;out=ici.parent.parent/"assets/illustrations";out.mkdir(exist_ok=True)
(ici/"page.html").write_text('<!doctype html><meta charset=utf-8><body><script>const M=[[0,1],[1,2],[2,3],[3,4]],C=[];const FONTS={};</script><script src=moteur.js></script><script src=carte.js></script><script src=dessins.js></script>')
with sync_playwright() as p:
    b=p.chromium.launch(args=["--allow-file-access-from-files"]);g=b.new_page(viewport={"width":800,"height":500},device_scale_factor=1.2)
    g.on("pageerror",lambda e:print("ERR",e));g.goto(f"file://{ici}/page.html")
    g.add_style_tag(content=f'@font-face{{font-family:J;src:url(file://{ici}/bowlby-one.woff2)}}svg{{width:800px!important;height:500px!important}}body{{width:800px;height:500px}}')
    g.evaluate("document.fonts.load('20px J')")
    for n in sys.argv[1:] or g.evaluate("Object.keys(D_)"):
        g.evaluate("n=>{document.getElementById('a').innerHTML=`<svg viewBox='-400 -250 800 500'>${D_[n]()}</svg>`}",n)
        im=Image.open(io.BytesIO(g.screenshot(type="png"))).convert("RGB");im.save(out/f"{n}.webp",quality=80,method=6)
    b.close()
