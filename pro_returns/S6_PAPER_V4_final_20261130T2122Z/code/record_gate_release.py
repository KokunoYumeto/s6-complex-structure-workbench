"""Persist an explicit root authorization after an actual full derivation read.

The caller supplies the gate ids only after reading every listed pre-release
derivation, program and output in full. This is a release receipt, not a proof
check admission and not an automated determination that a proof is valid.
"""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,sys
OUT=Path(__file__).resolve().parents[1];ROOT=OUT.parent
spec={
'VG02':('v_gate_roots',['VG02_derivation.md','VG02_root_residues.py','VG02_root_residues_output.txt']),
'VG05':('v_gate_roots',['VG05_derivation.md','VG05_integral_check.py','VG05_integral_check_output.txt']),
'VG01':('v_gate_parity_phase',['VG01_derivation.md','VG01_check.py','VG01_check_output.json']),
'VG03':('v_gate_framing',['proofblind_derivation.md','finite_and_stem_check.py','finite_and_stem_check.out','pre_release_manifest.json']),
'VG04':('v_gate_parity_phase',['VG04_derivation.md','VG04_local_quadratic.py','VG04_local_quadratic_output.json','VG04_global_chain.py','VG04_global_chain_output.json']),
}
path=OUT/'code/gate_releases.json';rows=json.loads(path.read_text()) if path.exists() else []
for gate in sys.argv[1:]:
    assert gate in spec and not any(r['gate']==gate for r in rows)
    agent,names=spec[gate];files=[]
    for name in names:
        p=OUT/'agents'/agent/name;b=p.read_bytes()
        files.append({'path':str(p.relative_to(ROOT)),'sha256':hashlib.sha256(b).hexdigest(),'lines':len(b.decode().splitlines()),'root_read_scope':'entire file, without omitted lines, before this release'})
    proof=ROOT/'scratch_checks/gate_private'/f'{gate}_printed.tex'
    assert proof.exists()
    rows.append({'gate':gate,'released_utc':datetime.now(timezone.utc).isoformat(),'releasing_instance':'/root GPT-6 Astra (OpenAI), ChatGPT Pro mode, inherited reasoning setting; numerical setting not separately exposed','checker':agent,'frozen_files_read_in_full':files,'printed_target_path':str(proof.relative_to(ROOT)),'printed_target_sha256':hashlib.sha256(proof.read_bytes()).hexdigest(),'status':'explicit target-proof release after full root reading; comparison and check-event admission remain open'})
path.write_text(json.dumps(rows,indent=2)+'\n')
print(json.dumps(rows[-len(sys.argv[1:]):],indent=2))
