"""Render a complete paper with Poppler; images are temporary, never packaged."""
from pathlib import Path
import argparse,subprocess,hashlib,json
p=argparse.ArgumentParser();p.add_argument('build');args=p.parse_args()
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'S6_PAPER_V4'
pdf=ROOT/'scratch_checks'/args.build/'paper.pdf';assert pdf.exists()
dest=ROOT/'scratch_checks/page_images'/args.build;dest.mkdir(parents=True,exist_ok=True)
cmd=['pdftoppm','-r','110','-png',str(pdf),str(dest/'page')]
r=subprocess.run(cmd,capture_output=True,text=True)
receipt={'build':args.build,'pdf_sha256':hashlib.sha256(pdf.read_bytes()).hexdigest(),'command':cmd,'exit_code':r.returncode,'stdout':r.stdout,'stderr':r.stderr,'pages':[{'page':int(x.stem.split('-')[-1]),'path':str(x.relative_to(ROOT)),'sha256':hashlib.sha256(x.read_bytes()).hexdigest()} for x in sorted(dest.glob('page-*.png'))]}
(OUT/'code'/f'{args.build}_render.json').write_text(json.dumps(receipt,indent=2)+'\n')
assert r.returncode==0
print(json.dumps({'build':args.build,'pages':len(receipt['pages']),'exit_code':r.returncode}))
