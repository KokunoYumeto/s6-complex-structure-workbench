"""Admit reviewed dependency-map changes with exact source guards."""
from pathlib import Path
import csv,json,re
from datetime import datetime,timezone
csv.field_size_limit(10**9)
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'S6_PAPER_V4'
p=OUT/'S6_SERIES_PUBLISH_V.tex';old=p.read_text();new=old
patches=json.loads((OUT/'agents/v_dependencies/proposed_source_edits.json').read_text())
assert len(patches)==18
for r in patches:
    if r.get('action')=='insert_after_reference_block':
        anchor=r'\newcommand{\SsixRepositoryCommit}'
        assert new.count(anchor)==1
        new=new.replace(anchor,r['new']+'\n'+anchor,1)
    else:
        assert new.count(r['old'])==1,(r['id'],new.count(r['old']))
        new=new.replace(r['old'],r['new'],1)
for pattern in [r'\\label\{([^}]+)\}',r'\\hypertarget\{tag-([^}]+)\}']:
    assert re.findall(pattern,old)==re.findall(pattern,new)
f=OUT/'S6_SERIES_PUBLISH_defects_V.tsv'
with f.open(newline='') as stream:reader=csv.DictReader(stream,delimiter='\t');fields=reader.fieldnames;rows=list(reader)
last=max(int(r['change_id'].split('-')[-1]) for r in rows if re.match(r'V-\d+$',r['change_id']))
for i,r in enumerate(patches,1):
    row={k:'' for k in fields}
    row.update(change_id=f'V-{last+i:05d}',type=r['type'],statement_id=r['statement_id'],old_location=f"published v3 line {r['old_line']}",old_page='pending baseline mapping',new_location=r['id'],new_page='pending final PDF',old_text=r.get('old',''),new_text=r['new'],reason=r['reason'],review_status='admitted after complete affected-proof and exact-map comparison; page reading pending',page_mapping_method='final label/source mapping pending')
    rows.append(row)
p.write_text(new,newline='\n')
with f.open('w',newline='') as stream:
    w=csv.DictWriter(stream,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
now=datetime.now(timezone.utc).isoformat()
note=f'''\n## Dependency-source corrections — {now}\n\nAdmitted 18 guarded changes: 13 regenerated current-paper reference definitions, three exact proof-source clarifications and two new definitions for existing III suppliers. Root read the complete affected proofs of 02M8, 02MT and 02MI, the complete proposed replacements, and the explicit integral maps. The quotient-map factorization is located in I16.7 and I16.6; the finite-fibre parity follows from the degree-four covering lattice with Gram matrix [[0,1],[1,4]]; the signed permutation of Picard generators carries the current III relative-disc maps exactly to V's phase map and its unchanged Whitehead quadratic image. No stated conclusion is refuted by these changes. Every label and tag target remains in its original sequence. Ordinary use-recheck events are merged separately, with no gated-check credit inferred.\n'''
for name in ['S6_PAPER_V4_report.md','PROGRESS_LEDGER.md']:
    with (OUT/name).open('a') as stream:stream.write(note)
print('Admitted 18 exact dependency source changes; all labels/tags preserved.')
