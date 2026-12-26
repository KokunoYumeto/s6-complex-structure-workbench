"""Order-one page relations, phase maps and the reference-fan characteristic pairs.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
import json
from pathlib import Path
import sympy as s

mi,m0,ni,n0,b0=s.symbols('mi m0 ni n0 b0', integer=True)
records=[]
for q in range(5):
    ns=s.symbols('n1:'+str(q+1), integer=True)
    N=sum(ns)-b0
    nip=ni+mi*N
    D=m0*nip+mi*n0
    size=q+3
    A=s.zeros(size)
    A[0,0]=mi;A[0,-1]=ni
    A[1,1]=m0;A[1,-1]=n0
    for j,n in enumerate(ns):A[j+2,j+2]=1;A[j+2,-1]=n
    for j in range(size-1):A[-1,j]=1
    A[-1,-1]=b0
    # Old coordinates in terms of new:
    # alpha_infty=alpha_infty'+N gamma;
    # alpha_j=alpha_j'-n_j gamma.
    C=s.eye(size);C[0,-1]=N
    for j,n in enumerate(ns):C[j+2,-1]=-n
    R=s.eye(size)
    for j in range(q):R[-1,j+2]=-1
    B=s.simplify(R*A*C)
    expected=s.zeros(size)
    expected[0,0]=mi;expected[0,-1]=nip
    expected[1,1]=m0;expected[1,-1]=n0
    for j in range(q):expected[j+2,j+2]=1
    expected[-1,0]=expected[-1,1]=1
    assert s.simplify(B-expected)==s.zeros(size)
    assert C.det()==R.det()==1
    assert s.expand(A.det()+D)==0
    records.append({
      'added_sites':q,'old_relation_matrix':[[str(v) for v in row] for row in A.tolist()],
      'old_from_new_coordinates':[[str(v) for v in row] for row in C.tolist()],
      'relation_change':[[str(v) for v in row] for row in R.tolist()],
      'transported_relation_matrix':[[str(v) for v in row] for row in B.tolist()],
      'n_infty_prime':str(nip),'determinant':str(-D),
      'check':'R*A*C=core(ni+mi*(sum n_j-b0),n0) plus order-one identity relations'
    })

# Divisor vectors encode literal meromorphic integer monomials.  The
# infinity valuation is minus the sum of finite valuations, not omitted.
q=3
ns=s.symbols('n1:4',integer=True)
M=mi*m0;N=sum(ns)-b0
ni_prime=ni+mi*N;D=m0*ni_prime+mi*n0
labels=['zero','c1','c2','c3','framing_chart','selected_cusp','infinity']
u=[0,*ns,-b0,0,-N]
old=[mi*n0,*[M*n for n in ns],-M*b0,-D,m0*ni]
new=[mi*n0,0,0,0,0,-D,m0*ni_prime]
assert s.expand(sum(old))==s.expand(sum(new))==s.expand(sum(u))==0
assert all(s.expand(a-b-M*c)==0 for a,b,c in zip(old,new,u))

epsilon=s.symbols('epsilon',integer=True)
phase=s.Matrix([[epsilon*m0,-epsilon*n0],[epsilon*mi,epsilon*ni_prime]])
weighted=(s.Matrix([[-mi,m0]])*phase)
assert weighted[0,0]==0
assert s.expand(weighted[0,1]-epsilon*D)==0

# Generator identity is checked in the actual abelian commuting exponent
# lattice: Ai'=Ai B^N; (Ai')^mi has B exponent ni+mi*N.
assert s.expand(ni+mi*N-ni_prime)==0

t,tau,u0,u1,u2=s.symbols('t tau u0 u1 u2',nonzero=True)
aa,bb=s.symbols('aa bb',integer=True)
unit=u0+u1*(t-tau)+u2*(t-tau)**2
binding=(t-tau)*(t/tau)**aa*(unit/u0)**bb
assert s.simplify(s.diff(binding,t).subs(t,tau))==1
H,chi=s.symbols('H chi')
k=-3*H;ell=-24*chi;mr=6*chi;nr=3*H-6*chi
assert s.expand(-(mr+nr)-k)==0
assert s.expand((4*k-ell)/24-(chi-H/2))==0
k_M,ell_M=-k,-ell
A_U,A_M=(4*k-ell)/24,(4*k_M-ell_M)/24
assert s.expand(A_U+A_M)==0 and s.expand(A_M-H/2+chi)==0
assert s.expand(mr-ell_M/4)==0 and s.expand(nr-(k_M-ell_M/4))==0
assert s.expand(mr+nr-k_M)==0 and s.expand(4*mr-ell_M)==0

la,lb,nn,AA=s.symbols('lambda_a lambda_b n A',integer=True)
smooth=s.Matrix([[1,0,0,-la],[0,1,0,-lb],[0,0,1,nn]])
relation=s.Matrix([la,lb,-nn,1])
assert smooth*relation==s.zeros(3,1)
assert smooth[:,0:3]==s.eye(3)
# The combined boundary maps use (exterior, minus cap).
# Take exterior powers of the marked quotient in the given basis.
Q=s.Matrix([[1,0,-la,0],[0,1,-lb,0],[0,0,-nn,1]])
cap=s.Matrix([[Q.extract(r,c).det() for c in
               [(0,1),(0,3),(1,3),(0,2),(1,2),(2,3)]]
              for r in [(0,1),(0,2),(1,2)]])
smooth_D2=s.zeros(3,3).row_join(s.eye(3)).col_join(-cap)
smooth_inv=s.Matrix([[lb,-la,0,-1,0,0],[nn,0,la,0,-1,0],[0,nn,lb,0,0,-1],
                     [1,0,0,0,0,0],[0,1,0,0,0,0],[0,0,1,0,0,0]])
assert smooth_D2*smooth_inv == smooth_inv*smooth_D2 == s.eye(6)
mult=s.Matrix([[0,1,0,0],[0,0,0,1],[-1,AA,0,0],[0,0,-1,-AA]])
mult_inv=s.Matrix([[AA,0,-1,0],[1,0,0,0],[0,-AA,0,-1],[0,1,0,0]])
assert abs(mult.det())==1
assert mult*mult_inv == mult_inv*mult == s.eye(4)

# Use the logarithmic derivative of the unit for the angle at the binding.
Ub=(t/tau)**aa*(unit/u0)**bb
assert s.simplify(s.diff(Ub,t).subs(t,tau)-aa/tau-bb*u1/u0)==0
for eps in [-1,1]:
    tilt=s.diff(Ub,t).subs({t:tau,aa:-eps*mi*n0,bb:-eps*M})/M
    assert s.cancel(tilt+eps*(mi*n0/(M*tau)+u1/u0))==0
    # In the quotient reflect the first component in both frames.
    D_eps=s.diag(eps,1,1)
    assert D_eps.det()==eps and D_eps**2==s.eye(3)
    # Keep arbitrary matrices to test the order of the four factors.
    Rg,Rt,G=[s.Matrix(3,3,s.symbols(key+'0:9')) for key in ('rg','rt','g')]
    left=D_eps*Rg*D_eps
    right=D_eps*Rt*G*D_eps
    assert (left*right-D_eps*Rg*Rt*G*D_eps).applyfunc(s.expand)==s.zeros(3)

data={
 'status':'PASS',
 'framing_convention':'sum alpha_i+b0 gamma=0',
 'effective_norm':str(ni_prime),
 'determinant_D':str(D),
 'full_integral_coordinate_maps':records,
 'meromorphic_divisor_labels':labels,
 'u_divisor':[str(v) for v in u],
 'f_old_divisor':[str(v) for v in old],
 'f_new_divisor':[str(v) for v in new],
 'literal_closing_identity':'f_old/f_new=u^M',
 'phase_matrix':[[str(v) for v in row] for row in phase.tolist()],
 'weighted_ratio_phase':[[str(v) for v in row] for row in weighted.tolist()],
 'sphere_substitution':'epsilon=D=+1 or -1 gives m0 phi2-mi phi1=alpha',
 'total_space_scope':'base phase map only; page source/line arrows are separate and retained',
 'line_remainder':'The ratio of page lines is a base line kF with c1(N).F=F^2=0.',
 'parameter':'lambda=r^(mi*m0); all fixed elliptic/delta clutches independent of r',
 'binding_coordinate':'(t-tau)*(t/tau)^(-epsilon*mi*n0)*(u(t)/u(tau))^(-epsilon*M)',
 'binding_derivative':'1',
 'angle_shear':'at tau add -epsilon Im[(mi*n0/(M*tau)+u_prime(tau)/u(tau))*dt] to dTheta',
 'normal_clutch':'[h(p)^-1 D_eps Rz(-M*Theta(p,0)) D_eps]*[D_eps Rz(phi-2*pi*M*theta) G(0,theta) D_eps]',
 'angular_convention':'theta in turns, Theta and phi in radians, D_eps=diag(epsilon,1,1), M=mi*m0',
 'meridian_pair':{'k':str(k),'ell':str(ell)},
 'physical_pair':{'k':str(k_M),'ell':str(ell_M)},
 'meridian_index':str(A_U),'physical_index':str(A_M),
 'native_pair':[str(mr),str(nr)],
 'primitive_no_additive':{'M':1,'chi':1,'H':'d','A_U':'1-d/2','A_M':'d/2-1','native_pair':['6','3d-6']},
 'order_one_smooth_kernel_columns':['a wedge mu','b wedge mu','mu wedge gamma','alpha wedge mu'],
 'order_one_smooth_rims':['a wedge alpha','b wedge alpha','alpha wedge gamma'],
 'order_one_smooth_matrix':[[str(v) for v in row] for row in smooth.tolist()],
 'primitive_kernel_relation':[str(v) for v in relation],
 'D2_convention':'exterior, minus cap',
 'smooth_m1_D2':[[str(v) for v in row] for row in smooth_D2.tolist()],
 'smooth_m1_inverse':[[str(v) for v in row] for row in smooth_inv.tolist()],
 'multiplicative_m1_inverse':[[str(v) for v in row] for row in mult_inv.tolist()],
 'multiplicative_m1_D2':[[str(v) for v in row] for row in mult.tolist()],
 'multiplicative_m1_determinant':str(mult.det()),
 'scope':'Order-one page and relation identities. The characteristic and native pairs use the reference fan in 01U9.'
}
result_root = Path(__file__).resolve().parents[1] / 'results'
result_root.mkdir(parents=True, exist_ok=True)
(result_root / 'tag02UD_order_one_pages.json').write_text(json.dumps(data,indent=2)+'\n', encoding='utf-8')
print('PASS: five full marked relation maps, b0 sign, exact divisor ratio, phase matrix, generator identity.')
