"""Replace repeated published-I arguments by exact root-line applications."""
from pathlib import Path
import csv,json,re
from datetime import datetime,timezone
csv.field_size_limit(10**9)
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'S6_PAPER_V4'
p=OUT/'S6_SERIES_PUBLISH_V.tex';old=p.read_text();new=old
patches=json.loads((OUT/'agents/v_text_review/proposed_d17_repairs.json').read_text())
assert len(patches)==3
refs=[('inv:D1.1','I.2.5'),('inv:D1.2','I.12.2'),('fam:src:A.1.1','I.7.2')]
for r in patches:
    assert new.count(r['old_text'])==1,r['proposal_id']
    new=new.replace(r['old_text'],r['new_text'],1)
for label,number in refs:
    definition=r'\expandafter\def\csname SRef@'+label+r'\endcsname{\href{\SsixRecordsPage}{'+number+'}}'
    assert 'SRef@'+label+'\\endcsname' not in new
    new=new.replace(r'\newcommand{\SsixRepositoryCommit}',definition+'\n'+r'\newcommand{\SsixRepositoryCommit}',1)
    patches.append(dict(proposal_id='V4-D17-REF-'+label,type='D04',statement_id='maps:src:E.2.1',v3_line=155,old_text='',new_text=definition,reason='Exact permanent-label reference for the published Paper I supplier.'))
for pattern in [r'\\label\{([^}]+)\}',r'\\hypertarget\{tag-([^}]+)\}']:
    assert re.findall(pattern,old)==re.findall(pattern,new)
f=OUT/'S6_SERIES_PUBLISH_defects_V.tsv'
with f.open(newline='') as stream:reader=csv.DictReader(stream,delimiter='\t');fields=reader.fieldnames;rows=list(reader)
last=max(int(r['change_id'].split('-')[-1]) for r in rows if re.match(r'V-\d+$',r['change_id']))
for i,r in enumerate(patches,1):
    row={k:'' for k in fields};row.update(change_id=f'V-{last+i:05d}',type=r['type'],statement_id=r['statement_id'],old_location=f"published v3 line {r['v3_line']}",old_page='pending baseline mapping',new_location=r['proposal_id'],new_page='pending final PDF',old_text=r['old_text'],new_text=r['new_text'],reason=r['reason'],review_status='admitted after complete 02M9 proof and exact published-I supplier comparison; page check pending',page_mapping_method='final source/label mapping pending');rows.append(row)
p.write_text(new,newline='\n')
with f.open('w',newline='') as stream:w=csv.DictWriter(stream,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
now=datetime.now(timezone.utc).isoformat()
note=f'''\n## Root-cohomology and direct-image citations — {now}\n\nThe repeated (3,4)-root computation in 02M9 now applies published I2.5, I12.2 and I7.2. Root read those complete supplier statements, the relevant full root/direct-image proofs, all of V02M9's proof and every old/new replacement. The identity root coordinates and cyclic-group maps send each tautological root line to O_X(S_j); R_1R_2^(-1) pulls back to L. The residues k modulo3 and −k modulo4 reproduce the displayed coarse degree, and L^3=O_X(S_2) carries K_X=O_X(−2S_2) to L^(-6). All displayed equations, conclusions, labels and tag targets remain. Six exact edits, including three new reference definitions, remove the repeated supplier proof while retaining the full application.\n'''
for n in ['S6_PAPER_V4_report.md','PROGRESS_LEDGER.md']:
    with (OUT/n).open('a') as stream:stream.write(note)
print('Admitted three D17 applications and three reference definitions.')
