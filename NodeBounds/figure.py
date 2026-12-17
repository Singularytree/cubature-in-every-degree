"""Plot the decimal center, purely illustrative."""
from pathlib import Path
import json
folder=Path(__file__).resolve().parent
def picture():
    pts=json.loads((folder/'certificate.json').read_bytes())['p']
    D=3*10**84
    yield r'\begin{picture}(220,194)(-1,-1)'
    yield r'\color{gray}\put(0,0){\line(1,0){218}}\qbezier(0,0)(54.5,94.4)(109,188.8)\qbezier(109,188.8)(163.5,94.4)(218,0)'
    for i,(a,b,w) in enumerate(pts):
        c=D-a-b
        color,size=('rust',6) if i==0 else ('teal',5) if i<=3 else ('navy',3)
        yield r'\color{'+color+r'}\put(%.3f,%.3f){\circle*{%s}}'%(109*(2*b+c)/D,188.8*c/D,size)
    yield r'\end{picture}'
if __name__=='__main__': (folder/'nodes.tex').write_text('\n'.join(picture())+'\n')
