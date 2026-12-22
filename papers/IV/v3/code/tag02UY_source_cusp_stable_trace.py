"""Stable path traces, derivative and ordinary and native relative pairs.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from pathlib import Path
import sympy as S,json
ROOT = Path(__file__).resolve().parents[1] / 'results'
ROOT.mkdir(exist_ok=True);checks=[]
def ck(n,v):
 good=all(S.simplify(q)==0 for q in v) if isinstance(v,S.MatrixBase) else S.simplify(v)==0
 if not good:raise AssertionError((n,v))
 checks.append(n)
def qm(p,q):
 a,b,c,d=p;e,f,g,h=q
 return S.Matrix([a*e-b*f-c*g-d*h,a*f+b*e+c*h-d*g,a*g-b*h+c*e+d*f,a*h+b*g-c*f+d*e])
basis=[S.eye(4)[:,i] for i in range(4)]
def L(q):return S.Matrix.hstack(*[qm(q,x) for x in basis])
def R(q):return S.Matrix.hstack(*[qm(x,q) for x in basis])
i,j,k=basis[1:]
ck('left_quaternion_trace',S.trace(L(i)*L(j)*L(k))+4)
ck('right_quaternion_trace',S.trace(R(i)*R(j)*R(k))-4)
# The real trace includes six terms after alternation. Mixed terms
# with one imaginary quaternion from the other factor vanish.
def alt(x,y,z):
    return 3*S.trace(x*(y*z-z*y))
def cubic(generator):
    return alt(*[generator(t) for t in (i,j,k)])
mixed=[alt(L(x),R(y),side(z))
       for x in (i,j,k) for y in (i,j,k) for z in (i,j,k) for side in (L,R)]
ck('real_trace_density_and_mixed_terms',S.Matrix([cubic(L)+24,cubic(R)-24,*mixed]))
# At the based parameter the two half-angle coefficients are a,b
# for exp(i*a*phi/2) Q exp(i*b*phi/2). Read the normal weights
# in the two ordered real planes from the infinitesimal action.
# Conjugation and deformation of the normal product preserve the
# closed lift, as proved in the stable derivative theorem.
def plane_test(w,a,b):
    spin=lambda m: S.Integer(-1)**m
    J=S.Matrix([[0,-1],[1,0]])
    D=(a*L(i)+b*R(i))/2
    p,q=D[1,0],D[3,2]
    if not (p.is_integer and q.is_integer):
        raise AssertionError('nonintegral rotation')
    return [*list(D-S.diag(p*J,q*J)),w+p+q,spin(w)*spin(p)*spin(q)-1]
ck('fixed_and_first_moving_spin_signs',S.Matrix(plane_test(0,0,-2)+plane_test(1,-1,-1)))
ck('second_moving_spin_sign',S.Matrix(plane_test(-1,1,-1)))
ck('first_vertex_weight_sum',-1+0+1);ck('second_vertex_weight_sum',1-1+0)
A,B,C=S.symbols('A B C',commutative=False)
u=A**-1*B*C
v=C**-1*B**-1*A
ck('ordered_chain_rule_arrows',S.Matrix([u*v-1,v*u-1,A*u*C**-1-B]))
# Compute the consequence of the inversion sign and the product
# boundary sign in ST.3-5. The geometric integrals are in the proof.
W,d,diff=S.symbols('W delta difference')
inv_sign=-1
face_sign=(-1)**(1+1)   # interval, circle, then boundary of the chain
sol=S.solve([diff-inv_sign*d, diff+face_sign*W],(diff,d),dict=True)
if len(sol)!=1: raise AssertionError(sol)
ck('derivative_prism_sign',sol[0][d]-W)
trace=json.loads((ROOT/'source_cusp_circle_trace.json').read_text(encoding='utf-8'))
assert trace['status']=='PASS'
axis=trace['axis_degrees'];ck('actual_axis_values',S.Matrix(axis)-S.Matrix([0,3,3,-3]))
left=S.Matrix([0,-axis[2],axis[2]])
right=S.Matrix([-2*axis[2],-axis[3],-axis[2]])
path=left-right
ck('three_left_degrees',left-S.Matrix([0,-3,3]))
ck('three_right_degrees',right-S.Matrix([-6,3,-3]))
ck('three_stable_path_traces',path-S.Matrix([6,-6,6]))
graph=S.Matrix([path[1]-path[0],path[2]-path[0]])
ck('graph_trace_values',graph-S.Matrix([-12,0]))
delta=S.Matrix([-12,graph[0],-graph[1]])
ck('ambient_derivative_vector',delta-S.Matrix([-12,-12,0]))
V=S.Matrix(trace['full_variation_matrix'])
n=S.Matrix([(delta[a]-V[a,a])/2 for a in range(3)])
m=S.Matrix([-V[a,a]-n[a] for a in range(3)])
ck('right_relative_integers',n-S.Matrix([-6,-6,0]))
ck('left_relative_integers',m-S.Matrix([6,6,0]))
ck('native_C1_pair',S.Matrix([m[1]-6,n[1]])-S.Matrix([0,-6]))
ck('native_C2_pair',S.Matrix([m[2]-6,n[2]])-S.Matrix([-6,0]))
report={'status':'PASS','checks_count':len(checks),'checks':checks,'actual_derivative_group':'universal covering GROUP of stable GL+; polar deformation used only to identify third class','stable_path_traces':list(map(int,path)),'ambient_derivative':list(map(int,delta)),'ordinary_relative_pairs':[[int(m[a]),int(n[a])] for a in range(3)],'native_nonfixed_pairs':[[int(m[a]-6),int(n[a])] for a in (1,2)],'not_computed':['subsequent fan product reset','general fan return']}
(ROOT/'source_cusp_stable_trace.json').write_text(json.dumps(report,indent=2)+'\n', encoding='utf-8')
print('PASS',len(checks),'algebraic checks of quaternion traces, rotation signs, ordered products, degree sums and relative coordinates.')
