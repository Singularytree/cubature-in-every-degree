import os
os.environ['OPENBLAS_NUM_THREADS']='1'
from check import *
import numpy as np,sys
import scipy.linalg as la
def generate(file,out):
    a=np.load(file)
    p=[[D//3,D//3,round(float(a[0,2])*10**17)*3*10**67]]
    for x,y,w in a[1::3]:
        x,y,w=[round(float(t)*10**17)*3*10**67 for t in (x,y,w)]
        p.extend([[x,y,w],[y,D-x-y,w],[D-x-y,x,w]])
    geom(p)
    pin=[0,1]
    f,den,K,free=system(p,pin)
    init=la.inv(np.array(K,dtype=float)/float(S))
    A=[[round(t.item()*1e40) for t in row] for row in init]
    for _ in range(4):
        AK=product(A,K)
        E=[[(S*S if i==j else 0)-int(x) for j,x in enumerate(row)] for i,row in enumerate(AK)]
        ne=norm(E)
        print('defect',ne,flush=True)
        if ne<10**60:break
        EA=product(E,A)
        A=[[a+int(e)//(S*S) for a,e in zip(r,s)] for r,s in zip(A,EA)]
    for it in range(13):
        b=max(map(abs,f))
        print('iteration',it,b*10**75//den,flush=True)
        if b*10**73<den:break
        sf=[v*D//den for v in f]
        for c,r in zip(free,A):
            p[c//3][c%3]-=sum(v*w for v,w in zip(sf,r))//S
        for h in range(1,166,3):
            x,y,w=p[h]
            p[h+1]=[y,D-x-y,w]
            p[h+2]=[D-x-y,x,w]
        f,den,_,_=system(p,pin,False)
    print('updating inverse',flush=True)
    _,_,K,_=system(p,pin)
    for it in range(3):
        AK=product(A,K)
        E=[[(S*S if i==j else 0)-int(x) for j,x in enumerate(row)] for i,row in enumerate(AK)]
        print('updated defect',norm(E),flush=True)
        if norm(E)<10**64:break
        EA=product(E,A)
        A=[[a+int(e)//(S*S) for a,e in zip(r,s)] for r,s in zip(A,EA)]
    certify(p,pin,A)
    Path(out).write_text(json.dumps(dict(p=p,pin=pin,A=A),separators=(',',':'))+'\n')
if __name__=='__main__':generate(*sys.argv[1:])
