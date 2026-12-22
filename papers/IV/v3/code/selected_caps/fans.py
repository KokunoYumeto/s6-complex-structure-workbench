"""Periodic fans, projection maps, compact stars and all quotient cones of 02T7.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cmp_to_key, lru_cache, reduce
from itertools import combinations, product
from math import gcd, lcm
from pathlib import Path
import json

HERE = Path(__file__).resolve().parents[2]/'results'/'selected_caps'


def cross(a, b, c):
    return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])


def area2(p):
    return sum(a[0]*b[1]-a[1]*b[0] for a, b in zip(p, p[1:]+p[:1]))


def polygon(points, keep_collinear=False):
    p = []
    for q in points:
        q = tuple(map(F, q))
        if not p or p[-1] != q:
            p.append(q)
    if p and p[0] == p[-1]:
        p.pop()
    if len(p) < 3 or area2(p) == 0:
        return ()
    if area2(p) < 0:
        p.reverse()
    if not keep_collinear:
        p = [q for i, q in enumerate(p) if cross(p[i-1], q, p[(i+1) % len(p)])]
    start = min(range(len(p)), key=p.__getitem__)
    return tuple(p[start:]+p[:start])


def clip(p, q):
    p = list(p)
    for a, b in zip(q, q[1:]+q[:1]):
        out = []
        if not p:
            return ()
        for c, d in zip(p, p[1:]+p[:1]):
            u, v = cross(a, b, c), cross(a, b, d)
            if u >= 0:
                out.append(c)
            if (u < 0 < v) or (v < 0 < u):
                t = u/(u-v)
                out.append(tuple(c[i]+t*(d[i]-c[i]) for i in range(2)))
        p = out
    return polygon(p)


def on_segment(p, a, b):
    return cross(a, b, p) == 0 and all(min(a[i], b[i]) <= p[i] <= max(a[i], b[i]) for i in range(2))


def primitive(v):
    d = lcm(*(F(x).denominator for x in v))
    z = tuple(int(x*d) for x in v)
    g = reduce(gcd, z)
    return tuple(x//abs(g) for x in z)


def ray3(p):
    return primitive((p[0], 1-p[0], p[1]))


def section3(v):
    return F(v[0], v[0]+v[1]), F(v[2], v[0]+v[1])


@lru_cache(None)
def determinant(columns):
    n = len(columns)
    a = [[F(columns[j][i]) for j in range(n)] for i in range(n)]
    value = F(1)
    for i in range(n):
        pivot = next((j for j in range(i, n) if a[j][i]), None)
        if pivot is None:
            return F(0)
        if pivot != i:
            a[i], a[pivot] = a[pivot], a[i]
            value = -value
        v = a[i][i]
        value *= v
        for j in range(i+1, n):
            q = a[j][i]/v
            for k in range(i+1, n):
                a[j][k] -= q*a[i][k]
    return value


def cone(columns):
    columns = list(sorted(columns))
    d = determinant(tuple(columns))
    assert d
    if d < 0:
        columns[-1], columns[-2] = columns[-2], columns[-1]
    return tuple(columns)


@lru_cache(None)
def inverse(columns):
    n = len(columns)
    a = [[F(columns[j][i]) for j in range(n)] + [F(i == j) for j in range(n)] for i in range(n)]
    for i in range(n):
        pivot = next(j for j in range(i, n) if a[j][i])
        a[i], a[pivot] = a[pivot], a[i]
        v = a[i][i]
        a[i] = [x/v for x in a[i]]
        for j in range(n):
            if j != i:
                v = a[j][i]
                a[j] = [x-v*y for x, y in zip(a[j], a[i])]
    return tuple(tuple(row[n:]) for row in a)


def mv(a, v):
    return tuple(sum(x*y for x, y in zip(row, v)) for row in a)


def pullback(parent, child):
    a = inverse(parent)
    return tuple(tuple(mv(a, col)[i] for col in child) for i in range(len(parent)))


def triangulate(p):
    p = list(p)
    out = []
    while len(p) > 3:
        ears = []
        for i in range(len(p)):
            a, b, c = p[i-1], p[i], p[(i+1) % len(p)]
            if cross(a, b, c) <= 0:
                continue
            other = [x for j, x in enumerate(p) if j not in {(i-1) % len(p), i, (i+1) % len(p)}]
            if any(cross(a, b, x) >= 0 and cross(b, c, x) >= 0 and cross(c, a, x) >= 0 for x in other):
                continue
            ears.append((b, i, (a, b, c)))
        assert ears, p
        _, i, tri = min(ears)
        out.append(cone(tuple(ray3(x) for x in tri)))
        p.pop(i)
    out.append(cone(tuple(ray3(x) for x in p)))
    return out


def stellar(fan, ray, require_decrease=True):
    changes = []
    for old in sorted(tuple(fan)):
        if ray in old:
            continue
        coordinates = mv(inverse(old), ray)
        if min(coordinates) < 0:
            continue
        parents = fan.pop(old)
        children = []
        for j, c in enumerate(coordinates):
            if not c:
                continue
            new = cone(old[:j]+(ray,)+old[j+1:])
            assert determinant(new) == c*determinant(old)
            if require_decrease:
                assert 0 < determinant(new) < determinant(old), (old, ray, coordinates)
            assert new not in fan
            fan[new] = parents
            children.append(new)
        changes.append({'old': old, 'coordinates': coordinates, 'children': children})
    return changes


def common3():
    A = [(1, 0, j) for j in range(5)]
    C = [(0, 1, j) for j in range(5)]
    alternating = [cone(t) for j in range(4) for t in [(C[j], A[j+1], A[j]), (A[j+1], C[j+1], C[j])]]
    grouped = [cone((A[j], A[j-1], C[0])) for j in range(1, 5)] + [cone((A[4], C[j], C[j-1])) for j in range(1, 5)]
    cells = []
    for i, a in enumerate(alternating):
        for j, b in enumerate(grouped):
            p = clip(polygon(tuple(map(section3, a))), polygon(tuple(map(section3, b))))
            if p:
                cells.append((p, (i, j)))
    assert len(cells) == len({p for p, _ in cells}) == 26
    assert sum(area2(p) for p, _ in cells) == 8
    vertices = {v for p, _ in cells for v in p}
    assert len(vertices) == 23
    closed = []
    fan = {}
    for p, owners in cells:
        z = []
        for a, b in zip(p, p[1:]+p[:1]):
            edge = [v for v in vertices if v != b and on_segment(v, a, b)]
            edge.sort(key=lambda v: sum((v[i]-a[i])**2 for i in range(2)))
            z.extend(edge)
        p = polygon(z, True)
        closed.append((p, owners))
        for tri in triangulate(p):
            assert tri not in fan
            fan[tri] = owners
    print('FO rational overlay:', len(cells), 'cells;', len(vertices), 'vertices; area 4.')
    print('FO compatible ear triangulation:', len(fan), 'cones; determinants', dict(sorted(Counter(determinant(t) for t in fan).items())))
    pre = dict(fan)
    steps = []
    for ray in [(2, 1, 7), (1, 2, 5)]:
        changes = stellar(fan, ray)
        assert changes
        steps.append({'ray': ray, 'changes': changes})
    assert len(fan) == 38 and all(determinant(t) == 1 for t in fan)
    faces = Counter(tuple(sorted(f)) for t in fan for f in combinations(t, 2))
    assert set(faces.values()) <= {1, 2}
    assert sum(area2(polygon(tuple(map(section3, t)))) for t in fan) == 8
    maps = []
    for t, (i, j) in sorted(fan.items()):
        arrow = [pullback(alternating[i], t), pullback(grouped[j], t)]
        assert all(x.denominator == 1 and x >= 0 for a in arrow for row in a for x in row)
        maps.append({'cone': t, 'parents': [i, j], 'maps': arrow,
                     'grouped_unit_exponent': mv(inverse(grouped[j]), (0, 0, 1)),
                     'inverse_torus_rows': inverse(t)})
    print('FO common fan:', len(fan), 'regular cones; both full parent exponent matrices integral and nonnegative.')
    return fan, {'alternating': alternating, 'grouped': grouped, 'cells': closed,
                 'triangulated': sorted(pre.items()), 'stellar_steps': steps,
                 'cones': maps, 'faces': sorted(faces.items())}


def fractional(v):
    return tuple(x-x.__floor__() for x in v)


def residue_ray(t):
    a = inverse(t)
    n = len(t)
    generators = [fractional(tuple(a[i][j] for i in range(n))) for j in range(n)]
    zero = (F(0),)*n
    known, todo = {zero}, [zero]
    while todo:
        x = todo.pop()
        for g in generators:
            y = fractional(tuple(a+b for a, b in zip(x, g)))
            if y not in known:
                known.add(y)
                todo.append(y)
    assert len(known) == determinant(t)
    choices = []
    for q in known-{zero}:
        v = tuple(sum(q[j]*t[j][i] for j in range(n)) for i in range(n))
        assert all(x.denominator == 1 for x in v)
        ray = primitive(v)
        q = mv(a, ray)
        choices.append((max(q), sum(q), ray, q))
    return min(choices)[2:]


def period(ray, k=1):
    a, b, c, d = ray
    return a, b, c, d+k*(-a+4*b+4*c)


def period_images(ray):
    width = -ray[0]+4*ray[1]+4*ray[2]
    assert width >= 0
    if width == 0:
        assert ray[3] == 0
        return [ray]
    low = F(-ray[3], width).__ceil__()
    high = F(width-ray[3], width).__floor__()
    return sorted({period(ray, k) for k in range(low, high+1)})


def quotient4(common, tag):
    E = (4, 1, 0, 0)
    fan = {cone((E,)+tuple((0,)+v for v in t)): owners for t, owners in common.items()}
    raw = dict(fan)
    steps = []
    while True:
        bad = next((t for t in sorted(fan) if determinant(t) > 1), None)
        if bad is None:
            break
        ray, coordinates = residue_ray(bad)
        images = period_images(ray)
        changes = []
        for image in images:
            changes.extend(stellar(fan, image))
        assert changes
        steps.append({'chosen': bad, 'residue': coordinates, 'ray': ray,
                      'period_images': images, 'changes': changes})
    print(tag, 'periodic quotient refinement:', len(steps), 'steps;', len(fan), 'regular four-cones.')
    return fan, {'initial': sorted(raw.items()), 'steps': steps, 'final': sorted(fan.items())}


def faces_of(fan, size):
    return Counter(tuple(sorted(f)) for t in fan for f in combinations(t, size))


def validate4(fan, common, data3, tag):
    facets = faces_of(fan, 3)
    assert set(facets.values()) <= {1, 2}
    zero = {f for f in facets if all(v[0] == 0 for v in f)}
    assert zero == {tuple(sorted((0,)+v for v in t)) for t in common}
    lower = {f for f in facets if all(v[3] == 0 for v in f)}
    upper = {f for f in facets if all(v[3] == -v[0]+4*v[1]+4*v[2] for v in f)}
    assert {tuple(sorted(period(v) for v in f)) for f in lower} == upper
    assert len(lower) == len(upper) == 4
    base_rows = [(0, 1, 1, 0), (1, 0, 0, 0), (-1, 4, 4, 0)]
    e0, e4 = (1, 0, 0, 0), (0, 0, 0, 1)
    E = (4, 1, 0, 0)
    records = []
    for t, (ai, gi) in sorted(fan.items()):
        physical = mv(inverse(t), e4)
        values = [tuple(sum(a*b for a, b in zip(row, v)) for v in t) for row in base_rows]
        assert all(x >= 0 for row in values for x in row)
        assert all(values[1][i]+values[2][i] == 4*values[0][i] for i in range(4))
        parent_records = []
        parents = [data3['alternating'][ai], data3['grouped'][gi]] if tag == 'FO' else [data3['alternating'][ai]]
        for p in parents:
            parent = cone((E,)+tuple((0,)+v for v in p))
            inv = inverse(parent)
            weights = tuple(int(4*x) % 4 for x in mv(inv, e0))
            rows = []
            for a in product(range(5), repeat=4):
                if not 1 <= sum(a) <= 4 or sum(x*y for x, y in zip(a, weights)) % 4:
                    continue
                character = tuple(sum(a[i]*inv[i][j] for i in range(4)) for j in range(4))
                exponent = tuple(sum(character[i]*v[i] for i in range(4)) for v in t)
                assert all(x.denominator == 1 and x >= 0 for x in exponent)
                rows.append({'generator': a, 'exponent': exponent})
            parent_records.append({'columns': parent, 'weights_mod4': weights,
                                   'invariant_maps': rows, 'inverse_torus_rows': inv})
        target = tuple(period(v) for v in t)
        unit_source = mv(inverse(target), (0, 1, -1, 0))
        unit_hom = mv(inverse(target), e4)
        assert all(x.denominator == 1 for x in unit_source+unit_hom)
        for unit, vector in [(unit_source, (0, 1, -1, 0)), (unit_hom, e4)]:
            assert tuple(sum(target[j][i]*unit[j] for j in range(4)) for i in range(4)) == vector
        local_orders = tuple(sum(a*b for a, b in zip((0, 1, 1, 0), v))-1 for v in t)
        original_orders = tuple(sum(a*b for a, b in zip((-1, 5, 4, 0), v))-1 for v in t)
        assert all(x >= 0 for x in local_orders+original_orders)
        records.append({'cone': t, 'inverse': inverse(t), 'physical_weights': physical,
                        'base_exponents': values, 'parents': parent_records,
                        'period_target': target, 'source_unit': unit_source,
                        'hom_unit': unit_hom, 'local_volume_orders': local_orders,
                        'original_volume_orders': original_orders})
    print(tag, 'quotient maps:', len(records), 'full invariant-generator maps, source/Hom coefficients, inverse characters and volume orders; 4 exact period faces on each side.')
    return {'charts': records, 'facets': sorted(facets.items()),
            'lower': sorted(lower), 'upper': sorted(upper)}


def selected4(common):
    Q0, Q1 = (0, 0, 1, 0), (0, 0, 1, 1)
    embed = lambda v: (v[0], v[1], 0, v[2])
    fan = {cone((Q0,)+tuple(embed(v) for v in t)): owners for t, owners in common.items()}
    top = cone((embed((1, 0, 4)), embed((0, 1, 4)), Q0, Q1))
    fan[top] = (-1, -1)
    assert len(fan) == 39 and all(determinant(t) == 1 for t in fan)
    facets = faces_of(fan, 3)
    assert set(facets.values()) <= {1, 2}
    lower = {f for f in facets if all(v[3] == 0 for v in f)}
    upper = {f for f in facets if all(v[3] == 4*v[0]+4*v[1]+v[2] for v in f)}
    S = lambda v: (v[0], v[1], v[2], v[3]+4*v[0]+4*v[1]+v[2])
    assert {tuple(sorted(S(v) for v in f)) for f in lower} == upper
    zero = {f for f in facets if all(v[2] == 0 for v in f)}
    assert zero == {tuple(sorted(embed(v) for v in t)) for t in common}
    records = []
    for t, owners in sorted(fan.items()):
        target = tuple(S(v) for v in t)
        source_unit = mv(inverse(target), (1, -1, 0, 0))
        hom_unit = mv(inverse(target), (0, 0, 0, 1))
        orders = tuple(sum(x*y for x, y in zip((5, 4, 1, 0), v))-1 for v in t)
        assert all(x >= 0 for x in orders)
        records.append({'cone': t, 'owners': owners, 'inverse': inverse(t),
                        'physical_weights': mv(inverse(t), (0, 0, 0, 1)),
                        'period_target': target, 'source_unit': source_unit,
                        'hom_unit': hom_unit, 'original_volume_orders': orders})
    print('Selected extension: 39 regular charts; common q-unit faces, full period and determinant arrows verified.')
    return fan, {'charts': records, 'lower': sorted(lower), 'upper': sorted(upper)}


def fixed_faces(fan):
    out = defaultdict(list)
    for t in sorted(fan):
        w = mv(inverse(t), (0, 0, 0, 1))
        f = tuple(sorted(v for v, a in zip(t, w) if a))
        out[f].append(t)
    return out


def curve_record(face, charts):
    assert len(charts) == 2
    auxs = [(2, 7, 11, 23), (3, 11, 17, 41)]
    weights = []
    degrees = []
    for aux in auxs:
        degree = [F(0)]*3
        tangent_weights = []
        for t in charts:
            inv = inverse(t)
            physical = mv(inv, (0, 0, 0, 1))
            a = mv(inv, aux)
            tangent = next(i for i, v in enumerate(t) if v not in face)
            tangent_weights.append(a[tangent])
            assert a[tangent]
            w = tuple(physical[t.index(v)] for v in face)
            weights.append(w)
            for i, v in enumerate(face):
                degree[i] += a[t.index(v)]/a[tangent]
        assert tangent_weights[0] == -tangent_weights[1]
        assert all(d.denominator == 1 for d in degree)
        degrees.append(tuple(degree))
    assert len(set(weights)) == 1 and degrees[0] == degrees[1]
    w, d = weights[0], degrees[0]
    product_w = reduce(lambda a, b: a*b, w)
    sum_w2 = sum(x*x for x in w)
    weighted_d = sum(a/b for a, b in zip(d, w))
    k = -weighted_d/product_w
    ell = (2*sum(a*b for a, b in zip(w, d))-sum_w2*weighted_d)/product_w
    target, source = charts
    matrix = pullback(target, source)
    # Both explicit overlap matrices are saved, not merely their degrees.
    assert pullback(source, target) == inverse(tuple(zip(*matrix)))
    return {'face': face, 'charts': charts, 'weights': w, 'degrees': d,
            'forward_rows': matrix, 'inverse_rows': pullback(source, target),
            'k_U': k, 'ell_U': ell, 'residue_U': (4*k-ell)/24}


def angle_compare(a, b):
    half = lambda v: 0 if v[1] > 0 or (v[1] == 0 and v[0] > 0) else 1
    if half(a) != half(b):
        return -1 if half(a) < half(b) else 1
    d = a[0]*b[1]-a[1]*b[0]
    return -1 if d > 0 else (1 if d < 0 else 0)


def surface_record(face, charts):
    reference = charts[0]
    tangent_indices = [i for i, v in enumerate(reference) if v not in face]
    Q = tuple(inverse(reference)[i] for i in tangent_indices)
    R = tuple(reference[i] for i in tangent_indices)
    assert tuple(mv(Q, v) for v in R) == ((1, 0), (0, 1))
    assert all(mv(Q, v) == (0, 0) for v in face)
    cycles = set()
    tangent_rays = set()
    divisors = {}
    negative_divisors = {}
    positive_divisors = {}
    records = []
    normals = lambda t: tuple(t.index(v) for v in face)
    ref_physical = mv(inverse(reference), (0, 0, 0, 1))
    neg_ray = next(v for v in face if ref_physical[reference.index(v)] == -1)
    pos_ray = next(v for v in face if ref_physical[reference.index(v)] == 1)
    mnegative0 = inverse(reference)[reference.index(neg_ray)]
    mpositive0 = inverse(reference)[reference.index(pos_ray)]
    m0 = tuple(a-b for a, b in zip(mpositive0, mnegative0))
    for t in charts:
        inv = inverse(t)
        w = mv(inv, (0, 0, 0, 1))
        assert w[t.index(neg_ray)] == -1 and w[t.index(pos_ray)] == 1
        rays = [mv(Q, v) for v in t if v not in face]
        assert abs(rays[0][0]*rays[1][1]-rays[0][1]*rays[1][0]) == 1
        cycles.add(tuple(sorted(rays)))
        tangent_rays.update(rays)
        mD = tuple(a-b-c for a, b, c in zip(inv[t.index(pos_ray)], inv[t.index(neg_ray)], m0))
        ell = tuple(sum(a*b for a, b in zip(mD, r)) for r in R)
        negative_char = tuple(a-b for a, b in zip(inv[t.index(neg_ray)], mnegative0))
        positive_char = tuple(a-b for a, b in zip(inv[t.index(pos_ray)], mpositive0))
        negative_ell = tuple(sum(a*b for a, b in zip(negative_char, r)) for r in R)
        positive_ell = tuple(sum(a*b for a, b in zip(positive_char, r)) for r in R)
        for ray in rays:
            value = sum(a*b for a, b in zip(ell, ray))
            if ray in divisors:
                assert divisors[ray] == value
            divisors[ray] = value
            for store, character in [(negative_divisors, negative_ell), (positive_divisors, positive_ell)]:
                value = sum(a*b for a, b in zip(character, ray))
                if ray in store:
                    assert store[ray] == value
                store[ray] = value
        records.append({'cone': t, 'inverse': inv, 'tangent_rays': rays,
                        'normal_difference_character': mD, 'divisor_character': ell,
                        'negative_divisor_character': negative_ell,
                        'positive_divisor_character': positive_ell})
    rays = sorted(tangent_rays, key=cmp_to_key(angle_compare))
    assert cycles == {tuple(sorted((rays[i], rays[(i+1) % len(rays)]))) for i in range(len(rays))}
    s = len(rays)
    I = [[0]*s for _ in range(s)]
    for i in range(s):
        a, b = rays[i-1], rays[(i+1) % s]
        I[i][i] = -a[0]*b[1]+a[1]*b[0]
        I[i][(i+1) % s] = I[(i+1) % s][i] = 1
    d = [divisors[r] for r in rays]
    a = [negative_divisors[r] for r in rays]
    b = [positive_divisors[r] for r in rays]
    assert d == [y-x for x, y in zip(a, b)]
    pairing = lambda x, y: sum(x[i]*I[i][j]*y[j] for i in range(s) for j in range(s))
    d2 = sum(d[i]*I[i][j]*d[j] for i in range(s) for j in range(s))
    a2, ab, b2 = pairing(a, a), pairing(a, b), pairing(b, b)
    assert d2 == a2-2*ab+b2
    p1 = sum(sum(row) for row in I)-2*s
    auxiliary_records = []
    for aux in [(2, 7, 11, 23), (3, 11, 17, 41), (5, 13, 29, 53)]:
        loc_p1 = loc_d2 = F(0)
        loc_a2 = loc_ab = loc_b2 = F(0)
        weights = []
        for t in charts:
            a = mv(inverse(t), aux)
            tangent = [a[i] for i, v in enumerate(t) if v not in face]
            assert all(tangent)
            denominator = tangent[0]*tangent[1]
            loc_p1 += sum(x*x for x in tangent)/denominator
            loc_d2 += (a[t.index(pos_ray)]-a[t.index(neg_ray)])**2/denominator
            nminus, nplus = a[t.index(neg_ray)], a[t.index(pos_ray)]
            loc_a2 += nminus**2/denominator
            loc_ab += nminus*nplus/denominator
            loc_b2 += nplus**2/denominator
            weights.append({'cone': t, 'tangent': tangent,
                            'negative': nminus, 'positive': nplus})
        assert (loc_p1, loc_d2, loc_a2, loc_ab, loc_b2) == (p1, d2, a2, ab, b2)
        auxiliary_records.append({'cocharacter': aux, 'weights': weights,
                                  'pairings': [loc_p1, loc_d2, loc_a2, loc_ab, loc_b2]})
    return {'face': face, 'reference': reference, 'projection_rows': Q,
            'section_columns': R, 'charts': records, 'tangent_rays': rays,
            'intersection_matrix': I, 'normal_divisor': d,
            'negative_divisor': [negative_divisors[r] for r in rays],
            'positive_divisor': [positive_divisors[r] for r in rays],
            'A_square': a2, 'AB': ab, 'B_square': b2,
            'auxiliary_checks': auxiliary_records,
            'D_square': d2, 'p1': p1, 'k_U': -(a2-ab+b2),
            'ell_U': -(p1+a2+2*ab+b2), 'residue_U': (p1-3*d2)/24}


def compact_stars(fan4, common):
    faces = fixed_faces(fan4)
    counts = Counter(len(f) for f in faces)
    assert counts == {4: 106, 3: 40, 2: 18}, counts
    chi_curves = [f for f in faces if len(f) == 3 and all(v[0] == 0 for v in f)]
    p_curves = [f for f in faces if len(f) == 3 and all(v[2] == 0 for v in f)]
    interior_curves = [f for f in faces if len(f) == 3 and f not in chi_curves and f not in p_curves]
    assert (len(chi_curves), len(p_curves), len(interior_curves)) == (10, 12, 18)
    Rp, Fminus = (0, 1, -1, 0), (-1, 0, 0, 0)
    v_faces = {f for f in faces_of(fan4, 3) if all(v[2] == 0 for v in f)}
    assert len(v_faces) == 16
    full = dict(fan4)
    for f in sorted(v_faces):
        full[cone((Rp,)+f)] = ('p', f)
    for t in common:
        full[cone((Fminus,)+tuple((0,)+v for v in t))] = ('finite', t)
    for j in range(4):
        full[cone((Fminus, Rp, (0, 1, 0, j), (0, 1, 0, j+1)))] = ('finite-p', j)
    assert len(full) == 296 and all(determinant(t) == 1 for t in full)
    completed = fixed_faces(full)
    surfaces = []
    for face in sorted(faces):
        if len(face) != 2 or all(v[0] == 0 and v[1] == 0 for v in face):
            continue
        surfaces.append(surface_record(face, completed[face]))
    assert len(surfaces) == 14
    curves = {key: [curve_record(f, completed[f]) for f in sorted(group)]
              for key, group in [('interior', interior_curves), ('interface', chi_curves), ('p', p_curves)]}
    points = []
    for face in sorted(faces):
        if len(face) != 4:
            continue
        t = faces[face][0]
        w = mv(inverse(t), (0, 0, 0, 1))
        den = reduce(lambda a, b: a*b, w)
        points.append({'face': face, 'cone': t, 'weights': w,
                       'k_U': 1/den, 'ell_U': sum(a*a for a in w)/den})
    def pair(records):
        return tuple(sum(row[key] for row in records) for key in ['k_U', 'ell_U'])
    exceptional = [s for s in surfaces if all(v[0] == 0 and v[2] == 0 for v in s['face'])]
    refinement = [s for s in surfaces if s not in exceptional]
    summary = {'interior_points': pair(points), 'interior_curves': pair(curves['interior']),
               'interior_total': pair(points+curves['interior']),
               'exceptional_surfaces': pair(exceptional), 'refinement_surfaces': pair(refinement),
               'p_curves': pair(curves['p']), 'interface_curves': pair(curves['interface'])}
    assert summary['interior_total'] == (-18, -126), summary
    assert summary['exceptional_surfaces'] == (-20, -20), summary
    assert summary['refinement_surfaces'] == (18, 126), summary
    assert summary['p_curves'] == (0, -18), summary
    assert summary['interface_curves'] == (0, 0), summary
    print('Fixed faces: 106 interior points; 18 interior, 10 interface and 12 p-curves; 4 strict, 4 exceptional and 10 refinement surfaces.')
    print('Compact completion:', len(full), 'regular charts; every 14 surface star complete; all 40 curve stars paired.')
    for name, value in summary.items():
        print(name, ':', value)
    for s in surfaces:
        print('SURFACE', s['face'], 'charts', len(s['charts']), 'p1', s['p1'], 'D2', s['D_square'])
    for key in ['interface', 'p']:
        for c in curves[key]:
            print('CURVE', key, c['face'], 'weights', c['weights'], 'degrees', c['degrees'], 'pair', (c['k_U'], c['ell_U']))
    return {'charts': [{'cone': t, 'inverse': inverse(t), 'owner': owner} for t, owner in sorted(full.items())],
            'points': points, 'curves': curves, 'surfaces': surfaces, 'summary': summary}


def encode(x):
    if isinstance(x, F):
        return x.numerator if x.denominator == 1 else f'{x.numerator}/{x.denominator}'
    if isinstance(x, dict):
        return {k: encode(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [encode(v) for v in x]
    return x


def main():
    fan3, data3 = common3()
    fan4, data4 = quotient4(fan3, 'FO')
    raw_ordinary = {t: (i, i) for i, t in enumerate(data3['alternating'])}
    ordinary4, ordinary_data = quotient4(raw_ordinary, 'MF')
    common_maps = validate4(fan4, fan3, data3, 'FO')
    ordinary_maps = validate4(ordinary4, raw_ordinary, data3, 'MF')
    selected_fan, selected_data = selected4(fan3)
    stars = compact_stars(fan4, fan3)
    result = {
              'common3': data3, 'common4': data4, 'ordinary4': ordinary_data,
              'common_maps': common_maps, 'ordinary_maps': ordinary_maps,
              'selected': selected_data, 'compact_stars': stars}
    (HERE/'fans.json').write_text(json.dumps(encode(result),indent=2)+'\n',encoding='utf-8',newline='\n')


if __name__ == '__main__':
    main()
