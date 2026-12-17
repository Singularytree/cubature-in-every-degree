"""Private combined replay. Uses the supplied Python checkers in their own directories."""
from pathlib import Path
import argparse, sys, hashlib, subprocess
root=Path(__file__).resolve().parent
def run(folder,script):
    print('Running',folder,script,flush=True)
    subprocess.run([sys.executable,'-B',script],cwd=root/folder,check=True)
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--extra',action='store_true',help='also run the two python-flint checks')
    parser.add_argument('--hash-only',action='store_true',help='verify file integrity only')
    args=parser.parse_args()
    seen=set()
    for line in (root/'SHA256SUMS').read_text('ascii').splitlines():
        digest,name=line.split('  ',1)
        path=(root/name).resolve()
        if name in seen or root not in path.parents or path!=root/name:
            raise SystemExit('Invalid path '+name)
        if hashlib.sha256(path.read_bytes()).hexdigest()!=digest:
            raise SystemExit('SHA-256 failure '+name)
        seen.add(name)
    needed={'Revision/compare_atlas.py','NodeBounds/verify.py','NodeBounds/SHA256SUMS','NodeBounds/centers.txt','EveryDegree/centers.txt'}
    needed.update('EveryDegree/'+s+'.py' for s in ('first','peel','controls','second','tail'))
    if not needed<=seen:raise SystemExit('Missing manifest entries')
    if (root/'NodeBounds/centers.txt').read_bytes()!=(root/'EveryDegree/centers.txt').read_bytes():
        raise SystemExit('Centers differ')
    print('PASS combined SHA-256',len(seen),'files and identical centers',flush=True)
    if args.hash_only:return
    run('Revision','compare_atlas.py')
    run('NodeBounds','verify.py')
    for s in ['first','peel','controls']+(['second','tail'] if args.extra else []):
        run('EveryDegree',s+'.py')
    print('PASS finite tests. Written proofs, Lean and priority require separate review.')
if __name__=='__main__':main()
