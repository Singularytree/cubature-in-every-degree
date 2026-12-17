"""Rigorous integer test in the degree-30 Bernstein basis."""
from math import comb
from pathlib import Path
import json
import sys
root=Path(__file__).resolve().parent
D=3*10**84
S=10**40
M=496
def require(test,reason):
    if not test: raise ArithmeticError(reason)
def geom(p):
    require(len(p)==166 and all(len(t)==3 and all(type(z)==int for z in t) for t in p),'format')
    verts=[(x,y,D-x-y) for x,y,w in p]
    require(p[0][:2]==[D//3,D//3],"centroid")
    for h in range(1,len(p),3):
        x,y,w=p[h]
        require(p[h+1]==[y,D-x-y,w] and p[h+2]==[D-x-y,x,w],"rotation")
    require(min(max(abs(x-p[1][1]),abs(y-p[1][0])) for x,y,w in p)>D//1000,"reflection gap")
    a=min(map(min,verts))
    w=min(r[2] for r in p)
    sep=min(max(abs(s-t) for s,t in zip(u,v)) for i,u in enumerate(verts) for v in verts[:i])
    require(min(a,w,sep)>D//10000 and max(t[2] for t in p)<D//2,'bad geometry')
    print('center lower floors x,y,z (combined), w, separation in 1e-10 units:',a*10**10//D,w*10**10//D,sep*10**10//D,flush=True)
def system(p,pin,der=True):
    free=[j for j in range(len(p)*3) if j not in pin]
    require(len(free)==M and sorted(set(pin))==pin and len(pin)==len(p)*3-M,'pinning')
    powers=[[[v**i for i in range(31)] for v in (x,y,D-x-y)] for x,y,w in p]
    den=D**30
    f=[];jac=[]
    for i in range(31):
        for j in range(31-i):
            k=30-i-j
            C=comb(30,i)*comb(30-i,j)
            vals=[];s=0
            for (x,y,w),(X,Y,Z) in zip(p,powers):
                a=X[i]*Y[j]*Z[k]
                s+=w*a
                if der:
                    dz=k*(a//Z[1])
                    vals.extend((w*(i*(a//x)-dz),w*(j*(a//y)-dz),a))
            f.append(M*C*s-den*D)
            if der:jac.append([S*C*vals[h]//den for h in free])
    return f,M*D*den,jac,free
def product(A,K):
    if '--pure' not in sys.argv:
        try:
            from flint import fmpz_mat
            return (fmpz_mat(A)*fmpz_mat(K)).tolist()
        except ImportError:
            pass
    cols=list(zip(*K))
    return [[sum(map(int.__mul__,r,c)) for c in cols] for r in A]
def norm(A):return max(sum(abs(x) for x in r) for r in A)
def bounds(b,den,m,e,power):
    # For r = 1/R, the movement and derivative bounds are
    # b*m/(den*S) and (e+M*m)/S**2 + (m/S)*10**22/R.
    R=10**power
    require(4*b*m*R<den*S,'shift')
    require(4*((e+M*m)*R+m*S*10**22)<S*S*R,'derivative')

def certify(p,pin,A):
    geom(p)
    require(pin==[0,1],"free coordinates")
    require(len(A)==M and all(len(row)==M and all(type(n)==int for n in row) for row in A),'matrix')
    f,den,K,free=system(p,pin)
    b=max(map(abs,f))
    m=norm(A)
    print('residual ceiling in 1e-66 units:',(b*10**66+den-1)//den,'inverse ceiling:',(m+S-1)//S,flush=True)
    require(b*10**66<den,'residual')
    require(m<10**16*S,'inverse size')
    AK=product(A,K)
    e=max(sum(abs(z-S*S*(i==j)) for j,z in enumerate(row)) for i,row in enumerate(AK))
    print('integer defect numerator with denominator 1e80:',e,flush=True)
    require(e*10**10<S*S,'inverse defect')
    require(166*3**30*31*30*4<10**22,'Hessian')
    for power in (45,42):
        bounds(b,den,m,e,power)
        print('PASS shift and derivative bounds for radius 10^-'+str(power))
    # Theorem 4 moves each Bernstein target by at most 9**31 / 10**250.
    bounds(b*10**250+den*9**31,den*10**250,m,e,45)
    # Corollary 1 allows a larger perturbation on the larger box.
    bounds(b*10**60+den,den*10**60,m,e,42)
    print('PASS density and moment-neighborhood bounds')
    gap=32*33*sum(w*x**31 for x,y,w in p)-2*D**32
    print('x^31 error floor in 1e-30 units:',gap*10**30//(32*33*D**32),flush=True)
    require(abs(gap)*10**35>32*33*D**32,'degree 31 control')
    print('PASS',len(p),'positive distinct interior nodes; fixed coordinates',pin,flush=True)
if __name__=='__main__':
    data=json.loads((root/'certificate.json').read_bytes())
    certify(data['p'],data['pin'],data['A'])
