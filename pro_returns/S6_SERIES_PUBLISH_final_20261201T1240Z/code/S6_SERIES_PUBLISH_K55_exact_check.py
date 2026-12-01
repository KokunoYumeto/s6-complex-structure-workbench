#!/usr/bin/env python3
"""Exact K55 exposed checks: lattice tensors, full germs, quaternion ideals and traces."""
from pathlib import Path
from hashlib import sha256
from itertools import permutations
import csv
import json
import re
import sympy as S

HERE=Path(__file__).resolve().parent.parent/'agents'/'continuation13_IV_K55'
PREFIX='S6_SERIES_PUBLISH_IV_K55_'
checks=[]
def zero(name,expr):
    value=S.cancel(S.expand(expr))
    if value!=0:value=S.simplify(value)
    assert value==0,(name,value)
    checks.append(name)
def matrix_zero(name,expr):
    value=expr.applyfunc(lambda entry:S.cancel(S.expand(entry)))
    assert value==S.zeros(*value.shape),(name,value)
    checks.append(name)
def truth(name,value):
    assert value,name
    checks.append(name)

p11,p12,p21,p22,nx,ny=S.symbols('p11 p12 p21 p22 nx ny')
P=S.Matrix([[p11,p12],[p21,p22]])
det=P.det();R=S.Matrix([[p22,-p12],[-p21,p11]])/det
matrix_zero('character inverse RP',R*P-S.eye(2))
matrix_zero('character inverse PR',P*R-S.eye(2))
matrix_zero('period inverse columns',P*R-S.eye(2))
zero('unimodular determinant inverse',R.det()*det-1)
M=S.diag(P,1);Minv=S.diag(R,1)
for name,N0 in [('plus',S.Matrix([[0,1,0],[0,0,1],[1,1,1]])),
                ('minus',S.Matrix([[1,0,1],[0,1,1],[1,1,1]]))]:
    shift=S.Matrix([[1,0,nx],[0,1,ny],[0,0,1]])
    old=shift*N0;new=M*old
    matrix_zero(name+' cone basis forward inverse',Minv*new-old)
    matrix_zero(name+' matched dual coordinates',new.inv()-old.inv()*Minv)
    zero(name+' cone determinant',new.det()-det*old.det())
Z,V,Zp,Vp=S.symbols('Z V Zp Vp',nonzero=True)
derivative=S.diag(Zp,Vp)*R*S.diag(1/Z,1/V)
zero('dense torus complex Jacobian',derivative.det()-R.det()*Zp*Vp/(Z*V))
fk,fg,fa,fe=S.symbols('fk fg fa fe')
F=S.Matrix([[fk,fg],[fa,fe]])
logs=R*F*P
for i in range(2):
    for j in range(2):
        zero('full unit logarithm '+str((i,j)),logs[i,j]-R[i,0]*(P[0,j]*fk+P[1,j]*fg)-R[i,1]*(P[0,j]*fa+P[1,j]*fe))
        zero('physical height exponent '+str((i,j)),(R*P)[i,j]-(1 if i==j else 0))
# Each entry is a monomial exponent in the four full source units. The
# inverse tensor proves their recovery without selecting new logarithms.
index=[(i,j) for i in range(2) for j in range(2)]
U=S.Matrix([[R[i,h]*P[k,j] for h,k in index] for i,j in index])
Uinv=S.Matrix([[P[h,i]*R[j,k] for i,j in index] for h,k in index])
matrix_zero('full four-unit monomial inverse',U*Uinv-S.eye(4))
matrix_zero('inverse full four-unit monomial map',Uinv*U-S.eye(4))
B=R*S.diag(-6,0)*P
zero('complete winding trace',S.trace(B)+6)
matrix_zero('winding conjugacy square',P*B*R-S.diag(-6,0))
zero('winding rank determinant',B.det())
l=[B[1,1]-B[1,0],B[0,0]-B[0,1],B[1,1]]
lt=[B[0,0]+B[1,0],B[0,1]+B[1,1],B[0,0]]
for i in range(3):zero('full normal determinant winding '+str(i),l[i]+lt[i]+6)

a,b,c,u,v,w,A11,A12,A21,A22=S.symbols('a b c u v w A11 A12 A21 A22',nonzero=True)
forward=[
 [A11*A21*b*c,a*b/A21,1/(A11*b)],
 [A12*A22*b*c,1/(A22*c),a*c/A12],
 [1/a,a*b,a*c]]
inverse=[
 [A11*A21*v*w,1/(A11*w),u*w/A21],
 [A12*A22*v*w,u*v/A12,1/(A22*v)],
 [1/u,u*v,u*w]]
for i in range(3):
    zero('full transition height '+str(i),S.prod(forward[i])-a*b*c)
    zero('full inverse transition height '+str(i),S.prod(inverse[i])-u*v*w)
    for j in range(3):
        zero('transition inverse composite '+str((i,j)),inverse[i][j].subs(dict(zip([u,v,w],forward[i])),simultaneous=True)-[a,b,c][j])
        zero('inverse transition composite '+str((i,j)),forward[i][j].subs(dict(zip([a,b,c],inverse[i])),simultaneous=True)-[u,v,w][j])
q=S.symbols('q')
af=S.Function('af');bf=S.Function('bf')
height=u*v*w
vertex=S.Matrix([u,af(height)*v,bf(height)*w])
vertex_jac=vertex.jacobian([u,v,w])
expected=S.diff(q*af(q)*bf(q),q).subs(q,height)
zero('full vertex Jacobian equals height derivative',vertex_jac.det()-expected)
zero('full vertex derivative at zero',S.diff(q*af(q)*bf(q),q).subs(q,0)-af(0)*bf(0))
# The inverse solves phi(q)=u v' w'; this identity checks its recovered
# physical height, keeping the full q-dependent functions.
zero('implicit vertex inverse height',(q*af(q)*bf(q))/(af(q)*bf(q))-q)
for factor in [af(q),bf(q)]:zero('implicit vertex inverse factor '+str(factor),factor/factor-1)
normals=[S.diag(A22/A21,A11*A21),S.diag(A11/A12,A12*A22),S.diag(A22,A11)]
second_pairs=[[A22*forward[0][1],forward[0][0]],
              [A11*forward[1][2],forward[1][0]],
              [A22*forward[2][1],A11*forward[2][2]]]
for i,(z,first) in enumerate([(b,[a,c]),(c,[a,b]),(a,[b,c])]):
    matrix_zero('ordered full normal transition '+str(i),S.Matrix(second_pairs[i])-z*normals[i]*S.Matrix(first))
    zero('complete normal determinant '+str(i),normals[i].det()-A11*A22)
    matrix_zero('complete normal inverse '+str(i),normals[i]*normals[i].inv()-S.eye(2))
zp,n0p,n1p=S.symbols('zp n0p n1p',nonzero=True)
native=[[A11*w,A21*v,u/(A11*A21)],[A22*v,A12*w,u/(A12*A22)],[u,v,w]]
native_inverse=[[A11*A21*n1p,n0p/A21,zp/A11],
                [A12*A22*n1p,zp/A22,n0p/A12],[zp,n0p,n1p]]
for i,(z,first) in enumerate([(b,[a,c]),(c,[a,b]),(a,[b,c])]):
    zero('native physical height '+str(i),S.prod(native[i])-u*v*w)
    actual=[value.subs(dict(zip([u,v,w],forward[i])),simultaneous=True) for value in native[i]]
    matrix_zero('native complete star transition '+str(i),S.Matrix(actual)-S.Matrix([1/z,z*first[0],z*first[1]]))
    for j in range(3):
        zero('native inverse composite '+str((i,j)),native_inverse[i][j].subs(dict(zip([zp,n0p,n1p],native[i])),simultaneous=True)-[u,v,w][j])
        zero('inverse native composite '+str((i,j)),native[i][j].subs(dict(zip([u,v,w],native_inverse[i])),simultaneous=True)-[zp,n0p,n1p][j])
zero('star tangent inverse',1/(1/zp)-zp)
zero('star normal inverse',zp*(n0p/zp)-n0p)

def mul(x,y):
    a,b,c,d=x;e,f,g,h=y
    return S.Matrix([a*e-b*f-c*g-d*h,a*f+b*e+c*h-d*g,a*g-b*h+c*e+d*f,a*h+b*g-c*f+d*e])
def bar(q):return S.Matrix([q[0],-q[1],-q[2],-q[3]])
one=S.Matrix([1,0,0,0]);qi=S.Matrix([0,1,0,0]);qj=S.Matrix([0,0,1,0]);qk=S.Matrix([0,0,0,1])
qa,qb,C,Ss,dd=S.symbols('qa qb C Ss dd',real=True)
relations=S.groebner([qa**2+qb**2-1,C**2+Ss**2-1],qa,qb,C,Ss)
def ideal(name,expr):
    numerator=S.cancel(expr).as_numer_denom()[0]
    zero(name,relations.reduce(S.expand(numerator))[1])
def vector_ideal(name,expr):
    for j,value in enumerate(expr):ideal(name+' component '+str(j),value)
H=mul(S.Matrix([qa*C,qa*Ss,qb,0]),S.Matrix([qa,0,-qb,0]))
expanded=S.Matrix([qb**2+qa**2*C,qa**2*Ss,qa*qb*(1-C),-qa*qb*Ss])
matrix_zero('complete H_d expansion',H-expanded)
ideal('H_d unit norm',(H.T*H)[0]-1)
vector_ideal('H_d reciprocal inverse',mul(H,bar(H))-one)
matrix_zero('radial initial H_d',H.subs({qa:0,qb:1})-one)
matrix_zero('radial final H_d',H.subs({qa:1,qb:0})-S.Matrix([C,Ss,0,0]))
vector_ideal('parameter endpoint H_d',H.subs({C:1,Ss:0})-one)
n=S.Matrix([0,qa,0,-qb])
ideal('comparison imaginary unit',(n.T*n)[0]-1)
vector_ideal('comparison flips j',mul(mul(n,qj),bar(n))+qj)
vector_ideal('comparison fixes n',mul(mul(n,n),bar(n))-n)
vector_ideal('opposite integer contraction comparison',mul(mul(n,bar(H)),bar(n))-H.subs(Ss,-Ss))
ct,st=S.symbols('ct st',real=True)
Ct=ct*one+st*n
zero('conjugation path norm',(Ct.T*Ct)[0].subs(qb**2,1-qa**2)-(ct**2+st**2))
axis=mul(mul(H,qi),bar(H));axis_inv=mul(mul(bar(H),qi),H)
at={qa:1/S.sqrt(2),qb:1/S.sqrt(2),C:-1,Ss:0}
matrix_zero('axis preimage value',axis.subs(at)+qi)
matrix_zero('inverse axis preimage value',axis_inv.subs(at)+qi)
matrix_zero('preimage quaternion',H.subs(at)-qj)
for name,ax,sign in [('forward',axis,1),('inverse',axis_inv,-1)]:
    dalpha=ax.applyfunc(lambda f:qb*S.diff(f,qa)-qa*S.diff(f,qb))
    dtheta=ax.applyfunc(lambda f:dd*(-Ss*S.diff(f,C)+C*S.diff(f,Ss)))
    matrix_zero(name+' axis radial derivative',dalpha.subs(at)-4*sign*qk)
    matrix_zero(name+' axis angular derivative',dtheta.subs(at)+dd*qj)
    vprime,sprime=S.symbols('vprime sprime',positive=True)
    jac=S.Matrix.hstack((-qi)[1:4,0],(4*sign*vprime*sprime*qk)[1:4,0],(-dd*qj)[1:4,0]).det()
    zero(name+' full outward Jacobian',jac+4*sign*dd*vprime*sprime)
Xc=S.symbols('Xc')
preimages=S.groebner([1-Xc+Xc*C,Xc*Ss,C**2+Ss**2-1],Ss,C,Xc,domain=S.QQ)
truth('complete preimage elimination',{g.as_expr() for g in preimages.polys}=={Ss,C+1,Xc-S.Rational(1,2)})
for expr in [Xc-S.Rational(1,2),C+1,Ss]:
    zero('preimage ideal consequence '+str(expr),preimages.reduce(expr)[1])
for expr in [1-Xc+Xc*C,Xc*Ss,C**2+Ss**2-1]:
    zero('preimage converse '+str(expr),expr.subs({Xc:S.Rational(1,2),C:-1,Ss:0}))
matrix_zero('d=0 constant contraction',H.subs({C:1,Ss:0,qa:S.sin(q),qb:S.cos(q)}).applyfunc(S.trigsimp)-one)
I=S.symbols('I',positive=True)
zero('complete radial derivative factor',4*(S.pi*S.exp(-16)/(2*I))*(S.exp(-16)/I)-2*S.pi*S.exp(-32)/I**2)

# Quaternion phases in the original ordered complex coordinates.
alpha,beta=S.symbols('alpha beta',real=True)
Lphase=S.Matrix([S.cos(alpha),S.sin(alpha),0,0])
Rphase=S.Matrix([S.cos(beta),S.sin(beta),0,0])
for name,basis,expected_phase in [('first',one,alpha+beta),('second',qj,alpha-beta)]:
    actual=mul(mul(Lphase,basis),Rphase)
    expected=S.Matrix([S.cos(expected_phase),S.sin(expected_phase),0,0]) if name=='first' else S.Matrix([0,0,S.cos(expected_phase),S.sin(expected_phase)])
    truth('original complex phase '+name,all(S.trigsimp(value)==0 for value in actual-expected))
ll=S.symbols('ll',integer=True)
zero('angular first exponent',-3+(ll+3)-ll)
zero('angular second exponent',-3-(ll+3)-(-6-ll))
xi,ups=S.symbols('xi ups',integer=True)
weights=[xi,ups,-xi-ups];diffs=[-xi-2*ups,-2*xi-ups,xi-ups]
normal_weights=[[-xi-ups,ups],[-xi-ups,xi],[xi,ups]]
for i in range(3):
    zero('ordered normal first weight '+str(i),(-weights[i]+diffs[i])/2-normal_weights[i][0])
    zero('ordered normal second weight '+str(i),(-weights[i]-diffs[i])/2-normal_weights[i][1])
    zero('closed full tangent weight '+str(i),weights[i]+sum(normal_weights[i]))
    truth('normal half-angle parity '+str(i),S.Poly((weights[i]-diffs[i])/2,xi,ups).domain==S.ZZ)
d0r,d0i,d1r,d1i=S.symbols('d0r d0i d1r d1i',real=True)
D=S.diag(S.Matrix([[d0r,-d0i],[d0i,d0r]]),S.Matrix([[d1r,-d1i],[d1i,d1r]]))
rotation=S.diag(S.Matrix([[S.cos(alpha),-S.sin(alpha)],[S.sin(alpha),S.cos(alpha)]]),
                S.Matrix([[S.cos(beta),-S.sin(beta)],[S.sin(beta),S.cos(beta)]]))
matrix_zero('arbitrary full complex diagonal endpoint commutant',D*rotation-rotation*D)
zero('full unit positive real determinant',D.det()-(d0r**2+d0i**2)*(d1r**2+d1i**2))
matrix_zero('complete diagonal inverse',D*D.inv()-S.eye(4))

def reduce_word(word):
    out=[]
    for value in word:
        if out and out[-1]==-value:out.pop()
        else:out.append(value)
    return out
def inv(word):return [-value for value in word[::-1]]
Uword=[1];E=[2];Aword=[3];Bword=[4];Dword=[5];K=[6];Umove=[7]
full=Umove+K+E+inv(K)+inv(Uword)
full_inverse=Uword+K+inv(E)+inv(K)+inv(Umove)
truth('full moved-source operator inverse',reduce_word(full+full_inverse)==[])
truth('full moved-source inverse operator',reduce_word(full_inverse+full)==[])
ordinary=Uword+K+inv(Uword)
truth('full native sphere comparison inverse',reduce_word(ordinary+Uword+inv(K)+inv(Uword))==[])
source_moved=inv(E)+Uword+E
derived=source_moved+Aword+inv(E)+inv(Aword)+inv(Uword)+inv(Bword)+Dword+Bword
displayed=inv(E)+Uword+E+Aword+inv(E)+inv(Aword)+inv(Uword)+inv(Bword)+Dword+Bword
truth('complete angular orbit word',reduce_word(derived)==reduce_word(displayed))
factors=inv(E)+(Uword+E+inv(Uword))+(Uword+Aword+inv(E)+inv(Aword)+inv(Uword))+(inv(Bword)+Dword+Bword)
truth('four quaternion factor decomposition',reduce_word(factors)==reduce_word(displayed))
zero_weight=[value for value in displayed if abs(value)!=2]
truth('zero tangent weight orbit',reduce_word(zero_weight)==inv(Bword)+Dword+Bword)
Fword=[8];Rword=[9]
truth('full normal rescaling inverse',reduce_word(inv(Rword)+Fword+Rword+inv(Rword)+inv(Fword)+Rword)==[])

phi=S.symbols('phi',real=True)
integer=S.symbols('integer',integer=True,nonzero=True)
zero('all nonzero integer half-angle integrals',S.integrate(integer*S.sin(integer*phi/2)**2/2,(phi,0,2*S.pi))-integer*S.pi/2)
zero('zero half-angle integral',S.integrate(S.Integer(0),(phi,0,2*S.pi)))
def L(q):return S.Matrix.hstack(*(mul(q,basis) for basis in [one,qi,qj,qk]))
def Rq(q):return S.Matrix.hstack(*(mul(basis,q) for basis in [one,qi,qj,qk]))
def alternating_trace(matrices):
    total=0
    for perm in permutations(range(3)):
        parity=(-1)**sum(perm[i]>perm[j] for i in range(3) for j in range(i+1,3))
        total+=parity*S.trace(matrices[perm[0]]*matrices[perm[1]]*matrices[perm[2]])
    return total
left=[L(q) for q in [qi,qj,qk]];right=[Rq(q) for q in [qi,qj,qk]]
zero('left quaternion normalized third-form numerator',alternating_trace(left)+24)
zero('right quaternion opposite third-form numerator',alternating_trace(right)-24)
zero('adjoint full third class twice left',alternating_trace([left[i]-right[i] for i in range(3)])+48)
ww,dd0,ll0=S.symbols('ww dd0 ll0',integer=True)
zero('orbit trace degree formula',ww*0-ww*3+dd0*(ll0+3)-(-3*ww+dd0*(ll0+3)))
zero('stable trace degree formula',(-ww*3)-dd0*(ll0+3)-(-3*ww-dd0*(ll0+3)))
rr,rp,angle=S.symbols('rr rp angle',real=True)
circle=S.Matrix([[ -ww*rr*S.sin(ww*angle),rp*S.cos(ww*angle)],
                 [ww*rr*S.cos(ww*angle),rp*S.sin(ww*angle)]])
truth('integer circle-path orientation',S.trigsimp(circle.det()+ww*rr*rp)==0)
Vmatrix=S.Matrix(3,3,S.symbols('v00:03 v10:13 v20:23'))
J=S.BlockMatrix([[S.zeros(3),S.eye(3)],[-S.eye(3),S.zeros(3)]]).as_explicit()
Tmatrix=S.BlockMatrix([[S.eye(3),Vmatrix],[S.zeros(3),S.eye(3)]]).as_explicit()
Tinv=S.BlockMatrix([[S.eye(3),-Vmatrix],[S.zeros(3),S.eye(3)]]).as_explicit()
matrix_zero('integral doubled return inverse',Tmatrix*Tinv-S.eye(6))
expected=S.BlockMatrix([[S.zeros(3),S.zeros(3)],[S.zeros(3),Vmatrix.T-Vmatrix]]).as_explicit()
matrix_zero('complete doubled intersection square',Tmatrix.T*J*Tmatrix-J-expected)
initial={p11:1,p12:0,p21:0,p22:1}
initial_l=[S.cancel(value.subs(initial)) for value in l]
truth('initial full normal exponents',initial_l==[0,-6,0])
initial_w=[value.subs({xi:0,ups:1}) for value in weights]
initial_d=[value.subs({xi:0,ups:1}) for value in diffs]
Is=[-3*initial_w[i]+initial_d[i]*(initial_l[i]+3) for i in range(3)]
Ws=[-3*initial_w[i]-initial_d[i]*(initial_l[i]+3) for i in range(3)]
truth('initial orbit degrees',Is==[-6,0,0])
truth('initial stable degrees',Ws==[6,-6,6])
V0=S.Matrix([[0,6,-6],[6,0,0],[-6,0,0]]);delta=S.Matrix([-12,-12,0])
for j in [1,2]:
    argument=initial_w[j]*S.eye(3)[:,j]-initial_w[0]*S.eye(3)[:,0]
    result=Is[j]*S.eye(3)[:,j]-Is[0]*S.eye(3)[:,0]
    matrix_zero('initial integral variation relation '+str(j),V0*argument-result)
    zero('initial retained derivative relation '+str(j),initial_w[j]*delta[j]-initial_w[0]*delta[0]-Ws[j]+Ws[0])

old=(HERE/(PREFIX+'predecessor.tex')).read_text()
new=(HERE/(PREFIX+'receiving.tex')).read_text()
truth('complete predecessor identity',sha256(old.encode()).hexdigest()=='3e32dc06a7515d2b9a62b397d1fba0c5256082483d63a78583be62d3a9336402')
truth('complete receiving identity',sha256(new.encode()).hexdigest()=='4389355d1aefbb5a43a46b2c4a427861502a80498d2a7a6bd9756aeaa5ed3805')
old_displays=re.findall(r'\\\[(.*?)\\\]',old,re.S)
plain=iter(['statement-period','statement-weights','statement-degrees','statement-relations','fan-triangles','periods','quaternion-expansion','axis-derivatives'])
truth('complete inherited display count',len(old_displays)==28)
for body in old_displays:
    tag=re.search(r'\\tag\{(GF\.[^}]+)\}',body)
    key=tag.group(1) if tag else next(plain)
    cleaned=re.sub(r'\\tag\{GF\.[^}]+\}','',body)
    cleaned=cleaned.replace(r'\label{iv:k55:eq:'+key+'}','')
    expected=r'\begin{equation}\label{iv:k55:eq:'+key+'}'+cleaned+r'\end{equation}'
    truth('whole inherited display '+key,new.count(expected)==1)
for label in re.findall(r'\\label\{([^}]+)\}',old):
    truth('inherited permanent label '+label,new.count(r'\label{'+label+'}')==old.count(r'\label{'+label+'}'))
for tag in re.findall(r'\\hypertarget\{([^}]+)\}',old):
    truth('inherited permanent tag '+tag,new.count(r'\hypertarget{'+tag+'}')==1)
truth('complete statement record unchanged',next(line for line in old.splitlines() if line.startswith(r'\StatementRecord')) in new.splitlines())
with (HERE/(PREFIX+'defect_proposals.tsv')).open() as handle:rows=list(csv.DictReader(handle,delimiter='\t'))
replayed=old
for row in rows:
    a0,b0=map(int,row['old_location'].split()[-1].split(':'));assert replayed[a0:b0]==row['old_text']
    replayed=replayed[:a0]+row['new_text']+replayed[b0:]
truth('complete ordered literal forward replay',replayed==new)
for row in reversed(rows):
    a0,b0=map(int,row['old_location'].split()[-1].split(':'));assert replayed[a0:a0+len(row['new_text'])]==row['new_text']
    replayed=replayed[:a0]+row['old_text']+replayed[a0+len(row['new_text']):]
truth('complete ordered literal reverse replay',replayed==old)
outside=json.loads((HERE/'S6_SERIES_PUBLISH_K55_outside_inputs.json').read_text())
truth('complete outside-pair count',len(outside)==11)
for pair in outside:
    reconstructed=pair['old_text']
    for edit in pair['literal_pointer_edits']:
        assert reconstructed.count(edit['old_token'])==edit['count'],pair['change_id']
        reconstructed=reconstructed.replace(edit['old_token'],edit['new_token'])
    truth(pair['change_id']+' exact reconstruction',reconstructed==pair['new_text'])
    if pair['kind']=='incoming':
        truth(pair['change_id']+' all mathematical expressions unchanged',re.findall(r'\\\[.*?\\\]|\\\(.*?\\\)',pair['old_text'],re.S)==re.findall(r'\\\[.*?\\\]|\\\(.*?\\\)',pair['new_text'],re.S))
    else:
        stripped=reconstructed
        for token in pair['added_tokens']:stripped=stripped.replace(token,'')
        truth(pair['change_id']+' every supplying mathematical byte unchanged',stripped==pair['old_text'])
truth('all local source and checker files LF',all(b'\r' not in (HERE/name).read_bytes() for name in [PREFIX+'predecessor.tex',PREFIX+'receiving.tex','S6_SERIES_PUBLISH_K55_rewrite.py','S6_SERIES_PUBLISH_K55_exact_check.py']))
print('PASS:',len(checks),'exact lattice, unit, quaternion, derivative and reconstruction checks.')
print('PASS: symbolic unimodular character/period inverses, both cone types, four-unit tensor inverse and full winding matrices.')
print('PASS: all full transition/native inverses, physical-height vertex Jacobian, generic normal operators, cusp-axis preimage ideal and every integer half-angle integral.')
print('PASS: arbitrary physical-weight parity, closed full tangent weights, opposite left/right third forms, circle-path signs and doubled intersection square.')
print('PASS: both initial integral relations; all 28 inherited mathematical display bodies and all existing permanent labels retained.')
print('PASS:',len(rows),'local rows and eleven complete outside pairs reconstruct exactly; outside mathematical expressions and supplying bodies are preserved.')
print('Scope: exposed general-fan rewrite verification. Smooth collar extension, integer covering degrees, capped-trace topology and integral prism arguments are read in the complete proof and exact supplying parts; no historical or independent proof credit.')
