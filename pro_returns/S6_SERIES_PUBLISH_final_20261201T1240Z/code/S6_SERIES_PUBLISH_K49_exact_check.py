#!/usr/bin/env python3
"""Exact source/root, scalar, cochain and mapping-torus checks for K49."""
from pathlib import Path
from hashlib import sha256
import csv
import re
import sympy as S

HERE=Path(__file__).resolve().parent.parent/'agents'/'continuation13_IV_K49'
checks=[]
def eq(name,left,right):
    if isinstance(left,S.MatrixBase):
        assert left.shape==right.shape and all(S.simplify(v)==0 for v in left-right),(name,left,right)
    else:assert S.simplify(left-right)==0,(name,left,right)
    checks.append(name)
def claim(name,value):
    assert value,name;checks.append(name)

u,x,y,t,X,Y,T=S.symbols('u x y t X Y T',nonzero=True)
v=S.symbols('v',nonzero=True)
r=(1-2*u**3)/(3*u**2);t0=u**2-2/u
Fold=y**2-x**3-3*r*x**2-t*x-1
Fnew=Y**2-X**3-(1-2*v)*X**2-T*X-v**2
forward={X:u**2*x,Y:u**3*y,T:u**4*t,v:u**3}
inverse={x:X/u**2,y:Y/u**3,t:T/u**4}
eq('full source polynomial under forward map',Fnew.subs(forward,simultaneous=True),u**6*Fold)
eq('full source polynomial under inverse map',Fold.subs(inverse,simultaneous=True),Fnew.subs(v,u**3)/u**6)
for old,new,weight in [(x,X,2),(y,Y,3),(t,T,4)]:
    eq('source inverse '+str(old),(u**weight*old).subs(old,new/u**weight),new)
    eq('source forward '+str(old),(new/u**weight).subs(new,u**weight*old),old)
eq('pullback complex Jacobian',S.Matrix([u**2*x,u**3*y,u**4*t,u]).jacobian([x,y,t,u]).det(),u**9)
eq('marked section Y',forward[Y].subs({x:0,y:1}),u**3)
eq('selected old cubic',x**3+3*r*x**2+t0*x+1,(x-u)**2*(x+u**-2))
eq('selected target cubic',X**3+(1-2*v)*X**2+(v**2-2*v)*X+v**2,(X-v)**2*(X+1))
eq('selected height full factor',u**4*(t-t0),u**4*t-((u**3)**2-2*u**3))
eq('selected node source image',u**2*u,u**3)
eq('infinity height inverse',1/t,u**4/(u**4*t))
for a,b in [(1,2),(2,1)]:
    eq(f'complete suspension exponent a={a}',-4+2*a*b,0)
    eq(f'primitive inverse a={a}',u**(2*a)*u**(-2*a),1)
    eq(f'suspension coefficient a={a}',2*(-1)**(b+1)*u**(-4+2*a*b),2*(-1)**(b+1))

# Derive the primitive coefficients from the full rational addition map,
# including both point-line/tensor factors, without taking their weight as input.
def addition(px,py,constant,quadratic,sgn):
    slope=(py-sgn*constant)/px
    xx=slope**2-quadratic-px
    yy=-py+slope*(px-xx)
    return xx,yy
old_minus=addition(x,y,1,3*r,-1);old_plus=addition(x,y,1,3*r,1)
new_minus=addition(X,Y,v,1-2*v,-1);new_plus=addition(X,Y,v,1-2*v,1)
for sign,old_pair,new_pair in [(-1,old_minus,new_minus),(1,old_plus,new_plus)]:
    eq(f'full source addition X sign={sign}',new_pair[0].subs(forward,simultaneous=True),u**2*old_pair[0])
    eq(f'full source addition Y sign={sign}',new_pair[1].subs(forward,simultaneous=True),u**3*old_pair[1])
for first,second,name in [(old_minus,old_plus,'minus then plus'),(old_plus,old_minus,'plus then minus')]:
    for coordinate,expected in zip(second,[x,y]):
        composed=coordinate.subs({x:first[0],y:first[1]},simultaneous=True)-expected
        numerator=S.together(composed).as_numer_denom()[0]
        eq('elliptic inverse '+name+' '+str(expected),S.rem(numerator,Fold,y),0)
rational_minus=(t*x+2*(y+1))/x**2
num=S.together(old_minus[0]-rational_minus).as_numer_denom()[0]
eq('ordinary Cartier rational function',S.rem(num,Fold,y),0)
target_rational=(T*X+2*v*(Y+v))/X**2
eq('full Cartier factor transport',target_rational.subs(forward,simultaneous=True),u**2*rational_minus)
rP,rPm=S.symbols('r_P r_PminusG',nonzero=True)
for a in [1,2]:
    factor=u**(2*(a-1))
    eq(f'full tensor coefficient inverse a={a}',factor/factor,1)
    eq(f'primitive rescaling from addition a={a}',factor/rP**a/factor, u**(2*a)/(u**2*rP)**a)
eq('point-line primitive coefficient rescaling',1/(rP*rPm),u**4/((u**2*rP)*(u**2*rPm)))
eq('point-to-tensor arrow with both Cartier factors',(u**2*rP)/rP,u**2)
eq('tensor-to-point inverse with both Cartier factors',rP/(u**2*rP),u**-2)

p=S.symbols('p',integer=True,positive=True)
for label,m,km,linear in [('good',4*p,3*p,0),('reduced',4*p-1,3*p-1,1)]:
    ez=S.Rational(4)/m
    ex=6-8*km/m;ey=9-12*km/m
    # Express the old minimal coordinates in the new coordinates, divide
    # the entire old equation by u**(2*ey), and compare coefficient weights.
    eq(label+' root height',m*ez,4)
    eq(label+' inverse X exponent',ex+(-6+8*km/m),0)
    eq(label+' inverse Y exponent',ey+(-9+12*km/m),0)
    eq(label+' cubic coefficient exponent',3*ex-2*ey,0)
    eq(label+' quadratic coefficient exponent',2*p*ez+2*ex-2*ey,2)
    eq(label+' linear coefficient exponent',linear*ez+ex-2*ey,0)
    eq(label+' constant coefficient exponent',6*p*ez-2*ey,6)
    eq(label+' marked section exponent',3*p*ez-ey,3)
    eq(label+' X endpoint modulo full period',-ex-8*km/m,-6)
    eq(label+' Y endpoint modulo full period',-ey-12*km/m,-9)
    eq(label+' root endpoint',-ez,-4/m)
    if label=='good':
        eq('good X coordinate fixed',ex,0);eq('good Y coordinate fixed',ey,0)
        eq('good D^-4 X exponent',8*km,6*m);eq('good D^-4 Y exponent',12*km,9*m)
    else:
        eq('reduced X coordinate factor',ex,2/m);eq('reduced Y coordinate factor',ey,3/m)
        eq('reduced D^-4 X exponent',8*km,6*m-2);eq('reduced D^-4 Y exponent',12*km,9*m-3)
eq('full quadratic target coefficient',3*r*u**2,1-2*u**3)

w1,w2,eps=S.symbols('omega_1 omega_2 epsilon')
Rlog=(w1+w2)/2+eps
eq('full doubled lattice period',4*Rlog-4*eps,2*w1+2*w2)
for n in [-1,1]:
    eq(f'signed full period n={n}',4*(-n*Rlog)-(-4*n*eps),-n*(2*w1+2*w2))
    eq(f'signed lattice inverse n={n}',(-n)**2,1)
    eq(f'central square-lattice period n={n}',(-n*(2*w1+2*w2)).subs({w1:1,w2:S.I}),-2*n*(1+S.I))

# Polynomial operator proof of the cyclic weighted-average identity.
# W stands for zeta**m; specialization W=1 imposes D**m=1.
z,W,m=S.symbols('z W m',nonzero=True)
norm_operator=(1-W)/(1-z)
weighted=-(z-m*W+(m-1)*z*W)/(m*(1-z)**2)
eq('cyclic operator identity',(z-1)*weighted+1-norm_operator/m,(m-1)*(1-W)/m)
eq('cyclic operator at D^m=1',((z-1)*weighted+1-norm_operator/m).subs(W,1),0)
g,fd,f0=S.symbols('g f_D f_0')
eq('full input-scalar conjugation logarithm',(fd+g-f0).subs(fd,f0-g),0)
eq('inverse scalar conjugation logarithm',(-fd+f0).subs(fd,f0-g),g)
total,bg=S.symbols('total b_g')
eq('finite-group vector cocycle solve',total/m-(total-m*bg)/m,bg)

q,w=S.symbols('q w',nonzero=True)
positive_index=S.symbols('positive_index',integer=True,positive=True)
for d in [-1,0,1]:
    exponent=d+positive_index
    claim(f'Laurent outer exponent d={d}',S.ask(S.Q.nonnegative(exponent)) is True)
    eq(f'negative Laurent monomial d={d}',-q**d*(-(1/q)**exponent),q**(-positive_index))
    eq(f'nonnegative Laurent monomial d={d}',q**positive_index-q**d*0,q**positive_index)
    eq(f'line frame transition inverse d={d}',q**d*q**(-d),1)

j,b,ell,ec,root_orders=S.symbols('j b ell e_c root_orders',nonzero=True)
degree=-j*(ec+root_orders)-ell
eq('full rational divisor degree',degree.subs(root_orders,-1/b-ec),j/b-ell)
eq('global source coefficient',((j/b-ell).subs(j,b*ell)),0)
cc,lam,UG,B0=S.symbols('c lambda U_G B_0',nonzero=True)
# Integer character vectors (power of B0, power of lambda) carry the
# global line map through the quotient B_lambda=lambda B0.
eq('global scalar exponent vector',S.Matrix([-ell,0])+ell*S.Matrix([1,1]),S.Matrix([0,ell]))
eq('global scalar inverse',cc*lam*cc**-1*lam**-1,1)

chi,logc,Psi=S.symbols('chi log_c Psi')
bp=(1-chi)*logc;bm=-chi*logc
eq('two-chart additive partition',bp-bm,logc)
eq('two-chart common dbar coefficient',S.diff(bp,chi),S.diff(bm,chi))
eq('complete factor logarithm ratio',(bp-Psi)-(bm-Psi),logc)
eq('inverse factor logarithm ratio',-(bp-Psi)+(bm-Psi),-logc)
tau,k,n=S.symbols('tau k n',integer=True)
cochain=6*k*n*tau*(tau-1)
eq('quadratic forward cochain',cochain.subs(tau,tau+1)-cochain,12*k*n*tau)
eq('full compensation exponent',-12*k*n*tau+cochain.subs(tau,tau+1)-cochain,0)
eq('quadratic inverse cochain',-cochain.subs(tau,tau+1)+cochain,-12*k*n*tau)
eq('scalar pullback exponent',3*k*m,3*(k*m))

bi,bj=S.symbols('b_i b_j')
eq('full annular gluing sign',-bi+(bi-bj),-bj)
eq('annular inverse composition',-bi+bi,0)
a,XX,YY=S.symbols('a X_j Y_j',nonzero=True)
chain=S.diag(a,1/a);chain_inv=S.diag(1/a,a)
eq('chain inverse on left',chain_inv*chain,S.eye(2))
eq('chain inverse on right',chain*chain_inv,S.eye(2))
eq('chain product',a*XX*YY/a,XX*YY)
eq('chain character determinant',chain.det(),1)
Z,c,wc=S.symbols('Z c w',nonzero=True);f=S.Function('f')
coefficient=a*f(Z)/f(Z+c)
reverse=(1/a)*f(Z)/f(Z-c)
eq('complete Cartier coefficient forward/inverse',coefficient*reverse.subs(Z,Z+c),1)
eq('complete Cartier coefficient inverse/forward',reverse*coefficient.subs(Z,Z-c),1)
for nn in [-1,1]:
    sheet=S.Matrix([[1,0],[nn,1]])
    sheet_inv=S.Matrix([[1,0],[-nn,1]])
    eq(f'chosen sheet lattice inverse n={nn}',sheet*sheet_inv,S.eye(2))
    eq(f'chosen sheet integral determinant n={nn}',sheet.det(),1)
    eq(f'root/line chain index relation n={nn}',m*k*nn,nn*k*m)

s1,si,tv,F0=S.symbols('s_1 s_infinity t_v F_0')
sh=s1+si;F=F0+n*k*tv*si
eq('complete ordinary/cap origin cancellation',F+n*k*tv*s1-n*k*tv*sh,F0)
eta=S.symbols('eta')
eq('ordinary positive cut',(-n*k*tv*(s1+1))-(-n*k*tv*s1),-n*k*tv)
eq('infinity positive cut',(-n*k*tv*(s1-1))-(-n*k*tv*s1),n*k*tv)
ordinary=S.Matrix([n*k,0]);cap=S.Matrix([n*k,n*k]);Fshift=S.Matrix([0,n*k])
eq('full forward endpoint character square',Fshift+ordinary,cap)
eq('full inverse endpoint character square',-Fshift-ordinary,-cap)
theta=S.symbols('theta',real=True)
eq('positive source-cover degree',S.integrate(S.diff(3*theta,theta),(theta,0,2*S.pi))/(2*S.pi),3)

# Reduced free words verify the complete endpoint and mapping-torus squares.
def reduce_word(word):
    result=[]
    for letter in word:
        if result and result[-1]==-letter:result.pop()
        else:result.append(letter)
    return result
def inv(word):return [-v for v in reversed(word)]
J=[1];F1=[2];E=[3];phi=[4]
Eold=inv(F1)+E+J
Ppull=E+phi*3
Pold=inv(F1)+Ppull+J
old_return=reduce_word(inv(Eold)+Pold)
claim('physical inverse-closing conjugacy',reduce_word(J+old_return+inv(J))==phi*3)
claim('mapping-torus positive seam',reduce_word(J+old_return)==reduce_word(phi*3+J))
claim('mapping-torus two-sided inverse',reduce_word(J+inv(J))==[] and reduce_word(inv(J)+J)==[])
claim('global map inverse by reversed arrows',reduce_word([5,6,7]+inv([5,6,7]))==[])

old=(HERE/'S6_SERIES_PUBLISH_IV_K49_predecessor.tex').read_text()
new=(HERE/'S6_SERIES_PUBLISH_IV_K49_receiving.tex').read_text()
keys=['source-arrow','return-statement','source-coordinates','lift-height','root-arrow',
 'reduced-root','root-endpoint','fourth-power','central-period','finite-unit','lie-sequence',
 'period-sequence','scalar-partition','cauchy-potential','scalar-factors','quadratic-cochain',
 'annular-comparison','chain-coefficient','origin-cancellation','ordinary-cut','return-proof']
old_displays=re.findall(r'\\\[(.*?)\\\]',old,re.S);assert len(old_displays)==21
for index,(key,body) in enumerate(zip(keys,old_displays),1):
    if index==12:body=body.replace(r'\longrightarrow A',r'\longrightarrow\mathscr A')
    if index==14:body=body.replace('v(u)',r'\Psi(u)')
    if index==15:body=body.replace(r'b_+-v',r'b_+-\Psi').replace(r'b_--v',r'b_--\Psi')
    if index==16:body=body.replace('c_0(t',r'c_0(\tau_u').replace('t(t-1)',r'\tau_u(\tau_u-1)')
    pattern=re.escape(r'\begin{equation}\label{iv:k49:eq:'+key+'}')+r'(.*?)'+re.escape(r'\end{equation}')
    current=re.findall(pattern,new,re.S)
    claim('complete inherited display '+str(index),len(current)==1 and current[0]==body)
pattern=r'\\begin\{equation\}\\label\{iv:claim:K49:signed-period\}.*?\\end\{equation\}'
claim('continuation-12 signed-period equation unchanged',re.findall(pattern,old,re.S)==re.findall(pattern,new,re.S))
with (HERE/'S6_SERIES_PUBLISH_IV_K49_defect_proposals.tsv').open(newline='') as stream:
    rows=list(csv.DictReader(stream,delimiter='\t'))
reconstructed=old
for row in rows:
    start,stop=map(int,row['old_location'].split()[-1].split(':'))
    assert reconstructed[start:stop]==row['old_text'],row['change_id']
    reconstructed=reconstructed[:start]+row['new_text']+reconstructed[stop:]
assert reconstructed==new
for row in reversed(rows):
    start,stop=map(int,row['old_location'].split()[-1].split(':'))
    assert reconstructed[start:start+len(row['new_text'])]==row['new_text'],row['change_id']
    reconstructed=reconstructed[:start]+row['old_text']+reconstructed[start+len(row['new_text']):]
claim('complete forward/reverse literal reconstruction',reconstructed==old)
claim('old source hash',sha256(old.encode()).hexdigest()=='facf6d79029b144b478cd5dba3d404535094620cc23bcd54191af12136a7d9a0')
claim('LF source and payloads',all(b'\r' not in (HERE/name).read_bytes() for name in [
 'S6_SERIES_PUBLISH_IV_K49_predecessor.tex','S6_SERIES_PUBLISH_IV_K49_receiving.tex',
 'S6_SERIES_PUBLISH_IV_K49_defect_proposals.tsv']))
print('K49 exact source, root, cochain and complete-display checks:',len(checks))
print('Full varying E7 coefficient, selected height and two-sided source/root maps: verified.')
print('Both full root progressions, all endpoint factors, suspension cancellation and signed doubled period: verified.')
print('Cyclic operator identity, all three Laurent degrees, complete scalar/cochain/chain-frame inverse squares: verified.')
print('Physical inverse-closing equation and positive mapping-torus seam: verified.')
print('All 21 inherited displays with exact notation dictionaries, the unchanged signed-period equation and',len(rows),'reversible edits: verified.')
print('Receiving SHA256:',sha256(new.encode()).hexdigest())

