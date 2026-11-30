"""Record only the exact rendered pages the root has actually viewed and read."""
from pathlib import Path
from datetime import datetime,timezone
import argparse,csv,json,hashlib
p=argparse.ArgumentParser();p.add_argument('--build',required=True);p.add_argument('--notes',required=True);a=p.parse_args()
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'S6_PAPER_V4'
notes=json.loads(Path(a.notes).read_text())
receipt=json.loads((OUT/'code'/f'{a.build}_render.json').read_text());pages={r['page']:r for r in receipt['pages']}
dest=OUT/'S6_PAPER_V4_page_readings.tsv';rows=[]
fields=['build','pdf_sha256','page','image_sha256','reader','read_utc','scope','finding','disposition']
if dest.exists():
    with dest.open() as f:rows=list(csv.DictReader(f,delimiter='\t'))
now=datetime.now(timezone.utc).isoformat()
for n,note in notes.items():
    info=pages[int(n)];assert hashlib.sha256((ROOT/info['path']).read_bytes()).hexdigest()==info['sha256']
    rows.append(dict(build=a.build,pdf_sha256=receipt['pdf_sha256'],page=n,image_sha256=info['sha256'],reader='/root GPT-6 Astra (OpenAI), ChatGPT Pro mode, inherited reasoning setting; numerical setting not separately exposed',read_utc=now,scope='entire rendered page image actually viewed and read',finding=note['finding'],disposition=note['disposition']))
with dest.open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
print(json.dumps({'build':a.build,'actually_read_pages':list(notes),'recorded_utc':now},indent=2))
