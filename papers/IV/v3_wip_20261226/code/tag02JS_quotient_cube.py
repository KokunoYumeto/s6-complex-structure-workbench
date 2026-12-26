"""Marked quotient cube with coprime multiplicities, using the split in 02JR.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from pathlib import Path
import json
import sympy as s
A,B,h=s.symbols('A B h',integer=True)
P=4*A+3*B
A1=s.Matrix([[1,0,0,0],[6,0,1,0],[-6,-1,-1,0],[-2,1,0,1]])
A2=s.Matrix([[1,0,0,0],[0,0,-1,0],[-6,1,0,0],[3,0,1,1]])
C1=s.eye(4);C1[2,0]=-1;C1[2,1]=1
C2=s.eye(4);C2[2,0]=1;C2[3,0]=-1
assert A1*A2*C1*C2==s.eye(4)
a1=s.eye(4)[:,2];a2=a1-s.eye(4)[:,3]
ell=[s.Matrix([0,0,-2*A,0]),s.Matrix([0,-B,0,0]),2*A*a1,-B*a2]
r=s.Matrix([-B,2*A-B,2*B-2*A,0])
matrices=[A1,A2,C1,C2]
d=[s.simplify(v+(s.eye(4)-M)*r) for M,v in zip(matrices,ell)]
expected=[s.Matrix([0,P,-P,-2*A-B]),s.Matrix([0,0,-P,2*A+B]),s.zeros(4,1),s.zeros(4,1)]
assert d==expected
# K is dual to the deck generator decreasing forward time by one.
# The matrix below takes new coordinates to old ones.
basis=s.eye(5)
basis[:4,4]=r
Q=[]
alpha=[]
for M,v,e in zip(matrices,d,ell):
    lift=M.row_join(-v).col_join(s.Matrix([[0,0,0,0,1]]))
    old=M.row_join(-e).col_join(s.Matrix([[0,0,0,0,1]]))
    assert s.simplify(old*basis-basis*lift)==s.zeros(5)
    Q.append(lift.extract([0,1,2,4],[0,1,2,4]))
    alpha.append(lift.extract([3],[0,1,2,4]).T)
assert s.simplify(Q[0]*Q[1]*Q[2]*Q[3])==s.eye(4)
assert s.simplify(Q[0]**3)==s.eye(4) and s.simplify(Q[1]**4)==s.eye(4)
G,U,W,K=[s.eye(4)[:,i] for i in range(4)]
eta=[-4*G-W+(P-2*A-B)*K,-3*G+U+(2*A+B)*K,s.zeros(4,1)]
beta=[-s.Rational(2,3)*A*K,-s.Rational(1,2)*B*K,s.zeros(4,1)]
lam=[(-U+W)/3,(-U+W)/2,s.zeros(4,1)]
for i in range(3):
    assert s.simplify(eta[i]+alpha[i]+(Q[i].T-s.eye(4))*U)==s.zeros(4,1)
    assert Q[i].T*beta[i]==beta[i]
for M in Q:
    assert M.det()==1 and M.T*G==G and M.T*K==K
assert alpha[3]==-G
b=[s.simplify(e-z) for e,z in zip(eta,beta)]
assert b[0]==-4*G-W+s.Rational(2,3)*P*K
assert b[1]==-3*G+U+s.Rational(1,2)*P*K
for i in range(3):assert s.simplify((Q[i].T-s.eye(4))*lam[i]-b[i])==s.zeros(4,1)
last=[-Q[3].T*Q[2].T*Q[1].T*eta[0],-Q[3].T*Q[2].T*eta[1],-Q[3].T*eta[2]]
last=[s.simplify(x) for x in last]
assert s.simplify(sum(last,s.zeros(4,1)))==G
assert (Q[3].T-s.eye(4))*W==G

def term(l,z):return s.simplify(3*h*s.Matrix.hstack(l,G,K,z).det())
contributions=[term(l,z) for l,z in zip(lam,b)]
def fourth(segments, matrix):
    start=W
    parts=[]
    for z in segments:
        parts.append(term(start,z))
        start=start+z
    assert s.simplify(start-matrix.T*W)==s.zeros(4,1)
    return parts

forward_parts=fourth(last,Q[3])
assert forward_parts==[-3*h,3*h,0]
contributions.append(sum(forward_parts))
assert contributions==[h,-3*h/2,0,0]
assert sum(contributions)==-h/2
# The inverse mapping-torus convention reverses every collar contribution.
for i in range(3):
    invb=-Q[i].inv().T*b[i]
    assert s.simplify((Q[i].inv().T-s.eye(4))*lam[i]-invb)==s.zeros(4,1)
    assert s.simplify(term(lam[i],invb)+contributions[i])==0
inverse_parts=fourth([-Q[3].inv().T*z for z in reversed(last)],Q[3].inv())
assert inverse_parts==[-t for t in reversed(forward_parts)]
assert inverse_parts==[0,-3*h,3*h]

# The complex orientation uses real-imaginary pairs in each row.
R=s.Matrix(2,2,s.symbols('R:4'))
J=s.Matrix(2,2,s.symbols('J:4'))
period=s.eye(2).row_join(R).col_join(s.zeros(2).row_join(J))
interleaved=period.extract([0,2,1,3],[0,1,2,3])
assert s.expand(interleaved.det()+J.det())==0
chain=s.Matrix.hstack(a1,a2,U,G+U)
assert chain.det()==1
# det(J)>0 in the cusp. Put dt first in the angular integral.
coordinate=[(-1)**3*v for v in contributions]
complex_sign=-chain.det()
parameter_sign=-1                         # K = -d(tau)
circle_sign=(-1)**5                       # dr, dt, G, U, W before d
quotient_sign=complex_sign*parameter_sign*circle_sign
assert quotient_sign==-1
k_M=quotient_sign*sum(coordinate)
ell_M=-2*h                                # normal calculation of 02JR
physical=[k_M,ell_M]
dual=[-v for v in physical]
assert dual==[h/2,2*h]
# The sphere determinant only affects the lower degree terms.
# Check substitutions for the two solution lines, with a free integer.
j=s.symbols('j',integer=True)
for sign in (-1,1):
    values={A:sign+3*j,B:-sign-4*j}
    assert P.subs(values)==sign
    assert [s.simplify(x.subs(values)) for x in contributions]==[h,-3*h/2,0,0]
    assert [v.subs({h:12}) for v in dual]==[6,24]
record=dict(A='l*N0',B='k*N1',P=str(P),positive_period='h=2*k*l',
    integral_parameter_shear=[str(x) for x in r],
    transformed_defects=[[str(x) for x in v] for v in d],
    quotient_matrices=[[[str(x) for x in row] for row in M.tolist()] for M in Q],
    eta=[[str(x) for x in v] for v in eta],beta=[[str(x) for x in v] for v in beta],
    boundary_differences=[[str(x) for x in v] for v in b],
    primitives=[[str(x) for x in v] for v in lam],
    last_segments=[[str(x) for x in v] for v in last],
    raw_contributions=[str(x) for x in contributions],raw_cube='-h/2=-k*l',
    inverse_convention_verified=True,
    last_raw=[str(x) for x in forward_parts],
    last_inverse_raw=[str(x) for x in inverse_parts],
    coordinate_contributions=[str(x) for x in coordinate],
    quotient_sign=int(quotient_sign),
    physical_forward_pair=[str(x) for x in physical],
    dual_forward_pair=[str(x) for x in dual],
    orientation='The deck form K is negative on forward time. After moving dt, the physical cube has the quotient sign. Duality negates the pair on that same base.',
    geometric_scope='For the marked split in 02JR, all positive k and l and either sign of P.')
print(json.dumps(record,indent=2))
result_root = Path(__file__).resolve().parents[1] / 'results'
result_root.mkdir(parents=True, exist_ok=True)
(result_root / 'tag02JS_quotient_cube.json').write_text(json.dumps(record,indent=2)+'\n')
