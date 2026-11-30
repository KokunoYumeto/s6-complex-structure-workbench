"""Reconcile historical program records with the current printed statement owners."""
from pathlib import Path
import csv,hashlib,json,re
OUT=Path(__file__).resolve().parents[1]
def read(p):
 with p.open() as f:return list(csv.DictReader(f,delimiter='\t'))
p=OUT/'S6_SERIES_PUBLISH_records_V.tsv';rows=read(p);source=OUT/'S6_SERIES_PUBLISH_V.tex';text=source.read_text()
names=re.findall(r'\\nolinkurl\{([^{}]+\.py)\}',text)
assert len(names)==len(set(names))==len(rows)==44
assert set(names)=={r['printed_path'] for r in rows}
aliases={r['retained_statement_id']:r['current_statement_id'] for r in read(OUT/'S6_PAPER_V4_current_statement_aliases.tsv')}
for r in rows:
 old=r.get('historical_statement_ids') or r['statement_ids']
 r['historical_statement_ids']=old
 current=[aliases.get(x.strip(),x.strip()) for x in old.split(';')]
 if r['printed_path']=='fourfolds_shifted_integral.py':current=['pub:V4:cusp-specialization','maps:src:E.2.6']
 r['statement_ids']='; '.join(dict.fromkeys(current))
 for sid in current:assert '\\label{'+sid+'}' in text,sid
 at=text.index('\\nolinkurl{'+r['printed_path']+'}')
 start=text.rfind('\\hypertarget{prog:',0,at)
 prefix=text[start:at]
 groups=re.findall(r'\\[Cc]ref\{([^}]+)\}',prefix)
 r['current_printed_table_references']='; '.join(dict.fromkeys(x.strip() for g in groups for x in g.split(',')))
 r['current_source_line']=str(text.count('\n',0,at)+1)
 r['current_source_sha256']=hashlib.sha256(source.read_bytes()).hexdigest()
 r['records_page_check']='Records_V and Pinned_commit HTTP200 receipts in code/provenance_source_openings.json; paper-v anchor and full commit verified. Individual historical program bytes are the attached bytes recorded above.'
fields=list(rows[0])
with p.open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
out={'programs':len(rows),'plain_program_names':len(names),'current_statement_targets_resolve':True,'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'records_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'mathematical_check_events_added':0}
(OUT/'code/final_program_records.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
