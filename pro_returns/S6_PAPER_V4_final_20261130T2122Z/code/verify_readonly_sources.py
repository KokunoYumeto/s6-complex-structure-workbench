"""Verify current I–IV bytes against the two authoritative attachment manifests."""
from pathlib import Path
import csv,hashlib,json
OUT=Path(__file__).resolve().parents[1];ROOT=OUT.parent;BASE=ROOT/'sources';SERIES=BASE/'S6_SERIES_PUBLISH_checkpoint_117'
def read(p):
 with p.open() as f:return list(csv.DictReader(f,delimiter='\t'))
bm={r['path']:r for r in read(BASE/'BASE_FILELIST.tsv')}
om={r['path']:r for r in read(SERIES/'S6_SERIES_PUBLISH_checkpoint_219_FILELIST.tsv')}
reports=[]
for paper,p in [('I',BASE/'S6_series_I_public_v1.tex')]+[(x,SERIES/f'S6_SERIES_PUBLISH_{x}.tex') for x in ['II','III','IV']]:
 key=p.name
 if p.parent==SERIES and key in om:
  row=om[key];manifest_name='checkpoint219'
 else:
  key=p.relative_to(BASE).as_posix();assert key in bm,key
  row=bm[key];manifest_name='base; no overriding checkpoint219 row'
 b=p.read_bytes();sha=hashlib.sha256(b).hexdigest()
 assert len(b)==int(row['size']) and sha==row['sha256'],paper
 reports.append({'paper':paper,'source':str(p.relative_to(ROOT)),'size':len(b),'sha256':sha,'manifest':manifest_name,'unchanged_from_attachment_manifest':True})
(OUT/'code/readonly_source_verification.json').write_text(json.dumps(reports,indent=2)+'\n')
print(json.dumps(reports,indent=2))
