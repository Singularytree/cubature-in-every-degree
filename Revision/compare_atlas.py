"""Read the published decimal strings exactly, with no intermediate binary floats."""
from pathlib import Path
import math,itertools,hashlib,json
from fractions import Fraction as F
base=Path(__file__).resolve().parent
D=3*10**84
def need(test):
    if not test:raise ArithmeticError("Atlas comparison failed")
def read(tag,blob):
    raw=(base/'Atlas'/(tag+'-rule.json')).read_bytes()
    need(hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==blob)
    j=json.loads(raw,parse_float=F)
    need(j['domain']=='triangle' and j['degree']==30 and j['points']==len(j['nodes'])==166 and j['quality']=='PI')
    pts=[tuple(p) for p in j['nodes']]
    if 'weights' in j:
        need(len(j['weights'])==166)
        pts=[(*p,w) for p,w in zip(pts,j['weights'])]
    need(len(set((x,y) for x,y,w in pts))==166 and min(w for _,_,w in pts)>0)
    margin=min(min(x,y,1-x-y) for x,y,_ in pts)
    boundary=[i+1 for i,(x,y,_) in enumerate(pts) if min(x,y,1-x-y)==0]
    print(tag,'minimum barycentric coordinate',margin,'boundary indices',boundary)
    need(margin>=0 and boundary==[15] if tag=='575f8d' else margin>F(6,10000))
    return pts
def scaled(pts):
    L=math.lcm(*(v.denominator for p in pts for v in p))
    return L,[tuple(int(v*L) for v in p) for p in pts]
def check(label,pts):
    L,triples=scaled(pts)
    sw=sum(w for _,_,w in triples)
    print(label,'mass',F(sw,L))
    fac=math.factorial
    worst=F()
    for a in range(31):
        for b in range(31-a):
            value=F(sum(w*x**a*y**b for x,y,w in triples),sw*L**(a+b))
            worst=max(worst,abs(value-F(2*fac(a)*fac(b),fac(a+b+2))))
    ceil=lambda v:(v.numerator+v.denominator-1)//v.denominator
    print('max normalized moment residual ceiling in units of 10^-21',ceil(worst*10**21))
    need(worst<F(1,10**12))
    ref=[(x*D,y*D) for x,y,w in triples]
    q=[]
    for s in (base.parent/'NodeBounds/centers.txt').read_text().splitlines():
        x,y,w=map(int,s.split())
        q.append((L*x,L*y,L*(D-x-y)))
    need(len(q)==166)
    ds=[[min(max(abs(x-u),abs(y-v)) for u,v in ref) for x,y,_ in itertools.permutations(p)] for p in q]
    witness=max(range(len(ds)),key=lambda i:min(ds[i]))
    dist=F(min(ds[witness]),L*D)
    print('1-based witness index',witness+1,'minimum distance over sites and all six images',dist)
    print('floor and ceiling in units of 10^-8',int(dist*10**8),ceil(dist*10**8))
    need(dist>F(1,100))
    if label=='C3':
        need(F(25,1000)<dist<F(26,1000))
        need(F(3,10**16)<worst<F(32,10**17))
if __name__=='__main__':
    old=read('575f8d','8f9427226f004b047e6b6e1832b9cb50de6b5da3')
    cyclic=read('78c776','bc3844c22cd6df2f332aa10b4162a71e27d5b3db')
    need(cyclic==read('eb19af','505419a86e50951c7e2101da3e815b2999fd3aeb'))
    check('early',old)
    check('C3',cyclic)
    print('PASS exact normalized residual checks and distinct stored node configurations.')
