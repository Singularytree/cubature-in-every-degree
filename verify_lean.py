"""Run each file at an unambiguous path. No dependency installation is attempted here."""
from pathlib import Path
import argparse,subprocess,sys
ROOT=Path(__file__).resolve().parent
PROJECTS={'NodeBounds':['Bridge','Generic','Thresholds','Finite'],'EveryDegree':['Selection','Triples','Rank31']}
def run(project, name, configured):
    folder=ROOT/project
    src=folder/'lean'/(name+'.lean')
    if configured:
        cmd=['lean', 'lean/'+src.name]
        here=folder
    else:
        cmd=['lake','env','lean',str(src.resolve())]
        here=folder/'lean'
    print(project, *cmd,flush=True)
    got=subprocess.run(cmd,cwd=here,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,encoding='utf-8',errors='replace')
    print(got.stdout,flush=True)
    out=got.stdout.lower()
    if got.returncode or 'sorry' in out or 'error:' in out or 'axioms' not in out:
        raise SystemExit('Lean replay incomplete or invalid: '+name)
if __name__=='__main__':
    args=argparse.ArgumentParser()
    args.add_argument('--configured',action='store_true',help='Use an already configured lean on PATH with Mathlib on LEAN_PATH.')
    args.add_argument('--only',nargs='+',choices=sum(PROJECTS.values(),[]))
    options=args.parse_args()
    for pr,names in PROJECTS.items():
        for name in names:
            if not options.only or name in options.only:run(pr,name,options.configured)
    print('PASS requested Lean files. No claim of end-to-end formalization.')
