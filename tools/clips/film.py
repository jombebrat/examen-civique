import sys,subprocess,os,json,time
from multiprocessing import Process
from playwright.sync_api import sync_playwright
n=sys.argv[1];d="/home/claude/clips/"+n;os.chdir(d);T=json.load(open("m.json"))["T"];F=30;N=int(T*F)
open("index.html","w").write('<!doctype html><meta charset=utf-8><body><script src=m.js></script><script src=s.js></script>')
def run(ts,out):
    with sync_playwright() as p:
        b=p.chromium.launch(args=["--allow-file-access-from-files"]);g=b.new_page(viewport={"width":1080,"height":1920});g.on("pageerror",lambda e:print("ERR",e));g.on("console",lambda e:print("LOG",e.text));g.goto(f"file://{d}/f.html");g.evaluate("prep()")
        for i,t in ts:
            g.evaluate(f"(async()=>{{draw({t});const k=document.getElementById('ck');if(k.style.display!='none')await k.decode()}})()");out(i,g.screenshot(type="jpeg",quality=92))
        b.close()
def part(k,a,b):
    f=subprocess.Popen(f"ffmpeg -v error -y -f image2pipe -framerate {F} -c:v mjpeg -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -crf 18 -preset veryfast -colorspace bt709 -color_primaries bt709 -color_trc bt709 p{k}.mp4".split(),stdin=subprocess.PIPE)
    run([(i,i/F) for i in range(a,b)],lambda i,d:f.stdin.write(d));f.stdin.close();assert f.wait()==0
os.path.exists("index.html") and os.remove("index.html")
open("f.html","w").write('<!doctype html><meta charset=utf-8><body><script src="m.js"></script><script src="fonts.js"></script><script src="../lib.js"></script><script src="s.js"></script>')
if len(sys.argv)>2:
    ts=sys.argv[3:];run([(t,float(t)) for t in ts],lambda i,x:open(f"fr/{i}.jpg","wb").write(x))
    c=min(6,len(ts));a=sum([["-i",f"fr/{t}.jpg"] for t in ts],[]);m=len(ts)
    fc="".join(f"[{i}]scale=300:-1[a{i}];" for i in range(m))+"".join(f"[a{i}]" for i in range(m))+f"xstack=inputs={m}:fill=gray:layout="+"|".join(f"{i%c*304}_{i//c*537}" for i in range(m))
    subprocess.check_call(["ffmpeg","-v","error","-y",*a,"-filter_complex",fc,"fr/sheet.jpg"])
else:
    t0=time.time();ps=[Process(target=part,args=(k,N*k//2,N*(k+1)//2)) for k in(0,1)];[p.start() for p in ps];[p.join() for p in ps];assert all(p.exitcode==0 for p in ps)
    open("l.txt","w").write("file p0.mp4\nfile p1.mp4\n");subprocess.check_call("ffmpeg -v error -y -f concat -i l.txt -c copy v.mp4".split());print(n,"film",round(time.time()-t0))
