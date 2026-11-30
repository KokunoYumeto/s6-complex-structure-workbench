"""Admit exact primary-locator corrections reviewed by root."""
from pathlib import Path
import csv,json,re,hashlib
from datetime import datetime,timezone
csv.field_size_limit(10**9)
OUT=Path(__file__).resolve().parents[1]
p=OUT/'S6_SERIES_PUBLISH_V.tex';old=p.read_text();new=old
patches=json.loads((OUT/'agents/v_text_review/proposed_citation_repairs.json').read_text())['replacements']
for r in patches:
    assert new.count(r['old_text'])==1,(r['proposal_id'],new.count(r['old_text']))
    new=new.replace(r['old_text'],r['new_text'],1)
for pattern in [r'\\label\{([^}]+)\}',r'\\hypertarget\{tag-([^}]+)\}']:
    assert re.findall(pattern,old)==re.findall(pattern,new)
f=OUT/'S6_SERIES_PUBLISH_defects_V.tsv'
with f.open() as s:r=csv.DictReader(s,delimiter='\t');fields=r.fieldnames;rows=list(r)
last=max(int(r['change_id'].split('-')[-1]) for r in rows if re.match(r'V-\d+$',r['change_id']))
for i,r in enumerate(patches,1):
    row={k:'' for k in fields};row.update(change_id=f'V-{last+i:05d}',type=r['type'],statement_id=r['owner'],old_location='published v3 '+r['owner'],old_page='pending baseline mapping',new_location='version4 '+r['proposal_id'],new_page='pending final PDF',old_text=r['old_text'],new_text=r['new_text'],reason=r['reason'],review_status='exact proposal and primary receipts reviewed; Hatcher195–196 reread by root; final page check pending',page_mapping_method='final label/source mapping pending');rows.append(row)
p.write_text(new)
with f.open('w',newline='') as s:w=csv.DictWriter(s,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
now=datetime.now(timezone.utc).isoformat()
note=f'\n## Primary citation corrections — {now}\n\nFour D18 changes name Hatcher’s explicit PID extension on printed p.196 at two visible uses and one metadata occurrence, and pin Bierstone–Milman to the byte-verified arXiv v2 edition. Root read all four exact proposals, the complete remaining-source review and receipt table, and Hatcher pp.195–196. No mathematical conclusion or tag changed.\n'
for name in ['S6_PAPER_V4_report.md','PROGRESS_LEDGER.md']:
    with (OUT/name).open('a') as f:f.write(note)
print(json.dumps({'edits':len(patches),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'time':now},indent=2))
