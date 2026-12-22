from son import *
b=60/118
pr=[(45,(60,64,67,72)),(38,(60,65,69,72)),(43,(59,62,65,71)),(36,(59,64,67,71))]
def disco(t0,t1,g=1,full=1):
    k=0;t=t0
    while t<t1-.03:
        rt,c=pr[(k//16)%4];q=k%16
        if q%4==0 and full:add(m,t,kick(),.75*g)
        if q%8==4 and full:add(m,t,clap(),.4*g)
        add(m,t,hh(.09 if q%4==2 else .03),(.4 if q%4==2 else .14)*g,.3)
        add(m,t,bas(rt-(0 if q%4<2 else -12)+(7 if q in(11,) else 0),.22),.5*g if q%2==0 or q in(3,11) else 0)
        if q in(3,6,11,14):
            for n in c:add(m,t,gui(n+12,.16),.09*g,-.4)
        if q==0:
            for n in c:add(m,t,stg(n+12,b*3.8,.15),.022*g,.2)
        if q in(12,13,14,15) and (k//16)%2:add(m,t,stg(c[q-12]+24,.16,.02),.05*g,.2)
        t+=b/4;k+=1
def doux(t0,t1,g=1,mi=0):
    k=0;t=t0;P=[(45,(60,64,67)),(41,(60,64,69)),(36,(60,64,67)),(43,(59,62,67))]
    while t<t1-.05:
        rt,c=P[(k//4)%4]
        if k%4==0:
            add(m,t,bas(rt,1.6),.45*g)
            for n in c:add(m,t,ep(n,2.2),.1*g);add(m,t,stg(n,min(2.4,t1-t+.2)),.02*g)
        if k%4 in(2,3):add(m,t,ep(c[k%3]+12,1),.09*g,.3)
        t+=.52;k+=1
disco(.02,A(1)-.1);add(m,A(1)-.08,np.diff(noi(.25,2),append=0)*env(X(.25),.25),.5)
def star(t):
    for i,n in enumerate((72,76,79,84,88,91)):add(fx,t+i*.05,cel(n,1),.12,(-1)**i*.5)
add(fx,(A(0)+.62*(E(0)-A(0))),pop(),.4);add(fx,A(1)-.02,boum(),1.2);disco(A(1)+.62,A(4)-.25);add(fx,A(1)+.6,cloche(69,1.2),.16);star(A(2)-.05)
# bande qui s'arrête : le disco se coupe net
x=X(.5);add(m,A(4)-.25,np.sin(2*np.pi*np.cumsum(220*(1-x/.5)**1.5)/sr)*env(x,.5,.01,.1),.25)
for n in(33,45,52):add(m,A(4)+.3,stg(n,E(5)-A(4)+.2,1),.05)
add(fx,A(4)+.05,clac(),.5);add(fx,A(4)+(E(4)-A(4))*.78,tch(.25,1),.5);x=X(.3);add(fx,A(4)+(E(4)-A(4))*.78,np.sin(2*np.pi*(1800*x-2600*x*x))*env(x,.3),.1)
add(fx,A(5),cloche(45,3),.3)
doux(A(6)-.15,A(9)-.1,1);add(fx,A(6)+1.9,pop(),.3)
for i in range(7):add(fx,A(7)+1.4+i*.075,tch(.08),.25)
for i in range(10):add(fx,A(8)+1.0+i*.07,tic(1500+i*150),.15)
for i in range(18):add(fx,A(9)-.05+i*.03,tch(.05),.14,r.uniform(-.7,.7))
add(fx,A(9)+.72,boum(),.9)
for i,ns in enumerate(((60,64,67),(65,69,72),(67,71,74))):
    for n in ns:add(m,A(9)+.72+i*.42,stg(n,1.4,.08),.05)
for i in range(60):add(fx,A(9)+.9+r.random()*1.0,clap(),.05*r.random(),r.uniform(-.9,.9))
doux(A(10)-.05,A(11)-.15,1);add(fx,A(10)+1.5,swo(.5),.5);add(fx,A(10)+1.85,cel(79),.3);add(fx,A(10)+1.95,cel(84),.3)
disco(A(11)-.1,O,.8);add(fx,A(12)-.02,pop(),.4)
mix()
