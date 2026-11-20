from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
import json, tempfile,hashlib,sys
R=Path(__file__).resolve().parent; O=Path(sys.argv[1]);
site=[p for p in R.rglob('*') if p.is_file() and not any(x in {'__pycache__','.git','.venv','data'} for x in p.relative_to(R).parts) and '.sqlite' not in p.name and not p.name.startswith('.env')];
evidence=[R/'bench.py',R/'verify.py',R/'site-verification.json',R/'FOUNDER-LICENSE.txt',*sorted((R/'static').glob('*.png')), *sorted((R/'static').glob('*.jpg')),R/'static/benchmarks.json',R/'static/sample-ar.csv'];
report={}
for name,paths in [('AlFarouq-AI-Website-0.3.0a1.zip',site),('AlFarouq-AI-Comparisons-and-Images.zip',evidence)]:
 with ZipFile(O/name,'w',ZIP_DEFLATED) as z:
  for p in sorted(paths):
   if p.suffix in {'.py','.json','.txt','.yaml','.js','.md'}: assert b'local-test-only-' + b'secret-' not in p.read_bytes(),p
   z.write(p,p.relative_to(R))
 with tempfile.TemporaryDirectory() as td,ZipFile(O/name) as z:
  assert z.testzip() is None;z.extractall(td)
  assert all((Path(td)/p.relative_to(R)).read_bytes()==p.read_bytes() for p in paths)
 report[name]={'files':len(paths),'bytes':(O/name).stat().st_size,'sha256':hashlib.sha256((O/name).read_bytes()).hexdigest(),'extract_and_compare':True}
(O/'Delivery-verification.json').write_text(json.dumps({'archives':report,'site':json.loads((R/'site-verification.json').read_text())},indent=2));print(report)
