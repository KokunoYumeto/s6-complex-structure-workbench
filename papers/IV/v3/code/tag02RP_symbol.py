"""The index on the Hopf boundary, with meridian class dual to the tautological line.

Index character and Riemann--Roch comparison by GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Bundle relation, pushforwards, examples and implementation by GPT-6.3 Astra
(OpenAI), in Codex at reasoning effort max.
"""
import json
from pathlib import Path

import sympy as sp

checks = []


def verify(name, value, target):
    residual = sp.cancel(value - target)
    assert residual == 0, (name, residual)
    checks.append({"label": "02RP", "name": name, "residual": str(residual)})


# Formal torus character with z_i = exp(u_i/2), w = exp(D/2+x).
u = sp.symbols("u1:4", nonzero=True)
z = sp.symbols("z1:4", nonzero=True)
w = sp.symbols("w", nonzero=True)
spinor = w * sp.prod(zz**-1 - zz for zz in z)
euler = sp.prod(u)
index_class = sp.prod(uu**2 / (zz - zz**-1)**2 for uu, zz in zip(u, z))
expected = w * sp.prod(uu / (zz - zz**-1) for uu, zz in zip(u, z))
verify("Dolbeault graded spinor character", (-1)**3 * spinor * index_class / euler, expected)

# We use lines in the rank-two bundle with roots a and -b.
# On a line in either summand, its dual has class -a or b.
x, a, b, d, c2 = sp.symbols("x a b d c2")
relation = (x + a) * (x - b)


def reduce_class(value):
    return sp.expand(sp.rem(value, relation, x))


def push(value):
    # The remainder is a pullback plus x times a pullback.
    return reduce_class(value).coeff(x, 1)


p1 = d**2 - 2*c2
vertical = 2*x + a - b
p1_total = p1 + vertical**2
verify("fibre degree", push(x), 1)
verify("second power", push(x**2), b - a)
verify("third power", push(x**3), a**2 - a*b + b**2)
verify("vertical Euler square", reduce_class(vertical**2), (a + b)**2)

exponent = x + (d + a + b)/2
density = exponent**3/6 - p1_total*exponent/24
surface = push(density)
verify("surface pushforward", surface, (3*d**2 - p1)/24 + (b**2 + b*d)/2)
rr = (d**2 + c2)/12 + (b**2 + b*d)/2
verify("Riemann--Roch for the negative-weight line", surface, rr)
verify("independence of the positive-weight line", sp.diff(surface, a), 0)
verify("zero determinant", reduce_class(density.subs(d, -a - b)),
       reduce_class(((4*x**3 - p1_total*x)/24).subs(d, -a - b)))

# Fixed section of the projective bundle over the plane in the remark.
h = sp.symbols("h")
plane = {a: h, b: 0, d: 3*h, c2: 3*h**2}
negative = sp.expand(surface.subs(plane)).coeff(h, 2)
positive = sp.expand(rr.subs(b, a).subs(plane)).coeff(h, 2)
verify("plane index", negative, 1)
verify("plane Euler characteristic of the positive-weight line", positive, 3)

# On the compact sheet b = -a, integral a^2 = -2, ad = d^2 = 0, integral c2 = 12.
sheet = sp.Poly(surface.subs({b: -a, c2: 12}), a, d)
verify("compact sheet", sheet.coeff_monomial(1) - 2*sheet.coeff_monomial(a**2), 0)

out = {
    "status": "PASS",
    "assertions": len(checks),
    "checks": checks,
    "formal_substitution": {
        "z_i": "exp(u_i/2)", "w": "exp(D/2+x)",
        "graded_spinor_character": str(spinor), "Euler": str(euler),
        "source_index_class": str(index_class), "result": str(sp.factor(expected)),
    },
    "relation": str(relation),
    "pushforward": str(surface),
    "plane": {"index": int(negative), "positive_weight_euler_characteristic": int(positive)},
    "scope": "Formal index character, fibre integration on the bundle of lines, and the two surface evaluations.",
}
result_root = Path(__file__).resolve().parents[1] / "results"
result_root.mkdir(parents=True, exist_ok=True)
(result_root / "tag02RP_symbol.json").write_text(json.dumps(out, indent=2) + "\n")
print(json.dumps(out))
