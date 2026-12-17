"""Integer rank test for the first extension. No third-party library required for verification."""
from pathlib import Path
from math import comb
import json,sys
root=Path(__file__).resolve().parent
D=3*10**84
S=10**44
N=528
extra=[(11,14),(7,79),(32,44),(40,5),(21,33),(54,22),(11,49),(39,29),(73,8),(23,63)]
def make():
    old=[list(map(int,line.split()))[:2] for line in (root/'centers.txt').read_text().splitlines()]
    pts=old+[[a*(D//100),b*(D//100)] for a,b in extra]
    if len(pts)!=176 or len(set(map(tuple,pts)))!=176 or min(min(x,y,D-x-y) for x,y in pts)<=0:raise ValueError("geometry")
    jet=[]
    den=D**31
    for x,y in pts:
        z=D-x-y
        row=[[],[],[]]
        for i in range(32):
            for j in range(32-i):
                k=31-i-j
                v=x**i*y**j*z**k
                c=S*comb(31,i)*comb(31-i,j)
                row[0].append(v*c//den)
                row[1].append(c*D*(i*(v//x)-k*(v//z))//den)
                row[2].append(c*D*(j*(v//y)-k*(v//z))//den)
        jet.extend(row)
    return jet
def generate(A):
    from flint import ctx,arb_mat
    ctx.prec=320
    a=arb_mat(A).inv()
    return [[int((e*S**2).mid().floor().unique_fmpz()) for e in r] for r in a.tolist()]
def verify(A,B):
    if len(B)!=N or any(len(r)!=N or any(type(t)!=int for t in r) for r in B):raise ValueError('dimensions')
    b=max(sum(map(abs,r)) for r in B)
    print('numerator of inverse norm',b,flush=True)
    if b>=10**26*S:raise ArithmeticError('inverse size')
    if '--pure' not in sys.argv:
        try:
            from flint import fmpz_mat
            C=(fmpz_mat(B)*fmpz_mat(A)).tolist()
        except ImportError:C=None
    else:C=None
    if C is None:
        cols=list(zip(*A))
        C=[[sum(map(int.__mul__,r,c)) for c in cols] for r in B]
    err=max(sum(abs(v-(i==j)*S**2) for j,v in enumerate(r)) for i,r in enumerate(C))
    print('defect numerator',err,flush=True)
    if 4*err>=S**2:raise ArithmeticError('defect')
    if 4*b*N*(10**45+8000*S)>=S*S*10**45:raise ArithmeticError('movement')
    print('PASS degree 31 including perturbations of 10^-45')
if __name__=='__main__':
    A=make()
    file=root/'inverse31.json'
    if '--generate' in sys.argv:
        B=generate(A)
        verify(A,B)
        file.write_bytes((json.dumps(B,separators=(',',':'))+'\n').encode())
    else:verify(A,json.loads(file.read_bytes()))
