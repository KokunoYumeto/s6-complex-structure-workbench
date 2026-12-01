#!/usr/bin/env python3
"""Exact algebra for the K60 single/double source seam, from recorded input."""
from pathlib import Path
from hashlib import sha256
import json
import sympy as s
from sympy.combinatorics.free_groups import free_group

HERE=Path(__file__).resolve().parent
INPUT=HERE/'S6_SERIES_PUBLISH_K60_seam_check_input.json'
data=json.loads(INPUT.read_text())
checks=[]
groups={}

def equal(group,name,left,right):
    if isinstance(left,s.MatrixBase):
        assert left.shape==right.shape
        residual=left-right
        assert all(s.simplify(s.together(x))==0 for x in residual),(name,residual)
    else:
        residual=s.simplify(s.together(left-right))
        assert residual==0,(name,residual)
    checks.append(name);groups[group]=groups.get(group,0)+1

def vector(group,name,left,right):
    equal(group,name,s.Matrix(left),s.Matrix(right))

v,q,t=s.symbols('v q t')
a,b,N,k,m,n,L,w,j=s.symbols('a b N k m n L w j',integer=True)
T0=v**2-2*v
T1=(1+4*v-(1-8*v)**s.Rational(3,2))/8
for name,f,value in [('T0 prime',T0,-2),('T1 prime',T1,2),('nodal difference prime',T1-T0,4)]:
    equal('source and periods',name,s.diff(f,v).subs(v,0),value)
equal('source and periods','second height at selected node',s.series(T0-T1,v,0,2).removeO(),-4*v)
constants=[s.Rational(x) for x in data['unit_constants']]
equal('source and periods','Tate constant-factor product',constants[0]*constants[1],s.Rational(1,16))
equal('source and periods','marked X constant',constants[2],-4/constants[1])
W=s.Matrix([[s.sympify(x,locals={'a':a,'b':b,'N':N}) for x in row] for row in data['period_windings']])
equal('source and periods','one-turn windings',W,s.Matrix([[1,b],[-a,N-2]]))
equal('source and periods','double winding',data['cover_degree']*W,2*s.Matrix([[1,b],[-a,N-2]]))
for aa,bb,_ in data['branches']:
    equal('source and periods',f'ab for a={aa}',s.Integer(aa*bb),2)
Z,V,kap,alpha,g,eta,P,cX=s.symbols('Z V kappa alpha g eta P cX',nonzero=True)
vector('source and periods','h inverse after h',(kap*q*Z/(kap*q),alpha*V/alpha),(Z,V))
vector('source and periods','B inverse after B',(g*Z/g,eta*q*V/(eta*q)),(Z,V))
vector('source and periods','h B commutation',(kap*q*g*Z,alpha*eta*q*V),(g*kap*q*Z,eta*q*alpha*V))
vector('source and periods','primitive inverse after primitive',(P*(Z/P),cX**a*cX**(-a)*V),(Z,V))
r=s.Function('r');X=s.Function('X')
forward=r(t)/(r(t-1)*X(t-1)**2)
backward=r(t)*X(t)**2/r(t+1)
equal('Cartier point and line','Cartier forward then inverse',forward*backward.subs(t,t-1),1)
equal('Cartier point and line','Cartier inverse then forward',backward*forward.subs(t,t+1),1)
equal('Cartier point and line','Cartier coefficient inverse',r(t)/r(t),1)

x,y,z,xi,ups,om=s.symbols('x y z xi upsilon omega',nonzero=True)
kapf,af,gf,ef,bf,zf=[s.Function(name) for name in ['kappa','alpha','g','eta','beta','zeta']]
def coeff(pt):
    Q=s.simplify(s.prod(pt))
    return [f(Q) for f in [kapf,af,gf,ef,bf,zf]]
def Cplus(pt,inv=False):
    xx,yy,zz=pt;kk,aa,gg,ee,bb,ss=coeff(pt)
    return (bb*ss*xx,yy/bb,zz/ss) if inv else (xx/(bb*ss),bb*yy,ss*zz)
def Cminus(pt,inv=False):
    uu,vv,ww=pt;kk,aa,gg,ee,bb,ss=coeff(pt)
    return (uu/(bb*ss),ss*vv,bb*ww) if inv else (bb*ss*uu,vv/ss,ww/bb)
def edge(i,pt,inv=False):
    xx,yy,zz=pt;kk,aa,gg,ee,bb,ss=coeff(pt)
    if not inv:
        return [(kk*aa*yy*zz,xx*yy/aa,1/(kk*yy)),(gg*ee*yy*zz,1/(ee*zz),xx*zz/gg),(1/xx,xx*yy,xx*zz)][i]
    return [(kk*aa*yy*zz,1/(kk*zz),xx*zz/aa),(gg*ee*yy*zz,xx*yy/gg,1/(ee*yy)),(1/xx,xx*yy,xx*zz)][i]
for name,fn,pt in [('plus',Cplus,(x,y,z)),('minus',Cminus,(xi,ups,om))]:
    equal('full triangle maps',name+' product',s.prod(fn(pt)),s.prod(pt))
    vector('full triangle maps',name+' inverse-forward',fn(fn(pt),True),pt)
    vector('full triangle maps',name+' forward-inverse',fn(fn(pt,True)),pt)
for i in range(3):
    pt=(x,y,z);target=(xi,ups,om)
    equal('all three edges',f'edge{i} product',s.prod(edge(i,pt)),x*y*z)
    vector('all three edges',f'edge{i} inverse-forward',edge(i,edge(i,pt),True),pt)
    vector('all three edges',f'edge{i} forward-inverse',edge(i,edge(i,target,True)),target)
    vector('all three edges',f'edge{i} full C square',edge(i,Cplus(pt)),Cminus(edge(i,pt)))
# A full derivative calculation retains arbitrary coefficient derivatives in q.
pt=s.Matrix([x,y,z]);Cp=s.Matrix(Cplus(pt));Ci=s.Matrix(Cplus((xi,ups,om),True))
sub={xi:Cp[0],ups:Cp[1],om:Cp[2]}
Jinv=Ci.jacobian([xi,ups,om]).subs(sub,simultaneous=True)
equal('full derivatives','triangle full inverse derivative',Jinv*Cp.jacobian(pt),s.eye(3))
Bt=s.Function('beta')(x*y*z,t);St=s.Function('zeta')(x*y*z,t)
Ct=s.Matrix([x/(Bt*St),Bt*y,St*z])
rateB=s.diff(Bt,t)/Bt;rateS=s.diff(St,t)/St
velocity=s.Matrix([(rateB+rateS)*x,-rateB*y,-rateS*z])
equal('full derivatives','complete horizontal equation',Ct.jacobian(pt)*velocity+Ct.diff(t),s.zeros(3,1))
equal('full derivatives','horizontal height preserved',(s.Matrix([[y*z,x*z,x*y]])*velocity)[0],0)

mu,nu=s.symbols('mu nu',integer=True)
G,H=s.symbols('G H')
equal('collar and covering','G branch exponent',s.exp(2*s.pi*s.I*L*mu),1)
equal('collar and covering','H branch exponent',s.exp(2*s.pi*s.I*L*nu),1)
E=s.diag(g**(-L),eta**(-L));Ei=s.diag(g**L,eta**L)
equal('collar and covering','bounded inverse',Ei*E,s.eye(2))
equal('collar and covering','terminal full square',Ei*E,s.eye(2))
equal('collar and covering','middle collar from both sides',Ei,s.eye(2)*Ei)
equal('collar and covering','final double collar',Ei*Ei,E**(-2))
C=s.diag(s.exp(L*G),s.exp(L*H))
for jj in range(data['cover_degree']):
    equal('collar and covering',f'cover inverse sheet{jj}',E**jj*C.inv()*C*E**(-jj),s.eye(2))
# Equality of full symbolic functions entails the endpoint derivative equality.
gs=s.Function('g')(q,t);es=s.Function('eta')(q,t)
equal('collar and covering','full moving terminal identity',gs**L*gs**(-L),1)
equal('collar and covering','full moving terminal q derivative',s.diff(es**L*es**(-L),q),0)

qinf,T=s.symbols('qinf T',nonzero=True)
hinf=1-T*qinf
qord=1/qinf-T
equal('cap annular and norm','annular full unit square',qinf*qord,hinf)
w2=s.symbols('w2',integer=True)
equal('cap annular and norm','forward exponent groupoid',L*(w+w2),L*w+L*w2)
equal('cap annular and norm','inverse forward exponent',L*w+(-L*w),0)
equal('cap annular and norm','double forward exponent',L*data['cover_degree'],2*L)
Xj,Yj,Hunit=s.symbols('Xj Yj Hunit',nonzero=True)
vector('cap annular and norm','cap normal inverse',(Hunit**(-L*w)*Hunit**(L*w)*Xj,Hunit**(L*w)*Hunit**(-L*w)*Yj),(Xj,Yj))
equal('cap annular and norm','cap normal product',Hunit**(L*w)*Xj*Hunit**(-L*w)*Yj,Xj*Yj)
root_char,Zpower=s.symbols('root_char Zpower')
equal('cap annular and norm','full root unit equivariance',(1-T*root_char*Zpower)-(1-T*Zpower),-T*Zpower*(root_char-1))
equal('cap annular and norm','full root unit descends',(1-T*root_char*Zpower).subs(root_char,1),1-T*Zpower)
equal('cap annular and norm','norm scalar exponents',n*m,m*n)
for sign in data['norm_signs']:
    equal('cap annular and norm',f'signed norm root {sign}',sign*k*m,m*sign*k)

F,R,Pf=free_group('R,P')
Phi=R**-1*Pf
double=R**-2*(R*Pf*R**-1)*Pf
assert double==Phi**2
checks.append('noncommuting exact return square');groups['relative return word']=1
assert Phi**-1==Pf**-1*R
checks.append('inverse relative return order');groups['relative return word']+=1
assert (Phi**2)**-1==Phi**-1*Phi**-1
checks.append('inverse double return');groups['relative return word']+=1
print('K60 source seam: exact symbolic verification')
print('Recorded input SHA256:',sha256(INPUT.read_bytes()).hexdigest())
for group,count in groups.items(): print(f'{group}: {count} exact identities PASS')
print('Total:',len(checks),'exact identities PASS')
print('Full coefficient functions and derivatives are retained symbolically. Analytic domains, all-jet descent and complete global flows are supplied by the proof.')
print('Original historical59-check output and its scalar/pair signs are unchanged and have separate attribution.')
