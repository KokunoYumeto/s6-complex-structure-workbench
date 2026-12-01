"""Build unchanged attached primary TeX in disposable external directories."""
from pathlib import Path
import concurrent.futures,hashlib,json,shutil,subprocess,sys
B=Path('/workspace/scratch/cec78598765b')
W=B/'restored/S6_SERIES_PUBLISH_checkpoint_117'
S=B/'restored/S6_GRIND_6_literature/papers'
O=B/'scratch_checks/iv_recovery_primary/attached2026'
D=Path(__file__).resolve().parent
patterns={'Engel2026':'*Engel_src','Wang2026':'*Wang_src','Yang2026':'*Yang_src',
 'LiuRollenske2026':'*Liu_Rollenske_src','Viaclovsky2026Two':'*Viaclovsky_two_parameter_src',
 'Viaclovsky2026Combs':'*Viaclovsky_combs_src','Viaclovsky2026Log':'*Viaclovsky_log_transformations_src'}
def build(item):
 key,pattern=item;src=next(S.glob(pattern));dest=O/key
 shutil.copytree(src,dest,dirs_exist_ok=True)
 tex=next(src.glob('*.tex'));rows=[]
 for n in range(1,4):
  cmd=[sys.executable,str(W/'code/c17_tex/code/pdflatex_legacy.py'),'-interaction=nonstopmode','-halt-on-error',tex.name]
  r=subprocess.run(cmd,cwd=dest,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
  (dest/f'pass{n}.out').write_text(r.stdout)
  rows.append({'pass':n,'returncode':r.returncode,'log':str(dest/f'pass{n}.out')})
  if r.returncode:break
 pdf=dest/(tex.stem+'.pdf')
 result={'key':key,'primary_path':str(tex),'primary_sha256':hashlib.sha256(tex.read_bytes()).hexdigest(),
  'build_directory':str(dest),'passes':rows,'source_unchanged':(dest/tex.name).read_bytes()==tex.read_bytes(),
  'pdf_path':str(pdf) if pdf.exists() else None,'pdf_sha256':hashlib.sha256(pdf.read_bytes()).hexdigest() if pdf.exists() else None}
 print(json.dumps(result),flush=True)
 return result
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
 records=list(pool.map(build,patterns.items()))
(D/'primary_builds.json').write_text(json.dumps(records,indent=2)+'\n')
