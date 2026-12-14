"""Integral calculations for a pair of matrices of orders five and six.

Run with Python 3.13 and SymPy 1.14 from the directory of this file.
The output lists the nonzero Smith factors and the arithmetic inputs
for studying the corresponding torus gluing.

Implementation and arithmetic checks by GPT-6.3 Astra (OpenAI), in Codex
at reasoning effort ultra, S6 calculations of 14 December 2026.
"""
from itertools import combinations
import json
from math import gcd

from sympy import Matrix, ZZ, diag, eye, symbols, zeros
from sympy.matrices.normalforms import smith_normal_form


def require(condition, description):
    if not condition:
        raise ArithmeticError(description)


def exterior(matrix, degree):
    """In increasing lexicographic bases, for rectangular matrices too."""
    rows = list(combinations(range(matrix.rows), degree))
    columns = list(combinations(range(matrix.cols), degree))
    return Matrix([[matrix.extract(i, j).det() for j in columns] for i in rows])


def difference(matrix, degree):
    action = exterior(matrix, degree)
    return action - eye(action.rows)


def smith(matrix, expected):
    form = smith_normal_form(matrix, domain=ZZ)
    factors = [abs(int(x)) for x in form.diagonal() if x]
    require(factors == expected, f"Smith factors {factors}, expected {expected}")
    return factors


def main():
    M1 = Matrix([
        [1, 0, 0, 0, 0, 0],
        [0, 1, 1, 0, 0, 0],
        [0, 0, 0, 0, 0, -1],
        [0, 0, 0, 0, 1, -1],
        [0, 0, 1, 0, -1, 0],
        [0, 0, 0, 1, 0, 0],
    ])
    M2 = Matrix([
        [1, 0, 0, 0, 0, 0],
        [-1, 1, 2, 1, -2, -2],
        [2, 0, -1, 0, 1, 1],
        [2, 0, 0, -1, 0, 2],
        [4, 0, 0, 0, -1, 1],
        [2, 0, 0, 0, -1, 0],
    ])
    I = eye(6)
    e = [I[:, j] for j in range(6)]
    ell = e[0].T
    u = Matrix([1, 0, 2, 1, 2, 0])
    x = symbols("x")
    phi5 = x**4 + x**3 + x**2 + x + 1
    char5 = (x - 1)**2 * phi5
    char6 = (x - 1)**2 * (x + 1)**2 * (x**2 + x + 1)
    rows = [[5, 4, -2, -1, -2], [6, 6, 3, -2, -2]]
    for M, v, order, polynomial, row in (
        (M1, e[0], 5, char5, rows[0]),
        (M2, -u, 6, char6, rows[1]),
    ):
        require(M.charpoly(x).as_expr() == polynomial.expand(), "spectrum")
        require(M**order == I and all(M**j != I for j in range(1, order)),
                "exact linear order")
        require(M*v == v and ell*M == ell, "fixed numerator and covector")
        require(abs((ell*v)[0]) == 1, "unit translation numerator")
        D = M[1:, 1:]
        norm = sum((D**j for j in range(order)), zeros(5))
        require(norm == eye(5)[:, 0]*Matrix([row]) and gcd(*row) == 1,
                "primitive norm row")

    N = (M1*M2).inv() - I
    B = I[:, [0, 2, 3]]
    P = (N*B).row_join(B)
    require(N*N == zeros(6) and abs(P.det()) == 1, "primitive marked cusp")
    factors = {"cusp": smith(N, [1]*3)}
    relations = (M1 - I).row_join(M2 - I)
    columns = relations[:, [2, 3, 5, 9, 10]]
    require(ell*columns == zeros(1, 5) and abs(columns[1:, :].det()) == 1,
            "basis of the kernel of ell")
    factors["coinvariants"] = smith(relations, [1]*5)
    require(ell*(e[0] - u) == zeros(1, 1), "sum of the two translations")
    left = (M1 - I).col_join(M2 - I)
    dual = (M1.T - I).col_join(M2.T - I)
    require(left.rank() == dual.rank() == 5, "two fixed lines")
    require(left*e[1] == dual*e[0] == zeros(12, 1), "fixed generators")
    local = [6 - A.rank() for A in (M1 - I, M2 - I, N)]
    require(local == [2, 2, 3] and 1 + 1 - (-6 + sum(local)) == 1,
            "local dimensions and Euler count")

    for name, pair, degree, expected in (
        ("Delta_2(M)", (M1, M2), 2, [1]*14 + [62]),
        ("Delta_2(M^t)", (M1.T, M2.T), 2, [1]*14 + [62]),
        ("Delta_3(M^t)", (M1.T, M2.T), 3, [1]*19),
    ):
        a, b = [difference(M, degree) for M in pair]
        delta = a.col_join(b)
        factors[name] = smith(delta, expected)
        if degree == 3:
            delta3 = delta
    D2 = M2[1:, 1:]
    factors["exterior_3(D2^t) - I"] = smith(difference(D2.T, 3), [1]*7 + [2])

    # Coefficients of the alternating form indexed by increasing triples.
    coefficients = {(0, 2, 3): 1, (0, 2, 4): -2, (0, 3, 4): 2,
                    (0, 3, 5): -1, (0, 4, 5): 1}
    omega = Matrix([coefficients.get(t, 0) for t in combinations(range(6), 3)])
    require(delta3*omega == zeros(40, 1), "invariant three-form")
    triple = Matrix.hstack(u, e[2] - e[1], 2*e[3] - e[1])
    require(M2*triple == triple*diag(1, -1, -1), "equivariant triple")
    value = int((omega.T*exterior(triple, 3))[0])
    require(value == 2 and value % 3 != 0, "three-form evaluation")
    return {"nonzero_Smith_factors": factors, "norm_rows": rows,
            "cusp_marking_determinant": int(P.det()),
            "relation_minor": int(columns[1:, :].det()),
            "local_fixed_dimensions": local, "omega_evaluation": value}


if __name__ == "__main__":
    print(json.dumps(main(), indent=2))
