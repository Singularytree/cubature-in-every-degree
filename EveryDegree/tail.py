"""Finite bridge via a degeneration of the space of polynomials."""
from flint import nmod_mat
from math import isqrt
P=65537
def cells(d):
    return [(i,s-i) for s in range(31,d+1) for i in range(2 if s==31 else 0,s+1)]
def site(h):
    return pow(3,h*h+3*h+1,P),pow(5,h**3+7*h+13,P)
def matrix(d,p=P):
    M=cells(d)
    R=[]
    for h in range(1,(len(M)+2)//3+1):
        x,y=site(h)
        xp=[pow(x,i,p) for i in range(d+1)]
        yp=[pow(y,i,p) for i in range(d+1)]
        v=[xp[i]*yp[j]%p for i,j in M]
        R.extend([v,[z*i%p for z,(i,j) in zip(v,M)],[z*j%p for z,(i,j) in zip(v,M)]])
    return nmod_mat(R,p)
def go():
    if any(P%k==0 for k in range(2,isqrt(P)+1)):raise ValueError('modulus')
    for d in range(32,54):
        M=matrix(d)
        n=(d+1)*(d+2)//2
        r=M.rank()
        print('degree',d,'nodes',(n+2)//3,'rows',M.nrows(),'columns',M.ncols(),'rank',r,flush=True)
        if r!=n-498 or M.nrows()!=3*((n+2)//3-166):raise ArithmeticError('rank')
if __name__=='__main__':go()
