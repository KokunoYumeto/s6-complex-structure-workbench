"""Build Paper V in an isolated output directory and report actual log defects."""
import argparse, hashlib, json, os, re, shutil, subprocess
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'S6_PAPER_V4'
p=argparse.ArgumentParser()
p.add_argument('--source',required=True)
p.add_argument('--name',required=True)
p.add_argument('--runtime',default='system')
p.add_argument('--passes',type=int,default=3)
args=p.parse_args()
source=Path(args.source).resolve()
work=ROOT/'scratch_checks'/args.name
work.mkdir(parents=True,exist_ok=True)
tex=work/'paper.tex'
shutil.copyfile(source,tex)
command=['pdflatex','-no-shell-escape'] if args.runtime=='system' else ['python',str(Path(args.runtime).resolve())]
exits=[]
for n in range(1,args.passes+1):
    cmd=command+['-interaction=nonstopmode','-halt-on-error','-file-line-error','-recorder','-synctex=1','paper.tex']
    run=subprocess.run(cmd,cwd=work,capture_output=True,text=True)
    (OUT/'code'/f'{args.name}_pass{n}.out').write_text(run.stdout,encoding='utf-8',newline='\n')
    (OUT/'code'/f'{args.name}_pass{n}.err').write_text(run.stderr,encoding='utf-8',newline='\n')
    exits.append(run.returncode)
    print('pass',n,'exit',run.returncode,flush=True)
    if run.returncode: break
log=(work/'paper.log').read_text(errors='replace') if (work/'paper.log').exists() else ''
over=[float(x) for x in re.findall(r'Overfull \\[hv]box \(([0-9.]+)pt too (?:wide|high)\)',log)]
issues=[x for x in log.splitlines() if re.search(r'Missing character|LaTeX Font Warning|undefined|^!',x)]
summary={'source':str(source.relative_to(ROOT)),'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'runtime':args.runtime,'format':re.findall(r'LaTeX2e <([^>]+)>',log),'exit_codes':exits,'overfull_count':len(over),'overfull_over_2pt':sum(x>2 for x in over),'overfull_max_pt':max(over,default=0),'issues':issues,'pdf_exists':(work/'paper.pdf').exists()}
if (work/'paper.pdf').exists():
    summary['pdf_sha256']=hashlib.sha256((work/'paper.pdf').read_bytes()).hexdigest()
    result=subprocess.run(['pdfinfo',str(work/'paper.pdf')],capture_output=True,text=True)
    (OUT/'code'/f'{args.name}_pdfinfo.out').write_text(result.stdout)
    pages=re.search(r'^Pages:\s+(\d+)',result.stdout,re.M)
    if pages: summary['pages']=int(pages.group(1))
(OUT/'code'/f'{args.name}_summary.json').write_text(json.dumps(summary,indent=2)+'\n')
if (work/'paper.log').exists(): shutil.copyfile(work/'paper.log',OUT/'code'/f'{args.name}.log')
print(json.dumps(summary,indent=2))
