"""Fresh exposed-source arithmetic for the two Eells--Kuiper receiving uses."""
from fractions import Fraction
from pathlib import Path
import json
import sympy as S

family = []
for h in range(56):
    mu = Fraction((2*(2*h-1))**2-4, 896)
    assert mu == Fraction(h*(h-1), 56)
    r = (h*(h-1)//2) % 28
    assert (h+56)*(h+55)//2 % 28 == r
    family.append(dict(h=h, numerator_mod28=r))
values = sorted({r['numerator_mod28'] for r in family})
assert values == [0,1,3,6,7,8,10,13,14,15,17,20,21,22,24,27]
assert len(values) == 16
assert Fraction(6**2-4,896) == Fraction(1,28)
connected_sums = [dict(copies=m, mu=f'{m}/28', numerator_mod28=m) for m in range(28)]
assert {r['numerator_mod28'] for r in connected_sums} == set(range(28))
p1,c,sigma,p,k = S.symbols('p1 c sigma p k')
phat = (p1+c**2)/2
cn = ((phat**2-sigma)/8 - 5*c**2*phat/12 + c**4/4)/28
ek = (p1**2-4*sigma)/896 - p1*c**2/192 + c**4/384
assert S.expand(cn-ek) == 0
assert S.simplify((6*p-3*k)/896-(p+k)/192+k/384-(p-4*k)/672) == 0
out = dict(passed=True, family_values=values, bundle_family=family,
           connected_sum_map=connected_sums,
           normalization='Crowley–Nordström (2.1) at d=0, divided by28, with p-hat=(p1+c^2)/2, equals the displayed spin-c formula; its c=0 restriction is Eells–Kuiper (11).',
           scope='Exact arithmetic and source-normalization comparison after exposure. Classification, additivity and geometric coboundary construction remain the cited mathematical inputs.')
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS: bundle-family image has16 residues; W2 boundary has mu1/28; connected-sum map has28 distinct residues; exact spin-c normalization and final substitution agree.')
