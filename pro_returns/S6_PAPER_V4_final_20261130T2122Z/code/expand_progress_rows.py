"""Expose each completed use/refutation review and every remaining section gate."""
from pathlib import Path
from datetime import datetime,timezone
import csv,json,collections
csv.field_size_limit(10**9)
OUT=Path(__file__).resolve().parents[1]
def read(p):
 with p.open() as f:return list(csv.DictReader(f,delimiter='\t'))
path=OUT/'S6_PAPER_V4_progress.tsv';rows=read(path);fields=list(rows[0]);by={(r['category'],r['id']):r for r in rows};now=datetime.now(timezone.utc).isoformat()
def record(cat,ident,status,evidence):
 key=(cat,ident)
 if key not in by:
  r={k:'' for k in fields};r.update(category=cat,id=ident,status=status,evidence=evidence,updated_utc=now);rows.append(r);by[key]=r
 else:
  r=by[key]
  if r['status']!=status or r['evidence']!=evidence:r.update(status=status,evidence=evidence,updated_utc=now)
for r in read(OUT/'S6_PAPER_V4_dependencies.tsv'):
 assert r['review_outcome'] and r['use_status']
 record('dependency-use',r['use_id'],'done','S6_PAPER_V4_dependencies.tsv; '+r['use_status']+'; '+r['evidence'])
for r in read(OUT/'agents/v_refutations/refutation_events_disposition.tsv'):
 assert r['v_disposition']
 record('refutation-use',r['review_id'],'done','agents/v_refutations/refutation_events_disposition.tsv; '+r['statement_id']+'; '+r['v_use_class']+'; bounded receiving-use review, no whole-source repair claim')
for r in read(OUT/'agents/v_refutations/refinements_D25_D27_disposition.tsv'):
 assert r['v_disposition']
 record('refinement-use',r['paper']+':'+r['change_id'],'done','agents/v_refutations/refinements_D25_D27_disposition.tsv; '+r['statement_id']+'; '+r['v_use_class']+'; see exact receiving-use disposition')
for r in read(OUT/'agents/v_text_review/section_review.tsv'):
 key=('V-section',r['unit'])
 if key not in by:record(*key,'open','Initial full-source reading complete: '+r['title']+'; final changed-source register sweep and image gates pending')
for gate in ['VG01','VG02','VG03','VG04','VG05']:
 admitted=(OUT/'code'/f'{gate}_admission.json').exists() or (gate in ['VG02','VG05'] and (OUT/'code/root_gate_admission.json').exists())
 assert admitted
 record('V-proof-gate',gate,'done','code/gate_releases.json; admitted scoped comparison and frozen artifacts; exact event S6_PAPER_V4:'+gate)
for ident,evidence in [
 ('references','S6_PAPER_V4_dependencies.tsv; code/v_checks_regeneration.json; actual current references and retained aliases'),
 ('series-table','OPEN_DECISIONS.md D-V4-007; findings V4-DEP-SERIES-TABLE; common I/II/PAPERS/V table retained with exact III/IV discrepancy delivered'),
 ('primary-cited-loci','agents/v_text_review/all_primary_coverage.tsv; all_primary_receipts.tsv; S6_PAPER_V4_primary_review.md')]:record('gate',ident,'done',evidence)
with path.open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
summary={'utc':now,'rows':len(rows),'by_category':dict(collections.Counter(r['category'] for r in rows)),'by_status':dict(collections.Counter(r['status'] for r in rows)),'note':'No scheduled three-hour progress review has yet occurred. These are granular current statuses, not retrospective review claims.'}
(OUT/'code/progress_expansion.json').write_text(json.dumps(summary,indent=2)+'\n')
with (OUT/'PROGRESS_LEDGER.md').open('a') as f:f.write(f'\n### Granular receiving-use ledger — {now}\n\nThe TSV now exposes all48 dependency-use rows,133 recorded-refutation receiving-use dispositions and1252 D25–D27 refinement-row dispositions individually. All five fresh Paper V proof gates have been admitted at their stated scopes. The32 source-review units remain open until final changed-text and image admission. Paper I’s62 underchecked results remain open; no Paper I check has started. The main V gate is final changed-page reading, source-standard admission, precise defect-page mapping and final metadata admission. This is a status update; the first scheduled three-hour movement review remains due at about19:57UTC.\n')
print(json.dumps(summary,indent=2))
