"""Exposed exact witnesses for two fixed-marking K87 intermediate claims.

The frozen receiving proof is unchanged.  This computation is in the same
exposed source group; it has no independent or whole-theorem refutation scope.
"""
import sympy as s

checks = 0


def check(name, lhs, rhs):
    global checks
    difference = lhs - rhs
    entries = list(difference) if isinstance(difference, s.MatrixBase) else [difference]
    assert all(s.simplify(entry) == 0 for entry in entries), (name, difference)
    checks += 1
    print(f"PASS {checks:02d} {name}")


m, h, nA, nB, dA, dB = 3, 7, 1, -2, 0, 0
t = s.Integer(2)
epsilon = h * nA + m * nB
check("fixed clockwise cap norm", s.Integer(epsilon), s.Integer(1))
forward = t ** (h * nA) * (t - 1) ** (m * nB)
old_forward = 1 / forward
check("fixed clockwise positive ordinary deck", forward, s.Integer(128))
check("predecessor fixed-marking forward multiplier", old_forward, s.Rational(1, 128))
check("two fixed-marking multipliers are unequal", forward / old_forward, s.Integer(16384))
positive_generator_f = t ** (-h * nA) * (t - 1) ** (-m * nB)
check("inverse-generator transport includes the integer signs", 1 / positive_generator_f, forward)

theta = s.symbols("theta", real=True)
mu = s.symbols("mu", integer=True, positive=True)
alpha0, kappa0, eta0 = s.symbols("alpha0 kappa0 eta0", nonzero=True)
alpha = alpha0 * s.exp(-2 * s.pi * s.I * mu * theta)
eta = eta0 * s.exp(4 * s.pi * s.I * mu * theta)
outer = s.diag(1 / alpha, kappa0 * alpha)
derivative = s.diag(2 * s.pi * s.I * mu / alpha,
                    -2 * s.pi * s.I * mu * kappa0 * alpha)
check("uncalibrated C2 normal derivative", s.diff(outer, theta), derivative)
check("uncalibrated half-phase changes both normal entries",
      outer.subs(theta, 1 / (2 * mu)), -outer.subs(theta, 0))
assert s.simplify(derivative[0, 0]) != 0
check("smallest tuple nonzero derivative witness",
      derivative[0, 0].subs({theta: 0, mu: 21, alpha0: 1}), 42 * s.pi * s.I)

# These factors are the local theta-cut coefficients of the prescribed
# inverse tensor lines, not a purported global gauge of U_{L,J}.
alpha_calibrated = alpha * s.exp(2 * s.pi * s.I * mu * theta)
eta_calibrated = eta * s.exp(-2 * s.pi * s.I * (2 * mu - 1) * theta)
check("inverse tensors give the scalar-winding-one coefficient pair",
      s.Matrix([alpha_calibrated, eta_calibrated]),
      s.Matrix([alpha0, eta0 * s.exp(2 * s.pi * s.I * theta)]))
outer_calibrated = s.diag(1 / alpha_calibrated, kappa0 * alpha_calibrated)
check("complete calibrated outer normal map is theta independent",
      s.diff(outer_calibrated, theta), s.zeros(2))
print("FORWARD_FIXED_TUPLE", (m, h, nA, nB, dA, dB), "t=2",
      "current=128", "predecessor=1/128", "ratio=16384")
print("UNCALIBRATED_DERIVATIVE", derivative)
print("CALIBRATED_OUTER", s.simplify(outer_calibrated))
print(f"PASS TOTAL {checks} exact exposed intermediate-scope checks")
print("Scope: two fixed-marking intermediate refutations only; no new independent group or theorem refutation.")
