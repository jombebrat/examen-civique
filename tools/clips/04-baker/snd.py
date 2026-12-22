from son import *
# charleston : banjo, tuba, clarinette
b=60/200
ch=[(41,(60,65,69)),(43,(59,62,67)),(36,(60,64,67)),(45,(60,64,69)),(38,(60,62,66)),(43,(59,65,67)),(36,(60,64,67)),(36,(58,64,67))]
ml=[72,0,0,76,0,0,79,0,81,0,79,76,0,0,0,0,74,0,0,77,0,0,81,0,79,0,77,74,0,0,72,0]
def ch20(t0,t1,cl=1,g=1):
    k=0;t=t0
    while t<t1-.04:
        rt,c=ch[(k//4)%8]
        if k%2==0:
            x=X(b*1.5);add(m,t,(np.sin(2*np.pi*f(rt+(0 if k%4==0 else 7)-(0 if rt<44 else 12))*x)+.4*np.sin(4*np.pi*f(rt+(0 if k%4==0 else 7)-(0 if rt<44 else 12))*x))*env(x,b*1.5,.02,.08)*np.exp(-2*x),.42*g)
        else:
            for i,n in enumerate(c):add(m,t+i*.008,gui(n+12,.25),.2*g,-.3)
        if k%8 in(0,3):add(m,t,tch(.1),.16*g,.4)
        n=ml[k%32]
        if cl and n:add(m,t,cla(n,b*1.7),.09*g,.2)
        t+=b;k+=1
def esp(t0,t1,g=1):
    k=0;t=t0;ns=[45,52,57,56,45,52,55,54]
    while t<t1-.05:add(m,t,piz(ns[k%8],.4),.42*g,-.2);add(m,t+.15,tic(1800),.12*g,.4);(k%8==4) and add(m,t,cla(69 if k%16==4 else 68,.5),.06*g,.3);t+=.3;k+=1
ch20(.02,A(1)-.05);chord(m,A(1)-.03,(57,60,63,66),lambda n:stg(n,1.3,.05),.07);esp(A(1)+.3,A(2)-.3)
ch20(A(2)-.15,A(4)-.1);esp(A(4)-.05,A(5)-.15);add(fx,A(4)+1.1,swo(.4),.5)
ch20(A(5)-.05,A(7)-.15);esp(A(7)-.05,A(9)-.2)
ch20(A(9)-.05,A(10)-.15,1,1)
for i,ns in enumerate(((60,64,67),(65,69,72),(67,71,74),(72,76,79))):
    for n in ns:add(m,A(10)-.05+i*.95,stg(n-12,1.4),.06);add(m,A(10)-.05+i*.95,tpt(n,.9),.018)
    add(m,A(10)-.05+i*.95,boum(),.4)
ch20(A(12)-.1,O)
sg=A(0)+(E(0)-A(0))*.62
for i in range(9):add(fx,sg+i*.075,tch(.09),.35)
add(fx,sg-.4,swo(.35),.4);add(fx,A(1)-.03,boum(.4),.6);add(fx,A(3)+.95,pop(),.35);add(fx,A(5)+.85,cel(84),.25);add(fx,A(5)+.95,cel(88),.2)
for i in range(5):add(fx,A(6)-.15+i*.18,pas(),.4)
add(fx,A(6)+1.65,pop(),.4);add(fx,A(6)+1.65,cel(79),.2)
w=A(7)+(E(7)-A(7))*.52;add(fx,w-.1,tch(.35,1),.5);add(fx,w,noi(1.7,12)*np.sin(np.pi*X(1.7)/1.7),.07)
for i in range(16):add(fx,w+i*.095,cel(81+[0,3,7,10][i%4]+i//4,.6),.05,r.uniform(-.6,.6))
add(fx,A(8)+.7,tch(.3),.4);add(fx,A(9)-.1,swo(.4),.5);add(fx,A(9)+.15,cloche(76,1.6),.16)
add(fx,A(13)+.25,pop(),.35);add(fx,A(13)+1.7,pop(),.4)
mix()
