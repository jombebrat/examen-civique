import sys,os,json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
from scripts import S
k=Kokoro("/home/claude/voix/k.onnx","/home/claude/voix/voices.bin")
for n in (sys.argv[1:] or S):
    os.makedirs(n+"/fr",exist_ok=True);o=[np.zeros(6000)];t=.25;M=[];C=[]
    for q in S[n]:
        s=(q[2] if len(q)>2 else q[0]).replace("*","").replace("...",",")
        a,sr=k.create(s,voice="ff_siwis",speed=1.0,lang="fr-fr");e=np.abs(a);w=np.where(e>.012)[0];a=a[max(0,w[0]-600):w[-1]+1800]
        M.append([round(t,3),round(t+len(a)/sr,3)]);C.append(q[0].replace("'","’"));o+=[a,np.zeros(int(q[1]*sr))];t+=len(a)/sr+q[1]
    sf.write(n+"/v.wav",np.concatenate(o),sr)
    T=round(M[-1][0]-.3+5.1,1);T=max(T,round(M[-1][1]+.5,1))
    json.dump(dict(M=M,T=T),open(n+"/m.json","w"));open(n+"/m.js","w").write(f"const M={json.dumps(M)},T={T},C={json.dumps(C,ensure_ascii=False)};")
    print(n,T,[(i,*m) for i,m in enumerate(M)],flush=True)
