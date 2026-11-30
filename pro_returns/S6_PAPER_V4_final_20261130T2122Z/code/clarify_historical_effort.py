"""Record the exact evidence limit for the earlier research sessions' effort."""
from pathlib import Path
from datetime import datetime,timezone
import csv,json,re,hashlib
csv.field_size_limit(10**9)
OUT=Path(__file__).resolve().parents[1]
p=OUT/'S6_SERIES_PUBLISH_V.tex';text=p.read_text()
old='in ChatGPT Pro mode, carried out the research of 12--16 November,'
new='in ChatGPT Pro mode (no separate numerical effort setting is recorded\nfor these sessions), carried out the research of 12--16 November,'
assert text.count(old)==1 and new not in text
before=hashlib.sha256(p.read_bytes()).hexdigest()
p.write_text(text.replace(old,new,1),newline='\n')
f=OUT/'S6_SERIES_PUBLISH_defects_V.tsv'
with f.open() as s:rd=csv.DictReader(s,delimiter='\t');fields=rd.fieldnames;rows=list(rd)
n=max(int(r['change_id'].split('-')[-1]) for r in rows if re.fullmatch(r'V-\d+',r['change_id']))+1
r={k:'' for k in fields};r.update(change_id=f'V-{n:05d}',type='D15',statement_id='pub:V:methodology',old_location='v3 and v4 methodology, historical GPT-6 research sessions',old_page='9',new_location='v4 section 1.5',new_page='pending final PDF',old_text=old,new_text=new,reason='The supplied v3 source and deposit form specify ChatGPT Pro mode for the research/derivation/writing sessions but no separate numerical effort. State this evidence limit explicitly without inventing a historical setting.',review_status='root read source and v3 deposit provenance; final page reading pending',page_mapping_method='actual current page 9; final source mapping pending');rows.append(r)
with f.open('w',newline='') as s:w=csv.DictWriter(s,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
now=datetime.now(timezone.utc).isoformat()
with (OUT/'OPEN_DECISIONS.md').open('a') as s:s.write(f'\n## D-V4-008 — earlier numerical effort not recorded — {now}\n\nThe published v3 source and submitted deposit form name GPT-6 Astra in ChatGPT Pro mode for the 12–20 November research, derivation and writing, but provide no separate numerical effort value for those sessions. Inventing a value or silently assigning the later inherited setting would lack evidence. State that no separate numerical setting is recorded for those sessions, and retain the separately documented inherited setting for publication and this run. Apply the same wording to the paper, deposit provenance and model table.\n')
print(json.dumps({'change_id':r['change_id'],'before_sha256':before,'after_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'time_utc':now,'decision':'D-V4-008'},indent=2))
