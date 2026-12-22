# instruments communs ; chaque clip a sa propre musique dans <clip>/snd.py
import numpy as np, soundfile as sf, json, sys
J=json.load(open("m.json"));M=J["M"];T=J["T"];A=lambda i:M[i][0];E=lambda i:M[i][1]
sr=48000;N=int(sr*T);m=np.zeros((N+sr*6,2));fx=np.zeros_like(m);r=np.random.default_rng(7);O=A(-1)-.3
X=lambda d:np.arange(int(sr*d))/sr
def add(b,t,s,g=1,pan=0):
    i=int(max(0,t)*sr)
    if i>=len(b):return
    s=s[:len(b)-i];b[i:i+len(s),0]+=s*g*(1-pan*.5);b[i:i+len(s),1]+=s*g*(1+pan*.5)
f=lambda n:440*2**((n-69)/12)
def lp(s,w):return np.convolve(s,np.ones(w)/w,'same')
def noi(d,w=1):n=int(sr*d);return np.convolve(r.standard_normal(n),np.ones(w)/w**.5,'same')
env=lambda x,d,a=.01,z=.05:np.minimum(1,x/a)*np.minimum(1,np.maximum(0,d-x)/z)
def piz(n,d=.8):x=X(d);return sum(np.sin(2*np.pi*f(n)*k*x)*np.exp(-(4.5+2.5*k)*x)/k**1.1 for k in(1,2,3,4,5))*np.minimum(1,x*500)
def bas(n,d=.5):x=X(d);return (np.sin(2*np.pi*f(n)*x)+.55*np.sin(4*np.pi*f(n)*x)*np.exp(-6*x)+.25*np.sin(6*np.pi*f(n)*x)*np.exp(-12*x))*np.exp(-2.6*x)*env(x,d,.006,.05)
def pno(n,d=1.2):x=X(d);return sum(np.sin(2*np.pi*f(n)*k*(1+.0004*k*k)*x)*np.exp(-(1.8+1.1*k)*x)/k**1.25 for k in range(1,8))*env(x,d,.003,.1)
def cla(n,d):x=X(d);ph=2*np.pi*f(n)*np.cumsum(1+.003*np.sin(2*np.pi*5*x)*np.minimum(1,x*2))/sr;return (np.sin(ph)+.45*np.sin(3*ph)+.2*np.sin(5*ph)+.05*np.sin(2*ph))*env(x,d,.04,.07)
def tpt(n,d,mu=0):x=X(d);ph=2*np.pi*f(n)*np.cumsum(1+.004*np.sin(2*np.pi*5.5*x)*np.minimum(1,x*3))/sr;b=np.minimum(1,x*18);return sum(np.sin(k*ph)*b**(k*.35)/k**(.75+mu) for k in range(1,9))*env(x,d,.02,.05)
def stg(n,d,a=.4):x=X(d);ph=2*np.pi*f(n)*np.cumsum(1+.004*np.sin(2*np.pi*5.2*x+n))/sr;return sum(np.sin(k*ph)/k**1.4 for k in range(1,8))*env(x,d,a,.4)
def flu(n,d):x=X(d);ph=2*np.pi*f(n)*np.cumsum(1+.004*np.sin(2*np.pi*5*x)*np.minimum(1,x*2))/sr;return (np.sin(ph)+.18*np.sin(2*ph)+.05*np.sin(3*ph)+.03*noi(d,6))*env(x,d,.05,.08)
def mar(n,d=1.2):x=X(d);return (np.sin(2*np.pi*f(n)*x)*np.exp(-5*x)+.35*np.sin(8*np.pi*f(n)*x)*np.exp(-16*x))*np.minimum(1,x*500)
def cel(n,d=1.8):x=X(d);return (np.sin(2*np.pi*f(n)*x)+.4*np.sin(2*np.pi*f(n)*3*x)*np.exp(-5*x)+.15*np.sin(2*np.pi*f(n)*6.2*x)*np.exp(-12*x))*np.exp(-2.6*x)*np.minimum(1,x*600)
def acc(n,d):x=X(d);v=1+.12*np.sin(2*np.pi*5.5*x);return sum(np.sin(2*np.pi*f(n)*k*x*(1+q))/k**.9 for k in range(1,9) for q in(-.002,.002))*.5*v*env(x,d,.04,.06)
def ep(n,d):x=X(d);return np.sin(2*np.pi*f(n)*x+1.6*np.exp(-5*x)*np.sin(2*np.pi*f(n)*x))*np.exp(-1.6*x)*env(x,d,.004,.05)
def gui(n,d=1.2):
    n0=max(2,int(sr/f(n)));b=lp(r.uniform(-1,1,n0),3);k=int(sr*d/n0)+1;o=[]
    for _ in range(k):o.append(b);b=.496*(b+np.roll(b,1))
    s=np.concatenate(o)[:int(sr*d)];return s*env(X(d)[:len(s)],d,.001,.05)
def cloche(n,d=3.5):x=X(d);return sum(a*np.sin(2*np.pi*f(n)*q*x)*np.exp(-z*x) for q,a,z in((.5,.6,.7),(1,.8,1),(1.19,.5,1.3),(1.5,.35,1.7),(2,.5,1.6),(2.7,.25,2.8),(4.1,.15,4)))*np.minimum(1,x*400)
def pop(d=.16):x=X(d);return np.sin(2*np.pi*(280*x+2600*x*x))*np.exp(-18*x)
def tch(d=.3,w=2):s=np.diff(noi(d,w),append=0);x=np.arange(len(s))/len(s);return s*np.sin(np.pi*x)**.6
def swo(d=.4):return noi(d,20)*np.sin(np.pi*X(d)/d)**2*.6
def kick(d=.28):x=X(d);return np.sin(2*np.pi*(45*x+9*(1-np.exp(-28*x))/2.2))*np.exp(-13*x)
def pas(v=1):x=X(.16);return (np.sin(2*np.pi*110*x)*np.exp(-40*x)+.2*noi(.16,8)*np.exp(-50*x))*v
def tam(d=.35):x=X(d);return (np.sin(2*np.pi*(70*x+3*(1-np.exp(-30*x))))*np.exp(-9*x)+.35*noi(d,14)*np.exp(-22*x))
def hh(d=.05):s=np.diff(noi(d,1),append=0);return s*np.exp(-70*X(d))*.6
def ride(d=.35):s=np.diff(np.diff(noi(d,1),append=0),append=0);x=X(d);return s*np.exp(-11*x)*.18+.05*np.sin(2*np.pi*5200*x)*np.exp(-14*x)
def balai(d=.16):return np.diff(noi(d,3),append=0)*np.sin(np.pi*X(d)/d)**.8*.5
def clap():x=X(.2);s=np.diff(noi(.2,2),append=0);return s*(np.exp(-60*x)+.6*np.exp(-60*abs(x-.012))+.6*np.exp(-28*np.maximum(0,x-.024)))*.5
def tic(h=2400):x=X(.04);return np.sin(2*np.pi*h*x)*np.exp(-160*x)+.4*hh(.04)
def boum(d=.6):x=X(d);return np.sin(2*np.pi*(52*x+8*(1-np.exp(-14*x))/3))*np.exp(-6*x)+.3*noi(d,30)*np.exp(-16*x)
def tampon():return np.r_[boum(.35)*1.0]+0
def clac():x=X(.12);return noi(.12,3)*np.exp(-60*x)+.8*np.sin(2*np.pi*190*x)*np.exp(-45*x)
def chord(b,t,ns,ins,g,**k):
    for n in ns:add(b,t,ins(n),g,**k)
def mix(gm=.46,gf=.55,coupe=.15,name="a.wav"):
    m[int((O-coupe)*sr):]*=0;q=int(.25*sr);i=int((O-coupe)*sr);m[i-q:i]*=np.linspace(1,0,q)[:,None]
    sig,_=sf.read("../signature.wav");sig=sig*1.25;i=int(O*sr);n=min(len(sig),N-i);fx[i:]=0;fx[i:i+n]+=sig[:n]*.8
    v,vr=sf.read("v.wav");n=int(len(v)*sr/vr);v=np.interp(np.arange(n)/sr,np.arange(len(v))/vr,v);V=np.zeros(N);V[:min(N,n)]=v[:N];V/=abs(V).max()
    e=np.convolve(abs(V),np.ones(7200)/7200,'same');d=1-.45*np.clip(e/.06,0,1)
    mm=m[:N]/max(1e-9,np.sqrt((m[:N]**2).mean()))*.075
    out=V[:,None]*.85+mm*gm*2.1*d[:,None]+fx[:N]*gf;out[-int(.4*sr):]*=np.linspace(1,0,int(.4*sr))[:,None]
    out=np.tanh(out);sf.write(name,out*.85/abs(out).max(),sr)
