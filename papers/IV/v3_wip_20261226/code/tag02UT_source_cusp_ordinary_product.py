"""Ordinary labelled plumbing, quaternion contractions and the physical circle axis.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs, boundary degrees and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from pathlib import Path
import json
import sympy as S

ROOT = Path(__file__).resolve().parents[1] / 'results'
ROOT.mkdir(exist_ok=True)
checks=[]
def check(name,value):
    if isinstance(value,bool): passed=value
    elif isinstance(value,S.MatrixBase): passed=all(S.trigsimp(S.simplify(x))==0 for x in value)
    else: passed=S.trigsimp(S.simplify(value))==0
    assert passed,name
    checks.append({'name':name,'pass':True})
def qm(p,q):
    w,x,y,z=p; a,b,c,d=q
    return S.Matrix([w*a-x*b-y*c-z*d,w*b+x*a+y*d-z*c,
                     w*c-x*d+y*a+z*b,w*d+x*c-y*b+z*a])
def qc(q): return S.Matrix([q[0],-q[1],-q[2],-q[3]])

a,b,c,kappa,alpha,eta,g=S.symbols('a b c kappa alpha eta g',nonzero=True)
D0=S.diag(eta/alpha,kappa*alpha)
D1=S.diag(kappa/g,g*eta)
D2=S.diag(eta,kappa)
check('C0_actual_ordered_transition',S.Matrix([eta*alpha**-1*a*b,kappa*alpha*b*c])-b*D0*S.Matrix([a,c]))
check('C1_actual_ordered_transition',S.Matrix([kappa*g**-1*a*c,g*eta*b*c])-c*D1*S.Matrix([a,b]))
check('C2_actual_ordered_transition',S.Matrix([eta*a*b,kappa*a*c])-a*D2*S.Matrix([b,c]))
for n,D in enumerate([D0,D1,D2]): check(f'C{n}_determinant_exact',D.det()-kappa*eta)
check('three_tangent_reciprocals',S.Matrix([kappa*(kappa**-1/b)-1/b,eta*(eta**-1/c)-1/c,a**-1-1/a]))

t,theta=S.symbols('t theta',real=True)
AA,BB=S.sin(t),S.cos(t)
p=S.Matrix([AA*S.cos(3*theta),-AA*S.sin(3*theta),BB,0])
p0=S.Matrix([AA,0,BB,0])
H=qm(p,qc(p0))
displayed=S.Matrix([BB**2+AA**2*S.cos(3*theta),-AA**2*S.sin(3*theta),
                    AA*BB*(1-S.cos(3*theta)),AA*BB*S.sin(3*theta)])
check('based_H_expansion',H-displayed)
check('H_unit',qm(H,qc(H))-S.Matrix([1,0,0,0]))
check('H_at_first_end',H.subs(t,0)-S.Matrix([1,0,0,0]))
check('H_at_second_end',H.subs(t,S.pi/2)-S.Matrix([S.cos(3*theta),-S.sin(3*theta),0,0]))
check('H_at_initial_parameter',H.subs(theta,0)-S.Matrix([1,0,0,0]))
check('H_at_final_parameter',H.subs(theta,2*S.pi)-S.Matrix([1,0,0,0]))

x0,y0,x1,y1=S.symbols('x0 y0 x1 y1',real=True)
Q=S.Matrix([x0,y0,x1,y1]) # Q=n0+j*conjugate(n1), not n0+j*n1.
He=H.subs(t,S.pi/2)
C6,S6=S.cos(6*theta),S.sin(6*theta)
check('Tminus_actual_complex_normal_loop',qm(qm(He,Q),qc(He))-S.Matrix([x0,y0,C6*x1+S6*y1,C6*y1-S6*x1]))
check('Tplus_actual_complex_normal_loop',qm(qm(He,Q),He)-S.Matrix([C6*x0+S6*y0,C6*y0-S6*x0,x1,y1]))
i=S.Matrix([0,1,0,0]);j=S.Matrix([0,0,1,0]);k=S.Matrix([0,0,0,1])
nu=qm(qm(H,i),qc(H))
check('axis_first_end',nu.subs(t,0)-i)
check('axis_second_end',nu.subs(t,S.pi/2)-i)
local=[]
for n in range(3):
    pt={t:S.pi/4,theta:(S.pi+2*S.pi*n)/3}
    check(f'minus_i_preimage_{n}',nu.subs(pt)+i)
    # In the oriented (k,j) plane the columns use t=vartheta(s) and theta.
    dt=nu.diff(t).subs(pt)
    dq=nu.diff(theta).subs(pt)
    local.append(S.Matrix([[dt[3],dq[3]],[dt[2],dq[2]]]).det())
    check(f'positive_s_derivative_{n}',nu.diff(t).subs(pt)-4*k)
    check(f'positive_theta_derivative_{n}',nu.diff(theta).subs(pt)-3*j)
check('target_outward_orientation_at_minus_i',S.Matrix.hstack(S.Matrix([-1,0,0]),S.Matrix([0,0,1]),S.Matrix([0,1,0])).det()-1)
check('regular_positive_local_degree_matrix',S.Matrix([det-12 for det in local]))

# At the outward boundary U=j exp(i psi) and H=exp(-3i theta).
# The representation sends ij to the product of the displayed matrices.
psi=S.symbols('psi',real=True)
ii=S.diag(S.I,-S.I)
jj=S.Matrix([[0,-1],[1,0]])
def rep(p):
    return S.eye(2)*p[0]+ii*p[1]+jj*p[2]+ii*jj*p[3]
U=jj*S.diag(S.exp(S.I*psi),S.exp(-S.I*psi))
B=rep(He).applyfunc(lambda v:S.simplify(v.rewrite(S.exp)))
def boundary(g,h):
    return S.simplify(S.trace(g.inv()*g.diff(psi)*h.diff(theta)*h.inv()
                            -g.inv()*g.diff(theta)*h.diff(psi)*h.inv()))
b1=boundary(U,B)
b2=boundary(U*B,U.inv())
check('MC_first_boundary_trace',b1-6)
check('MC_second_boundary_trace',b2-6)
degree_left=S.integrate(b1+b2,(psi,0,2*S.pi),(theta,0,2*S.pi))/(8*S.pi**2)
check('closed_left_factor_degree',degree_left-6)
# The volume determinant has a zero column in the source angle.
R=qc(H)
density=S.Matrix.hstack(R,R.diff(t),R.diff(psi),R.diff(theta)).det()
check('closed_right_factor_degree_rank_two',density)
# In z=x+iy the source Hopf representative is (1+jz)/sqrt(1+|z|^2).
x,y=S.symbols('x y',real=True)
U0=S.Matrix([1,0,x,-y])
hopf=qm(qm(U0,i),qc(U0))/(1+x*x+y*y)
orientation=S.Matrix.hstack(i[1:,0],hopf.diff(x)[1:,0],hopf.diff(y)[1:,0]).subs({x:0,y:0}).det()
check('complex_to_Hopf_curve_orientation',orientation+4)
degree_right=S.integrate(density,(t,0,S.pi/2),(psi,0,2*S.pi),(theta,0,2*S.pi))/(2*S.pi**2)
complex_pair=[int(degree_left),int(degree_right)]
hopf_pair=[int(S.sign(orientation))*n for n in complex_pair]

report={'status':'PASS',
 'checks_count':len(checks),'checks':checks,
 'statement':'02UT','quaternion_coordinate':'Q=n0+j*conjugate(n1)',
 'normal_loops':['diag(1,exp(-6i theta))','diag(exp(-6i theta),1)','diag(1,exp(-6i theta))'],
 'contractions':['H Q H^-1','H Q H','H Q H^-1'],
 'circle_axis':'H i H^-1','axis_degree':sum(int(S.sign(det)) for det in local), 'closed_frame_degrees_complex':complex_pair, 'closed_frame_degrees_Hopf':hopf_pair,
 'axis_domain_orientation':'ds wedge dtheta, each end circle collapsed',
 'axis_target_orientation':'outward sphere in imaginary quaternions',
 'ordinary_product':'periodic, labelled, oriented, based at the reference fibre',
 'not_assigned':['circle-trace correction','common-exterior variation matrix','nonfixed relative integers','arbitrary-fan return']}
(ROOT/'source_cusp_ordinary_product.json').write_text(json.dumps(report,indent=2)+'\n', encoding='utf-8')
print(f'PASS {len(checks)} exact ordinary-plumbing and physical-circle-axis checks; degree +3, no return assigned.')
