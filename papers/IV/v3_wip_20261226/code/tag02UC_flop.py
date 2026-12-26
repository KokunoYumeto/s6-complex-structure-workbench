"""Flop and reset frames, their compositions and all sixteen signs in 01U8.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from pathlib import Path
import hashlib
import itertools
import json
import sympy as sp
A=Path(__file__).resolve().parents[1]/'results'
A.mkdir(exist_ok=True)
P='tag02UC_flop_'
checks=[]

def ck(name,value,basis=None):
    values=list(value)if isinstance(value,sp.MatrixBase)else[value]
    for value in values:
        residual=sp.expand(value)
        if basis is not None:residual=basis.reduce(residual)[1]
        assert residual==0,(name,residual)
    checks.append(name)

def qm(p,q):
    a,b,c,d=p;e,f,g,h=q
    return sp.Matrix([a*e-b*f-c*g-d*h,a*f+b*e+c*h-d*g,
                      a*g-b*h+c*e+d*f,a*h+b*g-c*f+d*e])

def qc(p):return sp.Matrix([p[0],-p[1],-p[2],-p[3]])
def J(p):return sp.Matrix([p[0],p[1],p[2],-p[3]])
def norm(p):return sum(x*x for x in p)
def chain(*items):
    value=items[0]
    for item in items[1:]:value=qm(value,item)
    return value

units=[sp.eye(4)[:,i]for i in range(4)]
one,ii,jj,kk=units
ps=sp.symbols('p0:4');qs=sp.symbols('q0:4');ys=sp.symbols('y0:3')
p=sp.Matrix(ps);q=sp.Matrix(qs);y=sp.Matrix([0,*ys]);scale=sp.symbols('scale')
q_ring=sp.groebner([norm(q)-1],*qs,*ys,scale)
L=lambda v:sp.Matrix.hstack(*[qm(v,e)for e in units])
R=lambda v:sp.Matrix.hstack(*[qm(e,v)for e in units])
jm=sp.diag(1,1,1,-1);wm=sp.diag(-1,1,1,1)
ck('J anti-automorphism',J(qm(p,q))-qm(J(q),J(p)))
ck('J involution',J(J(p))-p)
ck('J equals k conjugate(q) k inverse',J(p)-chain(kk,qc(p),qc(kk)))
ck('right multiplication equals J L_Jq J',R(q)-jm*L(J(q))*jm)
ck('left quaternion inverse forward',L(q)*L(qc(q))-sp.eye(4),q_ring)
ck('left quaternion inverse reverse',L(qc(q))*L(q)-sp.eye(4),q_ring)

rc,rs=sp.symbols('rotation_cos rotation_sin')
rotation_ring=sp.groebner([norm(q)-1,rc*rc+rs*rs-1],*qs,rc,rs)
h=sp.eye(5);h[3,3]=rc;h[3,4]=-rs;h[4,3]=rs;h[4,4]=rc
hi=h.T;hpi=sp.diag(1,1,1,-1,-1)
ck('rotation inverse forward',h*hi-sp.eye(5),rotation_ring)
ck('rotation inverse reverse',hi*h-sp.eye(5),rotation_ring)
ck('rotation starts at identity',h.subs({rc:1,rs:0})-sp.eye(5))
ck('rotation ends at J plus negative line',h.subs({rc:-1,rs:0})-hpi)
ck('rotation determinant one',h.det()-1,rotation_ring)
d=sp.diag(L(q),sp.ones(1));di=sp.diag(L(qc(q)),sp.ones(1))
conjugate=h*d*hi;conjugate_inverse=h*di*hi
ck('stabilized conjugation reciprocal forward',conjugate*conjugate_inverse-sp.eye(5),rotation_ring)
ck('stabilized conjugation reciprocal reverse',conjugate_inverse*conjugate-sp.eye(5),rotation_ring)
ck('stabilized conjugation endpoint',hpi*d*hpi-sp.diag(jm*L(q)*jm,sp.ones(1)))

imag=lambda v:sp.Matrix(list(v)[1:])
adj=sp.Matrix.hstack(*[imag(chain(q,e,qc(q)))for e in units[1:]])
adj_inverse=sp.Matrix.hstack(*[imag(chain(qc(q),e,q))for e in units[1:]])
ck('adjoint inverse forward',adj*adj_inverse-sp.eye(3),q_ring)
ck('adjoint inverse reverse',adj_inverse*adj-sp.eye(3),q_ring)
ck('adjoint determinant one',adj.det()-1,q_ring)
z_y=chain(qc(q),y,q)
off=sp.Matrix.hstack(*[imag(qm(z_y,e)-qm(e,z_y))for e in units[1:]],sp.zeros(3,1))
c=sp.eye(7);c[:3,:3]=adj_inverse;c[:3,3:7]=scale*off
ci=sp.eye(7);ci[:3,:3]=adj;ci[:3,3:7]=-scale*adj*off
ck('full seven-dimensional triangular inverse forward',c*ci-sp.eye(7),q_ring)
ck('full seven-dimensional triangular inverse reverse',ci*c-sp.eye(7),q_ring)
xis=sp.symbols('xi0:3');xi=sp.Matrix([0,*xis])
dw=chain(-qm(xi,qc(q)),y,q)+chain(qc(q),y,qm(q,xi))
ck('actual source-to-base derivative commutator',dw-(qm(z_y,xi)-qm(xi,z_y)))
ck('triangular endpoint has zero shear',c.subs(scale,0)-sp.diag(adj_inverse,sp.eye(4)))
n=jm*L(q)*wm;ni=wm*L(qc(q))*jm;n0=jm*wm
ck('second normal block inverse forward',n*ni-sp.eye(4),q_ring)
ck('second normal block inverse reverse',ni*n-sp.eye(4),q_ring)
ck('based second frame equals J Lq J inverse',n*n0.inv()-jm*L(q)*jm)
ck('based second frame reciprocal',n0*ni-jm*L(qc(q))*jm)
ck('base and normal reflection determinant product',sp.det(jm[1:,1:])*sp.det(jm)-1)

def reduce_word(word):
    result=[]
    for letter,exponent in word:
        if result and result[-1]==(letter,-exponent):result.pop()
        else:result.append((letter,exponent))
    return result

def word_check(name,word,expected=()):
    assert reduce_word(word)==list(expected),name
    checks.append(name)

gamma=[('g',1),('C',-1),('ell_at_Tp',-1)]
gamma_inverse=[('ell_at_Tp',1),('C',1),('g',-1)]
word_check('full ambient Gamma inverse forward',gamma+gamma_inverse)
word_check('full ambient Gamma inverse reverse',gamma_inverse+gamma)
ck('ambient degree arithmetic on supplied three degrees',1-(-2)-1-2)
mm,nn,ss=sp.symbols('m n central')
v=sp.Matrix([mm,nn,ss])
directed=lambda v:sp.Matrix([-v[1],v[0]+2*v[1],v[2]+v[1]])
directed_inverse=lambda v:sp.Matrix([v[1]+2*v[0],-v[0],v[2]+v[0]])
reset=lambda v:sp.Matrix([v[0]+2*v[1],-v[1],v[2]+v[1]])
swap=lambda v:sp.Matrix([v[1],v[0],v[2]])
ck('directed integer inverse forward',directed_inverse(directed(v))-v)
ck('directed integer inverse reverse',directed(directed_inverse(v))-v)
ck('reset equals swap after directed map',swap(directed(v))-reset(v))
ck('reset full inverse including central coordinate',reset(reset(v))-v)

zs=sp.symbols('z0:3');ar,ai,br,bi,co,si=sp.symbols('a_real a_imag b_real b_imag middle_cos middle_sin')
z=sp.Matrix([0,*zs]);a=sp.Matrix([ar,ai,0,0]);b=sp.Matrix([br,bi,0,0])
alpha=J(b);beta=J(a)
family_ring=sp.groebner([norm(q)-1,norm(z)-1,norm(a)-1,norm(b)-1,co*co+si*si-1],
                        *qs,*zs,ar,ai,br,bi,co,si)
phase=lambda z:co*one+si*z
phase_inverse=lambda z:co*one-si*z
def second(z,q):return chain(qc(b),z,b),chain(a,q,phase(z),b)
def second_inverse(zp,qp):
    recovered=chain(b,zp,qc(b))
    return recovered,chain(qc(a),qp,qc(b),phase_inverse(recovered))
def first(nu,r):return chain(alpha,nu,qc(alpha)),chain(alpha,phase(nu),r,beta)
def first_inverse(nup,rp):
    recovered=chain(qc(alpha),nup,alpha)
    return recovered,chain(phase_inverse(recovered),qc(alpha),rp,qc(beta))
ck('unit Hopf phase inverse forward',qm(phase(z),phase_inverse(z))-one,family_ring)
ck('unit Hopf phase inverse reverse',qm(phase_inverse(z),phase(z))-one,family_ring)
zp,qp=second(z,q);nup,rp=first(J(z),J(q))
ck('full Cox reset base square',J(zp)-nup,family_ring)
ck('full Cox reset normal square',J(qp)-rp,family_ring)
ck('Cox base stays on unit imaginary sphere',norm(zp)-1,family_ring)
ck('Cox normal stays on unit quaternion sphere',norm(qp)-1,family_ring)
zr,qr=second_inverse(zp,qp)
ck('second product inverse forward base',zr-z,family_ring)
ck('second product inverse forward normal',qr-q,family_ring)
zb,qb=second_inverse(z,q);zf,qf=second(zb,qb)
ck('second product inverse reverse base',zf-z,family_ring)
ck('second product inverse reverse normal',qf-q,family_ring)
nr,rr=first_inverse(nup,rp)
ck('first product inverse forward base',nr-J(z),family_ring)
ck('first product inverse forward normal',rr-J(q),family_ring)
nb,rb=first_inverse(J(z),J(q));nf,rf=first(nb,rb)
ck('first product inverse reverse base',nf-J(z),family_ring)
ck('first product inverse reverse normal',rf-J(q),family_ring)
ck('full inverse reset base square',J(zb)-nb,family_ring)
ck('full inverse reset normal square',J(qb)-rb,family_ring)

parities=[]
sign=lambda value:1 if value%2==0 else -1
for weights in itertools.product([0,1],repeat=4):
    aa0,aa1,cc0,cc1=weights;total=sum(weights)
    sa=sign(aa0-aa1);sb=sign(cc0-cc1);sd=sign(aa0+aa1);se=sign(cc0+cc1);sm=sign(total)
    assert sa*sd==se*sb==sa*sm*sb==sb*sm*sa==1
    parities.append(dict(weights=list(weights),left_sign=sa,middle_sign=sm,right_sign=sb))
    checks.append('Cox endpoint signs for parity '+''.join(map(str,weights)))

radial=sp.symbols('radial',positive=True)
ck('radial collar unit-direction reciprocal',sp.Matrix([radial*x/radial-x for x in zs]))
omega=[('U',1),('f',1),('U',-1)];omega_inverse=[('U',1),('f',-1),('U',-1)]
word_check('whole exterior reset return inverse forward',omega+omega_inverse)
word_check('whole exterior reset return inverse reverse',omega_inverse+omega)
word_check('whole exterior return recovery',[('U',-1)]+omega+[('U',1)],[('f',1)])
source_arrow=[('Psi0',-1),('U',1),('Phi0',1)]
source_inverse=[('Phi0',-1),('U',-1),('Psi0',1)]
word_check('full initial source arrow reciprocal forward',source_arrow+source_inverse)
word_check('full initial source arrow reciprocal reverse',source_inverse+source_arrow)

report=dict(status='PASS',
 checks_count=len(checks),checks=checks,weight_parities=parities,
 algebraic_domains=['arbitrary quaternion anti-automorphism and matrix identities',
 'unit quaternion q; unrestricted imaginary base y and shear scale',
 'rotation cosine/sine with sum of squares one',
 'unit Hopf base z, unit complex coefficients a,b, and unit middle cosine/sine pair',
 'all16 integral-weight residue classes modulo2',
 'integer relative-coordinate identities, hence also central coordinate modulo28',
 'free-group cancellation for explicitly typed frame and return composition words'],
 scope='Formal quaternion, relative-coordinate, matrix and sign identities. See 01U8 for the geometric comparison.')
(A/(P+'algebra.json')).write_text(json.dumps(report,ensure_ascii=False,indent=2,sort_keys=True)+'\n',newline='\n')
print('PASS:',len(checks),'bounded quaternion, matrix, composition, relative-coordinate and Cox-sign identities.')
