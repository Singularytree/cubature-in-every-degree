"""Use disposable copies only. A successful test requires the stated computation to fail."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess,shutil
root=Path(__file__).resolve().parents[1]
def trial(folder,name,target,change,expect):
    with TemporaryDirectory() as tmp:
        base=Path(tmp)
        (base/'lean').mkdir()
        src=root/folder
        path=Path('lean')/(name+'.lean')
        shutil.copyfile(src/path,base/path)
        for f in ['centers.txt','certificate.json' if folder=='NodeBounds' else 'inverse31.json']:
            s=(src/f).read_bytes()
            if f==target:
                old=s
                s=change(s)
                if old==s: raise RuntimeError('mutation missing')
            (base/f).write_bytes(s)
        a=subprocess.run(['lean',path.as_posix()],cwd=base,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        if a.returncode==0 or 'evaluated that the proposition' not in a.stdout or 'is false' not in a.stdout or expect not in a.stdout:
            print(a.stdout)
            raise RuntimeError('wrong failure mode')
        print('PASS rejected',name,target,expect,flush=True)
if __name__=='__main__':
    # Corrupt the multiplier grammar and the deliberately ignored weight field respectively.
    trial('NodeBounds','Finite','certificate.json',lambda b:b.replace(b'"A":[[',b'"A":[[oops',1),'finiteMatrix')
    trial('EveryDegree','Rank31','centers.txt',lambda b:b.split(b' ',2)[0]+b' '+b.split(b' ',2)[1]+b' bad'+b.split(b' ',2)[2],'Rank31.finite')
