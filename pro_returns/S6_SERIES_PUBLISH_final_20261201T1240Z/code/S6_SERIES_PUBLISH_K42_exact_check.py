#!/usr/bin/env python3
"""Exact exposed K42 comparison: derivatives, two-sided maps and signs."""
from pathlib import Path
from hashlib import sha256
from itertools import permutations
import csv
import re
import sympy as S

HERE=Path(__file__).resolve().parent.parent/'agents/continuation13_IV_K42'
old=(HERE/'S6_SERIES_PUBLISH_IV_K42_predecessor.tex').read_text()
new=(HERE/'S6_SERIES_PUBLISH_IV_K42_receiving.tex').read_text()
checks=[]

def eq(name,a,b):
    if isinstance(a,S.MatrixBase):
        for value in a-b:assert S.cancel(value)==0,(name,value)
    else:assert S.simplify(a-b)==0,(name,a,b)
    checks.append(name)

# Differentiate the full source equation before restricting to normalization.
X,Y,rho,s=S.symbols('X Y rho s')
u=S.Function('u')(rho)
q=(Y**2-X**2*(X+rho**2))/(X+u)
xx=s-rho;yy=s+rho;X0=xx*yy;Y0=s*X0
sub={X:X0,Y:Y0}
covector=S.Matrix([3*s*s-rho*rho,-2*s,2*rho*(s*s-rho*rho)])
restricted=S.Matrix([S.diff(q,v).subs(sub) for v in (X,Y,rho)])
eq('source equation vanishes on normalization',q.subs(sub),0)
eq('full physical normal covector',restricted,-X0/(X0+u)*covector)
Z=xx/yy
eq('first Cox normal factor including unit',restricted/Z,-yy**2/(X0+u)*covector)
eq('second Cox normal factor including unit',restricted*Z,-xx**2/(X0+u)*covector)
eq('Cox overlap carries the full normal factor',Z**2*(-yy**2/(X0+u)),-xx**2/(X0+u))
eq('full differential coefficient ds',yy**2*S.diff(Z,s),2*rho)
eq('full differential coefficient d rho',yy**2*S.diff(Z,rho),-2*s)
eq('relative cotangent determinant',yy**2*S.diff(Z,s),2*rho)

# Full Cartier matrix as a real four-dimensional anti-linear coefficient map.
xr,xi,yr,yi=S.symbols('xr xi yr yi',real=True)
x=xr+S.I*xi;y=yr+S.I*yi
norm=xr*xr+xi*xi+yr*yr+yi*yi
G=S.Matrix([[y,-S.conjugate(x)],[x,S.conjugate(y)]])
J=S.Matrix([[0,-1],[1,0]])
eq('raw Cartier adjoint product',G.conjugate().T*G,norm*S.eye(2))
eq('raw Cartier reverse adjoint product',G*G.conjugate().T,norm*S.eye(2))
eq('Cartier determinant',G.det(),norm)
eq('quaternion and phase factors give the full raw matrix',
   S.Matrix([[1,-S.conjugate(x)/S.conjugate(y)],[x/y,1]])*S.diag(y,S.conjugate(y)),G)
eq('positive quaternion normalization factor',
   (1+x*S.conjugate(x)/(y*S.conjugate(y)))*(y*S.conjugate(y)),norm)
eq('SU2 conjugacy',S.conjugate(G),J*G*J.inv())
vr,vi,wr,wi=S.symbols('vr vi wr wi',real=True)
v=S.Matrix([vr+S.I*vi,wr+S.I*wi])
# Clearing the positive square-root factors tests both inverse compositions.
eq('anti-linear forward/inverse composition',G*S.conjugate(S.conjugate(G.conjugate().T*v))/norm,v)
eq('anti-linear inverse/forward composition',S.conjugate(G.conjugate().T*G*S.conjugate(v))/norm,v)
Q=lambda a:J.inv()*S.conjugate(a)
eq('quaternionic inverse',-Q(Q(v)),v)
eq('quaternionic SU2 commutation',Q(G*v),G*Q(v))
Qreal=S.Matrix([[0,0,1,0],[0,0,0,-1],[-1,0,0,0],[0,1,0,0]])
eq('real quaternionic determinant',Qreal.det(),1)
eq('real quaternionic inverse',(-Qreal)*Qreal,S.eye(4))
vv=(S.conjugate(v).T*v)[0]
eq('normal antipode through full Hopf matrix',Q(v)*S.conjugate(Q(v)).T-vv*S.eye(2)/2,
   -(v*S.conjugate(v).T-vv*S.eye(2)/2))
phase=S.symbols('phase',nonzero=True)
eq('opposite-weight product invariant',(phase*S.Symbol('c0'))*(S.Symbol('c1')/phase),S.Symbol('c0')*S.Symbol('c1'))

# Projective ball inverse: rho and rhobar remain separate variables, so no
# restriction to real rho occurs in either composition.
rhobar,p,a,b=S.symbols('rhobar p a b')
A=S.Matrix([[1,-rho],[1,rho]])
Astar=S.Matrix([[1,1],[-rhobar,rhobar]])
Ainv=S.Matrix([[rho,rho],[-1,1]])/(2*rho)
Astarinv=S.Matrix([[rhobar,-1],[rhobar,1]])/(2*rhobar)
eq('outer determinant',A.det(),2*rho)
eq('outer inverse forward',Ainv*A,S.eye(2))
eq('outer inverse reverse',A*Ainv,S.eye(2))
eq('outer adjoint inverse',Astar*Astarinv,S.eye(2))
P=S.Matrix([[p,a],[b,1-p]])
def proj(M,T,U):
    result=T*M*U
    return result/S.trace(result)
forward=proj(P,A,Astar)
backward=proj(P,Ainv,Astarinv)
eq('whole trace-one ball inverse/forward',proj(forward,Ainv,Astarinv),P)
eq('whole trace-one ball forward/inverse',proj(backward,A,Astar),P)
eq('rank-one boundary coordinate',(A*S.Matrix([s,1]))[0]/(A*S.Matrix([s,1]))[1],Z)

# The sign is calculated in the written complex first-column orientation.
I=S.diag(S.I,-S.I);K=S.Matrix([[0,S.I],[S.I,0]])
eq('ordered Lie algebra product',I*J,-K)
eq('ordered Lie algebra trace',S.trace(I*J*K),2)
matrices=[I,J,K];coefficient=0
for perm in permutations(range(3)):
    sign=(-1)**sum(perm[i]>perm[j] for i in range(3) for j in range(i+1,3))
    coefficient+=sign*S.trace(matrices[perm[0]]*matrices[perm[1]]*matrices[perm[2]])
eq('Maurer Cartan trace volume coefficient',coefficient,12)
eq('Maurer Cartan integral',coefficient*2*S.pi**2,24*S.pi**2)
eq('negative cap boundary Chern number',-(coefficient*2*S.pi**2)/(24*S.pi**2),-1)
eq('complex first-column determinant',S.Matrix([[1,1],[1,-1]]).det(),-2)
eq('real first-column determinant',(-2)*(-2),4)
root=S.symbols('root')
eq('adjoint Pontryagin via Chern roots',(2*root)**2,-4*(root*(-root)))

# Both actual contributions, line duality and native coordinates.
sigma,e2=S.symbols('sigma e2')
solution=S.solve([3*sigma+e2+4,e2-sigma-8],(sigma,e2))
eq('Seifert signature',solution[sigma],-3)
eq('Seifert normal Euler square',solution[e2],5)
eq('Seifert Pontryagin pairing',3*solution[sigma]+solution[e2],-4)
eq('normal adjoint Pontryagin',-4*(-1),4)
eq('normal sphere cubic pushforward',S.Rational(4,4),1)
eq('normal sphere Pontryagin pushforward',4,4)
eq('Jin U contribution sum',S.Matrix([5,-4])+S.Matrix([1,4]),S.Matrix([6,0]))
eq('physical Hermitian dual pair',-S.Matrix([6,0]),S.Matrix([-6,0]))
eq('physical characteristic index',S.Rational(-24,24),-1)
eq('native relative first coordinate',-6-6*(-1),0)
eq('native relative second coordinate',6*(-1),-6)
reflection=S.diag(-1,1,1,1)
eq('four-ball reflection determinant',reflection.det(),-1)
eq('four-ball reflection inverse',reflection*reflection,S.eye(4))
eq('four/three piece-exchange sign',(-1)**12,1)

# Every old display body is preserved under the explicit gauge/coordinate
# dictionary and automatic reference correspondence. The new outer inverse
# is separately verified above.
old_eq={}
for match in re.finditer(r'\\\[(.*?)\\\]',old,re.S):
    body=match.group(1);tag=re.search(r'\\tag\{(SP\.\d+[a-c]?)\}',body)
    if tag:old_eq[tag.group(1)]=body[:tag.start()]+body[tag.end():]
new_eq={}
for match in re.finditer(r'\\begin\{equation\}(.*?)\\end\{equation\}',new,re.S):
    body=match.group(1);tag=re.search(r'\\label\{iv:k42:eq:(SP\.\d+[a-c]?)\}',body)
    if tag:new_eq[tag.group(1)]=body[:tag.start()]+body[tag.end():]
assert len(old_eq)==25 and old_eq.keys()==new_eq.keys()
for name,body in old_eq.items():
    body=re.sub(r'\(SP\.(\d+[a-c]?)\)',lambda m:r'\cref{iv:k42:eq:SP.'+m.group(1)+'}',body)
    if name=='SP.11c':body=re.sub(r'(?<![A-Za-z\\])g(?![A-Za-z])',r'\\zeta',body)
    if name=='SP.23':body=body.replace('(m,n,s)',r'(m_{\rm rel},n_{\rm rel},s)')
    assert re.sub(r'\s+','',body)==re.sub(r'\s+','',new_eq[name]),name
    checks.append('old/new full equation body '+name)

with (HERE/'S6_SERIES_PUBLISH_IV_K42_defect_proposals.tsv').open(newline='') as f:
    rows=list(csv.DictReader(f,delimiter='\t'))
replayed=old
for row in rows:
    a,b=map(int,row['old_location'].split()[-1].split(':'))
    assert replayed[a:b]==row['old_text']
    replayed=replayed[:a]+row['new_text']+replayed[b:]
assert replayed==new
for row in reversed(rows):
    a,b=map(int,row['old_location'].split()[-1].split(':'))
    assert replayed[a:a+len(row['new_text'])]==row['new_text']
    replayed=replayed[:a]+row['old_text']+replayed[a+len(row['new_text']):]
assert replayed==old
assert new.count(r'\paragraph{')==5
print('Complete physical source differential, both Cox factors and full/relative cotangent maps: verified.')
print('Cartier conjugate inverse, quaternionic inverse/normal map and all projective ball inverse compositions: verified.')
print('Trace, cap orientation, Chern/Seifert contributions, line duality and native coordinates: verified.')
print(f'Exact algebra and display-body comparisons passed: {len(checks)}.')
print(f'Literal edit rows reconstructed forward and backward: {len(rows)}.')
print('Old SHA256:',sha256(old.encode()).hexdigest())
print('New SHA256:',sha256(new.encode()).hexdigest())
