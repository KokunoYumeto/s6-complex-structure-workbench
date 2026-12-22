"""Row 49, shorter parameter, cyclic norm, initial pair and cocharacter comparison.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from pathlib import Path
import sympy as S
import json

ROOT = Path(__file__).resolve().parents[1] / 'results'
ROOT.mkdir(exist_ok=True)
I=S.eye(4)
TA=S.Matrix([[1,-3,-3,-1],[0,-2,-3,-1],[0,1,1,0],[0,0,0,1]])
TB=S.Matrix([[1,0,0,0],[0,1,1,0],[0,-1,0,0],[0,0,0,1]])
TC=S.Matrix([[1,0,3,1],[0,1,2,1],[0,0,1,0],[0,0,0,1]])
A,B,C=[T.inv().T for T in (TA,TB,TC)]
assert TA*TB*TC==I and A*B*C==I
gamma,u_hom,w,delta=[I[:,i] for i in range(4)]
# Paper III, 02S2. The displayed cohomology u has dual period -u in the positive Tate marking.
# This is checked, rather than dropped: C sends gamma by -3w-delta and
# the physical u=-u_hom by +2w+delta, as in 01UE.
u=-u_hom
assert (C-I)*gamma==-3*w-delta
assert (C-I)*u==2*w+delta
K=3*u+2*gamma
H=-u-gamma
assert (C-I)*K==delta
n,k,v,D1,D2=S.symbols('n k v D1 D2',integer=True)
m=3*k
sigma=n*v*S.Matrix([D1,D2])+S.Matrix([0,n*m*v*(v-1)])
step=S.Rational(1,3)
tau=n*S.Matrix([D1,D2+2*m*v])/3
alpha=-2*n*m/9
assert S.simplify(sigma.subs(v,v+step)-sigma-tau-S.Matrix([0,alpha]))==S.zeros(2,1)
norm=sum((tau.subs(v,v+j*step)+S.Matrix([0,alpha]) for j in range(3)),S.zeros(2,1))
assert S.simplify(norm-n*S.Matrix([D1,D2+2*m*v]))==S.zeros(2,1)
u1,u2,gamma1,gamma2,Rlog,slog=S.symbols('u1 u2 gamma1 gamma2 Rlog slog')
u_log=S.Matrix([u1,u2]); gamma_log=S.Matrix([gamma1,gamma2]); delta_log=S.Matrix([0,1])
lift_log=(-gamma_log+m*v*delta_log-Rlog*delta_log)/3
g0_log=(-n*slog-2*n*Rlog)/3
bounded_log=n*u_log-2*n*lift_log+(2*n*k*v+g0_log)*delta_log
assert S.simplify(bounded_log-n*(3*u_log+2*gamma_log-slog*delta_log)/3)==S.zeros(2,1)
p=(-n*delta-n*(A-I)*K)/3
q=-n*(B-I)*K/3
assert p==n*w and q==-n*(u_hom+w)
assert p+A*q==S.zeros(4,1)
assert q==(B-I)*(n*u_hom)
assert k*(I+A+A**2)*p==-n*k*delta
assert -n*delta-3*p==n*(A-I)*K
assert -3*q==n*(B-I)*K
# Literal component graph defects, with j=0,1 as parity representatives.
ceilhalf=lambda j:(j+1)//2
component=[]
for j in [0,1]:
 forward=ceilhalf(j)-ceilhalf(j+1)
 triple=ceilhalf(j)-ceilhalf(j+3)
 inverse_B=ceilhalf(j)+1-ceilhalf(j+3)
 assert inverse_B-triple==1
 component.append(dict(parity=j,U=forward,U_cubed=triple,B_inverse=inverse_B,rho=1))
assert [a['U'] for a in component]==[-1,0]
assert [a['U_cubed'] for a in component]==[-2,-1]
e,j=S.symbols('e j',integer=True)
rho_cusp=1-3*e
g_cusp=S.expand((-n-2*n*rho_cusp)/3)
assert S.expand(g_cusp-2*n*e)==-n
root_e=m*(S.Rational(1,3)+j)
rho_cap=S.cancel(-3*root_e/m)
assert S.expand(rho_cap)==-1-3*j
root_g=S.expand(m*(n-2*n*rho_cap)/3)
assert S.expand(root_g-2*n*root_e)==m*n/3
assert S.expand((n+2*n)/3)==n
assert 3*alpha==-2*n*k
# All parameter phases in the third iterate are literal integer periods.
norm_phase=2*n*k*sum([S.Rational(0),S.Rational(1,3),S.Rational(2,3)])+3*alpha
assert S.simplify(norm_phase)==0
# The vertical formula uses the physical parameter orientation of 01UE.
h = S.symbols('h', integer=True)
vertical=-k*(h-1)**2
assert vertical.subs(h,1)==0 and vertical.subs(h,0)==-k
# The following polynomial on the cocharacter norm is a comparison
# in 02VM. In particular S=1 cannot distinguish these two answers.
Sfan=S.symbols('S',integer=True)
short_k,short_ell=-2*k,-8*k
assert 3*short_k==-6*k and 3*short_ell==-24*k
short_A=S.simplify((4*short_k-short_ell)/24)
assert short_A==0
fan=S.factor(short_ell*(Sfan-1)/8-short_k*(Sfan**2-1)/8)
assert fan.subs(Sfan,1)==0
assert fan==k*(Sfan-3)*(Sfan-1)/4
odd_integer_form=S.factor(fan.subs(Sfan,2*j+1))
assert odd_integer_form==j*k*(j-1)
witnesses=[]
for a,b in [(0,1),(1,4),(1,3),(3,14),(1,6),(2,5),(1,10),(3,7)]:
 r0,s0,gcd=S.gcdex(a,b)
 assert gcd==1 and a*r0+b*s0==1
 basis=S.Matrix([[b,-a],[r0,s0]])
 assert basis.det()==1 and basis*S.Matrix([a,b])==S.Matrix([0,1])
 norm_value=a*a-a*b+b*b
 value=int(fan.subs({k:1,Sfan:norm_value}))%28
 witnesses.append(dict(a=a,b=b,S=norm_value,value=value,
                       basis=[[int(z) for z in basis.row(i)] for i in range(2)]))
upper=sorted({int(fan.subs({k:1,Sfan:s}))%28 for s in range(1,113,2)})
assert sorted({z['value'] for z in witnesses})==upper
assert int(fan.subs({k:1,Sfan:13}))%28==2
all_k_range=sorted({int(fan.subs({k:kk,Sfan:ss}))%28 for kk in range(1,29) for ss in range(1,113,2)})
assert all_k_range==list(range(0,28,2))
def mat(M):return [[str(S.simplify(x)) for x in M.row(i)] for i in range(M.rows)]
data=dict(status='PASS: endpoint algebra and comparison polynomial',
          A=mat(A),B=mat(B),C=mat(C),K=mat(K),H=mat(H),
          K_jumps={name:mat((D-I)*K) for name,D in [('A',A),('B',B),('C',C)]},
          integral_primitive={'finite':mat(p),'ordinary_II':mat(q),'finite_norm':mat(-n*k*delta)},
          component_defects=component,rho_cusp=str(rho_cusp),rho_cap=str(rho_cap),
          root_cap_residual_power=str(S.factor(root_g-2*n*root_e)),
          sigma=mat(sigma),tau=mat(tau),alpha=str(alpha),norm=mat(norm),
          retained_unit_logarithmic_cancellation=mat(bounded_log),
          closing_arrow='X_(zeta3 r) -> X_r; the forward deck is its inverse',
          norm_parameter_phase=str(norm_phase),
          meridian_pair=[str(short_k),str(short_ell)],meridian_index=str(short_A),
          physical_pair=[str(-short_k),str(-short_ell)],physical_index=str(-short_A),
          comparison_polynomial=str(fan),integer_odd_S_form=str(odd_integer_form),
          k1_polynomial_residues=upper,k1_primitive_vectors=witnesses,
          all_k_polynomial_residues=all_k_range,
          scope='The norm polynomial is evaluated only for comparison. The physical negative fan has class -k by 01UE.',
          positive_fan_index=0, negative_fan_class=str(-k))
(ROOT/'os49_shorter_loop.json').write_text(json.dumps(data,indent=2)+'\n', encoding='utf-8')
print(json.dumps(data,indent=2))
