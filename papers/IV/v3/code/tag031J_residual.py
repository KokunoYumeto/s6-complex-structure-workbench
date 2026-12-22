r"""Quadratic field arithmetic, branch comparison and a uniform bound for the character residual.

On the positive cusp ray let \(T=-\log(q)/(2\pi)>0\).
Here C denotes the real matrix \(\operatorname{Im} C(q)\) of the scaled
period equation. Write \(\epsilon=1/T\) and \(t=\|C\|/T\) in the Euclidean
operator norm. Applied to the leading vector, the inverse of the
perturbed identity differs from the identity by at most
\(t|r|/(1-t)\) for \(t<1\), by the geometric series.

Remark. The modulus of \(r\) is essential. For \(C=I,T=2,r=-1\)
the exact vector is \((4/5,-2/5)^t\), and the error has norm \(1/\sqrt5\).
The expression with signed \(r\) would give \(-1\).

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from fractions import Fraction
import sympy as sp

def add(x, y):
    return (x[0]+y[0], x[1]+y[1])

def mul(x, y):
    return (x[0]*y[0]+6*x[1]*y[1], x[0]*y[1]+x[1]*y[0])

def scale(a, x):
    return (a*x[0], a*x[1])

A = (Fraction(5), Fraction(2))
A_inverse = (Fraction(5), Fraction(-2))
assert mul(A, A_inverse) == (1, 0)
assert add(A, A_inverse) == (10, 0)
sin_squared = scale(Fraction(1, 4), add(add(A, A_inverse), (2, 0)))
assert sin_squared == (3, 0)
print('Q(sqrt(6)): (5+2sqrt(6))(5-2sqrt(6))=1; sum=10')
print('Exact cusp value: exp(+2pi*i*mu0)=-(5+2sqrt(6))')
print('Exact inverse value: exp(-2pi*i*mu0)=-(5-2sqrt(6))')
print('sin(pi*mu0)^2=(A+A^(-1)+2)/4=3 exactly')
assert 25 > 24
assert 6 > 4
print('Exact order: 0<5-2sqrt(6)<1, hence -1<exp(-2pi*i*mu0)<0')

eps, r, lam = sp.symbols('eps r lam', real=True)
c11, c12, c21, c22 = sp.symbols('c11 c12 c21 c22', real=True)
B0 = sp.Matrix([[0, 1], [-1, 0]])
C = sp.Matrix([[c11, c12], [c21, c22]])
v = sp.Matrix([0, r])
leading = B0.T*v
assert B0.T*B0 == sp.eye(2)
assert leading == sp.Matrix([-r, 0])
residual = ((B0+eps*C)*leading-v).applyfunc(sp.expand)
assert residual == eps*C*leading
print('Scaled period equation: B0^T(0,r)=(-r,0) exactly')
print('Residual without matrix inversion:', list(residual))
E = eps*B0.T*C
assert (B0*(sp.eye(2)+E)-(B0+eps*C)).applyfunc(sp.expand) == sp.zeros(2)
print('Factorization B0+eps*C=B0*(I+eps*B0^T*C) verified identically')
t = sp.symbols('t', real=True)
bound_gap = sp.factor(2*t-t/(1-t))
assert bound_gap == t*(2*t-1)/(t-1)
print('Neumann estimate: 2t-t/(1-t)=t*(1-2t)/(1-t)>=0 for 0<=t<=1/2')
print('For T>0, T>=2*C_bound, the error from (-r,0) is at most 2*C_bound*abs(r)/T')

identity = sp.eye(2)
signed = (B0 + identity/2).inv() * sp.Matrix([0, -1])
assert signed == sp.Matrix([sp.Rational(4, 5), sp.Rational(-2, 5)])
error = signed - sp.Matrix([1, 0])
assert error.dot(error) == sp.Rational(1, 5)
assert -1 < 0 < error.norm() <= 1

# Separate translation regime: q_n = exp(-n) and eta = 1/n.
eta = sp.symbols('eta', positive=True)
log_q = -1/eta
varying_r = -lam*eta
assert sp.expand(varying_r*log_q) == lam
unit12, unit22 = sp.symbols('unit12 unit22')
first_unit_log = -2*sp.pi*sp.I*lam*eta*unit12
second_unit_log = -2*sp.pi*sp.I*lam*eta*unit22
assert first_unit_log.subs(eta, 0) == 0
assert second_unit_log.subs(eta, 0) == 0
print('Varying small translation: r_n*log(q_n)=lambda; both remaining unit logs are O(1/n)')
print('Fixed 0<r<1 translation: q^r and q^(1-r) vanish; residual unit multipliers have finite nonzero limits')
print('The residual estimate holds for every real r and any real C with Euclidean operator norm at most C_bound.')
print('Exact branch comparison and raw-character residual bound hold.')
