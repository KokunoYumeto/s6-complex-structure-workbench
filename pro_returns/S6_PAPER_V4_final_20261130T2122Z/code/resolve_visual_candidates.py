"""Reverse a disproved heading concern and name the mathematical table data."""
from pathlib import Path
from datetime import datetime,timezone
import csv,hashlib,json,re
csv.field_size_limit(10**9)
OUT=Path(__file__).resolve().parents[1];p=OUT/'S6_SERIES_PUBLISH_V.tex';text=p.read_text()
edits=[
 ('D14','maps:src:E.2.9','\\begin{proof}\\leavevmode\n\\begin{enumerate}[label=\\arabic*.,leftmargin=*]\n\\item \\emph{The aspherical target.}','\\begin{proof}\n\\begin{enumerate}[label=\\arabic*.,leftmargin=*]\n\\item \\emph{The aspherical target.}','The original PDF text and a 200dpi cropped render visibly contain Proof. at page136. The initial full-page visual reading was mistaken. Reverse the unnecessary trial leavevmode edit; preserve the original proof opener.','136'),
 ('D08','maps:src:F.2.13','the exact Smith records are','the Smith normal forms and cohomology ranks are','The displayed table consists of Smith normal forms and cohomology ranks. Name those mathematical objects explicitly in place of records.','68')]
before=hashlib.sha256(p.read_bytes()).hexdigest()
for typ,sid,old,new,reason,page in edits:
 assert text.count(old)==1,(sid,old)
 text=text.replace(old,new,1)
p.write_text(text,newline='\n')
f=OUT/'S6_SERIES_PUBLISH_defects_V.tsv'
with f.open() as s:r=csv.DictReader(s,delimiter='\t');fields=r.fieldnames;rows=list(r)
trial=next(r for r in rows if r['change_id']=='V-01554')
trial['review_status']='Rejected visual candidate: 200dpi original crop and PDF text show the existing Proof. heading. Trial edit reversed by V-01555; no final defect or mathematical change.'
trial['reason']='Initial full-page reading suggested a missing heading. Enlarged original rendering disproved that observation. This row retains the trial edit only; the original text is restored in V-01555.'
n=max(int(r['change_id'].split('-')[-1]) for r in rows if re.fullmatch(r'V-\d+',r['change_id']))
for i,(typ,sid,old,new,reason,page) in enumerate(edits,1):
 r={k:'' for k in fields};r.update(change_id=f'V-{n+i:05d}',type=typ,statement_id=sid,old_location='v4 working source and image review',old_page=page,new_location='v4 current source',new_page=page,old_text=old,new_text=new,reason=reason,review_status='exact trial reversal; original heading verified' if typ=='D14' else 'root read full page68 and exact table; wording admitted; final image pending',page_mapping_method='actual page-image review and source context');rows.append(r)
with f.open('w',newline='') as s:w=csv.DictWriter(s,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
now=datetime.now(timezone.utc).isoformat()
with (OUT/'PROGRESS_LEDGER.md').open('a') as s:s.write(f'\n### Visual candidate resolution — {now}\n\nThe full-page reading concern about Theorem18.7’s Proof. heading was disproved by the original PDF text and a 200dpi crop: the heading was present. The trial leavevmode change is reversed, with both trial and reversal retained in the defect history. A separate suspected plus sign on p159 was likewise resolved by enlarging the original image, which reads the correct minus. Neither observation is a mathematical error or a check event. The confirmed p68 wording replaces records by the exact Smith normal forms and cohomology ranks shown in its table.\n')
print(json.dumps({'utc':now,'before_sha256':before,'after_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'rows':[f'V-{n+i:05d}' for i in range(1,len(edits)+1)],'surviving_edits':1,'trial_reversed':True},indent=2))
