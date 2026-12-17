import first,peel,json
from pathlib import Path
root=Path(__file__).resolve().parent
def reject(name,fn,*args):
    try:fn(*args)
    except (ValueError,ArithmeticError) as e:
        print('REJECT',name,str(e),flush=True)
        return
    raise RuntimeError('false acceptance '+name)
A=first.make()
B=json.loads((root/'inverse31.json').read_bytes())
reject('short inverse',first.verify,A,B[:-1])
reject('wrong type',first.verify,A,[[False]+B[0][1:]]+B[1:])
reject('scale',first.verify,A,[[10**80]+B[0][1:]]+B[1:])
# Copy a value row into a derivative row. The interpolation matrix loses rank.
reject('dependent derivative row',first.verify,[A[0],A[0]]+A[2:],B)
data=json.loads((root/'directions.json').read_bytes())
reject('truncated triple list',peel.check,53,data['53'][:-1])
reject('ambiguous order',peel.check,32,[[0,0]]+data['32'][1:])
reject('collinear',peel.step,{(0,0),(1,1),(4,4)},100,1)
if len(peel.cells(31))!=30 or peel.area((1,1),(2,2),(4,4))!=0:raise ArithmeticError('negative controls')
for d in range(32,54):
    if data[str(d)]!=[[100,1]]*len(data[str(d)]):raise ArithmeticError('directions')
print('PASS seven negative controls and fixed lexicographic direction')
