"""Derivative at the cap, second Chern number and central integer of 02T7.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
import sympy as s
radius=s.symbols('epsilon_0',positive=True)
matrix=s.diag(radius**-2,-radius**-2)
inverse=s.diag(radius**2,-radius**2)
assert matrix*inverse==inverse*matrix==s.eye(2)
assert matrix.det()==-radius**-4
print('PASS eta=conjugate(xi)/epsilon_0^2; inverse xi=epsilon_0^2 conjugate(eta).')
print('PASS real derivative',matrix,'inverse',inverse,'determinant',matrix.det())
h,u=s.symbols('h u')
product=s.expand((h+6*u)*(-h+2*u))
assert product==-h*h-4*h*u+12*u*u
pairing=product.coeff(h,1).coeff(u,1)
assert pairing==-4
print('PASS full Chern-root product',product,'with h^2=u^2=0 and integral(h*u)=1.')
print('PASS capped c2',pairing)
pair=(pairing,4*pairing+24)
assert pair==(-4,8)
assert s.Rational(4*pair[0]-pair[1],24)==-1
print('Pair',pair,'and central integer -1.')
