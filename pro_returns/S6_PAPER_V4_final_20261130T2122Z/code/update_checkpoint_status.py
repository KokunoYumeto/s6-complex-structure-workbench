"""Record the actual state before the first scheduled checkpoint."""
from pathlib import Path
from datetime import datetime, timezone
import csv
OUT=Path(__file__).resolve().parents[1]
now=datetime.now(timezone.utc).isoformat()
p=OUT/'S6_PAPER_V4_progress.tsv'
with p.open() as f:r=csv.DictReader(f,delimiter='\t');fields=r.fieldnames;rows=list(r)
for r in rows:
    ev=''
    if r['category']=='dependency':ev='S6_PAPER_V4_dependencies.tsv; agents/v_dependencies/dependency_review.md'
    elif r['category']=='refutation':ev='agents/v_refutations/refutation_events_disposition.tsv; agents/v_refutations/refinements_D25_D27_disposition.tsv'
    elif r['category']=='defect':ev='agents/v_text_review/defect_type_by_section_review.tsv; agents/v_refutations/whole_V_scope_ledger.tsv; S6_SERIES_PUBLISH_defects_V.tsv'
    elif r['id']=='links':ev='S6_SERIES_PUBLISH_records_V.tsv; code/provenance_source_openings.json'
    if ev:r.update(status='done',evidence=ev,updated_utc=now)
with p.open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
p=OUT/'S6_PAPER_V4_new_tags.tsv'
with p.open() as f:r=csv.DictReader(f,delimiter='\t');fields=r.fieldnames;rows=list(r)
for r in rows:
    if r['provisional_tag']=='V4-001':r['kind']='lemma'
with p.open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
p=OUT/'S6_PAPER_V4_report.md';s=p.read_text()
s=s.replace('## Current work\n','## Initial state at restoration\n',1).replace('No source change has yet been admitted.','At restoration no source change had yet been admitted.',1)
s=s.replace('The supplied counts will be independently recomputed from checkpoint 219 before any additional checks are awarded.','The counts have been independently recomputed from checkpoint 219: all 239 rows agree; 62 results require 84 additional checks. None has yet been started, because the Paper V work precedes them.',1)
s+='\n## Current state before checkpoint 01 — '+now+'\n\nThe complete current cross-paper use census and refutation/refinement census are recorded, and all D01–D27 types have been applied across V. There are 34 admitted ordinary use/background events and no admitted gated strong events. Four dependency/application repairs and the specialization consolidation await their fresh gated comparisons. All 37 bibliography keys have now been reached by actual primary-source reading; the agent’s final receipts and four exact citation corrections are being admitted. The revised source builds in three passes on kernel 2026-11-01: 178 pages, zero overfull boxes, no missing fonts or undefined references. Baseline v3 builds cleanly on both runtimes (177 pages). The final dual-runtime builds, changed-page images, front reading, complete records and three-way provenance remain open. Papers I–IV have not been modified.\n'
p.write_text(s)
print('Updated actual progress rows and provisional lemma kind; no gate credit added.')
