#!/usr/bin/env python3
r"""Residual orders \(4,8,20\) in Theorems 23.6 and 23.8.

Read the marked patterns and compare the refined class and smooth model at
each zero position and cap choice with (23.113) and (23.132). Test all units
against one reference element in each cyclic group. Check the two Chinese
remainder maps at order \(20\).
"""
from collections import Counter
from datetime import datetime, timezone
from hashlib import sha256
from math import gcd
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
CATALOGUE = ROOT / 'computations/inputs/02LG_catalogue.txt'
pattern = re.compile(
    r'^MINIMAL162 (\d+) (\S+) F (.*?) c (\d+) '
    r'nu_kappa (-?\d+) (-?\d+) P (-?\d+) lambda (-?\d+) '
    r'mu (-?\d+) D3 (\d+) model (\S+)$')

reference_P = {4: 2, 8: 0, 20: 14}
reference_model = {4: 'Z4,1', 8: 'Z8,0', 20: 'Z4,1#Z5,1'}
rows = []
for line in CATALOGUE.read_text().splitlines():
    m = pattern.fullmatch(line)
    if m:
        j, key, finite, c, nu, kap, P, lam, mu, D, model = m.groups()
        rows.append((int(j), key, finite, int(c), int(P), int(lam), int(mu), int(D), model))
assert len(rows) == 162
residual = [r for r in rows if r[3] in reference_P]
assert len(residual) == 18

# Keys give OS/profile/a/b/zero. Indices start at zero.
# Each value lists (zero position, P) pairs for the indicated cap choices.
patterns = [
    # Semistable profiles, (23.113).
    ('55/default/5/4', ((2, 0), (3, 2), (4, 0)), ('()',)),
    ('45/default/1/8', ((1, 0), (2, 4), (3, 4), (4, 0)), ('()',)),
    # Residual additive data, (23.132). The empty tuple means original caps.
    ('45/II/1/8', ((2, 4), (3, 0)), ('()', '(1,)')),
    ('55/II/5/4', ((3, 0),), ('()', '(2,)')),
    ('55/default/1/20', ((2, 4), (3, 14), (4, 4)), ('()',)),
    ('55/II/1/20', ((3, 4),), ('()', '(2,)')),
]
models = {(4, 0): 'Z4,0', (4, 2): 'Z4,1',
          (8, 0): 'Z8,0', (8, 4): 'Z8,1',
          (20, 4): 'Z4,0#Z5,1', (20, 14): 'Z4,1#Z5,1'}
expected = {}
for prefix, values, choices in patterns:
    c = int(prefix.split('/')[-1])
    for zero, P in values:
        for cap in choices:
            expected[f'{prefix}/{zero}', cap] = (c, P, models[c, P])
assert len(expected) == len(residual)
assert {(key, cap): (c, P, model)
        for _, key, cap, c, P, _, _, _, model in residual} == expected
assert all(models[c, P] == reference_model[c] for c, P in reference_P.items())

print('UTC', datetime.now(timezone.utc).isoformat())
print('SOURCE_SHA256', sha256(Path(__file__).read_bytes()).hexdigest())
print('CATALOGUE_SHA256', sha256(CATALOGUE.read_bytes()).hexdigest())
distinct_orbit, same_orbit = Counter(), Counter()
for j, key, finite, c, P, lam, mu, D, model in residual:
    assert D == c * gcd(c, 3) and lam == 2 * P % c and mu == 0
    maps = []
    for u in range(1, c):
        if gcd(u, c) != 1:
            continue
        v = pow(u, -1, c)
        assert u * v % c == 1
        assert all(v * (u * x % c) % c == x for x in range(c))
        assert all(u * (v * x % c) % c == x for x in range(c))
        if u * reference_P[c] % c == P:
            assert u * (2 * reference_P[c] % c) % c == lam
            assert u**3 * 0 % D == mu
            maps.append((u, v))
    same = bool(maps)
    (same_orbit if same else distinct_orbit)[c] += 1
    reference_order = c // gcd(c, reference_P[c])
    pattern_order = c // gcd(c, P)
    assert same == (reference_order == pattern_order)
    print('ROW', j, key, 'F', finite, 'c', c,
          'reference_P_model', (reference_P[c], reference_model[c]),
          'pattern_P_model', (P, model), 'orders', (reference_order, pattern_order),
          'unit_maps_and_inverses', maps,
          'SAME_ORBIT' if same else 'DISTINCT_ORBIT')

assert dict(distinct_orbit) == {4: 4, 8: 4, 20: 4}
assert dict(same_orbit) == {4: 1, 8: 4, 20: 1}
for x in range(4):
    for y in range(5):
        z = (5 * x + 4 * y) % 20
        assert (z % 4, 4 * z % 5) == (x, y)
for z in range(20):
    assert (5 * (z % 4) + 4 * (4 * z % 5)) % 20 == z
for eps in (0, 1):
    assert (5 * (2 * eps) + 4) % 20 == 4 + 10 * eps
print('CRT20', 'forward=5x+4y', 'inverse=(z%4,4z%5)', 'ALL_COMPOSITES_IDENTITY')
print('DISTINCT_ORBIT', sorted(distinct_orbit.items()), 'SAME_ORBIT', sorted(same_orbit.items()))
print('SUMMARY', 'patterns', 18, 'distinct_orbit', sum(distinct_orbit.values()),
      'same_orbit', sum(same_orbit.values()), 'ALL_ASSERTIONS_PASSED')
