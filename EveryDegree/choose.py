from peel import *
import random,math
rng=random.Random(38491)
def solve(d):
    for attempt in range(600):
        pts=set(cells(d))
        directions=[]
        try:
            while len(pts)>1:
                if attempt==0:u,v=100,1
                elif attempt==1:u,v=1,100
                elif attempt==2:u,v=99,100
                elif attempt==3:u,v=-100,-1
                else:
                    while True:
                        u,v=rng.randint(-2500,2500),rng.randint(-2500,2500)
                        if math.gcd(u,v)==1 and max(abs(u),abs(v))>55:break
                step(pts,u,v)
                directions.append((u,v))
            print(d,attempt,len(directions),flush=True)
            return directions
        except ValueError:pass
    raise RuntimeError(d)
if __name__=='__main__':
    (root/'directions.json').write_text(json.dumps({d:solve(d) for d in range(32,54)}))
