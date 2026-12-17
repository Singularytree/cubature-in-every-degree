from pathlib import Path
import json,sys
D=3*10**84
def tables(pts):
    entries=['x,y,z,weight']
    for x,y,w in pts:
        vals=[x,y,D-x-y,w]
        # print all 84 digits plus 6 guard digits, rounded down
        entries.append(','.join('0.'+str(v*10**90//D).zfill(90) for v in vals))
    return {'Nodes166.csv':'\n'.join(entries)+'\n','centers.txt':''.join(' '.join(map(str,row))+'\n' for row in pts)}
if __name__=='__main__':
    folder=Path(__file__).resolve().parent
    for name,s in tables(json.loads((folder/'certificate.json').read_bytes())['p']).items():
        if sys.argv[1:]==['--generate']:(folder/name).write_bytes(s.encode('ascii'))
        if (folder/name).read_bytes()!=s.encode('ascii'): raise SystemExit('Mismatch '+name)
    print('PASS integer centers and decimal export')
