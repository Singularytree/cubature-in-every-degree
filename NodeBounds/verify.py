import os,sys,hashlib,subprocess
from pathlib import Path
base=Path(__file__).resolve().parent
os.chdir(base)
entries=(base/'SHA256SUMS').read_text(encoding='ascii').splitlines()
names=set()
for line in entries:
    h,p=line.split('  ',1)
    if p in names or Path(p).is_absolute() or '..' in Path(p).parts:
        raise SystemExit('Invalid entry: '+p)
    names.add(p)
    if hashlib.sha256(Path(p).read_bytes()).hexdigest()!=h: raise SystemExit('Hash failure: '+p)
if not {'check.py','audit.py','controls.py','weight.py','export_nodes.py','certificate.json','centers.txt','second.json','Nodes166.csv'}<=names:
    raise SystemExit('Incomplete manifest')
print('PASS SHA-256:',len(entries),'files',flush=True)
for path in ('check.py','audit.py','controls.py','export_nodes.py','weight.py'):
    subprocess.run([sys.executable,'-B',path],check=True)
print('PASS all Python checks. Lean replay is separate.')
