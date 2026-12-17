"""Separate orbit invariant proof using only Python integers for verification."""
from pathlib import Path
import math,json,sys
from itertools import combinations
src=Path(__file__).resolve().parent
Q=3*10**84
P=10**62
R=10**45
def need(test,reason):
    if not test:raise ValueError(reason)
def moment(i,j):
    f=math.factorial
    t=sum(math.comb(i,a)*math.comb(i-a,b)*f(i+j-a)*f(i+j-b)*f(j+a+b) for a in range(i+1) for b in range(i+1-a))
    return 2*t*(f(32)//f(2+2*i+3*j))
# integer first jets (value and two derivatives), in scaled coordinates
def mul(X,Y):
    x,a,b=X;y,c,d=Y
    return (x*y,a*y+x*c,b*y+x*d)
def add(X,Y):
    return tuple(a+b for a,b in zip(X,Y))
def sub(X,Y):
    return tuple(a-b for a,b in zip(X,Y))
def powers(X,n):
    t=[(1,0,0)]
    for _ in range(n):t.append(mul(t[-1],X))
    return t
def prepare(pts):
    need(len(pts)==166 and all(len(row)==3 and all(type(v)==int for v in row) for row in pts),'format')
    need(pts[0][:2]==[Q//3]*2,'centroid')
    need(all(min(x,y,Q-x-y,w)>Q//10000 and w<Q//2 for x,y,w in pts),'positivity')
    need(all(max(abs(x-u),abs(y-v))>Q//1000 for (x,y,w),(u,v,t) in combinations(pts,2)),'merger')
    need(all(max(abs(x-pts[1][1]),abs(y-pts[1][0]))>Q//1000 for x,y,w in pts),'mirror')
    data=[]
    for h in range(0,len(pts),1):
        if h and (h-1)%3:continue
        a,b,w=pts[h]
        if h:need(pts[h+1:h+3]==[[b,Q-a-b,w],[Q-a-b,a,w]],'rotations')
        x=(a,1,0);y=(b,0,1);z=(Q-a-b,-1,-1)
        p=add(add(mul(x,y),mul(x,z)),mul(y,z))
        q=mul(mul(x,y),z)
        v=mul(sub(x,y),mul(sub(y,z),sub(z,x)))
        data.append((1 if not h else 3,w,powers(p,15),powers(q,10),v))
    K=[];b=0
    L=math.factorial(32)*Q**31
    for alt in (0,1):
        for j in range(11-alt):
            for i in range((30-3*j-3*alt)//2+1):
                d=2*i+3*j+3*alt
                scale=Q**d
                val=0
                row=[]
                for n,w,pp,qq,v in data:
                    u=mul(pp[i],qq[j])
                    if alt:u=mul(u,v)
                    f,g,h=u
                    val+=n*w*f
                    row.append(P*n*f//scale)
                    if n==3:
                        row.extend([P*n*w*g//scale,P*n*w*h//scale])
                target=0 if alt else moment(i,j)
                b=max(b,abs(val*math.factorial(32)*Q**(30-d)-target*Q**31))
                K.append(row)
    need(len(K)==166 and all(len(r)==166 for r in K),'basis')
    print('residual ceiling in 1e-74 units:',(b*10**74+L-1)//L,flush=True)
    return K,b,L
def make(K):
    from flint import arb_mat,ctx
    ctx.prec=640
    inv=arb_mat(K).inv()
    return [[int((q*P**2).mid().floor().unique_fmpz()) for q in row] for row in inv.tolist()]
def verify(K,b,L,B):
    need(len(B)==166 and all(len(r)==166 and all(type(k)==int for k in r) for r in B),'matrix')
    trans=list(zip(*K))
    E=M=worst=0
    for i,r in enumerate(B):
        m=sum(map(abs,r))
        M=max(m,M)
        e=sum(abs(sum(map(int.__mul__,r,c))-P**2*(i==j)) for j,c in enumerate(trans))
        E=max(e,E)
        # relative face error with Taylor coefficient 10^15
        num=e*L*R+m*(b*P*R**2+166*L*R+10**15*P*L)
        den=P**2*L*R
        worst=max(worst,(num*10**9+den-1)//den)
        need(2*num<den,'face sign')
    print('row norm ceiling:',(M+P-1)//P,'defect numerator over 1e124:',E)
    print('relative face error ceiling in billionths:',worst)
    print('PASS 332 strict face signs in cyclic invariant basis')
if __name__=='__main__':
    args=prepare(json.loads((src/'certificate.json').read_bytes())['p'])
    dest=src/'second.json'
    if sys.argv[1:]==['--generate']:
        prop=make(args[0])
        verify(*args,prop)
        dest.write_text(json.dumps(prop,separators=(',',':'))+'\n')
    verify(*args,json.loads(dest.read_bytes()))
