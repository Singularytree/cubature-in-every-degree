"""Independent integer expansion check for Theorem 4, splitting off the tau_i."""
from math import comb, factorial as f
def require(b):
    if not b: raise ArithmeticError("weight check")
require(31*9*f(62)*3**30*60**30 < 10**200)
require(9**31 < 10**190)
require(166*3**30*31*30*4 < 10**22)
require(166*8*3**15*31*30*2 < 10**15)
# Compute 62! times each ordinary moment needed
xy=[(a,b) for a in range(31) for b in range(31-a)]
M=[[2*f(a)*f(b)*(f(62)//f(2+a+b)) for a in range(61)] for b in range(61)]
total=0
for i in range(31):
    j=30-i
    denom=2*(f(i)*f(j))**2*f(30)
    # polynomial numerator before 62! / denom
    poly=[]
    for u,v in xy:
        z=(-1)**(u+v)*comb(30,u+v)*comb(u+v,u)
        poly.append((u,v,z*(f(i+u)//f(u))*(f(j+v)//f(v))))
    for a,b in xy:
        integral=sum(h*M[b+v][a+u] for u,v,h in poly)
        require(integral == denom*((a,b)==(i,j)))
        total+=1
    require(9*31*f(62)*sum(abs(h) for u,v,h in poly)<10**200*denom)
print('PASS',total,'polynomial moments, coefficient bounds and Taylor constants')
