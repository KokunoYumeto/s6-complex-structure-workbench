"""Record the root's completed source, field and page review without proof credit."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, io, json, re, collections

csv.field_size_limit(10**9)
OUT=Path(__file__).resolve().parents[1]
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def js(p): return json.loads((OUT/p).read_text())
def rows(p):
    with (OUT/p).open() as f:return list(csv.DictReader(f,delimiter='\t'))
now=datetime.now(timezone.utc).isoformat()
source=sha(OUT/'S6_SERIES_PUBLISH_V.tex')
assert source=='3694a68483fd7f8358cec74220b1059ab41aede59fc5c7284ddb26a99c01d64d'
pages=js('code/v_page_admission.json')
assert pages['source_sha256']==source and not pages['missing_readings'] and pages['required_count']==67
assert sha(OUT/'S6_SERIES_PUBLISH_V.pdf')==pages['pdf_sha256']
meta=js('agents/v_text_review/deposit_provenance_validation.json')
assert meta['source_sha256']==source and meta['final_pdf_gate_admitted']
assert meta['unresolved_final_gates']==['root final fields admission']
assert sha(OUT/'agents/v_text_review/FINAL_CHANGED_TEXT_REVIEW.md')=='fc93ae9d9efcd62346cf9eb209bf0a5dc80a744de507fdb4387c7401ad370191'
mapping=js('agents/v_gate_framing/mapping_final_summary.json')
assert mapping['source_sha256']==source and mapping['mapped_rows']==104
assert mapping['original_1452_bytes_preserved'] and mapping['all_nonmapping_fields_preserved']
dep=js('agents/v_dependencies/analysis/dependency_table_summary.json')
assert dep['current_V_sha256']==source and dep['table_rows']==48
ledger=rows('S6_PAPER_V4_provenance_checks.tsv')
assert len(ledger)==82 and all(r['status'].startswith(('verified','CLOSED')) for r in ledger)
fields_path=OUT/'S6_PAPER_V4_deposit_fields_V.md'
before_fields=sha(fields_path)
text=fields_path.read_text()
text=re.sub(r'^\*\*Preparation status:\*\*.*?\n\n',f'**Admission status:** Root read and admitted the complete fields and the three-way provenance ledger at {now}. This status paragraph is not a deposit field.\n\n',text,count=1,flags=re.M)
text=re.sub(r'\n## Admission work remaining\n.*\Z','\n',text,flags=re.S)
fields_path.write_text(text,newline='\n')
# Preserve all historical rows and every mathematical/edit cell; only complete
# this run's review-status cells using the actual source and image admissions.
defects_path=OUT/'S6_SERIES_PUBLISH_defects_V.tsv'
before_defects=defects_path.read_bytes()
first=before_defects.index(b'V-01453\t')
prefix=before_defects[:first]
defects=rows('S6_SERIES_PUBLISH_defects_V.tsv'); names=list(defects[0])
status={r['change_id']:r for r in rows('agents/v_text_review/final_current_run_defect_status.tsv')}
assert len(defects)==1556 and len(status)==104
for r in defects[1452:]:
    s=status[r['change_id']]
    r['review_status']=s['status']+'; '+s['outcome']+' Final source and all required receiving page images admitted; exact nonprinted/superseded mapping retained. See code/v_phase_admission.json and code/v_page_admission.json.'
buf=io.StringIO();w=csv.DictWriter(buf,fieldnames=names,delimiter='\t',lineterminator='\n');w.writerows(defects[1452:])
defects_path.write_bytes(prefix+buf.getvalue().encode())
assert defects_path.read_bytes()[:first]==prefix
after_defects=rows('S6_SERIES_PUBLISH_defects_V.tsv')
for a,b in zip(csv.DictReader(io.StringIO(before_defects.decode()),delimiter='\t'),after_defects):
    assert all(a[k]==b[k] for k in names if k!='review_status')
progress=rows('S6_PAPER_V4_progress.tsv'); pfields=list(progress[0])
evidence={
 'notation':'agents/v_text_review/FINAL_CHANGED_TEXT_REVIEW.md; numbered definitions and exact coordinate maps',
 'sections-standard':'agents/v_text_review/FINAL_CHANGED_TEXT_REVIEW.md; 59 changed spans, 25 units, 675 D01–D27 rows',
 'pdfLaTeX-build':'code/v4_admitted_legacy_summary.json; kernel 2024-11-01; clean three-pass build',
 'current-kernel-build':'code/v4_admitted_current_summary.json; kernel 2026-11-01; clean three-pass build',
 'changed-pages-reading':'code/v_page_admission.json; all 61 changed pages read at identical final image hashes',
 'front-matter-reading':'code/v_page_admission.json; complete pages 1–10 read at identical final image hashes',
 'deposit-fields':'code/v_phase_admission.json; root read complete final fields; 1090-character plain version note',
 'provenance-three-way':'S6_PAPER_V4_provenance_checks.tsv; all 82 claims, exact recomputation and recorded primary/receipt scopes',
}
for r in progress:
    if r['category']=='V-section':
        r.update(status='done',evidence='agents/v_text_review/FINAL_CHANGED_TEXT_REVIEW.md; complete baseline line coverage plus all exact changed spans; D01–D27 section matrix; code/v_page_admission.json',updated_utc=now)
    if r['category']=='gate' and r['id'] in evidence:
        r.update(status='done',evidence=evidence[r['id']],updated_utc=now)
existing={(r['category'],r['id']) for r in progress}
for p in pages['required_pages']:
    key=('V-page',str(p))
    if key not in existing:
        r={k:'' for k in pfields};r.update(category=key[0],id=key[1],status='done',evidence='S6_PAPER_V4_final_page_readings.tsv; actual complete image reading or verified identical image reuse; code/v_page_admission.json',updated_utc=now);progress.append(r)
with (OUT/'S6_PAPER_V4_progress.tsv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=pfields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(progress)
open_rows=[r for r in progress if r['status']!='done']
assert len(open_rows)==63 and all(r['category']=='Paper-I-result' or r['id']=='Paper-I-three-checks' for r in open_rows)
receipt={
 'admitted_utc':now,'source_sha256':source,'pdf_sha256':pages['pdf_sha256'],
 'root_read_scope':'Complete final changed-source report and structural outcome; complete final deposit fields; all 82 provenance rows previously read, with P014/P016/G002 reread after final refresh; complete 104-row mapping output and explicit exceptions; all frozen/check/comparison files for VG01–VG05 read before their separate admissions; required image readings admitted separately.',
 'source_standard':'Complete coordinated baseline reading plus all 59 exact changed spans; all D01–D27 types reapplied in 25 source units; no further concrete defect found.',
 'dependency_rows':48,'new_history_rows':104,'required_page_readings':67,
 'unavailable_intermediate_renderings':mapping['unavailable_intermediate_renderings'],
 'fields_before_sha256':before_fields,'fields_after_sha256':sha(fields_path),
 'provenance_ledger_sha256':sha(OUT/'S6_PAPER_V4_provenance_checks.tsv'),
 'defects_before_sha256':hashlib.sha256(before_defects).hexdigest(),'defects_after_sha256':sha(defects_path),
 'defect_prefix_sha256':hashlib.sha256(prefix).hexdigest(),'defect_prefix_bytes':first,
 'mathematical_events_added_by_this_admission':0,'remaining_open_rows':len(open_rows),
 'Paper_I_state':'62 results require 84 further checks; no Paper I check started before this admission.'
}
(OUT/'code/v_phase_admission.json').write_text(json.dumps(receipt,indent=2)+'\n')
with (OUT/'PROGRESS_LEDGER.md').open('a') as f:
    f.write(f'\n### Paper V phase admitted — {now}\n\nAll Paper V open rows are closed at source {source} and PDF {pages["pdf_sha256"]}. Root has read and admitted the final source-standard report, required-page evidence, exact defect mappings, complete deposit fields and three-way provenance ledger. The67 required page rows are explicit in the progress TSV. The two unavailable intermediate methodology renderings remain precisely disclosed, with their current receiving owner mapped; neither affects final-source or final-image coverage. No mathematical credit is created by this administrative admission. The main remaining question is Paper I:62 results,84 missing independent check actions. No Paper I check preceded this V admission. This is an actual status transition, not a scheduled movement review.\n')
print(json.dumps(receipt,indent=2))
