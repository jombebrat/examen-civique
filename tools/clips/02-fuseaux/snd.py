from son import *
# electro-pop légère d'aéroport : 112 bpm, guitare claire, clap
b=60/112
pr=[(53,(65,69,72,76)),(55,(67,71,74)),(52,(64,67,71,74)),(57,(64,69,72))]
def pop_(t0,t1,dr=1,g=1):
    k=0;t=t0
    while t<t1-.03:
        rt,c=pr[(k//16)%4];q=k%16
        if q in(0,3,6,10,12):add(m,t,bas(rt-12,.4),.5*g)
        if q%2==0:add(m,t,gui(c[(q//2*3)%len(c)]+(12 if q%4 else 0),.5),.16*g,(-1)**(q//2)*.4)
        if q in(4,11):
            for n in c:add(m,t,ep(n,.6),.05*g)
        if dr:
            if q%8==0 or q==6:add(m,t,kick(),.5*g)
            if q%8==4:add(m,t,clap(),.32*g)
            if q%2:add(m,t,hh(),.12*g,.3)
        t+=b/2;k+=1
def flp(t0,d,v=.5):
    t=t0
    while t<t0+d:add(fx,t,clac()[:int(.03*sr)]*np.linspace(1,0,int(.03*sr)),v*r.uniform(.5,1),r.uniform(-.6,.6));t+=r.uniform(.018,.04)
def ding(t):add(fx,t,cel(79,1.6),.28);add(fx,t+.32,cel(75,1.8),.28)
flp(0,A(1)-.1,.22);pop_(.05,A(3)-.15,0,.8)
for i in(1,2):flp(A(i)-.1,.5);add(fx,A(i)+(E(i)-A(i))*(.55 if i==1 else .6),boum(.3),.5)
flp(A(3)-.1,.6,.7);add(fx,A(3),cloche(72,1.2),.2);pop_(A(3)-.05,A(9)-.05)
for i in range(4,9):flp(A(i)-.3,.42);add(fx,A(i)-.32,swo(.45),.5)
ding(A(4)-.15);pop_(A(9)-.05,A(10)-.2,1,1.05)
for i in range(12):
    t=A(9)+.1+i*.19;add(fx,t,cloche(72+[0,2,4,7,9,12][i%6],.9),.13,(-1)**i*.5);add(fx,t+.08,noi(.35,3)*np.exp(-9*X(.35)),.14,(-1)**i*.6)
pop_(A(10)-.1,O,1,.85)
for i in range(12):add(fx,A(10)-.1+i*.085,pop(),.16,r.uniform(-.7,.7))
add(fx,A(11)-.1,swo(.4),.5);add(fx,A(12)-.02,boum(.35),.6)
mix()
