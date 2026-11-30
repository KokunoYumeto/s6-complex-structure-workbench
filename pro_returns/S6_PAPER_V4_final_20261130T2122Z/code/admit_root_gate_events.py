"""Admit the two root-read gated comparisons at their exact declared scope."""
from pathlib import Path
from datetime import datetime,timezone
import csv,hashlib,json
OUT=Path(__file__).resolve().parents[1];ROOT=OUT.parent
proposals=json.loads((OUT/'agents/v_gate_roots/proposed_check_events.json').read_text())
releases={r['gate']:r for r in json.loads((OUT/'code/gate_releases.json').read_text())}
targets={'VG02':('maps:src:E.2.1','targeted proof check'),'VG05':('pub:V4:cusp-specialization','independent re-proof')}
p=OUT/'CHECK_EVENTS.tsv'
with p.open() as f:r=csv.DictReader(f,delimiter='\t');fields=r.fieldnames;rows=list(r)
seen={r['event_id'] for r in rows};now=datetime.now(timezone.utc).isoformat();admitted=[]
for i,pr in enumerate(proposals,1):
    gate=pr['gate_id']
    if gate not in targets:continue
    eid='S6_PAPER_V4:'+gate
    if eid in seen:continue
    assert pr['target_opened_only_after_release'] and pr['frozen_derivation_unchanged']
    for f in releases[gate]['frozen_files_read_in_full']:
        assert hashlib.sha256((ROOT/f['path']).read_bytes()).hexdigest()==f['sha256']
    assert hashlib.sha256((ROOT/pr['printed_proof_path']).read_bytes()).hexdigest()==pr['printed_proof_sha256']
    sid,typ=targets[gate];r={k:'' for k in fields}
    r.update(statement_id=sid,date='2026-11-30',who='GPT-6 Astra (OpenAI), ChatGPT Pro mode, inherited reasoning setting with no separately exposed numerical setting; S6_PAPER_V4 / v_gate_roots',type=typ,outcome=pr['scope']+' '+pr['outcome']+' Frozen derivation and new computation were saved before target access; root read every line and explicitly released the printed proof; complete post-release comparison read and admitted by root.',event_id=eid,phase='S6_PAPER_V4 gated comparison',source_file='agents/v_gate_roots/proposed_check_events.json',source_row=str(i),source_event_type=typ,evidence_group='S6_PAPER_V4:gated:'+gate,publish_input_file='CHECK_EVENTS.tsv',publish_input_row=str(len(rows)+2),date_utc=now,where='; '.join([pr['derivation_path'],pr['comparison_path'],pr['independent_computation'],'code/gate_releases.json']))
    rows.append(r);seen.add(eid);admitted.append(eid)
with p.open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
receipt={'admitted_utc':now,'events':admitted,'root_comparison_read_scope':'complete VG02_comparison.md and VG05_comparison.md, including extra printed-step comparisons; no whole-theorem claim for VG02'}
(OUT/'code/root_gate_admission.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
