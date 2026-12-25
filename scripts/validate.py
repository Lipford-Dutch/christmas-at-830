from pathlib import Path
import subprocess, sys, re
root=Path(__file__).resolve().parents[1]
subprocess.run([sys.executable,str(root/'production/Run.py'),'check'],check=True)
for p in root.rglob('*'):
 if not p.is_file() or '.git' in p.parts or p.suffix in ('.png','.jpg','.blend','.zip','.pyc'):continue
 text=p.read_text(encoding='utf-8-sig')
 if p.name!='validate.py':
  assert not re.search(r'https://photos\.(?:app\.goo\.gl|google\.com)/',text),str(p)
 assert p.name not in ('Bindings.json','Ledger.json'),str(p)
assert (root/'docs/assets/hero-poster.png').stat().st_size>10000
for name in ['index.html','film.html','production.html','styles.css','site.js','assets/favicon.svg']:
 assert (root/'docs'/name).is_file(),name
print('Public bundle and production baseline verified.')
