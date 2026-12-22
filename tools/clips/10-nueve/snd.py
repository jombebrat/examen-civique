from son import *
# guitare espagnole (mode phrygien), palmas, puis marche
W=lambda i,k:A(i)+(E(i)-A(i))*k
ch=[(45,(57,60,64,69)),(43,(55,59,62,67)),(41,(53,57,60,65)),(40,(56,59,64,68))]
b=60/112
def esp(t0,t1,g=1,pal=1,mel=1,tam_=0):
    k=0;t=t0;ml=[76,77,76,74,72,71,72,74,71,72,71,69,68,69,71,68]
    while t<t1-.05:
        rt,c=ch[(k//8)%4]
        if k%8 in(0,3,6):
            for i,n in enumerate(c):add(m,t+i*.014,gui(n,1.0),.22*g,-.2)
        if k%4==0:add(m,t,bas(rt,.6),.35*g)
        if k%8 in(1,4,5,7):add(m,t,gui(c[k%4]+12,.5),.14*g,.3)
        if mel and k%2==0:add(m,t,gui(ml[(k//2)%16],.9),.3*g,.15)
        if pal and k%8 in(2,3,6):add(m,t,clap(),.3*g,.4)
        if tam_:add(m,t,tam(.25),tam_*(1 if k%4==0 else .45))
        t+=b/2;k+=1
def bombe(t,d):add(fx,t,np.diff(noi(d,2),append=0)*env(X(d),d,.04,.1),.4)
def moteur(t,d,g=.2):x=X(d);add(fx,t,(lp(noi(d,30),20)*(1+.8*np.sign(np.sin(2*np.pi*23*x)))+.4*np.sin(2*np.pi*46*x))*env(x,d,.3,.4),g)
esp(.02,A(1)-.15);add(fx,W(0,.6),pop(),.35,-.4);add(fx,W(0,.8),pop(),.35,.4)
bombe(A(1)-.15,.7)
for i,n in enumerate((57,60,64,69,68,64,59,56)):add(m,A(1)-.1+i*.26,gui(n,1.8),.42)
esp(A(2)-.1,A(4)-.1,.95,0,1,.3);bombe(W(2,.45),.6);bombe(W(3,.45),.55);add(fx,W(3,.6),boum(.4),.7)
for i in range(26):add(fx,A(4)+i*.045,tic(1900+i*50),.13)
esp(A(4)-.05,A(5)-.2,1,1,1,.35)
moteur(A(5)-.3,A(8)+1.4-A(5),.3)
esp(A(5)-.1,A(8)-.1,1,1,0,.75);bombe(W(6,.5),.4);bombe(W(6,.76),.4)
add(fx,A(7),pop(),.35,-.3);add(fx,A(7)+.25,pop(),.35,.3)
esp(A(8)-.05,A(9)-.1,1.1,1,1,.75)
for i in range(9):add(fx,A(9)-.1+i*.27,cloche([52,59,56,64,52,59,56,61,52][i],2.6),.24,(-1)**i*.5)
for n in(52,59,64,68):add(m,A(9)-.1,stg(n,2.4),.04)
for i,n in enumerate((69,68,64,60,57,56,52,45)):add(m,A(10)-.1+i*.32,gui(n,1.8),.42)
esp(A(11)-.1,O,1,1,1,.4);bombe(A(12)-.05,.6);add(fx,A(12)+.1,boum(.4),.7)
mix()
