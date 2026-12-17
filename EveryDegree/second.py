"""Enclose an alternative degree-31 interpolation matrix in centered monomials."""
from pathlib import Path
from flint import arb,arb_mat,ctx
ctx.prec=384
root=Path(__file__).resolve().parent
def check():
    rows=[]
    def jets(x,y):
        a,b=[arb(1)],[arb(1)]
        for t in range(31):
            a.append(a[-1]*x); b.append(b[-1]*y)
        ij=[(i,k-i) for k in range(32) for i in range(k+1)]
        rows.append([a[i]*b[j] for i,j in ij])
        rows.append([i*a[i-1]*b[j] if i else arb(0) for i,j in ij])
        rows.append([j*a[i]*b[j-1] if j else arb(0) for i,j in ij])
    for s in (root/'centers.txt').read_text().splitlines():
        # independently scale coordinates to [-1,1]
        a,b,w=map(int,s.split())
        jets(*(2*(arb(z)/(3*10**84)+arb('0 +/- 1.01e-45'))-1 for z in [a,b]))
    for x,y in [(17,24),(12,71),(27,43),(48,7),(30,22),(55,32),(14,51),(42,37),(77,4),(24,49)]:
        jets(arb(x)/50-1,arb(y)/50-1)
    A=arb_mat(rows)
    if A.nrows()!=528 or A.ncols()!=528:raise ArithmeticError('size')
    B=A.mid().inv().mid()
    E=B*A
    bound=arb(0)
    for i,r in enumerate(E.tolist()):
        error=sum(abs(t-int(i==j)) for j,t in enumerate(r))
        if not (error<arb(1)/2):raise ArithmeticError('norm')
        bound=bound.max(error)
    print('PASS independently chosen ten sites, centered monomials, interval defect bound',bound.upper())
if __name__=='__main__':check()
