"""Remove an availability claim incompatible with the specified deposit route."""
from pathlib import Path
import csv,re
from datetime import datetime,timezone
csv.field_size_limit(10**9)
OUT=Path(__file__).resolve().parents[1]
p=OUT/'S6_SERIES_PUBLISH_V.tex';s=p.read_text()
a='\nThe additional checks for version~4 accompany its source distribution.'
assert s.count(a)==1
s=s.replace(a,'',1);p.write_text(s)
f=OUT/'S6_SERIES_PUBLISH_defects_V.tsv'
with f.open() as stream:r=csv.DictReader(stream,delimiter='\t');fields=r.fieldnames;rows=list(r)
n=max(int(r['change_id'].split('-')[-1]) for r in rows if re.match(r'V-\d+$',r['change_id']))+1
r={k:'' for k in fields};r.update(change_id=f'V-{n:05d}',type='D15',statement_id='pub:V:methodology',old_location='v4 working §1.5',old_page='initial v4 PDF page pending',new_location='v4 §1.5',new_page='pending final PDF',old_text=a,new_text='',reason='The specified Hexagon deposit accepts TeX alone; the records must not be described as accompanying that source deposit. The verified historical records-page statement remains.',review_status='metadata audit finding admitted; exact sentence removed; page check pending',page_mapping_method='final source/page mapping pending');rows.append(r)
with f.open('w',newline='') as stream:w=csv.DictWriter(stream,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
f=OUT/'code/update_front_provenance.py';s=f.read_text().replace('\nThe additional checks for version~4 accompany its source distribution.','');f.write_text(s)
note='\n## Source-availability correction — '+datetime.now(timezone.utc).isoformat()+'\n\nThe metadata audit identified one newly introduced availability sentence inconsistent with the specified TeX-only deposit. It has been deleted. The historical records-page link remains, and the revision records are delivered in this overlay without claiming that Hexagon carries them.\n'
for name in ['S6_PAPER_V4_report.md','PROGRESS_LEDGER.md']:
    with (OUT/name).open('a') as stream:stream.write(note)
print('Removed one unsupported source-distribution sentence and recorded D15 correction.')
