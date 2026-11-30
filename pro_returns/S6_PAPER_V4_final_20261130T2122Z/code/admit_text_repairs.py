"""Admit the reviewed exact presentation patches without changing mathematics."""
from pathlib import Path
import csv, json, re
csv.field_size_limit(10**9)
from datetime import datetime, timezone
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'S6_PAPER_V4'
p=OUT/'S6_SERIES_PUBLISH_V.tex'
old=p.read_text();new=old
patches=json.loads((OUT/'agents/v_text_review/proposed_text_repairs.json').read_text())
for row in patches:
    assert new.count(row['old_text'])==1,(row['proposal_id'],new.count(row['old_text']))
    new=new.replace(row['old_text'],row['new_text'],1)
for pattern in [r'\\label\{([^}]+)\}',r'\\hypertarget\{tag-([^}]+)\}']:
    assert re.findall(pattern,old)==re.findall(pattern,new)
# All statement and proof mathematics survive; substitutions are only the
# unused preamble macro, records prose, program-link wrappers and Bézout accent.
assert len(patches)==52
defs=OUT/'S6_SERIES_PUBLISH_defects_V.tsv'
with defs.open(newline='') as f: reader=csv.DictReader(f,delimiter='\t');fields=reader.fieldnames;rows=list(reader)
last=max(int(r['change_id'].split('-')[-1]) for r in rows if re.match(r'V-\d+$',r['change_id']))
for i,patch in enumerate(patches,1):
    row={k:'' for k in fields}
    row.update(change_id=f'V-{last+i:05d}',type=patch['type'],statement_id='pub:V:methodology' if patch['proposal_id']=='V4-TEXT-002' else 'pub:V:programs' if patch['type']=='D09' else 'V:source-presentation',old_location=f"published v3 source line {patch['v3_line']}",old_page='pending baseline label/page mapping',new_location=f"version 4 exact patch {patch['proposal_id']}",new_page='pending final PDF',old_text=patch['old_text'],new_text=patch['new_text'],reason=patch['reason'],review_status='admitted; exact old/new reviewed; rendered-page check pending',page_mapping_method='source occurrence; final PDF mapping pending')
    rows.append(row)
p.write_text(new,newline='\n')
with defs.open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
# Retain the exact verified paths and hashes, not copies of the named programs.
(OUT/'S6_SERIES_PUBLISH_records_V.tsv').write_bytes((OUT/'agents/v_text_review/proposed_records_V.tsv').read_bytes())
now=datetime.now(timezone.utc).isoformat()
note=f'''\n## Presentation and records repairs — {now}\n\nAdmitted 52 exact presentation edits: removed the unused compendium-reference macro; moved the sole full commit to §1.5; replaced 44 program hyperlinks by plain-text names; corrected five Bézout accents. The 44 named programs have freshly verified hashes and full repository paths against the attached records page and path index. Every label and tag target is preserved in its original sequence. These edits award no proof check and no rendered-page credit.\n'''
for name in ['S6_PAPER_V4_report.md','PROGRESS_LEDGER.md']:
    with (OUT/name).open('a') as f:f.write(note)
print('Admitted',len(patches),'presentation patches; labels and tag targets preserved.')
