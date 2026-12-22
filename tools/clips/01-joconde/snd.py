from son import *
b=60/132
ch=[(38,(65,69,72,76)),(43,(65,69,71,76)),(36,(64,67,71,74)),(45,(64,67,73,76))]
def swing(t0,t1,mel=1,g=1):
    k=0;t=t0
    while t<t1-.05:
        rt,c=ch[(k//4)%4];w=[0,4,7,10 if k//4%2 else -1][k%4]
        add(m,t,bas(rt+w,.6),.55*g);add(m,t,ride(),.5*g,.4)
        if k%2:add(m,t,balai(),.3*g,.3);add(m,t+b*.66,ride(.2),.3*g,.4)
        if k%4 in(1,3) and (k//4)%2==0 or k%8==6:
            for n in c:add(m,t+(b*.66 if k%4==3 else 0),pno(n,.35),.07*g,-.3)
        if mel and (k//8)%2==1:
            for d,n in(((0,c[3]),(.66,c[2])) if k%2 else ((.33,c[1]+12),)):add(m,t+d*b,cla(n,.22),.05*g,-.2)
        t+=b;k+=1
swing(.05,A(6)+.9);swing(A(7)-.05,A(9)-.3,1);swing(A(9)-.1,A(11)-.12,0,.7);swing(A(12)-.1,O,1)
for n in(62,65,68,72):add(m,A(11)+.05,tpt(n,.5),.05)
for i,n in enumerate((69,68,67,66)):add(m,A(11)+.62-.0+i*0,tpt(n,.02),0)
add(fx,.95,swo(.35),.6);add(fx,1.35,pop(),.35);add(fx,1.55,clac(),.5)
for i in range(4):add(fx,2.35+i*.24,pas(),.6)
add(fx,A(1)-.3,swo(),.4);add(fx,W(1,.62) if 0 else A(1)+(E(1)-A(1))*.62,clac(),.7)
add(fx,A(2)+.95,swo(.5),.5)
for i in range(6):add(fx,A(3)-.1+i*.285,pas(),.5,-.4+i*.15)
add(fx,A(4)+1.05,tch(.2),.5);add(fx,A(4)+1.5,pop(),.4)
add(fx,A(5)+.95,clac(),1.);add(fx,A(5)+1.0,cloche(55,.8),.12);add(fx,A(6)-.1,swo(.45),.5);add(fx,A(7),pop(),.3)
for i in range(12):add(fx,A(8)-.2+i*.11,pas(),.18,r.uniform(-1,1))
add(fx,A(9)+.35,clac(),.4);add(fx,A(10)+1.9,pop(),.4);add(fx,A(11)+.08,boum(),1.)
for t in(A(12),A(13)-.05,A(13)+1.35):add(fx,t,pop(),.35)
mix()
