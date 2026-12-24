import pathlib, subprocess, sys, json
root=pathlib.Path(__file__).resolve().parent
spec=dict(sections=[[i*10,10,20,1] for i in range(5)],hinge=[45,69,106],ear=[54,4,107],band=[48,-34,135])
def run(f,data=b'',flags=('-I','-S')):
    return subprocess.run([sys.executable,*flags,str(f)],input=data,capture_output=True,env={'PYTHONUTF8':'1'},timeout=6,check=False)
def check(ok,b):
    p=run(root/'head.py',b)
    assert (p.returncode==0)==ok
    if ok: assert json.loads(p.stdout)==spec
    else: assert not p.stdout and b'Rejected' in p.stderr
raw=json.dumps(spec).encode()
check(True,raw)
for key,value in [('output','../x.pdf'),('file','file:///x'),('script','model.py'),('ref','https://example.invalid'),('ear',[True,1,1]),('hinge',[45,69,float('nan')]),('band',[1,-34,135]),('sections',spec['sections'][::-1]),('sections',[])]:
    check(False,json.dumps({**spec,key:value}).encode())
for b in (raw+b' '*4097,raw[:-1]+b',"ear":[54,4,107]}',b'['*1200,b'null',b'\xff',b'{}'):
    check(False,b)
assert run(root/'head.py',raw,flags=()).returncode!=0
legacy=list((root/'scripts').glob('*.py'))+list((root/'assets/guide').glob('*.py'))
assert len(legacy)==17
for path in legacy:
    assert path.read_bytes().startswith(b'raise SystemExit("Disabled')
    p=run(path)
    assert p.returncode!=0 and b'Disabled' in p.stderr
assert not list((root/'.github/workflows').glob('*.y*ml'))
print('PASS: numeric round trip, 15 malformed inputs, isolation flags, 17 disabled modules, workflow absent')
