"""Exposed-source recomputation of Miranda's numerical criteria for IV F1.

The table data were compared with the actual primary images, printed pp.193--195.
This verifies the finite integer claims; it does not supply a geometric proof.
"""
from collections import Counter
from itertools import product
from pathlib import Path
import json

# fibre: (Euler number, root rank, genus drop, degree of the J-pole)
data = {
    'I1': (1, 0, 0, 1), 'II': (2, 0, 0, 0),
    'I2': (2, 1, 1, 2), 'III': (3, 1, 1, 0),
    'I3': (3, 2, 1, 3), 'IV': (4, 2, 1, 0),
    'I4': (4, 3, 2, 4), 'I5': (5, 4, 2, 5),
    'I7': (7, 6, 3, 7), 'I8': (8, 7, 4, 8),
    'I1*': (7, 5, 3, 1), 'I3*': (9, 7, 4, 3),
    'IV*': (8, 6, 3, 0), 'III*': (9, 7, 4, 0),
}
roots = {
    43: [('III*',)], 45: [('I8',)], 46: [('I3*',)],
    47: [('I7',), ('I2', 'III')],
    49: [('IV*',), ('I2', 'III')],
    50: [('I1*',), ('I3', 'IV')],
    55: [('I5',), ('I4',)],
    56: [('I5',), ('I3', 'IV'), ('I2', 'III')],
}
rows = []
for table_row, choices in roots.items():
    for fixed in product(*choices):
        left = 12 - sum(data[f][0] for f in fixed)
        for n_ii in range(left // 2 + 1):
            fibres = list(fixed) + ['II'] * n_ii + ['I1'] * (left - 2*n_ii)
            c = Counter(fibres)
            euler, rank, gamma, degree = [sum(data[f][i] for f in fibres) for i in range(4)]
            assert (euler, rank, gamma) == (12, 7, 4)
            assert degree > 0
            a0, b0, a1 = c['II'] + c['IV*'], c['IV'], c['III'] + c['III*']
            r0, r1 = degree - a0 - 2*b0, degree - a1
            assert r0 >= 0 and r0 % 3 == 0
            assert r1 >= 0 and r1 % 2 == 0
            profiles = [
                sorted([1]*a0 + [2]*b0 + [3]*(r0//3)),
                sorted([1]*a1 + [2]*(r1//2)),
                sorted(data[f][3] for f in fibres if data[f][3]),
            ]
            assert all(sum(p) == degree for p in profiles)
            excess = 2*degree - 2 - sum(sum(e-1 for e in p) for p in profiles)
            # Miranda (1.11), with ii*=0 for the eight root systems.
            numerator = sum(6-data[f][3] for f in fibres if data[f][3])
            numerator += 2*c['IV'] + 3*(c['III']+c['III*']) + 4*(c['II']+c['IV*']) - 12
            assert numerator % 6 == 0 and numerator//6 == excess
            rows.append(dict(row=table_row, fibres=fibres, euler=euler, root_rank=rank,
                             genus_drop=gamma, degree=degree, profiles=profiles, excess=excess))
assert len(rows) == 24
assert Counter(r['excess'] for r in rows) == Counter({0: 13, 1: 8, -1: 3})
assert {tuple(r['fibres']) for r in rows if r['excess'] < 0} == {
    ('I8', 'II', 'II'), ('I7', 'III', 'II'), ('I5', 'IV', 'III'),
}
# Compare every recomputed profile against the recovered concrete witnesses.
old = json.loads((Path(__file__).parents[1] / 'c17_f1_check.json').read_text())
old_by_fibres = {(r['row'], tuple(r['fibres'])): r for r in old}
for r in rows:
    q = old_by_fibres[r['row'], tuple(r['fibres'])]
    assert (r['degree'], r['profiles'], r['excess']) == (q['degree'], q['profiles'], q['excess'])
    if r['excess'] >= 0:
        ps = q['permutations']; d = r['degree']; identity = list(range(d))
        assert all(sorted(p) == identity for p in ps)
        composed = identity
        for p in reversed(ps):
            composed = [p[j] for j in composed]
        assert composed == identity
        orbit = {0}
        while True:
            enlarged = orbit | {p[j] for p in ps for j in orbit}
            if enlarged == orbit: break
            orbit = enlarged
        assert len(orbit) == d
        observed = []
        for p in ps:
            unseen = set(range(d)); lengths = []
            while unseen:
                j = min(unseen); length = 0
                while j in unseen:
                    unseen.remove(j); length += 1; j = p[j]
                lengths.append(length)
            observed.append(sorted(lengths))
        assert [observed[i] for i in (0, 1, 3)] == r['profiles']
        assert observed[2] == ([1]*d if r['excess'] == 0 else [1]*(d-2)+[2])
        assert sum(d-len(p) for p in observed) == 2*d-2
out = dict(scope='Miranda (1.3)--(1.11) for all 24 F1 candidates; exact verification of 21 retained permutation witnesses',
           criterion_1_5='rank is 7 in every case, below its rank-8 premise',
           criterion_1_6='total genus drop is 4 in every case',
           criterion_1_8='degree is positive in every case',
           candidates=rows, passed=True)
Path(__file__).with_suffix('.json').write_text(json.dumps(out, indent=2)+'\n')
print('PASS: 24 candidates have Euler 12, rank 7, genus drop 4, positive degree, and both congruences; 3 negative-excess exclusions; 21 exact retained witnesses verified.')
