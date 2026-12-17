"""Regression and adversarial tests. Never invoked by the certificate builders."""
from fractions import Fraction as F
import itertools,json
from math import factorial as f
import audit,check as c
def must(ok):
    if not ok: raise RuntimeError('failed control')
def reject(why,fn,*args):
    try:fn(*args)
    except (ValueError,ArithmeticError) as e:
        print('REJECT',why,str(e),flush=True)
        return
    raise RuntimeError('accepted '+why)
def rank(rows):
    a=[[F(x) for x in r] for r in rows]
    h=0
    for j in range(len(a[0])):
        idx=next((k for k in range(h,len(a)) if a[k][j]),None)
        if idx is None:continue
        a[h],a[idx]=a[idx],a[h]
        for k in range(h+1,len(a)):
            q=a[k][j]/a[h][j]
            a[k]=[u-q*v for u,v in zip(a[k],a[h])]
        h+=1
        if h==len(a):break
    return h
def main():
    tri=set(itertools.permutations((F(1,6),F(1,6),F(2,3))))
    for n in range(3):
        for i in range(n+1):
            must(sum(x**i*y**(n-i) for x,y,z in tri)/3==F(2*f(i)*f(n-i),f(n+2)))
    must(sum(x**3 for x,_,_ in tri)/3!=F(1,10))
    print('PASS positive degree-two rule with failure at degree three')
    # Middle moment matrix in ordinary monomials
    ij=[(i,j) for i in range(16) for j in range(16-i)]
    moments=[[2*f(i+a)*f(j+b)*(f(32)//f(i+j+a+b+2)) for a,b in ij] for i,j in ij]
    # independent finite-field minor test mod 1009
    for h in range(136):
        k=next(k for k in range(h,136) if moments[k][h]%1009)
        moments[k],moments[h]=moments[h],moments[k]
        inv=pow(moments[h][h],-1,1009)
        for k in range(h+1,136):
            q=moments[k][h]*inv%1009
            moments[k]=[(x-q*y)%1009 for x,y in zip(moments[k],moments[h])]
    print('PASS 136-dimensional Gram matrix mod 1009')
    roots=[v for v in itertools.product((-1,0,1),repeat=3) if sum(map(abs,v))>=2 and next(z for z in v if z)>0]
    must(len(roots)==10 and rank([[x**i*y**j*z**(3-i-j) for i in range(4) for j in range(4-i)] for x,y,z in roots])==10)
    print('PASS 10 Robinson points and cubic interpolation')
    obj=json.loads((c.root/'certificate.json').read_bytes())
    p,A,pin=obj['p'],obj['A'],obj['pin']
    Q=c.D
    for label,q in [('missing point',p[:-1]),('centroid moved',[[p[0][0]+1]+p[0][1:]]+p[1:]),('zero weight',[p[0][:2]+[0]]+p[1:]),('duplicate orbit',p[:1]+p[4:7]+p[4:]),('broken orbit',p[:1]+[p[2],p[1]]+p[3:])]:
        reject(label,c.geom,q)
        reject(label,audit.prepare,q)
    reject('wrong pins',c.certify,p,[1,2],A)
    reject('missing matrix row',c.certify,p,pin,A[1:])
    reject('swapped inverse rows',c.certify,p,pin,[A[1],A[0]]+A[2:])
    K,b,L=audit.prepare(p)
    B=json.loads((c.root/'second.json').read_bytes())
    reject('altered normalization',audit.verify,K,L//2,L,B)
    reject('negative preconditioner',audit.verify,K,b,L,[[-v for v in B[0]]]+B[1:])
    reject('missing column',audit.verify,K,b,L,[B[0][1:]]+B[1:])
    # Synthetic norm test. The smaller box passes, but the wider one must fail.
    c.bounds(0,1,10**20*c.S,0,45)
    reject('wider radius only',c.bounds,0,1,10**20*c.S,0,42)
    # Independent center checks in the ordinary basis
    for d in range(31):
        for i in range(d+1):
            q=sum(w*x**i*y**(d-i) for x,y,w in p)
            must(abs(q*f(d+2)-2*f(i)*f(d-i)*Q**(d+1))*10**70<Q**(d+1)*f(d+2))
    print('PASS 496 ordinary center residuals below 10^-70 and 17 fault injections')
if __name__=='__main__':main()
