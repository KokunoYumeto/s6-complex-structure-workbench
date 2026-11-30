"""Admit one scoped gate only after root has read its full released comparison."""
from pathlib import Path
from datetime import datetime,timezone
import csv,json,hashlib,sys
OUT=Path(__file__).resolve().parents[1];ROOT=OUT.parent
gate=sys.argv[1]
specs={
'VG01':('maps:src:E.1.5','v_gate_parity_phase','Original order-four reduced surface: exact affine covering, integral pullback lattice and inverse, orientations, even pairing, and non-descent of pure q_X through the elliptic-origin map. The other theorem assertions are outside this check.'),
'VG03':('maps:src:E.2.9','v_gate_framing','Exact quotient-map factorization through the weighted Hopf targets, zero framed external-product class, transverse inverse-image bordism and agreement of the boundary framing. Asphericity and the complete target homology are outside this check.'),
'VG04':('maps:src:E.2.18','v_gate_parity_phase','Signed Picard-to-phase coordinate map and inverse, exact global chain transport and resulting Whitehead quadratic image. Other non-splitting conclusions are outside this targeted scope.'),
}
sid,agent,scope=specs[gate]
release=next(r for r in json.loads((OUT/'code/gate_releases.json').read_text()) if r['gate']==gate)
for f in release['frozen_files_read_in_full']:
    assert hashlib.sha256((ROOT/f['path']).read_bytes()).hexdigest()==f['sha256']
proof=ROOT/release['printed_target_path'];assert hashlib.sha256(proof.read_bytes()).hexdigest()==release['printed_target_sha256']
comparison=OUT/'agents'/agent/f'{gate}_comparison.md';assert comparison.exists()
p=OUT/'CHECK_EVENTS.tsv'
with p.open() as f:r=csv.DictReader(f,delimiter='\t');fields=r.fieldnames;rows=list(r)
eid='S6_PAPER_V4:'+gate;assert not any(r['event_id']==eid for r in rows)
now=datetime.now(timezone.utc).isoformat();typ='targeted proof check';r={k:'' for k in fields}
derivation_name='proofblind_derivation.md' if gate=='VG03' else gate+'_derivation.md'
r.update(statement_id=sid,date='2026-11-30',who=f'GPT-6 Astra (OpenAI), ChatGPT Pro mode, inherited reasoning setting with no separately exposed numerical setting; S6_PAPER_V4 / {agent}',type=typ,outcome=scope+' PASS at this exact scope; frozen derivation and new computation were saved before target access, root read every line and explicitly released the target, and root read the complete post-release comparison before admission. No unresolved disagreement in this scope.',event_id=eid,phase='S6_PAPER_V4 gated comparison',source_file=str(comparison.relative_to(OUT)),source_row='1',source_event_type=typ,evidence_group='S6_PAPER_V4:gated:'+gate,publish_input_file='CHECK_EVENTS.tsv',publish_input_row=str(len(rows)+2),date_utc=now,where='agents/'+agent+'/'+gate+'_derivation.md; '+str(comparison.relative_to(OUT))+'; code/gate_releases.json')
r['where']='agents/'+agent+'/'+derivation_name+'; '+str(comparison.relative_to(OUT))+'; code/gate_releases.json'
rows.append(r)
with p.open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
receipt={'gate':gate,'event_id':eid,'admitted_utc':now,'comparison_sha256':hashlib.sha256(comparison.read_bytes()).hexdigest(),'root_read_scope':'complete frozen artifacts as listed in release; complete post-release comparison before admission','scope':scope}
(OUT/'code'/f'{gate}_admission.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
