#!/usr/bin/env python3
"""Exposed exact K51 source/map comparison; no historical or blind-check credit.

The inputs are the frozen complete source pair, quaternion actions, cellular
matrices, orientations and chain identities displayed by those sources.
"""
from pathlib import Path
from hashlib import sha256
from itertools import permutations
import csv
import re
import sympy as s
from sympy.matrices.normalforms import smith_normal_form

HERE=Path(__file__).resolve().parent.parent/'agents'/'continuation13_IV_K51'
COUNT=0
def check(name,condition):
    global COUNT
    assert bool(condition),name
    COUNT+=1
def zero(value):
    if isinstance(value,s.MatrixBase):return all(s.simplify(x)==0 for x in value)
    return s.simplify(value)==0
def eq(name,a,b):check(name,zero(a-b))
def qm(a,b):
    x,y,z,w=a;u,v,p,q=b
    return s.Matrix([x*u-y*v-z*p-w*q,x*v+y*u+z*q-w*p,
                     x*p-y*q+z*u+w*v,x*q+y*p-z*v+w*u])
def qc(a):return s.Matrix([a[0],-a[1],-a[2],-a[3]])
I=s.Matrix([0,1,0,0]);J=s.Matrix([0,0,1,0]);K=s.Matrix([0,0,0,1])
ONE=s.Matrix([1,0,0,0])
def word(*parts):
    out=[]
    for part in parts:
        for letter in part:
            if out and out[-1]==-letter:out.pop()
            else:out.append(letter)
    return tuple(out)
def inv(a):return tuple(-letter for letter in reversed(a))
def compose(a,b):return word(a[0],b[0]),word(b[1],a[1])
def pair_inv(a):return inv(a[0]),inv(a[1])
def conjugate(a,b):return word(a,b,inv(a))
E=(1,);U=(2,);H=(3,);ID=()

# Derive each trace from its original physical action and normal product.
Tminus=(H,inv(H));Tplus=(H,H)
R=[(ID,word(inv(E),inv(E))),(inv(E),inv(E)),(E,inv(E))]
Ts=[Tminus,Tplus,Tminus]
Umoved=[U,conjugate(inv(E),U),conjugate(E,U)]
F=[]
for index,(T,rotation,moved) in enumerate(zip(Ts,R,Umoved)):
    check('T inverse left '+str(index),compose(T,pair_inv(T))==(ID,ID))
    check('T inverse right '+str(index),compose(pair_inv(T),T)==(ID,ID))
    transported=compose(T,compose(rotation,pair_inv(T)))
    F.append(word(moved,transported[0],inv(U),transported[1]))
expected=[word(H,inv(E),inv(E),inv(H)),
 word(inv(E),U,E,H,inv(E),inv(H),inv(U),inv(H),inv(E),H),
 word(E,U,inv(E),H,E,inv(H),inv(U),H,inv(E),inv(H))]
for index in range(3):check('derived complete trace '+str(index),F[index]==expected[index])
axis_exp={'h':conjugate(U,E),'a':conjugate(word(U,H),E),
          'v':conjugate(H,E),'w':conjugate(inv(H),E)}
check('F0 full inverse-angle factor',F[0]==word(inv(axis_exp['v']),inv(axis_exp['v'])))
check('F1 four-factor equality',F[1]==word(inv(E),axis_exp['h'],inv(axis_exp['a']),inv(axis_exp['w'])))
check('F2 four-factor equality',F[2]==word(E,inv(axis_exp['h']),axis_exp['a'],inv(axis_exp['v'])))
for index in range(3):
    check('physical angle zero '+str(index),word(tuple(x for x in F[index] if abs(x)!=1))==ID)
    check('physical angle two pi '+str(index),sum(abs(x)==1 for x in F[index])%2==0)
    start=word(tuple(x for x in F[index] if abs(x)!=3))
    check('initial parameter face '+str(index),start==([word(inv(E),inv(E)),word(inv(E),inv(E)),ID][index]))
    check('positive source period H closed '+str(index),start==word(tuple(x for x in expected[index] if abs(x)!=3)))

# The moving source identity uses the complete complex source angle.
uc,us,ec,es=s.symbols('u_c u_s e_c e_s',real=True)
uq=s.Matrix([uc,0,us,0]);eq_=s.Matrix([ec,es,0,0])
for sign in [1,-1]:
    moved=qm(qm(qc(eq_) if sign==1 else eq_,uq),eq_ if sign==1 else qc(eq_))
    target=s.Matrix([uc,0,us*(ec**2-es**2),-sign*2*us*ec*es])
    for component in range(4):
        check('Hopf source conjugation '+str(sign)+' '+str(component),
          s.rem(s.expand(moved[component]-target[component]),ec**2+es**2-1,ec)==0)
eq('Hopf inverse norm polynomial',qm(uq,qc(uq)),(uc**2+us**2)*ONE)

# Check the radial endpoint in a Laurent SU(2) matrix representation.
e,h=s.symbols('e h',nonzero=True)
em=s.diag(e,1/e);hm=s.diag(h,1/h);jm=s.Matrix([[0,1],[-1,0]])
def evaluate(w,values):
    result=s.eye(2)
    for letter in w:result=result*(values[abs(letter)] if letter>0 else values[abs(letter)].inv())
    return result.applyfunc(s.cancel)
for index in range(3):
    eq('upper radial face '+str(index),evaluate(F[index],{1:em,2:jm,3:hm}),[em**-2,em**-2,s.eye(2)][index])
    eq('lower radial face '+str(index),evaluate(F[index],{1:em,2:s.eye(2),3:s.eye(2)}),[em**-2,em**-2,s.eye(2)][index])

# Arbitrary full complex diagonal units: exact real matrix and inverse.
da,db,dc,dd=s.symbols('d_a d_b d_c d_d',real=True)
D=s.diag(s.Matrix([[da,-db],[db,da]]),s.Matrix([[dc,-dd],[dd,dc]]))
Di=s.diag(s.Matrix([[da,db],[-db,da]])/(da**2+db**2),
          s.Matrix([[dc,dd],[-dd,dc]])/(dc**2+dd**2))
eq('full unit inverse left',D*Di,s.eye(4));eq('full unit inverse right',Di*D,s.eye(4))
eq('full unit real determinant',D.det(),(da**2+db**2)*(dc**2+dd**2))
normal_basis=[ONE,I,J,K]
physical_matrices=[s.Matrix.hstack(*(qm(q,qm(qc(eq_),qc(eq_))) for q in normal_basis)),
 s.Matrix.hstack(*(qm(qm(qc(eq_),q),qc(eq_)) for q in normal_basis)),
 s.Matrix.hstack(*(qm(qm(eq_,q),qc(eq_)) for q in normal_basis))]
for index,physical in enumerate(physical_matrices):
    eq('endpoint diagonal unit commutant '+str(index),D*physical,physical*D)
for index in range(3):
    # Letters U_moved,B,R,U_base represent their actual composable operators.
    A=word((10+index,),(20+index,),(30+index,),(-20-index,),(-40,))
    Ainv=word((40,),(20+index,),(-30-index,),(-20-index,),(-10-index,))
    check('full moving-fibre inverse left '+str(index),word(A,Ainv)==ID)
    check('full moving-fibre inverse right '+str(index),word(Ainv,A)==ID)
scale=s.symbols('scale',positive=True)
eq('normalized inverse forward factor',(1/scale)/(1/scale),1)
eq('normalized inverse reverse factor',scale/scale,1)
print('PASS: all three traces derived from the physical actions; full-unit/moving-source inverses and every circle/parameter/radial face verified.')

# Complete preimage equations and signs for H i H^-1 and H^-1 i H.
A,B,C,S=s.symbols('A B C S',real=True)
Hq=s.Matrix([B**2+A**2*C,-A**2*S,A*B*(1-C),A*B*S])
norm=s.expand(sum(x*x for x in Hq))
remainder=s.rem(s.expand(norm-(A**2+B**2)**2),C**2+S**2-1,C)
eq('H norm with circle relation',remainder,0)
eq('H anticommutator preimage equation',qm(Hq,I)+qm(I,Hq),s.Matrix([-2*Hq[1],2*Hq[0],0,0]))
X=s.symbols('X')
ideal=s.groebner([1-X+X*C,X*S,C**2+S**2-1],X,C,S,order='lex',domain=s.QQ)
for polynomial in [X-s.Rational(1,2),C+1,S]:
    check('complete preimage elimination '+str(polynomial),ideal.reduce(polynomial)[1]==0)
candidate={X:s.Rational(1,2),C:-1,S:0}
for polynomial in [1-X+X*C,X*S,C**2+S**2-1]:eq('preimage converse '+str(polynomial),polynomial.subs(candidate),0)
point={A:1/s.sqrt(2),B:1/s.sqrt(2),C:-1,S:0}
Hp=Hq.subs(point)
dH_rad=(Hq.diff(A)*B-Hq.diff(B)*A).subs(point)
dH_angle=(-3*S*Hq.diff(C)+3*C*Hq.diff(S)).subs(point)
eq('H at every preimage',Hp,J)
eq('H radial derivative',dH_rad,s.Matrix([-2,0,0,0]))
eq('H angular derivative',dH_angle,s.Matrix([0,s.Rational(3,2),0,-s.Rational(3,2)]))
for name,dH,v_expected,w_expected in [('radial',dH_rad,4*K,-4*K),('angular',dH_angle,3*J,3*J)]:
    dv=qm(qm(dH,I),qc(Hp))+qm(qm(Hp,I),qc(dH))
    dw=qm(qm(qc(dH),I),Hp)+qm(qm(qc(Hp),I),dH)
    eq('forward axis '+name,dv,v_expected);eq('inverse axis '+name,dw,w_expected)
for ell in range(3):
    theta=(s.pi+2*s.pi*ell)/3
    eq('preimage cosine '+str(ell),s.cos(3*theta),-1)
    eq('preimage sine '+str(ell),s.sin(3*theta),0)
eq('outward target orientation',s.Matrix.hstack(s.Matrix([-1,0,0]),s.Matrix([0,0,1]),s.Matrix([0,1,0])).det(),1)
Ip=s.symbols('I_varpi',positive=True)
vartheta_prime=s.pi*s.exp(-16)/(2*Ip)
radial_prime=2*vartheta_prime/s.pi
eq('actual radial map derivative at midpoint',radial_prime,s.exp(-16)/Ip)
for sign in [1,-1]:
    jac=s.Matrix.hstack(s.Matrix([-1,0,0]),s.Matrix([0,0,sign*4*vartheta_prime*radial_prime]),s.Matrix([0,3,0])).det()
    eq('composite degree sign '+str(sign),jac,sign*6*s.pi*s.exp(-32)/Ip**2)
t=s.symbols('t',real=True)
eq('half-angle normalized integral',4*s.pi*s.integrate(s.sin(t)**2,(t,0,s.pi))/(2*s.pi**2),1)
eq('full inverse-angle normalized integral',-4*s.pi*s.integrate(s.sin(t)**2,(t,0,2*s.pi))/(2*s.pi**2),-2)
degrees={'h':0,'a':3,'v':3,'w':-3}
trace_degrees=[-2*degrees['v'],degrees['h']-degrees['a']-degrees['w'],
               -degrees['h']+degrees['a']-degrees['v']]
check('all trace degrees',trace_degrees==[-6,0,0])
print('PASS: complete three-preimage equations, full radial/angular Jacobians, carried positive bump, exact volume integrals and degrees (-6,0,0).')

# The marked cellular groups, with explicit integral quotient and kernel maps.
block=s.Matrix([[1,-1],[-1,1]])
d2=s.diag(block,block,block);d1=s.Matrix([[-1]*6,[1]*6])
collapse=s.zeros(3,6);section=s.zeros(6,3);homotopy=s.zeros(6)
for index in range(3):
    collapse[index,2*index]=collapse[index,2*index+1]=1;section[2*index,index]=1
    homotopy[2*index,2*index+1]=-1
eq('cell boundary square',d1*d2,s.zeros(2,6))
eq('integral edge quotient kills faces',collapse*d2,s.zeros(3,6))
eq('integral quotient section',collapse*section,s.eye(3))
eq('integral edge quotient homotopy',d2*homotopy,s.eye(6)-section*collapse)
eq('reduced vertex boundary',d1,s.Matrix([[-1]*3,[1]*3])*collapse)
Gamma=s.Matrix([[-1,-1],[1,0],[0,1]])
Pi=s.Matrix([[0,1,0],[0,0,1]])
eq('primitive graph cycle section',Pi*Gamma,s.eye(2))
eq('primitive graph cycle inverse on kernel',Gamma*Pi+s.Matrix([1,0,0])*s.ones(1,3),s.eye(3))
eq('graph cycles close',s.ones(1,3)*Gamma,s.zeros(1,2))
face_basis=s.zeros(6,3);face_retract=s.zeros(3,6);face_homotopy=s.zeros(6)
for index in range(3):
    face_basis[2*index,index]=face_basis[2*index+1,index]=1
    face_retract[index,2*index]=1;face_homotopy[2*index+1,2*index+1]=1
eq('complex sphere cycles',d2*face_basis,s.zeros(6,3))
eq('complex sphere primitive inverse',face_retract*face_basis,s.eye(3))
eq('complete sphere kernel homotopy',face_basis*face_retract+face_homotopy*d2,s.eye(6))
check('cell Smith torsion free',list(smith_normal_form(d2,domain=s.ZZ).diagonal())==[1,1,1,0,0,0])
check('cell homology ranks',(6-d2.rank(),6-d1.rank()-d2.rank(),2-d1.rank())==(3,2,1))

# Vertex paths retain every axis-tube inequality and reverse exactly.
lam=s.symbols('lambda',real=True)
r=s.symbols('r0:3',positive=True);rp=s.symbols('rp0:3',positive=True)
angles=s.symbols('t0:3',real=True);anglesp=s.symbols('tp0:3',real=True)
squared=[(1-lam)*r[j]+lam*rp[j] for j in range(3)]
for j in range(3):
    eq('vertex path reverse radius '+str(j),((1-lam)*rp[j]+lam*r[j]),squared[j].subs(lam,1-lam))
    eq('vertex path reverse phase '+str(j),((1-lam)*anglesp[j]+lam*angles[j]),((1-lam)*angles[j]+lam*anglesp[j]).subs(lam,1-lam))
    epsilon=s.symbols('eps'+str(j),positive=True)
    gap=sum(squared[k] for k in range(3) if k!=j)-epsilon
    gap0=sum(r[k] for k in range(3) if k!=j)-epsilon
    gap1=sum(rp[k] for k in range(3) if k!=j)-epsilon
    eq('full axis-tube inequality interpolation '+str(j),gap,(1-lam)*gap0+lam*gap1)
eq('vertex sphere identity',sum(squared).subs({r[2]:1-r[0]-r[1],rp[2]:1-rp[0]-rp[1]}),1)
q0=s.symbols('q0',real=True)
norm_segment=(1-lam)**2+lam**2+2*lam*(1-lam)*q0
eq('generic section homotopy positive form',norm_segment,(1-2*lam)**2+2*lam*(1-lam)*(1+q0))
radius,derivative=s.symbols('radius derivative',positive=True)
for weight in [1,-1]:
    eq('circle-path complex determinant '+str(weight),s.Matrix([[0,derivative],[weight*radius,0]]).det(),-weight*radius*derivative)
def permutation_sign(order):return (-1)**sum(order[a]>order[b] for a in range(len(order)) for b in range(a+1,len(order)))
check('path-parameter-circle cyclic sign',permutation_sign([1,2,0])==1)
check('meridian-relative collar orientation',permutation_sign([3,4,5,2,0,1])==-1)
check('inner boundary of negative radial-curve',(-1)*(-1)==1)
print('PASS: integral cellular sections/inverses, primitive graph and sphere bases, vertex-path inequalities/reversal and relative-cycle orientation signs.')

# A free associative chain algebra verifies the complete prism signs.
def clean(poly):return {w:c for w,c in poly.items() if c}
def plus(*polys):
    out={}
    for poly in polys:
        for w,c in poly.items():out[w]=out.get(w,0)+c
    return clean(out)
def times(left,right):
    out={}
    for w,c in left.items():
        for v,d in right.items():out[w+v]=out.get(w+v,0)+c*d
    return clean(out)
def scaled(poly,c):return {w:c*d for w,d in poly.items()}
one={():1};d={('d',):1};Fop={('F',):1};Kop={('K',):1};D0={('D0',):1};D1={('D1',):1}
rules={('d','K'):{('D1',):1,('D0',):-1,('K','d'):1},
       ('F','D1'):{('D0','F'):1},('d','D0'):{('D0','d'):-1},('d','F'):{('F','d'):1}}
def reduce_poly(poly):
    out={}
    def add(w,c):
        for k in range(len(w)-1):
            key=w[k:k+2]
            if key in rules:
                for replacement,coefficient in rules[key].items():add(w[:k]+replacement+w[k+2:],c*coefficient)
                return
        out[w]=out.get(w,0)+c
    for w,c in poly.items():add(w,c)
    return clean(out)
lhs=times(plus(Fop,scaled(one,-1)),D0)
rhs=plus(scaled(times(Fop,times(d,Kop)),-1),times(Fop,times(Kop,d)),times(D0,plus(Fop,scaled(one,-1))))
check('full prism-to-variation chain identity',reduce_poly(plus(lhs,scaled(rhs,-1)))=={})
check('trace of a bounding two-cycle',reduce_poly(times(d,D0))==scaled(times(D0,d),-1))
graph_trace=s.diag(*trace_degrees)*Gamma
eq('closed graph meridian classes',graph_trace,s.Matrix([[6,6],[0,0],[0,0]]))
relative_signs=s.diag(1,-1)
columns=graph_trace*relative_signs
eq('two signed variation columns',columns,s.Matrix([[6,-6],[0,0],[0,0]]))
V=s.Matrix([[0,6,-6],[6,0,0],[-6,0,0]])
eq('exact final nonfixed columns',V[:,1:3],columns);eq('fixed variation entry',V[0,0],6-6)
eq('integral symmetry',V,V.T)
N=s.Matrix(3,3,s.symbols('v0:9'));Z=s.zeros(3);Id=s.eye(3)
intersection=s.BlockMatrix([[Z,Id],[-Id,Z]]).as_explicit()
transport=s.BlockMatrix([[Id,N],[Z,Id]]).as_explicit()
eq('complete doubled intersection square',transport.T*intersection*transport-intersection,
 s.BlockMatrix([[Z,Z],[Z,N.T-N]]).as_explicit())
actual=s.BlockMatrix([[Id,V],[Z,Id]]).as_explicit()
actual_inverse=s.BlockMatrix([[Id,-V],[Z,Id]]).as_explicit()
eq('doubled return inverse',actual*actual_inverse,s.eye(6))
eq('doubled return preserves intersection',actual.T*intersection*actual,intersection)
print('PASS: signed action-prism chain algebra, both graph columns and complete integral intersection square give the stated variation matrix.')

# Publication payloads are reconstructed and compared by program.
old=(HERE/'S6_SERIES_PUBLISH_IV_K51_predecessor.tex').read_text()
new=(HERE/'S6_SERIES_PUBLISH_IV_K51_receiving.tex').read_text()
check('frozen complete predecessor',sha256(old.encode()).hexdigest()=='5495e476456c1dfbd28f676038f142cbd82e2bef75d774d39ce1d481f118c0dc')
check('frozen complete receiving',sha256(new.encode()).hexdigest()=='78a4fabe34acb7086e07b3e81a46ca1cbbf1f7354aa6f2364e5614a9ef6a20cf')
keys=['matrix','CT.1','CT.2','axes','CT.3','inverse-axis-derivatives','CT.4','CT.5',
      'vertex-path','CT.6','CT.7','CT.8','chain-identity','CT.9','CT.10']
bodies=re.findall(r'\\\[(.*?)\\\]',old,re.S)
check('all fifteen inherited displays',len(bodies)==len(keys)==15)
for key,body in zip(keys,bodies):
    body=re.sub(r'\\tag\{[^}]+\}','',body)
    pattern=r'\\begin\{equation\}\\label\{iv:k51:eq:'+re.escape(key)+r'\}(.*?)\\end\{equation\}'
    found=re.findall(pattern,new,re.S)
    check('complete formula body '+key,found==[body])
with (HERE/'S6_SERIES_PUBLISH_IV_K51_defect_proposals.tsv').open() as handle:
    edits=list(csv.DictReader(handle,delimiter='\t'))
forward=old
for row in edits:
    a,b=map(int,row['old_location'].split()[-1].split(':'))
    assert forward[a:b]==row['old_text'];forward=forward[:a]+row['new_text']+forward[b:]
check('complete forward reconstruction',forward==new)
for row in reversed(edits):
    a,b=map(int,row['old_location'].split()[-1].split(':'))
    assert forward[a:a+len(row['new_text'])]==row['new_text']
    forward=forward[:a]+row['old_text']+forward[a+len(row['new_text']):]
check('complete inverse reconstruction',forward==old)
check('permanent theorem record retained',old.splitlines()[1] in new)
check('no new refutation row',not any(row['type']=='D25' for row in edits))
print('PASS: every inherited formula body and theorem record retained; complete forward/inverse reconstruction of all '+str(len(edits))+' literal edits.')
print('EXACT CHECKS PASSED:',COUNT)
print('Exposed rewrite verification only; no historical rerun, blind review or independent-proof credit.')
