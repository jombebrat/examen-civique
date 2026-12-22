from son import *
# boîte à musique (célesta), cordes, cloche
b=.5
pr=[(48,(60,64,67,72)),(43,(59,62,67,74)),(45,(60,64,69,72)),(41,(60,65,69,77)),(48,(60,64,67,76)),(43,(59,62,65,74)),(48,(60,64,67,72)),(43,(59,62,67,71))]
ml=[84,None,88,86,84,None,83,None,81,None,84,83,81,None,79,None,88,None,91,89,88,None,86,None,84,86,83,None,84,None,None,None]
def boite(t0,t1,me=1,st=1,g=1,mn=0):
    k=0;t=t0
    while t<t1-.05:
        rt,c=pr[(k//4)%8]
        fl=lambda n:n-(1 if mn and n%12 in(4,9,11) else 0)
        add(m,t,cel(fl(c[[0,2,1,3][k%4]]),1.4),.12*g,-.3)
        add(m,t+b/2,cel(fl(c[[2,3,2,1][k%4]]+0),1),.07*g,.3)
        if k%4==0:
            add(m,t,bas(rt-0,1.2),.3*g)
            if st:
                for n in c[:3]:add(m,t,stg(fl(n),min(b*4.3,t1-t+.3)),.028*g)
        n=ml[k%32]
        if me and n:add(m,t,cel(n,1.8),.17*g,.1)
        t+=b;k+=1
def page(t):add(fx,t,tch(.4,4),.6);add(fx,t+.1,swo(.3),.4);add(fx,t+.45,clac(),.35)
boite(.02,A(1)-.2);add(fx,1.75,swo(.5),.5);add(fx,2.0,pop(),.3)
for i in(1,2,3,4,5,7,8,9,10,11):page(A(i)-.3)
boite(A(1)-.05,A(5)-.25,0,1,.9,1)
w=A(2)+(E(2)-A(2))*.62
for i in range(3):add(fx,w+i*.14,clac(),.8,(i-1)*.6);add(fx,w+i*.14+.35,boum(.3),.6,(i-1)*.6)
for i in range(4):add(fx,A(3)+.1+i*.16,clac(),.45,r.uniform(-.5,.5))
for i in range(2):add(fx,A(4)+.35+i*.9,boum(.3),.8,.4);add(fx,A(4)+.35+i*.9,clac(),.8,.4)
boite(A(5)-.05,A(8)-.25,1,1,1);
for i in range(10):add(fx,A(5)+.5+i*.11,tch(.08),.2,.4)
add(fx,A(6)-.05,boum(.35),.5)
for d in(.05,.5,.95):add(fx,A(7)+d,cloche(64,1.4),.13,-.5)
add(fx,A(7)+.65,pop(),.35,.5)
for i in range(5):add(fx,A(7)+.75+i*.2,tam(.12),.3,.5)
boite(A(8)-.05,A(10)-.25,1,1,1.2)
for i in range(9):add(fx,A(8)+.05+i*.09,pop(),.22,(i-4)/5)
for i in range(6):add(fx,A(9)+.05+i*.17,clac(),.5,(-1)**i*.6)
x=X(A(11)-A(10));add(fx,A(10)-.1,noi(A(11)-A(10),16)*np.minimum(1,x*3)*.6+lp(noi(A(11)-A(10),2)*(r.random(len(x))>.9985)*8,20),.25)
for n in(41,48,53,56):add(m,A(10)-.1,stg(n,A(11)-A(10)+.2,.3),.07)
add(fx,A(10)+1.3,boum(),1.)
for d,ns in((0,(60,64,67)),(.35,(65,69,72)),(.7,(67,72,76))):
    for n in ns:add(m,A(11)-.05+d,stg(n,1.9,.1),.045);add(m,A(11)-.05+d,cel(n+12),.1)
for i in range(4):add(fx,A(11)+.4+i*.6,cloche([60,64,57,62][i],2.4),.13,(-1)**i*.4)
boite(A(12)-.1,O);add(fx,A(12)-.25,swo(.4),.5);add(fx,A(13)-.02,pop(),.4)
mix()
