"""Oriented Haefliger normalization for the nonzero class of 02SY.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from fractions import Fraction
from pathlib import Path
import json

sigma = -16
normal_euler_square = 0
omega_L = Fraction(3 * sigma, 2)
whitehead_square_to_L = -4
omega_S2 = omega_L / whitehead_square_to_L
H_GT = omega_S2 / 3
H_Takase = Fraction(normal_euler_square - sigma, 8)
assert omega_L == -24
assert omega_S2 == 6
assert H_GT == H_Takase == 2
assert H_GT != 0

out = {
    "status": "PASS",
    "actual_test": "Punctured Kummer embedding in S5, followed by S5 inclusion in S6; outward-normal-first boundary",
    "existence_sources": [
        "Hughes and Melvin (1985), Case 2, p. 624",
        "Takase (arXiv:math/0506356v1), Proposition 4.1 and Remark 4.2, pp. 7-8",
    ],
    "equatorial_class": "Haefliger's result as recalled by Gauniyal and Turchin (2026), section 4, p. 1492",
    "scope": "Arithmetic of the two formulas for the given embedded surface and the signed generators proved in the paper.",
    "sigma": sigma,
    "normal_euler_square": normal_euler_square,
    "Nemethi_Pinter_Theorem9_1_6_Omega_L": str(omega_L),
    "literal_Whitehead_square_to_L": whitehead_square_to_L,
    "Omega_S2": str(omega_S2),
    "Gauniyal_Turchin_H": str(H_GT),
    "Takase_H": str(H_Takase),
    "group_morphism": "The two integer-valued group isomorphisms agree on a nonzero class and hence on the whole infinite cyclic group.",
}
result_root = Path(__file__).resolve().parents[1] / 'results'
result_root.mkdir(parents=True, exist_ok=True)
(result_root / 'haefliger_normalization_bridge.json').write_text(json.dumps(out, indent=2)+'\n', encoding='utf-8')
print(json.dumps(out, indent=2))
