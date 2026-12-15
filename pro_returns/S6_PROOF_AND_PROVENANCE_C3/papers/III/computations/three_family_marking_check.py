#!/usr/bin/env python3
"""GPT-6 Astra (OpenAI), ChatGPT Pro mode, run S6_PROOF_AND_PROVENANCE_C2,
13 December 2026.
Fresh bounded exact checks of the explicitly printed matrices in III 02JA.
Independent literal transcription; no imports of earlier review scripts or outputs.
Checks inverses, rational fixed spaces, all sixteen mod-two covectors, exterior
cube fixed spaces and restriction to the stated kernel torus. This is not a
proof of the geometric comparison, framing theorem, or whole family construction.
"""
from itertools import combinations, product
from pathlib import Path
import hashlib, json
import sympy as S
import argparse

_parser = argparse.ArgumentParser(description=__doc__)
_parser.add_argument("--paper", type=Path, default=Path(__file__).resolve().parent.parent / "paper.tex")
_parser.add_argument("--receipt", type=Path, help="Optional path for the full check receipt; no file is written by default.")
_args = _parser.parse_args()

def _save_receipt(value):
    if _args.receipt is not None:
        _args.receipt.write_text(json.dumps(value, indent=2) + "\n")

I=S.eye(4)
def wedge(A,k):
 c=list(combinations(range(4),k))
 return S.Matrix([[A.extract(r,q).det() for q in c] for r in c])
def common(ms):return S.Matrix.vstack(*[a-S.eye(a.rows) for a in ms]).nullspace()
def same_span(vs,v):return len(vs)==1 and S.Matrix.hstack(vs[0],S.Matrix(v)).rank()==1
families={
 'two_parameter':([S.Matrix([[1,0,0,0],[-2,0,-1,0],[0,1,0,0],[1,1,0,1]]),S.Matrix([[1,0,0,0],[0,1,0,0],[-2,-1,1,0],[-2,-1,0,1]]),S.Matrix([[1,0,0,0],[0,1,1,0],[0,0,1,0],[0,0,0,1]]),S.Matrix([[1,0,0,0],[0,1,0,0],[0,-1,1,0],[1,0,0,1]])],True,[0,0,0,1],[1,0,0,0],[1,0,0,0],0),
 'liu_rollenske':([S.Matrix([[-1,-1,-1,0],[2,1,1,0],[0,0,1,0],[0,0,0,1]]),S.Matrix([[1,1,0,1],[-2,0,-1,-1],[0,-1,1,-1],[0,0,0,1]])],False,[-1,0,2,0],[0,0,0,1],[0,2,0,-1],3),
 'logarithmic':([S.Matrix([[1,-1,0,2],[0,-1,-1,6],[0,1,0,0],[0,0,0,1]]),S.Matrix([[1,0,1,-3],[0,0,1,0],[0,-1,0,6],[0,0,0,1]]),S.Matrix([[1,0,0,1],[0,1,1,0],[0,0,1,0],[0,0,0,1]])],False,[1,0,0,0],[0,0,0,1],[0,0,0,1],3)
}
receipt={}
for name,(hs,invt,hvec,cvec,wvec,chi) in families.items():
 cs=[a.inv().T if invt else a.T for a in hs]
 assert all(a.det()==1 for a in hs)
 assert same_span(common(hs),hvec),(name,'homology')
 assert same_span(common(cs),cvec),(name,'cohomology')
 mod2=[v for v in product(range(2),repeat=4) if all(all(int(x)%2==0 for x in (a-I)*S.Matrix(v)) for a in cs)]
 assert mod2==[(0,0,0,0),tuple(cvec)],(name,mod2)
 wc=common([wedge(a,3) for a in cs]);assert same_span(wc,wvec),(name,'wedge3')
 for co,ind in zip(wc[0],combinations(range(4),3)):
  if chi not in ind:assert co==0,(name,'restriction')
 receipt[name]={'homology_fixed':hvec,'cohomology_fixed':cvec,'mod2_all_solutions':mod2,'exterior_cube_fixed':wvec,'restriction_to_kernel':'zero'}
PV=S.Matrix([[-2,1,0,1],[-6,0,-1,0],[0,-1,0,0],[-1,0,0,0]])
PVi=S.Matrix([[0,0,0,-1],[0,0,-1,0],[0,-1,0,6],[1,0,1,-2]])
PL=S.Matrix([[0,-1,0,0],[-1,0,0,0],[0,6,-1,0],[1,-2,0,1]])
PLi=S.Matrix([[0,-1,0,0],[-1,0,0,0],[-6,0,-1,0],[-2,1,0,1]])
for name,a,b in [('PV',PV,PVi),('Plog',PL,PLi)]:
 assert a*b==I and b*a==I
 receipt[name]={'determinant':int(a.det()),'both_inverse_products':'identity'}
a,b,c,d=S.symbols('a b c d')
H=S.Matrix([[S.Rational(1,2),0,-a-c,-b-d,0,0],[0,1,0,0,-1,-1],[S.Rational(1,4),0,a,b,0,0],[0,0,0,0,1,0],[S.Rational(1,4),0,c,d,0,0],[0,0,0,0,0,1]])
assert S.expand(H.det()+a*d-b*c)==0
receipt['03BD_six_frame']={'determinant':str(S.factor(H.det()))}
paper=_args.paper
receipt['paper_sha256']=hashlib.sha256(paper.read_bytes()).hexdigest()
receipt['scope']=__doc__
receipt['credit']='GPT-6 Astra (OpenAI), ChatGPT Pro mode'
receipt['agent']='GPT-6 Astra (OpenAI), ChatGPT Pro mode, run S6_PROOF_AND_PROVENANCE_C2'
receipt['run']='S6_PROOF_AND_PROVENANCE_C2'
receipt['script_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
_save_receipt(receipt)
print('PASS: three invariant tables; all mod-two covectors; two exact marking inverses; symbolic cusp orientation determinant.')
