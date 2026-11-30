"""Add requested non-target supplier material without releasing target proofs."""
from pathlib import Path
import hashlib,importlib.util,json
import sys
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'S6_PAPER_V4'
spec=importlib.util.spec_from_file_location('gate_builder',OUT/'code/make_gate_packets.py');mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
cats={p:mod.catalog(OUT/'S6_SERIES_PUBLISH_V.tex' if p=='V' else OUT/'papers'/f'{p}.tex')[1] for p in ['I','III','V']}
requests={
'VG02':[('V','maps:src:E.1.2'),('I','inv:D1.1'),('I','inv:D1.2'),('I','fam:src:A.1.1')],
'VG05':[('V','maps:src:E.1.5'),('V','pub:V:cusp-chern-generators'),('III','maps:src:D.1.2')],
'VG01':[('III','maps:src:D.1.4'),('V','maps:src:E.1.2')],
'VG04':[('III','mapsIII:def:cyclic-cohomology-data'),('III','maps:src:D.1.6'),('III','maps:src:D.1.9'),('V','maps:src:E.2.12'),('V','maps:src:E.2.16')],
'VG03':[('I','mapsI:src:A.1.1'),('I','mapsI:src:A.1.2'),('I','mapsI:src:A.1.3'),('I','mapsI:src:A.2.1'),('III','maps:src:B.1.2'),('III','maps:src:B.2.1'),('V','maps:src:E.2.8')],
}
for gate,refs in requests.items():
    if len(sys.argv)>1 and gate not in sys.argv[1:]:continue
    text='# Additional non-target suppliers for '+gate+'\n\nThese are supplier statements and proofs. The target proof remains withheld.\n'
    if gate=='VG01':
        text+='\nScope clarification: the parity step concerns the original rank-four torus fibration reduced surface S2, with the specified sphere twist v2/4. The order-four reduced fibre of the resolved fourfold also has the elliptic factor; its first homology is a separate group. Prove that the original S2 intersection form is even and that this obstructs descent of an odd coefficient of q_X=u*w+6gamma*delta through its degree-four cover. No target proof step is supplied here.\n'
    if gate=='VG04':
        text+='\nConvention supplied as datum: V chooses its normalization generators (H,E1,E2,E3)=-(Hplus,EBplus,ECplus,EAplus) from the complex-oriented III basis. Derive the coefficient map, inverse and induced phase/quadratic map; do not assume their values. The ordered phase model is supplied by the non-target theorem E2.16 below.\n'
    for p,sid in refs:
        s=next(i for i in cats[p] if i['sid']==sid)
        assert sid not in ['maps:src:E.2.1','pub:V4:cusp-specialization']
        text+='\n## '+p+' '+sid+'\n\n```tex\n'+s['statement']+'\n'+s['proof']+'\n```\n'
    path=ROOT/'scratch_checks/gates'/gate/'supplier_context.md';path.write_text(text)
    print(gate,len(text.splitlines()),hashlib.sha256(text.encode()).hexdigest())
