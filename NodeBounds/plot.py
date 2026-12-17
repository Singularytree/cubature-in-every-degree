"""Generate the README illustration from the decimal centers. No proof uses this graphic."""
import csv,math
from pathlib import Path
here=Path(__file__).resolve().parent
with (here/'Nodes166.csv').open(encoding='ascii') as f:
    pts=list(csv.DictReader(f))
assert len(pts)==166
h=380*math.sqrt(3)/2
def point(x,y,z):
    return f'{260+190*(y-x):.4f}',f'{21+h*(1-z):.4f}'
vertices=' '.join(','.join(point(*p)) for p in [(1,0,0),(0,1,0),(0,0,1)])
lines=['<svg xmlns="http://www.w3.org/2000/svg" width="520" height="374" viewBox="0 0 520 374">',
       '<title>Degree 30 on the triangle. One centroid and 55 cyclic triples.</title>',
       '<rect width="520" height="374" rx="8" fill="#fafbfc"/>',
       f'<polygon points="{vertices}" fill="white" stroke="#7990a7" stroke-width="1.1"/>']
for i,row in enumerate(pts):
    x,y=point(*(float(row[k]) for k in ('x','y','z')))
    color,r=('#d05418',5) if i==0 else ('#008578',4) if i<=3 else ('#153b66',2.55)
    lines.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}"/>')
(here/'triangle.svg').write_bytes(('\n'.join(lines+['</svg>'])+'\n').encode())
