"""Source exponents, origin maps and residues in the reduced type III return.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from pathlib import Path
import json
import sympy as S

l=S.symbols('l',integer=True,nonnegative=True)
m=4*l+3;k=3*l+2
exponents={
    'linear_root_term':3*m-4*k,
    'first_source_constant':6*m-6*k,
    'second_source_constant':5*m-6*k,
    'second_source_section_x':2*m-2*k,
    'second_source_section_y':3*m-3*k,
}
assert S.expand(exponents['linear_root_term'])==1
assert S.expand(exponents['first_source_constant'])==6*(l+1)
assert S.expand(exponents['second_source_constant'])==2*l+3
assert S.expand(exponents['second_source_section_x'])==2*l+2
assert S.expand(exponents['second_source_section_y'])==3*l+3
t=S.symbols('t')
x=S.Symbol('x')
discriminants=[16*S.discriminant(f,x) for f in (x**3+t*x+1,x**3+t*x-t)]
assert S.expand(discriminants[0]+16*(4*t**3+27))==0
assert S.expand(discriminants[1]+16*t**2*(4*t+27))==0
s,v,theta,g,c,M=S.symbols('s v theta g C m')
gamma=S.Matrix([g,-c-s-M*v])
delta=S.Matrix([0,1])
o=S.Matrix([-g*s/M,c*s/M+s**2/(2*M)+s*v])
sigma=S.Matrix([g*v,-c*v-M*(v**2-v)/2])
zero=lambda a:all(S.simplify(x)==0 for x in a)
assert zero(o.subs(v,v+1)-o-s*delta)
assert zero(sigma.subs(v,v+1)-sigma-s*delta-gamma)
assert zero(o.subs(s,s+2*M)-o+2*gamma-2*M*delta)
assert zero(sigma.subs(s,s+2*M)-sigma)
F=sigma-o
angular=S.simplify(F.subs(v,v+theta)-F)
assert zero(angular-theta*gamma+M*theta*(theta-1)*delta/2)
assert zero(angular.subs(s,s+2*M)-angular+2*M*theta*delta)
parameter,reference=S.symbols('c_parameter c_reference')
omega=S.Symbol('omega')
cochain=(parameter-reference)*omega/M
assert S.simplify(cochain.subs(parameter,parameter+M)-cochain)==omega
# omega is the logarithm at infinity, s the one at the selected node.
t_c=S.Symbol('t_c')
nu=1/t
q=t-t_c
cap=1-t_c*nu
assert S.cancel(nu*q-cap)==0
assert S.cancel(nu/cap-1/q)==0
assert S.simplify(cap.subs(t_c,-S.Rational(27,4))-1)!=0
assert S.Poly(4*t_c**3+27,t_c).eval(0)==27
assert zero(gamma+S.Matrix([-g,c+s+M*v]))
chi=S.simplify((m+1)/4)
line_square=-2*m
p1=-24*chi
index=S.simplify((12*line_square-p1)/24)
assert chi==l+1
assert index==-3*l-2
assert S.simplify(3+3*m-12*chi)==0
residues=[int(index.subs(l,i))%28 for i in range(28)]
assert sorted(residues)==list(range(28))
physical = S.simplify(-index)
assert physical == 3*l+2
classes = [int(physical.subs(l,i))%28 for i in range(28)]
assert sorted(classes) == list(range(28))
assert all((u + v) % 28 == 0 for u,v in zip(residues,classes))
# Only the starting residue matters after subtracting the first index.
assert 3*19 % 28 == 1
for start in range(28):
    for a in range(28):
        index_l=start+((19*(a-2)-start) % 28)
        assert start <= index_l <= start+27
        assert (3*index_l+2) % 28 == a
    for index_l in range(start,start+28):
        a=(3*index_l+2) % 28
        assert start+((19*(a-2)-start) % 28)==index_l
out={
    'start_residues_tested':28,
    'inverse_pairs_per_direction':28*28,
    'status':'PASS',
    'scope':'Exact source exponents, ordinary-to-cap arrow, outward period, angular deck identities and characteristic arithmetic in 01U3.',
    'physical_character':'V=exp(2*pi*i*zeta_2), positive delta; gamma_out=B^{-1}',
    'ordinary_to_cap_cochain':str(cochain),
    'annular_ratio':str(nu),
    'inverse_cap':str(1/cap),
    'inverse_ordinary':str(S.cancel(nu/cap)),
    'positive_parameter_deck_at_cusp':'V -> (t-t_c)*V',
    'orientation_input':'Positive Thom sign from the page orientation in 01U3.',
    'root_exponents':{a:str(S.expand(b)) for a,b in exponents.items()},
    'source_discriminants':[str(S.factor(x)) for x in discriminants],
    'origins':{'o':[str(x) for x in o],'sigma':[str(x) for x in sigma]},
    'angular_difference':[str(x) for x in angular],
    'chi':str(chi),'line_square':str(line_square),'relative_p1':str(p1),
    'meridian_index':str(index),'physical_index':str(physical),
    'meridian_residues_l_0_through_27':residues,'physical_classes_l_0_through_27':classes,
}
result_root = Path(__file__).resolve().parents[1] / 'results'
result_root.mkdir(parents=True, exist_ok=True)
(result_root / 'reduced_iii_classes.json').write_text(json.dumps(out,indent=2)+'\n', encoding='utf-8')
print(json.dumps(out,indent=2))
