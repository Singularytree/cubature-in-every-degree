"""Exact combinatorial determinant verification. Each direction orders an exposed basis."""
from pathlib import Path
import json
root=Path(__file__).resolve().parent
def cells(d):
    return [(i,s-i) for s in range(31,d+1) for i in range(2 if s==31 else 0,s+1)]
def area(a,b,c):
    return (a[0]-b[0])*(a[1]-c[1])-(a[1]-b[1])*(a[0]-c[0])
def step(points,u,v):
    pairs=sorted((u*a+v*b,(a,b)) for a,b in points)
    if any(a[0]==b[0] for a,b in zip(pairs,pairs[1:])):raise ValueError('tie')
    a,b=pairs[0][1],pairs[1][1]
    c=next((x for _,x in pairs[2:] if area(a,b,x)),None)
    if c is None:raise ValueError('collinear')
    points.difference_update((a,b,c))
def check(d,directions):
    points=set(cells(d))
    m=(d+1)*(d+2)//2
    if len(points)!=m-498:raise ValueError('size')
    for u,v in directions:
        if type(u)!=int or type(v)!=int or len(points)<3:raise ValueError('bad step')
        step(points,u,v)
    if len(points) not in [0,1] or len(directions)+len(points)!=(m+2)//3-166:raise ValueError('wrong remainder')
    return len(directions),len(points)
if __name__=='__main__':
    data=json.loads((root/'directions.json').read_bytes())
    for d in range(32,54):
        print('degree',d,'triples and singletons',check(d,data[str(d)]))
