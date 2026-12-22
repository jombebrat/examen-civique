from son import *
# valse musette ; mineure côté prison
b=60/168
G=[(43,(59,62,67)),(43,(59,62,67)),(38,(60,62,66)),(38,(60,62,66)),(45,(60,64,69)),(38,(60,62,66)),(43,(59,62,67)),(43,(59,62,67))]
Mi=[(40,(59,64,67)),(40,(59,64,67)),(45,(60,64,69)),(45,(60,64,69)),(47,(59,63,66)),(47,(57,63,66)),(40,(59,64,67)),(40,(59,64,67))]
mG=[74,79,83,81,79,78,76,None,74,72,None,69,71,72,76,74,72,69,67,71,74,79,None,None]
mM=[71,76,79,78,76,75,76,None,71,72,None,76,75,None,71,69,None,66,67,71,76,76,None,None]
def musette(t0,t1,ch,ml,g=1,a=1):
    k=0;t=t0
    while t<t1-.04:
        rt,c=ch[(k//3)%8]
        if k%3==0:add(m,t,bas(rt,.5),.5*g)
        else:
            for n in c:add(m,t,acc(n,.13),.035*g,-.3)
            add(m,t,balai(.08),.2*g,.4)
        n=ml[k%24]
        if a and n:add(m,t,acc(n,b*(1.9 if ml[(k+1)%24] is None else .95)),.075*g,.15)
        t+=b;k+=1
def mouette(t,g=.09,pan=.4):
    for i in range(3):
        x=X(.28);h=1500-700*(x/.28)**1.5+200*np.sin(np.pi*x/.28);ph=2*np.pi*np.cumsum(h)/sr;add(fx,t+i*.33,(np.sin(ph)+.5*np.sin(2*ph)+.3*np.sin(3*ph))*env(x,.28,.05,.1),g*(1-.2*i),pan)
def vague(t,d=2.4,g=.16):add(fx,t,noi(d,9)*np.sin(np.pi*X(d)/d)**2,g)
w=A(0)+(E(0)-A(0))*.62
musette(.02,w-.02,G,mG);mouette(.35);vague(0)
add(fx,w+.18,boum(),1.3);add(fx,w+.18,cloche(43,1.6),.35);add(fx,w+.2,cloche(50,1),.2)
for n in(40,47,52):add(m,w+.2,stg(n,1.3,.05),.09)
musette(A(1)-.15,A(2)-.15,G,mG);mouette(A(1)+.3,.08,-.5);vague(A(1),2.8)
for i in range(3):
    x=X(.45);ph=2*np.pi*np.cumsum(330*(1+.07*np.sin(2*np.pi*11*x)))/sr;add(fx,E(1)-.35+i*.0,sum(np.sin(q*ph)/q**.7 for q in range(1,7))*env(x,.45,.04,.12),.05 if i==0 else 0)
musette(A(2)-.05,A(7)-.1,Mi,mM,.95)
for i in range(6):add(fx,A(2)+i*.3,pas(),.3,-.5+i*.2);add(fx,A(3)+i*.26,pas(),.3,.5-i*.2)
for i in range(3):add(fx,A(3)+.1+i*.33,cloche(76+i,.3),.09,.3)
add(fx,A(3)+1.15,boum(.4),.7)
for i in range(6):add(fx,A(4)-.1+i*.08,pop(),.2)
add(fx,A(5),pop(),.35,-.4);add(fx,A(5)+1.05,pop(),.35,.4);add(fx,A(6)+.5,boum(.4),.7)
for i in range(5):add(fx,A(7)-.1+i*.17,pas(),.4)
vague(A(7)+.4,2.0,.4);x=X(1.5)
for i in range(7):add(fx,A(8)+.1+i*.2,pop(),.2*r.uniform(.6,1),r.uniform(-.4,.4))
for k in range(16):add(m,A(7)+k*.2,piz([40,47,52,55][k%4]+k//4,.3),.35)
for i in range(30):add(fx,A(9)-.1+i*.05,tch(.05),.22)
add(fx,A(9)+1.45,boum(),.8);musette(A(9)-.1,A(10)-.1,Mi,mM,.8)
add(fx,A(10)+.95,clac(),1.);add(fx,A(10)+1.1,noi(.9,40)*np.sin(np.pi*X(.9)/.9)*(1+.8*np.sin(2*np.pi*17*X(.9))),.2)
musette(A(10)+1.2,O,G,mG,1.05);mouette(A(11)+.1,.08)
for d,n in((0,88),(.09,93)):add(fx,A(11)+1.1+d,cel(n,.9),.3)
add(fx,A(13),pop(),.4)
for i in range(1,13):add(fx,A(i)-.3,tch(.35,4),.45)
mix()
