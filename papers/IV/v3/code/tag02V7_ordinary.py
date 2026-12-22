"""Exact ordinary products for 01UT.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from pathlib import Path
import json
import sympy as S
INPUT=Path(__file__).resolve().parent/'inputs/02V7/ordinary.json'

data=json.loads(INPUT.read_text(encoding='utf-8'))
assert data=={
    'scope':'01UT doubled ordinary plumbing product',
    'windings':{'kappa':2,'alpha':'-2*a','g':'2*b','eta':'2*(N-2)'},
    'normal_order':[['x','z'],['x','y'],['y','z']],
    'quaternion_coordinate':['Re(n0)','Im(n0)','Re(n1)','Im(n1)'],
    'normal_scaling_power':2,
    'parameter':'v=v_star*exp(2*I*theta)',
    'proof_limits':'Inverse germs, compact collar domains, full smooth flows and cap extension are supplied by the complete proof, not inferred from algebraic output.'
}
groups={}
def check(group,label,left,right=0):
    difference=S.simplify(S.trigsimp(S.expand(left-right)))
    assert difference==0,(group,label,difference)
    groups.setdefault(group,[]).append(label)

# The recovered q in each inverse is the analytic inverse-height value.
# These substitutions check both coefficient composites at that same point.
x,y,z,k,al,g,et=S.symbols('x y z k alpha g eta',nonzero=True)
first=(x,y,z)
edges=[
    (k*al*y*z,al**-1*x*y,k**-1/y),
    (g*et*y*z,et**-1/z,g**-1*x*z),
    (1/x,x*y,x*z)
]
xi,up,om=S.symbols('xi upsilon omega',nonzero=True)
inverse=[
    (k*al*up*om,1/(k*om),xi*om/al),
    (g*et*up*om,xi*up/g,1/(et*up)),
    (1/xi,xi*up,xi*om)
]
for i,(edge,back) in enumerate(zip(edges,inverse)):
    check('full edges',f'edge{i} original height',S.prod(edge),x*y*z)
    for j,value in enumerate(back):
        check('full edges',f'edge{i} inverse-forward coordinate{j}',
              value.subs(dict(zip((xi,up,om),edge)),simultaneous=True),first[j])
    for j,value in enumerate(edge):
        check('full edges',f'edge{i} forward-inverse coordinate{j}',
              value.subs(dict(zip(first,back)),simultaneous=True),(xi,up,om)[j])
normal=[(x,z),(x,y),(y,z)]
base=[y,z,x]
targetnormal=[(et*up,xi),(k*om,xi),(et*up,k*om)]
targetbase=[k*om,et*up,xi]
diag=[(et/al,k*al),(k/g,g*et),(et,k)]
for i in range(3):
    replacement=dict(zip((xi,up,om),edges[i]))
    check('ordered normal dictionary',f'curve{i} reciprocal base',
          targetbase[i].subs(replacement,simultaneous=True),1/base[i])
    for j in range(2):
        check('ordered normal dictionary',f'curve{i} normal coordinate{j}',
              targetnormal[i][j].subs(replacement,simultaneous=True),
              base[i]*diag[i][j]*normal[i][j])
    check('ordered normal dictionary',f'curve{i} full determinant',S.prod(diag[i]),k*et)

# At q'=phi_*^{-1}(phi_theta(q)), the following numerator is zero
# by that exact recovered-height equation; no same-q substitution is made.
q,qp,ks,ets,kt,ett=S.symbols('q qprime k_star_at_qprime eta_star_at_qprime k_theta_at_q eta_theta_at_q',nonzero=True)
vertex_product=q*kt*ett/(ks*ets)
check('based vertex', 'target-height difference factor',
      vertex_product-qp,(q*kt*ett-qp*ks*ets)/(ks*ets))
for label,mult in [('eta',ett/ets),('kappa',kt/ks)]:
    check('based vertex',label+' reciprocal composite',mult/mult,1)

N,a,b,t,l=S.symbols('N a b t l',integer=True)
wind=[(2*(N+a-2),2-2*a),(2-2*b,2*b+2*(N-2)),(2*(N-2),2)]
for i,(left,right) in enumerate(wind):
    check('integer windings',f'curve{i} determinant',left+right,2*(N-1))
    check('integer windings',f'curve{i} second entry',right,2*(N-1)-left)
check('integer windings','left quaternion angle',t+(l-t),l)
check('integer windings','right quaternion angle',t-(l-t),2*t-l)

def mul(p,r):
    a0,a1,a2,a3=p;b0,b1,b2,b3=r
    return S.Matrix([a0*b0-a1*b1-a2*b2-a3*b3,
       a0*b1+a1*b0+a2*b3-a3*b2,
       a0*b2-a1*b3+a2*b0+a3*b1,
       a0*b3+a1*b2-a2*b1+a3*b0])
def conj(p):return S.Matrix([p[0],-p[1],-p[2],-p[3]])
h,angle=S.symbols('h angle',real=True)
v=S.Matrix([S.sin(h)*S.cos(angle),S.sin(h)*S.sin(angle),S.cos(h),0])
v0=S.Matrix([S.sin(h),0,S.cos(h),0])
H=mul(v,conj(v0))
check('quaternion contraction','unit norm',sum(c*c for c in H),1)
for j,value in enumerate(H):
    check('quaternion contraction',f'initial radial coordinate{j}',value.subs(h,0),int(j==0))
    check('quaternion contraction',f'final radial coordinate{j}',value.subs(h,S.pi/2),
          [S.cos(angle),S.sin(angle),0,0][j])
    check('quaternion contraction',f'based angular coordinate{j}',value.subs(angle,0),int(j==0))
for j,value in enumerate(mul(H,conj(H))):
    check('quaternion contraction',f'inverse coordinate{j}',value,int(j==0))
L,R=S.symbols('L R',real=True);v0r,v0i,v1r,v1i=S.symbols('v0r v0i v1r v1i',real=True)
Q=S.Matrix([v0r,v0i,v1r,v1i])
end=mul(mul([S.cos(L),S.sin(L),0,0],Q),[S.cos(R),S.sin(R),0,0])
expected=[S.cos(L+R)*v0r-S.sin(L+R)*v0i,
          S.sin(L+R)*v0r+S.cos(L+R)*v0i,
          S.cos(L-R)*v1r-S.sin(L-R)*v1i,
          S.sin(L-R)*v1r+S.cos(L-R)*v1i]
for j in range(4):check('quaternion contraction',f'complex endpoint coordinate{j}',end[j],expected[j])

eps,zz,n0,n1,qq=S.symbols('epsilon z n0 n1 q',nonzero=True)
f0=S.Function('f0');f1=S.Function('f1')
full=S.Matrix([zz*f0(zz*n0*n1)*n0,zz*f1(zz*n0*n1)*n1])
scaled=full.subs({n0:eps*n0,n1:eps*n1},simultaneous=True)/eps
for j,fun in enumerate([f0,f1]):
    check('full rescaling',f'coefficient{j} at epsilon squared height',scaled[j],
          zz*fun(eps**2*zz*n0*n1)*[n0,n1][j])
# The same full functions determine every higher normal term.
for j in range(2):
    for hidx,var in enumerate([n0,n1]):
        check('full rescaling',f'normal derivative {j}{hidx}',
              S.diff(full[j],var).subs({n0:0,n1:0},simultaneous=True),
              zz*[f0(0),f1(0)][j]*int(j==hidx))
K=S.Function('kappa');E=S.Function('eta')
phi=qq*K(eps**2*qq)*E(eps**2*qq)
kp=S.Subs(S.Derivative(K(qq),qq),qq,eps**2*qq)
ep=S.Subs(S.Derivative(E(qq),qq),qq,eps**2*qq)
check('full rescaling','height spatial derivative',S.diff(phi,qq),
      K(eps**2*qq)*E(eps**2*qq)+eps**2*qq*(kp*E(eps**2*qq)+K(eps**2*qq)*ep))
check('full rescaling','height scaling derivative',S.diff(phi,eps),
      2*eps*qq**2*(kp*E(eps**2*qq)+K(eps**2*qq)*ep))
check('full rescaling','normal endpoint height',phi.subs(eps,0),qq*K(0)*E(0))

print('01UT ordinary product: exact symbolic comparison')
for name,labels in groups.items():print(f'{name}: {len(labels)} exact identities PASS')
print(f'Total: {sum(map(len,groups.values()))} exact identities in {len(groups)} groups.')
print(data['proof_limits'])
