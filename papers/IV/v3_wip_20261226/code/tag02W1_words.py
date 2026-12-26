"""Two branches and 56 integral witness paths for the source-zero fan returns in 02W1.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from pathlib import Path
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
import json
import re
import sympy as s

ROOT = Path(__file__).resolve().parents[1]
OUT=ROOT / "results"
OUT.mkdir(exist_ok=True)
PREFIX="tag02W1_"
checks = []


def check(name, condition):
    assert condition, name
    checks.append(name)
    print("PASS", name)


def mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B)))
             for j in range(len(B[0]))] for i in range(len(A))]


def inv2(P):
    a, b, c, d = P[0] + P[1]
    assert a * d - b * c == 1
    return [[d, -b], [-c, a]]


Q = ([[1, -1], [0, 1]], [[1, 0], [-1, 1]])
Id = [[1, 0], [0, 1]]
slots = [(0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2)]


def gaussian(rows, rhs):
    """Solve all ten equations in nine unknowns by rational row reduction."""
    A = [[F(x) for x in row] + [F(y)] for row, y in zip(rows, rhs)]
    pivots, r = [], 0
    for c in range(9):
        p = next((i for i in range(r, len(A)) if A[i][c]), None)
        if p is None:
            continue
        A[r], A[p] = A[p], A[r]
        divisor = A[r][c]
        A[r] = [x / divisor for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c]:
                factor = A[i][c]
                A[i] = [x - factor * y for x, y in zip(A[i], A[r])]
        pivots.append(c)
        r += 1
    assert r == 9
    assert all(any(row[:-1]) or row[-1] == 0 for row in A)
    solution = [F(0)] * 9
    for i, c in enumerate(pivots):
        solution[c] = A[i][-1]
    assert all(sum(F(a) * x for a, x in zip(row, solution)) == F(y)
               for row, y in zip(rows, rhs))
    return solution, [list(map(str, row)) for row in A]


def data(a, P):
    b = 3 - a
    W = [[1, b], [-a, -2]]
    B = [[2 * x for x in row] for row in mul(mul(inv2(P), W), P)]
    x, y = inv2(P)[0][1], inv2(P)[1][1]
    w = [x, y, -x - y]
    d = [-x - 2 * y, -2 * x - y, x - y]
    ell = [B[1][1] - B[1][0], B[0][0] - B[0][1], B[1][1]]
    I = [-w[i] + d[i] * (ell[i] + 1) for i in range(3)]
    J = [-w[i] - d[i] * (ell[i] + 1) for i in range(3)]
    return dict(B=B, w=w, d=d, ell=ell, I=I, J=J)


def equations(info, selected, c, e):
    w, I, J = (info[key] for key in ("w", "I", "J"))
    rows, rhs = [], []
    for i in (1, 2):
        vector = [-w[0], w[1] if i == 1 else 0, w[2] if i == 2 else 0]
        for r in range(3):
            row = [0] * 9
            for j in range(3):
                row[slots.index(tuple(sorted((r, j))))] += vector[j]
            rows.append(row)
            rhs.append((I[i] if r == i else 0) - (I[0] if r == 0 else 0))
        row = [0] * 9
        row[6 + i], row[6] = w[i], -w[0]
        rows.append(row)
        rhs.append(J[i] - J[0])
    row = [0] * 9
    row[slots.index((selected, selected))] = 1
    rows.append(row)
    rhs.append(c)
    row = [0] * 9
    row[6 + selected] = 1
    rows.append(row)
    rhs.append(e)
    return rows, rhs


def unpack(sol):
    assert all(x.denominator == 1 for x in sol)
    V = [[0] * 3 for _ in range(3)]
    for (i, j), x in zip(slots, sol[:6]):
        V[i][j] = V[j][i] = int(x)
    return V, list(map(int, sol[6:]))


def seed(a):
    b, mu = 3 - a, -1
    c = -2 * mu - 2
    expected_V = [[c, 4 * a - 6, 6 - 4 * a],
                  [4 * a - 6, 2 * b - 4, 0],
                  [6 - 4 * a, 0, -4]]
    expected_delta = [c, 8 - 4 * a - 2 * b, 4 * a - 4]
    info = data(a, Id)
    rows, rhs = equations(info, 0, c, c)
    sol, _ = gaussian(rows, rhs)
    V, delta = unpack(sol)
    assert (V, delta) == (expected_V, expected_delta)
    return dict(a=a, b=b, mu=mu, P=Id, word="", V=V, delta=delta, S=0, **info)


def exponent_matrix(P):
    Pi = inv2(P)
    return [[Pi[i][h] * P[j][k]
             for h in range(2) for j in range(2)]
            for i in range(2) for k in range(2)]


def step(old, choice):
    P = mul(old["P"], Q[choice])
    info = data(old["a"], P)
    w, I, J = (info[key] for key in ("w", "I", "J"))
    assert all(w)
    c, e = old["V"][choice][choice], old["delta"][choice]
    rho = F(e - c, 4)
    native_left = F(-c - e - 4, 4)
    assert rho.denominator == native_left.denominator == 1
    rows, rhs = equations(info, 2, c, 2 * c - e)
    sol, rref = gaussian(rows, rhs)
    V, delta = unpack(sol)
    C = w[2] ** 2 * c - w[2] * I[2]
    E = w[2] * (2 * c - e) - J[2]
    formula_V = [[F(I[r], w[r]) * (r == t) + F(C, w[r] * w[t])
                  for t in range(3)] for r in range(3)]
    formula_delta = [F(J[r] + E, w[r]) for r in range(3)]
    assert formula_V == V and formula_delta == delta
    left_new, right_new = native_left + 2 * rho, -rho
    assert -2 - 2 * left_new - 2 * right_new == V[2][2]
    assert -2 - 2 * left_new + 2 * right_new == delta[2]
    assert (left_new + 2 * right_new, -right_new) == (native_left, rho)
    assert 2 * V[2][2] - delta[2] == e
    assert rho + F(delta[2] - V[2][2], 4) == 0
    exponent = exponent_matrix(P)
    inverse_exponent = exponent_matrix(inv2(P))
    assert mul(exponent, inverse_exponent) == [[int(i == j) for j in range(4)]
                                              for i in range(4)]
    return dict(a=old["a"], b=old["b"], mu=old["mu"], P=P,
                word=old["word"] + str(choice), V=V, delta=delta,
                S=old["S"] + int(rho), selected=choice, c=c, e=e,
                native_left=int(native_left), native_right=int(rho),
                C=C, E=E, full_unit_exponents=exponent, rref=rref, **info)


def reverse_word(P):
    cur, backward = [row[:] for row in P], []
    while cur[0][1]:
        u, r = cur[0][0], -cur[0][1]
        assert u > 0 and r > 0
        choice = 0 if r >= u else 1
        nxt = mul(cur, inv2(Q[choice]))
        assert nxt[0][0] - nxt[0][1] < u + r
        cur = nxt
        backward.append(str(choice))
    assert cur == Id
    return "".join(reversed(backward))


def qm(p, q):
    a, b, c, d = p
    e, f, g, h = q
    return (a * e - b * f - c * g - d * h,
            a * f + b * e + c * h - d * g,
            a * g - b * h + c * e + d * f,
            a * h + b * g - c * f + d * e)


def reflect(p):
    return p[0], p[1], p[2], -p[3]


print("Source-zero branches, 02W1")
z, n0, n1, A, D = s.symbols("z n0 n1 A D", nonzero=True)
u, v, w = n0 / n1, z * n1, n1
check("first ruling inverse", [s.cancel(v/w), s.cancel(u*w), w] == [z, n0, n1])
u, v, w = n1 / n0, z * n0, n0
check("second ruling inverse", [s.cancel(v/w), w, s.cancel(u*w)] == [z, n0, n1])
check("both ruling source products", s.cancel((n0/n1)*(z*n1)*n1) == z*n0*n1
      and s.cancel((n1/n0)*(z*n0)*n0) == z*n0*n1)
check("Cox q and reciprocal", s.cancel(A/(A*D)*D) == 1)
phase = s.symbols("phase", nonzero=True)
Sp = s.Matrix([[1+phase, 1-phase], [1-phase, 1+phase]])/2
Sinv = Sp.subs(phase, 1/phase)
check("interchange inverse and scalar overlap", s.simplify(Sp*Sinv) == s.eye(2)
      and Sp*(z*s.eye(2)) == (z*s.eye(2))*Sp)
check("interchange complex determinant", s.factor(Sp.det()) == phase)
p = s.symbols("p0:4")
q = s.symbols("q0:4")
check("complex-meridian reflection anti-homomorphism",
      all(s.expand(x-y) == 0 for x,y in zip(reflect(qm(p,q)), qm(reflect(q),reflect(p)))))
check("complex-meridian reflection involution", reflect(reflect(p)) == p)
theta = s.symbols("theta", real=True)
check("native Hopf volume degree minus two",
      s.integrate(-s.sin(theta)**2, (theta,0,2*s.pi))*4*s.pi/(2*s.pi**2) == -2)
left, right, central = s.symbols("left right central")
T = (-right, left+2*right, central+right)
reset = (T[1], T[0], T[2])
check("link followed by reflection gives reset",
      reset == (left+2*right,-right,central+right))
check("selected reset is its own inverse",
      (reset[0]+2*reset[1],-reset[1],reset[2]+reset[1]) == (left,right,central))
check("seed displays agree in both branches",
      all(2*(3-a)-4 == 2-2*a and 8-4*a-2*(3-a) == 2-2*a for a in (1,2)))

paper = (ROOT / "paper.tex").read_text(encoding="utf-8")
def theorem_text():
    label = r"\label{night:P3K.88}"
    assert paper.count(label) == 1
    here = paper.index(label)
    last = paper.index(r"\end{proof}", here) + len(r"\end{proof}")
    return paper[paper.rindex(r"\begin{theorem}", 0, here):last]
table_text = theorem_text()
table = re.findall(r"(\d+) & \\\(\\mathtt\{([01]+)\}\\\) & \\\(\((-?\d+),(-?\d+);(-?\d+),(-?\d+)\)\\\) & (-?\d+)\\\\", table_text)
assert len(table) == 56
expected = {}
for branch, group in enumerate((table[:28], table[28:]), 1):
    assert [int(r[0]) for r in group] == list(range(28))
    expected[branch] = [(row[1],list(map(int,row[2:6])),int(row[6])) for row in group]

witnesses, all_counts, total_steps = [], {}, 0
for a in (1,2):
    initial = seed(a)
    states, by_word = [], {"": initial}
    frontier = [step(initial,0)]
    for length in range(1,11):
        states.extend(frontier)
        by_word.update((state["word"],state) for state in frontier)
        if length < 10:
            frontier = [step(state,i) for state in frontier for i in (0,1)]
    check(f"branch {a}: all 1023 full rank-nine integer target systems",
          len(states) == 1023)
    check(f"branch {a}: every exact Euclidean word recovers its basis",
          all(reverse_word(state["P"]) == state["word"] for state in states))
    check(f"branch {a}: all 28 central residues", {state["S"]%28 for state in states} == set(range(28)))
    def score(state):
        entries = state["P"][0] + state["P"][1]
        return max(map(abs,entries)),sum(map(abs,entries)),len(state["word"]),*entries
    selected = [min((state for state in states if state["S"]%28 == r),key=score)
                for r in range(28)]
    check(f"branch {a}: all 28 printed lexicographic bases and integer sums",
          all((state["word"],state["P"][0]+state["P"][1],state["S"]) == expected[a][r]
              for r,state in enumerate(selected)))
    check(f"branch {a}: two length-two checks",
          (by_word["00"]["S"],by_word["01"]["S"]) == ((0,0) if a == 1 else (6,-3)))
    for residue,state in enumerate(selected):
        word = state["word"]
        path = [by_word[word[:n]] for n in range(len(word)+1)]
        total_steps += len(word)
        witnesses.append(dict(branch=a,residue=residue,word=word,P=state["P"],S=state["S"],path=path))
        print(f"WITNESS a={a} class={residue:02d} word={word} P={state['P']} S={state['S']}")
    all_counts[str(a)] = {"enumerated":len(states),"witness_steps":sum(len(state["word"]) for state in selected)}

check("all 56 full witness paths",len(witnesses) == 56)
result = dict(scope="02W1. Two branches of the source-zero return",
              input_sha256=sha256(table_text.encode()).hexdigest(),checks=checks,
              counts=all_counts,total_target_systems=2046,total_witness_steps=total_steps,
              witnesses=witnesses)
target = OUT/(PREFIX+"witnesses.json")
target.write_text(json.dumps(result,indent=2)+"\n")
print("TOTAL_WITNESS_STEPS",total_steps)
print("FULL_TARGET_SYSTEMS",2046)
print("WITNESSES_SHA256",sha256(target.read_bytes()).hexdigest())
print("PASS_TOTAL",len(checks))
