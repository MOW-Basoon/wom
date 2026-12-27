"""Check this edition, replay all ten outputs, and print only after a full match."""
from pathlib import Path
from hashlib import sha256
import json,subprocess,sys
if not __debug__:raise SystemExit('enable assertions')
D=Path(__file__).resolve().parent

def unique(pairs):
    data={}
    for key,value in pairs:
        if key in data:raise ValueError('duplicate field')
        data[key]=value
    return data

def run():
    spec=json.loads((D/'claims.json').read_bytes(),object_pairs_hook=unique)
    expected={p.relative_to(D).as_posix() for p in D.rglob('*')
              if p.is_file() and p.suffix in ('.py','.sql')}|{'results.json'}
    if set(spec['checksums'])!=expected:
        raise SystemExit('File list differs from this edition')
    for file,pin in spec['checksums'].items():
        p=D/file
        data=p.read_bytes()
        if file=='results.json':data=data.replace(b'\r\n',b'\n')
        if sha256(data).hexdigest()!=pin:
            raise SystemExit('Source differs from this edition: '+file)
    answer={}
    for k in ('policies','69','70','70-cost','71','72','73','74','75'):
        name='compare.py' if k=='70-cost' else 'check.py'
        path=D/'policies.py' if k=='policies' else D/('study-'+k)/name
        result=json.loads(subprocess.check_output([sys.executable,'-X','utf8','-B',str(path)],cwd=D))
        if k=='policies':answer.update(result)
        else:answer[k]=result
    return answer

def compare(result,saved):
    output=(json.dumps(result,sort_keys=True,indent=2)+'\n').encode('utf8')
    if output!=saved.replace(b'\r\n',b'\n'):
        raise SystemExit('Recomputed results differ from results.json')
    return output

if __name__=='__main__':
    sys.stdout.buffer.write(compare(run(),(D/'results.json').read_bytes()))
