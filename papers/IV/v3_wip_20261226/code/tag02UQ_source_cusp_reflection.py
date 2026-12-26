"""Reflection on the character and fan lattices and the two conjugate positive returns.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from pathlib import Path
import json
import sympy as S
root = Path(__file__).resolve().parents[1] / 'results'
root.mkdir(exist_ok=True)
checks=[]
def check(name,value):
    assert value,name
    checks.append({'name':name,'pass':True})
M=S.Matrix([[-1,0,0],[0,1,0],[1,0,1]])
N=M.T
check('character_involution',M*M==S.eye(3))
check('cone_involution',N*N==S.eye(3))
check('physical_delta_retained',N*S.Matrix([0,1,0])==S.Matrix([0,1,0]))
check('height_retained',(N*S.Matrix(S.symbols('x y h')))[2]==S.symbols('h'))
Z,V,Q,P=S.symbols('Z V Q P',nonzero=True)
arrow=(Q/Z,V,Q)
check('source_arrow_square',S.simplify(Q/(Q/Z)-Z)==0)
# In the theta product t is Q**j for an arbitrary j >= 1.  The common
# factor 1-t cancels from the quotient defining the Cartier section.
t,X,g,q,lam,C=S.symbols('t X g q lam C',nonzero=True)
def paired(x):
    return (1-t*x)*(1-t/x)
def same(lhs,rhs):
    return S.cancel(lhs-rhs)==0
check('inversion_of_each_product_pair',same(paired(1/X),paired(X)))
check('inversion_of_the_leading_factor',same((1-1/X)/(1-X),-1/X))
# At truncation j the Q-shift removes one factor at each end of
# the two strings and introduces one at the other end of each.
edge=(1-Q*t*X)/(1-X)*(1-1/X)/(1-t/X)
check('shift_end_factors',same(edge,-(1-Q*t*X)/(X-t)))
check('shift_multiplier',same(edge.subs(t,0),-1/X))
inv_factor=(-P/Z)/(-1/Z)
check('theta_quotient_under_inversion',same(inv_factor,P))
shift_factor=edge.subs({X:Z/P,t:0})/edge.subs({X:Z,t:0})
check('source_deck_multiplier',same(shift_factor,P))
target_factor=shift_factor.subs(P,1/P)
check('line_factor_cancellation',same(target_factor*inv_factor,1))
def equal_pair(left,right):
    return all(same(a,b) for a,b in zip(left,right,strict=True))
def reflect(z,v):
    return Q/z,v
def deck(z,v,p):
    return Q*z,p*v
def suspend(z,v,u):
    return z/u,lam*q*C*v
check('reindexed_cartier_map',equal_pair(
    deck(1/Z,inv_factor*V,1/P),reflect(Z,V)))
zs,vs=reflect(Z,V)
check('reverse_source_period',equal_pair(
    reflect(*deck(Z,V,P)),(zs/Q,vs/target_factor)))
check('continued_suspension',equal_pair(
    reflect(*suspend(Z,V,g)),suspend(zs,vs,1/g)))
check('inverse_suspension',equal_pair(
    reflect(g*Z,V/(lam*q*C)),(zs/g,vs/(lam*q*C))))
check('both_periods',equal_pair(
    reflect(*suspend(*deck(Z,V,P),g)),suspend(zs/Q,vs/target_factor,1/g)))
e1=(1,0);e2=(0,1);zero=(0,0);one=(1,1)
anti=[(zero,e1,e2),(e1,e2,one)]
main=[(zero,e1,one),(zero,e2,one)]
J=lambda p:(-p[0],p[1])
def normalize(triangle):
    # Translation-independent representative of one triangle orbit.
    candidates=[]
    for v in triangle:
        candidates.append(tuple(sorted((p[0]-v[0],p[1]-v[1]) for p in triangle)))
    return min(candidates)
check('actual_reflected_triangle_orbits',
      set(normalize(tuple(J(p) for p in t)) for t in anti)==set(normalize(t) for t in main))
def edge(v):
    return min(v,(-v[0],-v[1]))
old_edges={edge(e1),edge(e2),edge((1,-1))}
new_edges={edge(J(v)) for v in old_edges}
check('physical_fixed_edge_kept',edge(e2) in new_edges)
check('only_nonfixed_diagonal_replaced',new_edges=={edge(e1),edge(e2),edge((1,1))})
initial=json.loads((root/'source_cusp_characteristic_pair.json').read_text(encoding='utf-8'))
reflected=json.loads((root/'source_cusp_reflected_pair.json').read_text(encoding='utf-8'))
physical=initial['source_physical_A']
check('initial_physical_class',physical==-1)
check('conjugate_physical_class',physical==reflected['A_M'])
check('conjugate_class_and_fixed_edge_coordinates',
      reflected['relative_fixed_edge_coordinates']==[0,-6,physical])
report={'status':'PASS',
 'checks_count':len(checks),'checks':checks,'character_matrix':str(M),'cone_matrix':str(N),
 'source_arrow':'(Z,V,Q)->(Q/Z,V,Q)','physical_delta':'unchanged',
 'return_arrows':['Phi_T=beta alpha','Phi_JT=alpha beta=alpha Phi_T alpha^-1'],
 'specific_fan_class':physical,'oriented_residue':physical%28,
 'scope':('Theta factor identities, full period maps, lattice reflection, and '
          'comparison of the two supplied physical values. The proof in 01UJ '
          'gives the analytic extension and conjugacy. The starting pair is from 02UN.')}
(root/'source_cusp_reflection.json').write_text(json.dumps(report,indent=2)+'\n', encoding='utf-8')
print(f'PASS {len(checks)} factor, map, lattice and class checks. Physical class {physical} modulo 28.')
