"""Weighted shorter loop, finite characters, simultaneous endpoints and reference indices.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from pathlib import Path
from itertools import product
import json
import sympy as S

ROOT = Path(__file__).resolve().parents[1] / 'results'
ROOT.mkdir(exist_ok=True)
a,b,k1,k2,z=S.symbols('a b k1 k2 z')
ee,ff,gg,hh=S.symbols('E11 E12 E21 E22')
# For a contracting suspension, k is obtained from the jump of -G
# and z is the upper right cohomology entry in that basis.
T=S.Matrix([[1,b*(gg*k1-ee*k2),b*(hh*k1-ff*k2),z],
            [0,ee,ff,a*k1],[0,gg,hh,a*k2],[0,0,0,1]])
e1=S.Matrix([1,0,0,0])
expected=S.Matrix([1,b*k2,-b*k1,-z])
# Retain the SL(2) relation by checking the actual linear equations.
assert S.simplify(T.T*expected-e1)==S.zeros(4,1)

# Outward period, positive elliptic marking. In this block k
# represents +G and z is the full integer Z_i. In contracting
# coordinates the arguments of T are therefore -k and -z.
Sg=S.diag(-1,1,1,1)
Tout=Sg*T.subs({k1:-k1,k2:-k2,z:-z})*Sg
assert (Tout-T.subs(a,-a)).applyfunc(S.expand)==S.zeros(4)
assert S.simplify(Tout.T*expected-e1)==S.zeros(4,1)
E=S.Matrix([[ee,ff],[gg,hh]])
R=E.adjugate().T
kcol=S.Matrix([k1,k2])
gcol=S.Matrix([k2,-k1])
Aout=S.eye(4)
Aout[1:3,0]=b*gcol
Aout[1:3,1:3]=R
Aout[3,0]=-z
Aout[3,1:3]=a*kcol.T*R
def sl2zero(entry):
    return S.reduced(S.expand(entry),[ee*hh-ff*gg-1],ee,ff,gg,hh)[1]==0
assert all(sl2zero(d) for d in Tout.T*Aout-S.eye(4))
assert all(sl2zero(d) for d in Aout.T*Tout-S.eye(4))
assert Aout*e1==expected
# Integer lifting and the signed IV*, III pair.
eta,order,P_i,sign=S.symbols('eta order P_i sign',integer=True)
Z=-order-b*eta
cochain=(P_i*S.Matrix([0,0,0,1])-sign*(Aout.subs(z,Z)-S.eye(4))*e1)/b
assert S.simplify(cochain-S.Matrix([0,-sign*k2,sign*k1,(P_i-sign*order)/b-sign*eta]))==S.zeros(4,1)
assert S.simplify(cochain[3].subs({b:6,P_i:4,order:-2,sign:1})-(1-eta))==0
assert S.Rational(4-2,6)==S.Rational(1,3)
# The I2 normalization line has node gluing (1,-1).
line_glue=[S.Integer(1),S.Integer(-1)]
t=[S.Integer(1),S.Integer(-1)]
d=[S.Integer(1),S.Integer(-1)]
for j in range(2):
    assert t[(j+1)%2]*line_glue[j]==line_glue[(j+1)%2]*t[j]
    assert d[j]==line_glue[j]*line_glue[(j+1)%2]*d[(j+1)%2]
LT=S.Matrix([[0,t[1]],[t[0],0]])
DD=S.diag(*d)
assert DD*LT*DD.inv()==-LT

# Each row gives b and root orders as residue-polynomials. z_i records
# chi_i=exp(2*pi*i*z_i/b) on the exact root line.
rows=[
    ('E7 single good IIIstar',2,lambda l,k:[4*l],[1]),
    ('E6 single good IVstar',3,lambda l,k:[3*l],[2]),
    ('OS47 single good III',2,lambda l,k:[4*l],[1]),
    ('OS56 single good III',2,lambda l,k:[4*l],[1]),
    ('OS56 single good IV',3,lambda l,k:[3*l],[2]),
    ('OS50 single I1star',2,lambda l,k:[2],[1]),
    ('E6 joint a1 b6',6,lambda l,k:[3*l,4*k],[2,3]),
    ('E6 joint a2 b3',3,lambda l,k:[3*l,4*k+1],[2,0]),
    ('E6 joint a3 b2',2,lambda l,k:[3*l+2,4*k],[0,1]),
    ('E7 joint a1 b2',2,lambda l,k:[4*l,6*k+1],[1,0]),
    ('OS50 joint a6 b2',2,lambda l,k:[2,6*l+1],[1,0]),
    ('OS50 joint a2 b6',6,lambda l,k:[2,3*(2*l+1)],[3,2]),
]
residue_records=[]
for name,bval,orders,zvals in rows:
    checked=0
    for lval,kval in product(range(1,bval+1),repeat=2):
        ms=orders(lval,kval)
        M=S.prod(ms)
        assert M%bval==0
        for ns in product(range(bval),repeat=len(ms)):
            Ps=[int(M//m)*n for m,n in zip(ms,ns)]
            for epsval in [1,-1]:
                if (sum(Ps)-epsval)%bval:
                    continue
                checked+=1
                assert all((P+epsval*zz)%bval==0 for P,zz in zip(Ps,zvals)),(name,ms,ns,epsval,Ps)
    assert checked>0
    residue_records.append(dict(row=name,b=bval,characters=zvals,checked_residue_tuples=checked,
                                relation='P_i + epsilon z_i = 0 mod b'))

M,B,eps,v,U,C,Gamma,j=S.symbols('M B eps v U C Gamma j',integer=True)
tau=S.Matrix([eps*Gamma/B,(U+eps*C-eps*M*v)/B])
sigma=S.Matrix([eps*Gamma*v,v*(U+eps*C)-eps*M*(v*v-v)/2])
alpha=eps*M*(B-1)/(2*B**2)
tau_closed=tau+S.Matrix([0,alpha])
assert S.simplify(sigma.subs(v,v+1/B)-sigma-tau_closed)==S.zeros(2,1)
norm=S.Matrix([S.summation(tau_closed[i].subs(v,v+j/B),(j,0,B-1)) for i in range(2)])
assert S.simplify(norm-B*tau)==S.zeros(2,1)

# Exact polynomial verification of every nonempty canonical branch.
from scalar_catalogue import catalogue
ll,kk=S.symbols('l k',integer=True,nonnegative=True)
loc={'l':ll,'k':kk}
polynomial_rows=[]
for row in catalogue():
    if row['empty']:
        continue
    bv=row['b']
    mv=S.sympify(row['M'],locals=loc)
    hv=S.sympify(row['H'],locals=loc)
    cv=S.sympify(row['chi'],locals=loc)
    values={'M_over_b':S.expand(mv/bv),'k_w':S.expand(-3*hv/bv),
            'ell_w':S.expand(-24*cv/bv),'A_w':S.expand((cv-hv/2)/bv)}
    for name,value in values.items():
        assert S.Poly(value,ll,kk).domain.is_ZZ,(row['id'],name,value)
    assert S.expand(4*values['k_w']-values['ell_w']-24*values['A_w'])==0
    # The reference pair is first computed on the meridian-one line.
    # The physical pair and index on the same oriented base have opposite signs.
    values.update(k_M_w=-values['k_w'],ell_M_w=-values['ell_w'],A_M_w=-values['A_w'])
    for key in ('k','ell','A'):
        values[key+'_U_w']=values.pop(key+'_w')
    assert S.expand(4*values['k_M_w']-values['ell_M_w']-24*values['A_M_w'])==0
    polynomial_rows.append(dict(id=row['id'],profile=row['profile'],a=row['a'],b=bv,
                                **{name:str(value) for name,value in values.items()}))
assert len(polynomial_rows)==30

data=dict(status='PASS: exact algebra and finite residues',
          weighted_T=[[str(q) for q in T.row(i)] for i in range(4)],
          homology_gamma_column=[str(q) for q in expected],
          outward_T=[[str(q) for q in Tout.row(i)] for i in range(4)],
          outward_A=[[str(q) for q in Aout.row(i)] for i in range(4)],
          outward_cochain=[str(S.simplify(q)) for q in cochain],
          period_convention='weighted_T is contracting. For outward_T use the jump of +G and z = -ord(rho) - b eta.',
          ivstar_iii=dict(orders=[3,4],norms=[1,-1],P_infty=4,Z_infty='2-6*eta',
                         outward_last='1-eta',opposite_column_residue='1/3'),
          I2_line_gluing=[1,-1],I2_translation_frame=[1,-1],I2_deck_frame=[1,-1],I2_commutator=-1,
          rows=residue_records,catalogue_polynomial_rows=polynomial_rows,
          cusp_tau=[str(q) for q in tau],endpoint_constant=str(alpha),
          closed_origin=[str(q) for q in sigma],
          identities=['T^t (1,bk2,-bk1,-z)^t=e1','outward transport and its full signed annular cochain',
                      'D L_G D^-1=-L_G on the marked I2 normalization',
                      'all periodic finite-cap character congruences','sigma(v+1/b)-sigma(v)=tau+alpha delta',
                      'exact b-step norm equals the prescribed one-gamma endpoint',
                      'integral M/b and the meridian and physical characteristic polynomials in all 30 nonempty branches'])
(ROOT/'weighted_shorter_loop.json').write_text(json.dumps(data,indent=2)+'\n', encoding='utf-8')
print('PASS:', '; '.join(data['identities']))
for row in residue_records: print(row)
for row in polynomial_rows: print(row)
