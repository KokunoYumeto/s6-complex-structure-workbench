#!/usr/bin/env python3
"""Exact exposed K100 coordinate, fan, recurrence and residue verification.

The written proof establishes the full GL(2,Z) range. This program checks its
symbolic identities, exact twelve fan identifications, complete finite residue
domain and sixteen actual primitive witness paths. It does not execute or
reconstruct the unavailable historical fan-algebra program.
"""
from pathlib import Path
from fractions import Fraction
from hashlib import sha256
import json
import math
import sympy as sp

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'agents/continuation12_IV_K100_text'
STEM='S6_SERIES_PUBLISH_IV_K100_'
pre=(OUT/(STEM+'pre_admission.tex')).read_bytes()
assert sha256(pre).hexdigest()=='45a37f0f4787126f287a21b8c45ffabe5a161d38190cd56dee8e15af573b64d0'
assert pre.count(b'\n')==645
predecessor_bytes=(OUT/(STEM+'predecessor.tex')).read_bytes()
assert sha256(predecessor_bytes).hexdigest()=='7211fa4724f0ba0ca2415e2c32c20cc37239d51b8eaf9a0c38d5844dd04d6852'
assert predecessor_bytes==(OUT/(STEM+'after_proposed_K99.tex')).read_bytes()
assert predecessor_bytes.count(b'\n')==645
checks=0
symbols=[]


def require(value):
    global checks
    assert value
    checks+=1


def equal(left,right,name=None):
    entries=list(left-right) if isinstance(left,sp.MatrixBase) else [left-right]
    for value in entries:require(sp.cancel(value)==0)
    if name:symbols.append(name)


def matrix(a):return sp.Matrix(a)


# Full coefficient actions: logarithms are placeholders for the actual based
# holomorphic logarithms of the four units on their source bidisc.
a,b,c,d=sp.symbols('a b c d')
P=matrix([[a,b],[c,d]])
R=P.inv()
L=matrix([[sp.Symbol('log_kappa'),sp.Symbol('log_g')],
              [sp.Symbol('log_alpha'),sp.Symbol('log_eta')]])
equal(R*P,sp.eye(2),'both integral period and character basis inverses')
equal(P*R,sp.eye(2))
equal(P*(R*L*P)*R,L,'full four-unit coefficient matrix and inverse')
Q0=matrix([[1,-1],[0,1]])
Q1=matrix([[1,0],[-1,1]])
for Q in [Q0,Q1]:
    equal((P*Q).inv()*L*(P*Q),Q.inv()*(R*L*P)*Q,
          'elementary change of every full unit exponent')
    equal(Q*(Q.inv()*L*Q)*Q.inv(),L)

# Three Cox overlaps and their actual inverse maps. The original height is
# preserved, so each unit is evaluated at the same (s,q) in both directions.
A,B,C,u,v,w=sp.symbols('A B C u v w',nonzero=True)
E11,E12,E21,E22=sp.symbols('E11 E12 E21 E22',nonzero=True)
cox=[([E11*E21*B*C,E21**-1*A*B,E11**-1/B],
      [E11*E21*v*w,1/(E11*w),u*w/E21]),
     ([E12*E22*B*C,E22**-1/C,E12**-1*A*C],
      [E12*E22*v*w,u*v/E12,1/(E22*v)]),
     ([1/A,A*B,A*C],[1/u,u*v,u*w])]
for index,(forward,backward) in enumerate(cox):
    equal(sp.prod(forward),A*B*C,f'C{index} height and reciprocal chart')
    for x,y in zip(backward,[A,B,C]):
        equal(x.subs(dict(zip([u,v,w],forward)),simultaneous=True),y)
    for x,y in zip(forward,[u,v,w]):
        equal(x.subs(dict(zip([A,B,C],backward)),simultaneous=True),y)
native=[[E11*w,E21*v,u/(E11*E21)],
        [E22*v,E12*w,u/(E12*E22)],[u,v,w]]
for index,(forward,_) in enumerate(cox):
    target=[x.subs(dict(zip([u,v,w],forward)),simultaneous=True) for x in native[index]]
    z0,normal=([B,[A,C]],[C,[A,B]],[A,[B,C]])[index]
    equal(matrix(target),matrix([1/z0,z0*normal[0],z0*normal[1]]),
          f'C{index} full native normal product')

z,n0,n1=sp.symbols('z n0 n1',nonzero=True)
rulings=[([n0/n1,z*n1,n1],[v/w,u*w,w]),
         ([n1/n0,z*n0,n0],[v/w,w,u*w])]
for index,(forward,backward) in enumerate(rulings):
    equal(sp.prod(forward),z*n0*n1,f'ruling {index} common height')
    for x,y in zip(backward,[z,n0,n1]):
        equal(x.subs(dict(zip([u,v,w],forward)),simultaneous=True),y)
    for x,y in zip(forward,[u,v,w]):
        equal(x.subs(dict(zip([z,n0,n1],backward)),simultaneous=True),y)
t=sp.Symbol('t',nonzero=True)
H=matrix([[1,1],[1,-1]])/sp.sqrt(2)
S=H*sp.diag(1,t)*H
equal(S*H*sp.diag(1,1/t)*H,sp.eye(2),'unitary normal-swap path and inverse')
equal(S.subs(t,1),sp.eye(2))
equal(S.subs(t,-1),matrix([[0,1],[1,0]]))
equal(S.det(),t)

# Both OF.13 Cox quaternion products, their raw norm, the physical action,
# and the exact anti-automorphism used for the complex reset.
def quaternion_product(left,right):
    a,b,c,d=left;e,f,g,h=right
    return matrix([a*e-b*f-c*g-d*h,a*f+b*e+c*h-d*g,
                   a*g-b*h+c*e+d*f,a*h+b*g-c*f+d*e])


zr,zi,ar,ai,br,bi=sp.symbols('zr zi ar ai br bi',real=True)
Z=zr+sp.I*zi;cc0=ar+sp.I*ai;cc1=br+sp.I*bi
def complex_pair_quaternion(first,second):
    return matrix([sp.re(first),sp.im(first),sp.re(second),-sp.im(second)])


cox_first=quaternion_product(complex_pair_quaternion(1,Z),
                           complex_pair_quaternion(cc0,sp.conjugate(cc1)))
cox_second=quaternion_product(complex_pair_quaternion(1/Z,1),
    complex_pair_quaternion(Z*cc0,sp.conjugate(Z*cc1)))
equal(cox_first,cox_second,'both full OF.13 Cox quaternion products')
equal((cox_first.T*cox_first)[0],
      (1+zr*zr+zi*zi)*(ar*ar+ai*ai+br*br+bi*bi),'positive raw Hopf norm')
cr,sr=sp.symbols('cos_theta sin_theta',real=True)
physical=complex_pair_quaternion((cr-sp.I*sr)*cc0,
                               sp.conjugate((cr+sp.I*sr)*cc1))
equal(quaternion_product(complex_pair_quaternion(1,Z),physical),
      quaternion_product(cox_first,matrix([cr,-sr,0,0])),
      'full physical right quaternion multiplication')
qa=matrix(sp.symbols('qa0:4'));qb=matrix(sp.symbols('qb0:4'))
reflection=sp.diag(1,1,1,-1)
equal(reflection*quaternion_product(qa,qb),
      quaternion_product(reflection*qb,reflection*qa),'reset anti-automorphism')
equal(reflection*reflection,sp.eye(4))
require(reflection.det()==-1)
require(reflection[1:4,1:4].det()==-1)

# The common-link conjugation followed by the complex reset is an involution
# on the complete native triple; its selected ambient entries follow exactly.
T=matrix([[0,-1,0],[1,2,0],[0,1,1]])
reset=matrix([[0,1,0],[1,0,0],[0,0,1]])
F=reset*T
equal(F,matrix([[1,2,0],[0,-1,0],[0,1,1]]),'full native triple with central coordinate')
equal(F*F,sp.eye(3),'inverse complex-reset recurrence')
mu,nu,index=sp.symbols('mu nu index')
new_mu,new_nu,new_index=F*matrix([mu,nu,index])
old_a=-(mu+nu);old_b=old_a+2*nu
equal(-(new_mu+new_nu),old_a)
equal(-(new_mu+new_nu)+2*new_nu,2*old_a-old_b)
equal(new_index-index,(old_b-old_a)/2)

# Full polynomial solution of the integral prism equations. Positive rho,
# sigma are coprime for the actual canonical fan, with no excluded factors.
rho,sigma=sp.symbols('rho sigma',integer=True,positive=True)
norm=rho*rho+rho*sigma+sigma*sigma
weights=matrix([sigma,rho,-rho-sigma])
D=matrix([rho*(rho+sigma),sigma*(rho+sigma),-rho*sigma])
V=27*D*D.T
delta=(6-27*norm)*D
for j in [1,2]:
    vector=sp.zeros(3,1);vector[j]=weights[j];vector[0]=-weights[0]
    equal(V*vector,sp.zeros(3,1),'full integral variation prism')
    equal((delta.T*vector)[0],0,'full stable-derivative prism')
equal(V,V.T)


def index_value(S):return -4+sp.Rational(3,2)*(S-1)-sp.Rational(27,8)*(S*S-1)


for which,substitution in [(0,{sigma:rho+sigma}),(1,{rho:rho+sigma})]:
    next_norm=norm.subs(substitution,simultaneous=True)
    a=V[which,which];b=delta[which]
    increment=(b-a)/2
    equal(increment,index_value(next_norm)-index_value(norm),
          f'Q{which} exact central increment')
    next_V=V.subs(substitution,simultaneous=True)
    next_delta=delta.subs(substitution,simultaneous=True)
    equal(next_V[2,2],a)
    equal(next_delta[2],2*a-b)
equal(index_value(1),-4)
equal(index_value(3),-28)
equal(V.subs({rho:1,sigma:1})[2,2],27)
equal(delta.subs({rho:1,sigma:1})[2],75)
S0,h=sp.symbols('S0 h',integer=True)
equal(index_value(S0+112)-index_value(S0),-756*S0-42168,
      'exact modulus-112 period')
equal(index_value(2*h+1),-4+3*h-27*h*(h+1)/2,
      'integral odd-norm index polynomial')
equal(index_value(2*h+1)-(h*(h+7)/2-4),-14*h*(h+1))

# Exact twelve-member identical-fan group and literal triangle translations.
I=((1,0),(0,1));rotation=((-1,-1),(1,0));swap=((0,1),(1,0));negative=((-1,0),(0,-1))


def mul(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def inverse(A):
    z=det(A);require(abs(z)==1)
    return ((A[1][1]//z,-A[0][1]//z),(-A[1][0]//z,A[0][0]//z))
def vector(A,v):return tuple(sum(A[i][j]*v[j] for j in range(2)) for i in range(2))


group={I};todo=[I]
while todo:
    current=todo.pop()
    for generator in [rotation,swap,negative]:
        target=mul(current,generator)
        if target not in group:group.add(target);todo.append(target)
group=sorted(group)
require(len(group)==12)


def triangle_class(vertices):
    vertices=sorted(vertices);origin=vertices[0]
    return tuple(sorted((x-origin[0],y-origin[1]) for x,y in vertices))


triangles=[[(0,0),(1,0),(0,1)],[(1,0),(0,1),(1,1)]]
triangle_set=sorted(triangle_class(t) for t in triangles)
for G in group:
    require(mul(G,inverse(G))==I)
    require(sorted(triangle_class([vector(G,v) for v in triangle]) for triangle in triangles)==triangle_set)
    xx,yy=sp.symbols('xx yy')
    vx,vy=vector(inverse(G),(xx,yy))
    equal(vx*vx+vx*vy+vy*vy,xx*xx+xx*yy+yy*yy)


def canonical(P):
    candidates=[]
    for G in group:
        C=mul(P,G)
        if det(C)!=1:continue
        if C[0]==(1,0) and C[1][1]==1:candidates.append((C,G))
        elif C[0][0]>0 and C[0][1]<0:candidates.append((C,G))
    require(len(candidates)==1)
    return candidates[0]


q0=((1,-1),(0,1));q1=((1,0),(-1,1))
def factor(C):
    reverse=[];mat=C
    while mat[0][1]<0:
        p,r=mat[0][0],-mat[0][1]
        require(p>0 and r>0 and math.gcd(p,r)==1)
        which=0 if r>=p else 1
        nxt=mul(mat,inverse([q0,q1][which]))
        require(nxt[0][0]-nxt[0][1]<p+r)
        reverse.append(which);mat=nxt
    require(mat[0]==(1,0) and mat[1][1]==1)
    return mat[1][0],list(reversed(reverse))


def integer(value):
    value=Fraction(value);require(value.denominator==1);return value.numerator


def scalar_index(S):return integer(-4+Fraction(3,2)*(S-1)-Fraction(27,8)*(S*S-1))


states=[]
def path(C):
    j,word=factor(C);current=((1,0),(j,1))
    V=[[27,0,0],[0,0,0],[0,0,0]];derivative=[-21,0,0];value=-4
    first=len(states)
    states.append([list(current[0])+list(current[1]),-1,27,-21,-24,value,
                   [0,1,-1],sum(V,[]),derivative])
    for which in word:
        a,b=V[which][which],derivative[which]
        n=integer(Fraction(b-a,2));value+=n
        current=mul(current,[q0,q1][which])
        p,r=current[0][0],-current[0][1];w=[r,p,-r-p]
        cc=w[2]**2*a;ee=w[2]*(2*a-b)
        V=[[integer(Fraction(cc,w[k]*w[l])) for l in range(3)] for k in range(3)]
        derivative=[integer(Fraction(ee,v)) for v in w]
        S=p*p+p*r+r*r;D=[p*(p+r),r*(p+r),-p*r]
        require(V==[[27*x*y for y in D] for x in D])
        require(derivative==[(6-27*S)*x for x in D])
        require(value==scalar_index(S))
        for k in [1,2]:
            require([V[l][k]*w[k]-V[l][0]*w[0] for l in range(3)]==[0,0,0])
            require(w[k]*derivative[k]-w[0]*derivative[0]==0)
        for k in range(3):
            n_k=integer(Fraction(derivative[k]-V[k][k],2))
            m_k=-V[k][k]-n_k
            require(-(m_k+n_k)==V[k][k] and 2*n_k+V[k][k]==derivative[k])
        states.append([list(current[0])+list(current[1]),which,a,b,n,value,w,sum(V,[]),derivative])
    require(current==C)
    return j,word,[first,len(states)]


def bezout(a,b):
    r0,r1=a,b;s0,s1=1,0;t0,t1=0,1
    while r1:
        q=r0//r1;r0,r1=r1,r0-q*r1;s0,s1=s1,s0-q*s1;t0,t1=t1,t0-q*t1
    require(r0==1 and s0*a+t0*b==1)
    return s0,t0


# Deterministic primitive integer witnesses, chosen by increasing max(x,y),
# then lexicographic (x,y). These are actual integral vectors, not residue lifts.
witness={}
for bound in range(1,14):
    for x in range(bound+1):
        for y in range(bound+1):
            if max(x,y)!=bound or math.gcd(x,y)!=1:continue
            S=x*x+x*y+y*y;value=scalar_index(S)
            witness.setdefault(value%28,(x,y,S,value))
require(sorted(witness)==[0,3,4,5,7,10,11,12,14,17,18,19,21,24,25,26])
witness_rows=[]
for residue,(x,y,S,value) in sorted(witness.items()):
    u,v=bezout(x,y);P=((y,-x),(u,v))
    require(det(P)==1 and vector(inverse(P),(0,1))==(x,y))
    C,G=canonical(P);j,word,state_range=path(C)
    require(mul(C,inverse(G))==P)
    require(value==states[state_range[1]-1][5])
    witness_rows.append([residue,x,y,u,v,S,value,list(P[0])+list(P[1]),
                         list(G[0])+list(G[1]),j,word,state_range])

# This entire finite residue domain is auxiliary verification of the written
# upper bound; the actual witnesses above prove attainment in the full range.
counts={};residues=set();primitive_count=0
for x in range(112):
    for y in range(112):
        if math.gcd(math.gcd(x,y),112)!=1:continue
        primitive_count+=1;S=x*x+x*y+y*y
        require(S%2==1)
        counts[S%112]=counts.get(S%112,0)+1
        residues.add(scalar_index(S)%28)
require(primitive_count==9216)
require(sorted(counts)==list(range(1,112,2)))
require(residues==set(witness))
mod7=[[h,h*h%7,(4*h*h+3)%7] for h in range(7)]
require({row[2] for row in mod7}=={0,3,4,5})
require({r for r in range(28) if r%7 in {0,3,4,5}}==residues)

data={
    'scope': {'source':[6,1],'root_order':2,'norm':1,'seed_pair':[-27,-12],
              'seed_native':[-3,-24,-4],'evidence':'exposed only; no historical execution credit'},
    'symbolic_identity_groups':symbols,
    'fan_group_matrix_rows':[list(G[0])+list(G[1]) for G in group],
    'mod7_rows_schema':['h','h_squared_mod7','index_mod7'],
    'mod7_rows':mod7,
    'residue_domain':{'modulus':112,'range':[0,111],'predicate':'gcd(x,y,112)=1','count':primitive_count},
    'norm_count_rows_schema':['S_mod112','count'],
    'norm_count_rows':[[S,counts[S]] for S in sorted(counts)],
    'witness_rows_schema':['class','x','y','u','v','S','full_integer_index','P_row_major','G_row_major','vertical_j','forward_Q_word','state_range_half_open'],
    'witness_rows':witness_rows,
    'state_rows_schema':['canonical_matrix_row_major','selected_old_curve_minus1_for_seed','old_a','old_b','native_right_increment','full_integer_index','physical_weights','variation_row_major','stable_derivative'],
    'state_rows':states,
    'image':sorted(residues),
    'exact_component_checks':checks,
}


def readable_json(data):
    lines=['{']
    for number,(key,value) in enumerate(data.items()):
        suffix=',' if number+1<len(data) else ''
        if key.endswith('_rows'):
            lines.append('  '+json.dumps(key)+': [')
            lines.extend('    '+json.dumps(row,separators=(',',':'))+(',' if i+1<len(value) else '') for i,row in enumerate(value))
            lines.append('  ]'+suffix)
        else:lines.append('  '+json.dumps(key)+': '+json.dumps(value,ensure_ascii=False)+suffix)
    lines.append('}')
    return '\n'.join(lines)+'\n'


encoded=readable_json(data)
assert json.loads(encoded)==data
(OUT/(STEM+'exposed_algebra.json')).write_text(encoded,newline='\n')
print('K100 exposed exact coordinate/fan algebra: PASS')
print('Guarded pre-admission source: 645 lines; SHA',sha256(pre).hexdigest())
print('Guarded current predecessor: 645 lines; SHA',sha256(predecessor_bytes).hexdigest())
print('Full unit/period matrices, three Cox inverses, native normals, both rulings and inverse normal-swap path: exact.')
print('Both full Cox quaternion products, positive metric, physical multiplication and reset anti-automorphism: exact.')
print('Native triple/reset involution, both polynomial prism recurrences and all index increments: exact.')
print('Identical-fan group: 12 matrices; complete translated triangle pairs and inverse matrices checked.')
print('Complete primitive residue domain:',primitive_count,'pairs modulo 112; norm classes:',len(counts))
print('Actual integral witnesses:',len(witness_rows),'complete directed states:',len(states))
print('Exact component checks:',checks)
print('Image:',','.join(map(str,sorted(residues))))
print('Data SHA256:',sha256(encoded.encode()).hexdigest())
print('Historical e6_order_three_fan_algebra.* is unavailable in the attached tree and both archive catalogs; no execution credit assigned.')
print('One exposed K100 group; no canonical writes, independent-check credit or final-page credit.')
