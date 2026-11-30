"""Admit the reviewed specialization extraction and associated typography."""
from pathlib import Path
import csv,json,re
from collections import Counter
from datetime import datetime,timezone
csv.field_size_limit(10**9)
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'S6_PAPER_V4'
p=OUT/'S6_SERIES_PUBLISH_V.tex';old=p.read_text();new=old
patches=json.loads((OUT/'agents/v_text_review/proposed_d12_repairs.json').read_text())
patches+=json.loads((OUT/'agents/v_text_review/proposed_supplemental_text_repairs.json').read_text())
for r in patches:
    assert new.count(r['old_text'])==1,r['proposal_id']
    new=new.replace(r['old_text'],r['new_text'],1)
for pattern,addition in [(r'\\label\{([^}]+)\}','pub:V4:cusp-specialization'),(r'\\hypertarget\{tag-([^}]+)\}','V4-001')]:
    expected=Counter(re.findall(pattern,old));expected[addition]+=1
    assert Counter(re.findall(pattern,new))==expected
f=OUT/'S6_SERIES_PUBLISH_defects_V.tsv'
with f.open(newline='') as stream:
    reader=csv.DictReader(stream,delimiter='\t');fields=reader.fieldnames;rows=list(reader)
last=max(int(r['change_id'].split('-')[-1]) for r in rows if re.match(r'V-\d+$',r['change_id']))
for i,r in enumerate(patches,1):
    row={k:'' for k in fields};row.update(change_id=f'V-{last+i:05d}',type=r['type'],statement_id='pub:V4:cusp-specialization' if r['type']=='D12' else '',old_location=f"published v3 line {r['v3_line']}",old_page='pending baseline mapping',new_location=r['proposal_id'],new_page='pending final PDF',old_text=r['old_text'],new_text=r['new_text'],reason=r['reason'],review_status='admitted after complete old and replacement proof reading, full receiving homology proof and exact downstream use comparison; page check pending',page_mapping_method='final source/label mapping pending');rows.append(row)
p.write_text(new,newline='\n')
with f.open('w',newline='') as stream:
    w=csv.DictWriter(stream,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
f=OUT/'S6_PAPER_V4_new_tags.tsv'
with f.open(newline='') as stream:
    reader=csv.DictReader(stream,delimiter='\t');fields=reader.fieldnames;rows=list(reader)
record={k:'' for k in fields}
record['kind']='lemma'
values={'provisional_tag':'V4-001','tag':'V4-001','statement_id':'pub:V4:cusp-specialization','label':'pub:V4:cusp-specialization','title':'Integral cusp specialization and finite covering cokernels','statement':'For the fixed cusp W, sp:H^q(W;Z) -> H^q(F;Z)^(A_0) is an integral isomorphism for 0<=q<=4. For the transverse shifted product, R^2g_*Z -> j_*wedge^2(V_1+V_2) is injective, its finite-value cokernel has global sections ((Z/3)^4+(Z/4)^4+Z/2)^2, and the cokernel from global invariants is (Z/12)^7.','reason':'Extract unchanged reusable assertions from the former 02MP proof. Keep 02MP and its label as aliases of the full homology theorem 02MQ.','status':'provisional; series run assigns permanent tag','source':'S6_SERIES_PUBLISH_V.tex'}
for k in fields:record[k]=values.get(k,record.get(k,''))
rows.append(record)
with f.open('w',newline='') as stream:
    w=csv.DictWriter(stream,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
now=datetime.now(timezone.utc).isoformat()
note=f'''\n## Specialization owner and homology consolidation — {now}\n\nEight D12 edits extract the original first two proof items of 02MP into the named specialization lemma V4-001. Its integral map, finite-cover cokernel and equation 029P are retained. The complete second-homology conclusion is contained in 02MQ, whose Mayer–Vietoris proof remains in full; 02MP and its original label are now aliases of that theorem. Every existing label and tag target retains its multiplicity, with exactly one new provisional label/tag. Downstream uses now name the specialization lemma and retain the same cusp marking, coefficient tensor map and peripheral homology maps. Root read the complete old proof, replacement, receiving 02MQ proof, and each changed use. Three later Čech/punctuation repairs were also admitted. This admission is not a gated strong check.\n'''
for n in ['S6_PAPER_V4_report.md','PROGRESS_LEDGER.md']:
    with (OUT/n).open('a') as stream:stream.write(note)
with (OUT/'OPEN_DECISIONS.md').open('a') as stream:
    stream.write(f'''\n## D-V4-006 — Records macro ({now})\n\nThe general series prompt names SsixPublishRecords; the more specific Paper V prompt §2 step6 expressly names SsixRecordsPage. Retain SsixRecordsPage with the required RECORDS.md#paper-v target. The full commit appears once through SsixRepositoryCommit; program basenames remain plain text.\n''')
print('Admitted eight D12 edits, three typography edits, and provisional V4-001; all permanent identities retained.')
