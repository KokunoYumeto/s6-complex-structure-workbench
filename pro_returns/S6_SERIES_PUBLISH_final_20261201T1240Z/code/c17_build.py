"""Build a series source with isolated verified formats and retain actual diagnostics."""
import argparse, datetime, hashlib, json, pathlib, re, shutil, subprocess, sys
W=pathlib.Path(__file__).resolve().parents[1]
B=W.parents[1]
p=argparse.ArgumentParser()
p.add_argument('paper',choices=['I','II','III','IV','V'])
p.add_argument('name')
p.add_argument('--mode',choices=['legacy','current'],default='current')
p.add_argument('--passes',type=int,default=3)
p.add_argument('--nonstop-errors',action='store_true')
p.add_argument('--source')
p.add_argument('--build-dir',help='Reuse an isolated auxiliary directory between source batches.')
a=p.parse_args()
source=pathlib.Path(a.source).resolve() if a.source else W/f'S6_SERIES_PUBLISH_{a.paper}.tex'
out=B/'scratch_checks'/(a.build_dir or a.name);out.mkdir(parents=True,exist_ok=True)
records=W/'code'/'c17_build';records.mkdir(exist_ok=True)
wrapper=W/'code'/'c17_tex'/'code'/f'pdflatex_{a.mode}.py'
exits=[]
start=datetime.datetime.now(datetime.timezone.utc).isoformat()
sourcehash=hashlib.sha256(source.read_bytes()).hexdigest()
for n in range(1,a.passes+1):
    cmd=[sys.executable,str(wrapper),'-interaction=nonstopmode','-file-line-error','-recorder','-synctex=1','-jobname=paper','-output-directory='+str(out)]
    if not a.nonstop_errors:cmd+=['-halt-on-error']
    cmd+=[str(source)]
    r=subprocess.run(cmd,cwd=W,capture_output=True)
    (records/f'{a.name}_pass{n}.out').write_bytes(r.stdout)
    (records/f'{a.name}_pass{n}.err').write_bytes(r.stderr)
    exits.append(r.returncode);print('pass',n,'exit',r.returncode,flush=True)
    if r.returncode and not a.nonstop_errors:break
log=(out/'paper.log').read_text(errors='replace') if (out/'paper.log').exists() else ''
over=[float(v) for v in re.findall(r'Overfull \\[hv]box \(([\d.]+)pt too (?:wide|high)\)',log)]
issues=[line for line in log.splitlines() if re.search(r'Missing character|LaTeX Font Warning|undefined|^!|^.*\.tex:\d+:',line)]
summary={'paper':a.paper,'name':a.name,'start_utc':start,'end_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'source_sha256':sourcehash,'source_unchanged_during_build':sourcehash==hashlib.sha256(source.read_bytes()).hexdigest(),'mode':a.mode,'format':re.findall(r'LaTeX2e <([^>]+)>',log),'exit_codes':exits,'overfull_count':len(over),'overfull_over_2pt':sum(v>2 for v in over),'overfull_max_pt':max(over,default=0),'issues':issues,'pdf_exists':(out/'paper.pdf').exists(),'scratch_build_directory':str(out)}
if summary['pdf_exists']:
    summary['pdf_sha256']=hashlib.sha256((out/'paper.pdf').read_bytes()).hexdigest()
    r=subprocess.run(['pdfinfo',str(out/'paper.pdf')],capture_output=True,text=True)
    (records/f'{a.name}_pdfinfo.out').write_text(r.stdout)
    m=re.search(r'^Pages:\s+(\d+)',r.stdout,re.M)
    if m:summary['pages']=int(m.group(1))
if (out/'paper.log').exists():shutil.copyfile(out/'paper.log',records/f'{a.name}.log')
(records/f'{a.name}_summary.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps({k:v for k,v in summary.items() if k!='issues'},indent=2))
print('diagnostic_lines',len(issues))
