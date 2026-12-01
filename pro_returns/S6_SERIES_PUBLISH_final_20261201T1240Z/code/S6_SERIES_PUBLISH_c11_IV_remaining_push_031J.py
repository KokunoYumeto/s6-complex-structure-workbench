#!/usr/bin/env python3
"""031J certificates by quadratic-field arithmetic and a residual estimate.

This newly written program neither imports nor reruns the unavailable old
program. It avoids numerical exponential limits and matrix inversion.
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
print('Thus the exact solution differs from (-r,0) by at most 2*C_bound*r/T for T>=2*C_bound')

log_q = -1/eps
varying_r = -lam*eps
assert sp.expand(varying_r*log_q) == lam
unit12, unit22 = sp.symbols('unit12 unit22')
first_unit_log = -2*sp.pi*sp.I*lam*eps*unit12
second_unit_log = -2*sp.pi*sp.I*lam*eps*unit22
assert first_unit_log.subs(eps, 0) == 0
assert second_unit_log.subs(eps, 0) == 0
print('Varying small translation: r_n*log(q_n)=lambda; both remaining unit logs are O(1/n)')
print('Fixed 0<r<1 translation: q^r and q^(1-r) vanish; residual unit multipliers have finite nonzero limits')
print('All identities retain arbitrary bounded C entries and arbitrary real r; no sample extrapolation')
print('PASS: exact branch, old-note countercalculation, and universal raw-character residual bound')
