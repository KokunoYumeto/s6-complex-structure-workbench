"""Make the existing proof heading visible before its initial enumeration."""
from pathlib import Path
from datetime import datetime,timezone
import csv,hashlib,json,re
csv.field_size_limit(10**9)
OUT=Path(__file__).resolve().parents[1];p=OUT/'S6_SERIES_PUBLISH_V.tex';text=p.read_text()
old='\\begin{proof}\n\\begin{enumerate}[label=\\arabic*.,leftmargin=*]\n\\item \\emph{The aspherical target.}'
new=old.replace('\\begin{proof}\n','\\begin{proof}\\leavevmode\n',1)
assert text.count(old)==1
before=hashlib.sha256(p.read_bytes()).hexdigest();p.write_text(text.replace(old,new,1),newline='\n')
f=OUT/'S6_SERIES_PUBLISH_defects_V.tsv'
with f.open() as s:r=csv.DictReader(s,delimiter='\t');fields=r.fieldnames;rows=list(r)
n=max(int(r['change_id'].split('-')[-1]) for r in rows if re.fullmatch(r'V-\d+',r['change_id']))+1
r={k:'' for k in fields};r.update(change_id=f'V-{n:05d}',type='D14',statement_id='maps:src:E.2.9',old_location='v4 Theorem18.7 proof opener at page135/136 break',old_page='135–136 in v4_final_current',new_location='v4 Theorem18.7 proof opener',new_page='pending rebuilt PDF',old_text=old,new_text=new,reason='Whole-page image reading found no visible Proof. heading although the source proof environment was present. Force horizontal mode before the initial enumeration so the existing amsthm heading is emitted.',review_status='root confirmed both page images; local layout repair, rebuilt images pending',page_mapping_method='actual final-current images135–136')
rows.append(r)
with f.open('w',newline='') as s:w=csv.DictWriter(s,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
print(json.dumps({'change_id':r['change_id'],'before_sha256':before,'after_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'utc':datetime.now(timezone.utc).isoformat(),'mathematical_text_change':False},indent=2))
