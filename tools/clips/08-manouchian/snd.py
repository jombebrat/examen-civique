from son import *
# piano seul, presque rien ; le tampon fait la percussion
def tamp(t,g=1.5):add(fx,t,boum(.5),g);add(fx,t,clac(),g*.9);add(fx,t+.02,noi(.12,3)*np.exp(-40*X(.12)),.5)
W=lambda i,k:A(i)+(E(i)-A(i))*k
def phrase(t0,t1,st,g=1,oc=0):
    k=0;t=t0
    while t<t1-.1:
        bs,ns=st[(k//6)%len(st)]
        if k%6==0:add(m,t,pno(bs,2.6),.34*g,-.2)
        add(m,t,pno(ns[k%6%len(ns)]+oc,1.8),.2*g,.2*(-1)**k);t+=.4;k+=1
Am=(45,(64,69,72,71,69,64));F_=(41,(65,69,72,76,72,69));C=(48,(64,67,72,74,72,67));Gs=(43,(62,67,71,74,71,67));Dm=(38,(62,65,69,72,69,65));Ee=(40,(64,68,71,74,71,68))
add(m,.05,pno(45,3),.35);add(m,.05,pno(57,3),.2)
tamp(W(0,.52)+.12);tamp(W(0,.86)+.12)
for n in(45,57,60,64):add(m,A(1)-.1,pno(n,3),.2)
phrase(A(2)-.2,A(4)-.2,[Am,F_,C,Gs])
for i in range(12):add(fx,W(3,.66)+i*.1,tch(.08,3),.16,.3)
add(fx,A(4)-.3,tch(.4,4),.5);add(m,A(4),pno(45,2.6),.35);tamp(A(5)+.1,1.9)
add(fx,A(6)-.3,tch(.4,4),.5);add(m,A(6),pno(44,2.6),.35);tamp(A(7)+.1,1.9)
phrase(A(8)-.3,A(10)-.3,[Am,F_,Dm,Ee],1.25)
for i in range(10):add(fx,A(8)-.2+i*.13,tch(.16,3),.2,r.uniform(-.7,.7))
for i in range(5):add(fx,A(9)-.05+(i>0)*1.35+i*.12,tch(.2,3),.4,(-1)**i*.5);add(fx,A(9)+(i>0)*1.35+i*.12+.1,clac(),.35)
# battements de cœur, puis silence
for i in range(3):
    t=A(10)-.2+i*.85;add(fx,t,kick(.3),.9);add(fx,t+.2,kick(.3),.6)
add(m,W(10,.72),pno(33,4.5),.5);add(m,W(10,.72),pno(45,4.5),.25)
for i in range(6):add(m,A(11)-.05+i*.18,pno([64,69,72,76,81,84][i],2.4),.11)
for i,(ns) in enumerate(((41,65,69,72),(43,67,71,74),(48,67,72,76),(48,72,76,79))):
    for n in ns:add(m,A(12)-.1+i*.95,pno(n,2.6),.2);add(m,A(12)-.1+i*.95,stg(n,1.5,.3),.03)
phrase(A(13)-.1,O-.2,[C,Gs,Am,F_],1.0)
for t in(A(14),W(14,.55),W(15,.45)):add(fx,t,boum(.3),.5)
mix(gm=.5)
