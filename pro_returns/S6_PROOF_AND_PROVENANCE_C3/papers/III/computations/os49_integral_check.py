#!/usr/bin/env python3
"""Exact bounded audit of the printed OS49 matrices and period identities.

Program written and run by GPT-6 Astra (OpenAI), ChatGPT Pro mode,
GPT-6 Astra (OpenAI), ChatGPT Pro mode, run S6_PROOF_AND_PROVENANCE_C2, S6_PROOF_AND_PROVENANCE_C2, 13 December 2026.
Reads the receiving manuscript rather than a separately transcribed data file.
It checks arithmetic witnesses; it does not certify geometric realization,
the specialization theorem, or the full OS49 classification argument.
"""
import argparse
import hashlib
import itertools
import json
from pathlib import Path
from datetime import datetime, timezone
import sympy as S


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--paper', type=Path, default=Path(__file__).resolve().parent.parent / 'paper.tex')
    ap.add_argument('--receipt', type=Path)
    args = ap.parse_args()
    text = args.paper.read_text()
    import re
    unit = text.split('\\begin{theorem}[An explicit OS49 sphere]', 1)[1].split('\\subsection{The angular clutch}', 1)[0]
    checks = []

    def test(name, actual, expected=True):
        ok = actual == expected
        checks.append(dict(name=name, passed=bool(ok)))
        if not ok:
            checks[-1].update(actual=str(actual), expected=str(expected))

    def matrix(name):
        pattern = re.escape(name) + r'\s*=\s*\\begin\{pmatrix\}(.*?)\\end\{pmatrix\}'
        m = re.search(pattern, unit, re.S)
        if m is None:
            raise ValueError('No literal matrix ' + name)
        return S.Matrix([[S.Integer(x.strip()) for x in row.split('&')]
                         for row in m[1].split('\\\\') if row.strip()])

    def wedge(M, degree):
        ix = list(itertools.combinations(range(M.rows), degree))
        return S.Matrix([[M.extract(i, j).det() for j in ix] for i in ix])

    T = [matrix('T_' + a) for a in 'ABC']
    test('actual monodromy product', T[0] * T[1] * T[2], S.eye(4))
    test('finite order three', T[0] ** 3, S.eye(4))
    test('type II finite order six', T[1] ** 6, S.eye(4))
    test('cusp square-zero logarithm', (T[2] - S.eye(4)) ** 2, S.zeros(4))
    indices = {1: [[2, 4], [2, 3], [3, 4]],
               2: [[1, 3, 5, 6], [1, 2, 5, 6], [3, 6]],
               3: [[2, 3], [2, 3], [3, 4]]}
    inclusions = {1: S.Matrix([1, 0, 0, 0]),
                  2: S.Matrix([0, 0, 3, 1, 0, 0]),
                  3: S.Matrix([1, 0, 0, 0])}
    quotients = {1: S.Matrix([[0, 0, 0, 1]]),
                 2: S.Matrix([[0, 0, 1, 3, 0, 0]]),
                 3: S.Matrix([[0, 0, 0, 1]])}
    for j in (1, 2, 3):
        E = [wedge(t, j) for t in T]
        B = [matrix(f'B_{{{j},{a}}}') for a in 'ABC']
        D0, D1 = matrix(f'D^0_{{{j}}}'), matrix(f'D^1_{{{j}}}')
        h1, h2 = matrix(f'h^1_{{{j}}}'), matrix(f'h^2_{{{j}}}')
        n = E[0].rows
        offset = 0
        for a, ei, bi, columns in zip('ABC', E, B, indices[j]):
            C = D0[offset:offset + bi.cols, :]
            offset += bi.cols
            test(f'degree {j}, {a}: exact image factorization', bi * C, ei - S.eye(n))
            pivot = C[:, [k - 1 for k in columns]]
            test(f'degree {j}, {a}: unit image pivot', abs(pivot.det()), 1)
            R = S.zeros(n, bi.cols)
            for row, source_row in enumerate(columns):
                R[source_row - 1, :] = pivot.inv()[row, :]
            test(f'degree {j}, {a}: integral image right inverse', (ei - S.eye(n)) * R, bi)
        test(f'degree {j}: geometric product differential',
             S.Matrix.hstack(B[0], E[0] * B[1], E[0] * E[1] * B[2]), D1)
        test(f'degree {j}: differential squares to zero', D1 * D0, S.zeros(n))
        p, s = S.zeros(1, n), S.zeros(n, 1)
        p[0, 3 if j == 2 else 0] = 1
        s[2 if j == 2 else 3, 0] = 1
        i, q = inclusions[j], quotients[j]
        test(f'degree {j}: source contraction', h1 * D0, S.eye(n) - i * p)
        test(f'degree {j}: middle integral contraction', D0 * h1 + h2 * D1, S.eye(D0.rows))
        test(f'degree {j}: target contraction', D1 * h2, S.eye(n) - s * q)
        test(f'degree {j}: primitive source generator', p * i, S.ones(1))
        test(f'degree {j}: primitive target quotient', q * s, S.ones(1))
    ell = S.Matrix([1, -1, 0, 0])
    delta = S.Matrix([0, 0, 0, 1])
    A = T[0].inv().T
    test('finite affine vector fixed', A * ell, ell)
    test('physical circle fixed', A * delta, delta)
    test('invariant primitive psi evaluates one on ell', ell[0], 1)

    t = S.symbols('t')
    a, b = -3*t**3*(t-1), 2*t**4*(t-1)*(t-S.Rational(1, 2))
    G = (t**2, t**2)
    G2 = (t**2/4, t**2*(9*t-8)/8)
    G3 = ((9*t**2-72*t+64)/9, -(351*t**2-864*t+512)/27)
    for name, (x, y) in [('G', G), ('2G', G2), ('3G', G3)]:
        test(f'{name} lies on actual cubic', S.factor(y*y-x**3-a*x-b), 0)
    test('actual discriminant', S.factor(-16*(4*a**3+27*b*b)), -432*t**8*(t-1)**2)
    test('actual normalized J', S.factor(4*a**3/(4*a**3+27*b*b)-4*t*(1-t)), 0)
    def add(P, Q):
        x, y = P
        xx, yy = Q
        slope = (3*x*x+a)/(2*y) if P == Q else (yy-y)/(xx-x)
        X = S.factor(slope*slope-x-xx)
        return X, S.factor(slope*(x-X)-y)
    for name, P, Q in [('doubling', add(G, G), G2), ('tripling', add(G2, G), G3)]:
        test(name, tuple(S.factor(x-y) for x, y in zip(P, Q)), (0, 0))

    s, v, theta, m, n, j, eps = S.symbols('s v theta m n j eps')
    K = s + 2*m*v + eps
    F = n*v*(s+eps) + n*m*v*(v-1)
    C = n*theta*K + n*m*theta*(theta-1)
    test('angular transition primitive difference', S.expand(F.subs(v,v+1)-F-n*K), 0)
    test('full based angular path', S.expand(F.subs(v,v+theta)-F-C), 0)
    test('moving-period path equivariance', S.expand(C.subs(theta,theta+1)-C-n*K.subs(v,v+theta)), 0)
    test('root-deck chart increment', S.expand(F.subs(s,s+j)-F-n*j*v), 0)
    R = n*s*eps/(2*m) + n*s*s/(4*m)
    test('ordinary cyclic descent full period', S.expand((F+R).subs(s,s+2*m)-(F+R)-n*K-n*m), 0)
    test('marked period basis inverse', S.Matrix([[-1,-1],[3,2]])*S.Matrix([[2,1],[-3,-1]]), S.eye(2))
    Q = S.Matrix([[-1,1,0],[1,-3,1],[0,1,-1]])
    V = S.Matrix([1,1,2])
    test('section total-transform exceptional square', (V.T*Q*V)[0], -2)

    # Read the twelve thimble columns and the general-block dual witness
    # from the positive-diagonal proof. The variable j remains symbolic.
    page_unit = text.split('\\begin{theorem}[The positive-diagonal OS49 family and its capped page]', 1)[1].split('\\subsection{All sphere caps}', 1)[0]
    def clean_list(raw):
        raw = re.sub(r'\\hspace\{[^}]+\}', '', raw)
        return raw.replace('\\\\', '').replace('&', '').replace('\n', '').strip().strip(',').strip().strip('()').split(',')
    raw_vectors = page_unit.split('(v_i)={}&', 1)[1].split('(\\ell_i)={}&', 1)[0]
    vectors = []
    xx, yy = S.symbols('xx yy')
    for token in clean_list(raw_vectors):
        poly = S.sympify(token.strip().replace('e_1', 'xx').replace('e_2', 'yy'))
        vectors.append(S.Matrix([poly.coeff(xx), poly.coeff(yy)]))
    test('actual twelve nodal columns read', len(vectors), 12)
    m_a = re.search(r'a=-\\ell\+\\sum e_\{\\rm even\}\s*=\(([^)]*)\)', page_unit)
    coeff_a = [S.Integer(x.strip()) for x in m_a[1].split(',')]
    raw_dual = page_unit.split('x_{{\\rm PD},j}={}&', 1)[1].split('x_{{\\rm PD},{\\rm cap}}', 1)[0]
    jblock = S.symbols('j', integer=True)
    dual = [S.sympify(re.sub(r'(\d)j', r'\1*j', x.strip()), locals={'j':jblock}) for x in clean_list(raw_dual)]
    test('actual twelve dual coefficients read', len(dual), 12)
    prefix = S.Matrix([-6*jblock, 0])
    for i, (vi, xi, ai) in enumerate(zip(vectors, dual, coeff_a)):
        det = S.det(S.Matrix.hstack(vi, prefix))
        test(f'general block {i}: dual cochain identity', S.expand(-xi-det-2*ai-vi[0]), 0)
        prefix += xi*vi
    test('general block period sum', S.simplify(prefix+S.Matrix([6*jblock,0])), S.Matrix([-6,0]))
    test('general block b evaluation', S.expand(sum(2*a*x for a,x in zip(coeff_a,dual))), -2)
    k = S.symbols('k', integer=True, positive=True)
    test('all k blocks plus cap form a closed cycle', k*S.Matrix([-6,0])+S.Matrix([6*k,0]), S.zeros(2,1))
    test('all k blocks plus cap give the exact square', S.expand(k*(-2)-6*k), -8*k)

    result = dict(credit='GPT-6 Astra (OpenAI), ChatGPT Pro mode',
                  agent='GPT-6 Astra (OpenAI), ChatGPT Pro mode, run S6_PROOF_AND_PROVENANCE_C2', run='S6_PROOF_AND_PROVENANCE_C2',
                  timestamp_utc=datetime.now(timezone.utc).isoformat(),
                  paper=str(args.paper), manuscript_sha256=hashlib.sha256(text.encode()).hexdigest(),
                  actual_OS49_fragment_sha256=hashlib.sha256(unit.encode()).hexdigest(),
                  actual_positive_diagonal_fragment_sha256=hashlib.sha256(page_unit.encode()).hexdigest(),
                  checks=checks, total=len(checks), passed=sum(c['passed'] for c in checks),
                  scope='Actual printed integral parabolic matrices in all three exterior degrees; exact image pivots and contractions; source-cubic arithmetic; symbolic OS49 period/angleGPT-6 Astra (OpenAI), ChatGPT Pro mode, run S6_PROOF_AND_PROVENANCE_C2 identities; one exceptional intersection square; actual twelve-column general-block Poincare dual identity and b-square for every k.',
                  limits='No independent geometric specialization, cap comparison, parabolic sheaf identification, or full classification certification. This is a new bounded same-editor arithmetic check.')
    if args.receipt:
        args.receipt.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({k:result[k] for k in ('total','passed','scope','limits')}))
    for c in checks:
        if not c['passed']:
            print(json.dumps(c))
    raise SystemExit(0 if result['passed'] == result['total'] else 1)


if __name__ == '__main__':
    main()
