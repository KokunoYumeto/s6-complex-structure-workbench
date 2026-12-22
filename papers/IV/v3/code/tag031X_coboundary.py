"""Characteristic pairings of the spin-c coboundary.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from pathlib import Path
import json
import sympy as sp

p, k = sp.symbols("p k", integer=True)
Q = sp.Matrix([[k, 1], [1, 0]])
assert Q.det() == -1
Qi = Q.inv()
assert Qi == sp.Matrix([[0, 1], [1, -k]])
pvec = sp.Matrix([p+k, 3])
cvec = sp.Matrix([k, 1])
p_sq = sp.expand((pvec.T*Qi*pvec)[0])
pc_sq = sp.expand((pvec.T*Qi*cvec)[0])
c_four = sp.expand((cvec.T*Qi*cvec)[0])
assert p_sq == 6*p-3*k
assert pc_sq == p+k
assert c_four == k
mu = sp.factor(p_sq/sp.Integer(896)-pc_sq/sp.Integer(192)
               +c_four/sp.Integer(384))
assert sp.simplify(mu-(p-4*k)/672) == 0
# Euler sequence on CP2: c1=3H, c2=3H^2.
assert 3**2-2*3 == 3
actual = []
# The raw pair on the annulus is (-6, -24). The cap M_psi has
# epsilon_cap = -1. The base V_phi of the filling is -M_psi.
for sign, base in ((-1, "M_psi"), (1, "V_phi")):
    sub = {p: -24*sign, k: -6*sign}
    assert mu.subs(sub) == 0
    actual.append({"oriented_base": base,
                   "multiple_of_raw_pair": sign,
                   "k": int(sub[k]), "p": int(sub[p]),
                   "Q": [[int(v.subs(sub)) for v in row]
                         for row in Q.tolist()],
                   "p1_squared": int(p_sq.subs(sub)),
                   "p1_c_squared": int(pc_sq.subs(sub)),
                   "c_fourth": int(c_four.subs(sub)),
                   "signature": 0,
                   "mu": "0"})
# Independently calibrate the framing-only direction p=4k.
assert mu.subs(p, 4*k) == 0
result = {"statement": "031X", "status": "PASS",
          "intersection_determinant": -1,
          "intersection_inverse": str(Qi),
          "p1_squared": str(p_sq), "p1_c_squared": str(pc_sq),
          "c_fourth": str(c_four), "spin_c_mu": str(mu),
          "actual_six_loop_cases": actual,
          "pure_framing_direction_mu": "0",
          "geometric_boundary_identification":
          "proved in the accompanying text, not inferred from this arithmetic"}
serialized = json.dumps(result, indent=2)
result_root = Path(__file__).resolve().parents[1] / 'results'
result_root.mkdir(parents=True, exist_ok=True)
(result_root / 'tag031X_coboundary.json').write_text(serialized+"\n")
print(serialized)
