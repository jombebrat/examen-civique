from son import *
# lyre, tambourin et flûte, mode dorien
b=60/116
mel=[74,None,77,76,74,72,69,None,72,74,76,72,74,None,69,None,77,79,81,79,77,76,74,None,76,74,72,69,74,None,None,None]
dr=[(50,57,62),(48,55,60),(50,57,65),(45,57,60)]
def lyre(t0,t1,fl=1,g=1,tr=0):
    k=0;t=t0
    while t<t1-.04:
        c=dr[(k//8)%4];n=[0,2,1,2,0,2,1,1][k%8]
        add(m,t,gui(c[n]+tr+(12 if k%2 else 0),.9),.3*g,-.25)
        if k%4==0:add(m,t,bas(c[0]-12+tr,.6),.4*g);add(m,t,tam(),.4*g)
        if k%4==3 or k%8==6:add(m,t,tam(.15),.2*g)
        if k%2==1:add(m,t,np.diff(noi(.09,1),append=0)*np.exp(-45*X(.09)),.1*g,.4)
        x=mel[k%32]
        if fl and x:add(m,t,flu(x+tr,b*.52*(1.9 if mel[(k+1)%32] is None else 1)),.16*g,.25)
        t+=b/2;k+=1
def rire(t,n=5,h=64):
    for i in range(n):
        x=X(.12);h2=f(h-i*1.5)*(1+.18*np.exp(-22*x));ph=2*np.pi*np.cumsum(h2)/sr;s=(sum(np.sin(k*ph)*a for k,a in((1,.5),(2,.8),(3,1),(4,.6),(5,.25))))*env(x,.12,.015,.06);add(fx,t+i*.135,s,.09,(-1)**i*.5)
def tess(t,d=.6):
    for _ in range(int(d*60)):add(fx,t+r.random()*d,tic(r.uniform(2500,5200)),.07,r.uniform(-.8,.8))
def cocorico(t,g=.14):
    for d,n,l in((0,67,.13),(.16,72,.13),(.32,76,.14),(.5,79,.55)):
        x=X(l);h=f(n)*(1+(.03*np.sin(2*np.pi*13*x)) )*(1-.12*np.maximum(0,x/l-.6)*(l>.3));ph=2*np.pi*np.cumsum(h)/sr;add(fx,t+d,sum(np.sin(k*ph)/k**.6 for k in range(1,8))*env(x,l,.02,.06),g)
lyre(.02,A(1)-.25);tess(0,.5)
rire(A(0)+1.65);rire(A(0)+1.75,4,58)
lyre(A(1)-.05,A(4)-.05,1,1)
for i in range(1,13):
    if i not in(9,):tess(A(i)-.2)
for i in(2,3):add(fx,A(i)+(E(i)-A(i))*.55,boum(.3),.6)
rire(A(4)+.55,6);rire(A(4)+.7,6,57);rire(A(4)+.8,5,69)
lyre(A(5)-.05,A(6)-.2,0,1,-2);rire(A(5)+2.2,5,60)
lyre(A(6)-.05,A(7)-.1,1,1.15)
for i in range(8):add(m,A(7)+i*.42,tam(),.6);add(m,A(7)+i*.42+.28,tam(.15),.3)
for n in(50,57):add(m,A(7),stg(n,3.6),.05)
add(fx,A(7)+.93,boum(),1.);
for d,n in((0,57),(.18,62),(.36,65),(.54,69)):add(m,A(8)-.05+d,tpt(n,.5 if n==69 else .17),.06)
tess(A(9)-.05,1.2);tess(A(9)+.3,1.2)
for i in range(7):add(fx,A(9)+i*.12,mar(79-i*3,.4),.14)
lyre(A(10)-.1,O,1,1.05)
cocorico(A(12)+.42,.17)
mix()
