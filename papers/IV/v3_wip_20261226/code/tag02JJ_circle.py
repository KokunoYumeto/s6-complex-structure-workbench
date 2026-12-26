"""Characteristic-number identities for the free-circle filling.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
import json
from pathlib import Path
import sympy as S
k = S.Symbol('k', nonzero=True)
ell, r, eps = S.symbols('ell r eps')
p1sq=(ell+k)**2/k
mu=S.factor((p1sq-4*eps)/896-(ell+k)/192+k/384)
expected=(3*ell**2/k-8*ell-4*k-12*eps)/2688
assert S.simplify(mu-expected)==0
spin=S.factor(mu.subs(ell,4*k+24*r))
spin_expected=(k-eps+32*r+144*r*r/k)/224
assert S.simplify(spin-spin_expected)==0
index=S.factor(k/S.Integer(6)-ell/S.Integer(24))
assert S.simplify(index-(4*k-ell)/24)==0
out={'disk_p1_squared':str(p1sq),'disk_p1_z_squared':str(ell+k),'disk_z_fourth':str(k),'disk_signature':'sign(k)', 'mu':str(mu),'spin_substitution':str(spin),'twisted_spin_Dirac_index':str(index),'zero_shear_zero_p1':'all relative characteristic products and signature zero', 'scope':'Free-circle model with k nonzero. The zero-shear line refers to the case where both the shear and first Pontryagin class vanish.'}
result_root = Path(__file__).resolve().parents[1] / 'results'
result_root.mkdir(parents=True, exist_ok=True)
path=(result_root / 'tag02JJ_circle.json')
path.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
