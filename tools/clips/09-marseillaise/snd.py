from son import *
# La Marseillaise (1792, domaine public), fifre, tambour, puis cordes
q=.5
MM=[(62,.25),(62,.75),(62,.25),(67,1),(67,1),(69,1),(69,1),(74,1.5),(71,.5),(67,.75),(67,.25),(71,.75),(67,.25),(64,1),(72,2),(69,.75),(66,.25),(67,2.75),(67,.75),(69,.25),(71,1),(71,1),(71,1),(72,.75),(71,.25),(71,1),(69,2),(69,.75),(71,.25),(72,1),(72,1),(72,1),(74,.75),(72,.25),(71,2.75)]
def mel(t0,t1,ins,g=.1,sp=1,tr=0,i0=0,pan=0,bass=0,dr=0):
    t=t0;i=i0
    while t<t1-.08:
        n,d=MM[i%len(MM)];D=min(d*q*sp,t1-t)
        add(m,t,ins(n+tr,D*.95),g,pan);t+=d*q*sp;i+=1
    if bass or dr:
        t=t0+(1.25*q*sp if i0==0 else 0);k=0;B=[43,43,50,43,43,43,48,50,43,43,43,50,43,50,50,43]
        while t<t1-.05:
            if bass:add(m,t,bas(B[k%16],q*sp),bass)
            if dr:
                add(m,t,tam(.3),dr);add(m,t+q*sp*.5,np.diff(noi(.09,2),append=0)*np.exp(-34*X(.09)),dr*.5)
                if k%2:add(m,t+q*sp*.75,np.diff(noi(.08,2),append=0)*np.exp(-34*X(.08)),dr*.4)
            t+=q*sp;k+=1
W=lambda i,k:A(i)+(E(i)-A(i))*k
fif=lambda n,d:flu(n+12,d)+.3*flu(n,d)
mel(.02,A(1)+.1,fif,.14,.85,0,3,0,.35,.35)
add(fx,A(1)+.15,swo(.6),.7);add(fx,A(1)+.7,cloche(45,1.8),.4);add(fx,A(1)+.7,boum(),1.1)
for n in(43,50,55,58):add(m,A(1)+.65,stg(n,1.8,.05),.06)
for i in range(14):add(m,A(2)-.1+i*.25,tam(.2),.35 if i%4 else .6)
add(fx,W(2,.62),boum(.7),1.2);add(m,A(2),stg(43,3.2),.06);add(m,A(2),stg(50,3.2),.05)
k=0;t=A(3)-.1
while t<A(4)-.3:add(m,t,piz([55,62,67,71,69,62,66,62][k%8]-12*(k%2==0),.4),.35);t+=.25;k+=1
add(fx,A(3)+.9,pop(),.35);add(fx,W(3,.72),pop(),.35)
mel(A(4)-.15,A(5)-.25,lambda n,d:cel(n,1.4),.16,1,0,0)
for i in range(8):add(fx,A(4)-.2+i*.2,tch(.1),.2,.3)
mel(A(5)-.1,A(7)-.1,lambda n,d:fif(n,d)+.35*tpt(n,d,.3),.11,.8,0,3,0,.45,.6)
for i in range(16):add(fx,A(5)-.2+i*.2,pas(),.35,r.uniform(-.4,.4))
add(fx,A(6)-.1,tch(.3,1),.5);add(fx,A(6)+.12,tch(.25,1),.5)
mel(A(7)-.05,A(8)+.9,lambda n,d:cla(n-12-(1 if n%12 in(11,4) else 0),d),.13,1.3,0,3)
add(fx,W(7,.62),swo(.5),.4);add(fx,W(7,.62)+.65,clac(),1);add(fx,W(7,.62)+.65,cloche(79,1),.15)
add(fx,A(8)+.1,swo(.5),.7);w=W(8,.6);add(fx,w,swo(.5),.6);add(fx,w+.5,cloche(45,1.8),.4);add(fx,w+.5,boum(),1.1)
for i in range(11):add(m,A(9)-.1+i*.09*1.2,np.diff(noi(.08,2),append=0)*np.exp(-34*X(.08)),.2+.04*i)
w=W(9,.62);add(fx,w,tch(.18,1),.8);add(fx,w+.2,boum(.6),1.2)
mel(A(10)-.05,A(11)-.3,lambda n,d:pno(n-12,2),.22,1.6,0,3)
mel(A(11)-.15,A(12)-.2,lambda n,d:tpt(n,d)+.9*stg(n,d,.04)+.5*fif(n,d),.075,.85,0,3,0,.55,.6)
for ns,d in(((55,59,62),0),((52,55,60),1.7)):
    for n in ns:add(m,A(11)-.1+d,stg(n,1.7),.04)
mel(A(12)-.05,O,fif,.12,.85,0,0,0,.4,.3);add(fx,A(13)-.02,pop(),.4)
mix()
