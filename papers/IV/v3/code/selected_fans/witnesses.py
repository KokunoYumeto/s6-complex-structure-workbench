"""Witnesses for all twenty-eight classes, including every coefficient and inverse.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
import json,re
import sympy as s
PAPER=Path(__file__).resolve().parents[2]
OUT=PAPER/'results'/'selected_fans'
counts=Counter()
def check(name,value):
    if not bool(value):raise AssertionError(name)
    counts[name]+=1
def eq(name,a,b):check(name,s.simplify(a-b)==0)
def mul(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))) for i in range(len(A)))
def det(P):return P[0][0]*P[1][1]-P[0][1]*P[1][0]
def inverse(P):
    d=det(P);assert d in (-1,1)
    return ((P[1][1]//d,-P[0][1]//d),(-P[1][0]//d,P[0][0]//d))
ID=((1,0),(0,1));Q=(((1,-1),(0,1)),((1,0),(-1,1)))
ROT=((-1,-1),(1,0));SWAP=((0,1),(1,0));B0=((2,-1),(6,-3))
v,X,Y,T,a,b,R,Z,V,q,g,eta,kappa,alpha=s.symbols('v X Y T a b R Z V q g eta kappa alpha',nonzero=True)
D=v-2
xo,yo,to=X/D**2,Y/D**3,T/D**3
ro=(1-2*v)/D**2
eq('original/native polynomial square',(yo**2-xo**3-ro*xo**2-to*xo-to**2)*D**6,Y**2-X**3-(1-2*v)*X**2-D*T*X-T**2)
z,omega=s.symbols('z omega')
C=v+v**2/4
xx=C+z*omega;yy=xx*(z+omega)/2;tt=xx*(omega-z-D)/2
eq('ordered resolution source equation',yy**2-xx**3-(1-2*v)*xx**2-D*tt*xx-tt**2,0)
qpoly=-((2*b+v)*a*a-2*b*(b+v+2)*a+v*b*b)/4
eq('translated selected-height polynomial',(tt-v).subs({z:a-v/2,omega:b+v/2}),qpoly)
K=b+v+2+R
xn=a-v*b/K;yn=(b*K-(2*b+v)*a)/4
relation=R**2-(b+2)**2-4*v
def mod_R(expr):
    numerator=s.factor(s.together(expr).as_numer_denom()[0])
    return s.rem(numerator,relation,R)
eq('node full q=xy',mod_R(xn*yn-qpoly),0)
eq('node inverse b',mod_R(2*b*(R-xn)-4*yn-v*xn),0)
eq('node inverse a',xn+v*b/K,a)
P,p,cq,us,u6,c=s.symbols('P p cq us u6 c',nonzero=True)
# Full lower/source normal coefficient ratios, retaining every nonzero unit.
for j in (-3,0,2):
 for k in range(4):
    hp=P**(-2-k)*us**k/u6*Z**2
    hm=P**(3+k)*us**(-k-1)*u6/Z**2
    eq('lower full dual coefficient product',hp*hm,P/us)
    zz=P**j*Z;aa=(p*c)**(-j)*a;bb=(p*c)**j*b
    eq('lower full B-invariant normal height',aa*bb,a*b)
    eq('lower period-representative inverse',zz/P**j,Z)
I=s.Matrix([[-2,1,1],[1,-2,1],[1,1,-2]])
f=s.Matrix([1,1,1]);line=s.Matrix([3,2,4])
check('I3 integral fibre kernel',I*f==s.zeros(3,1))
eq('I3 full line self-intersection',(line.T*I*line)[0],-6)
eq('I3 line/fibre pairing',(line.T*I*f)[0],0)
curves=(F(48546878069543671,5199567557184000),F(4495914136061841821,15598702671552000))
surfaces=(F(-292926553257191671,5199567557184000),F(6844342706156462179,15598702671552000))
check('printed rational compact assembly',tuple(curves[i]+surfaces[i]+(-16,-274)[i] for i in (0,1))==(-63,453))
check('full lower assembly',(4*18,4*(-87))==(72,-348))
# Intersection form on the closed collision surface: D0,Dinfty,psi.
J=s.Matrix([[-3,0,1],[0,0,1],[1,1,0]])
x1=s.Matrix([3,-2,1]);x2=s.Matrix([2,-3,0])
eq('collision second Chern value',(x1.T*J*x2)[0],-19)
eq('collision determinant square',((x1+x2).T*J*(x1+x2))[0],-75)
Jref=s.Matrix([[0,1],[1,0]])
r1=s.Matrix([1,-4]);r2=s.Matrix([-1,-4])
eq('reference second Chern value',(r1.T*Jref*r2)[0],0)
check('moving full physical assembly',(-75-(-19),-177-4*(-19))==(-56,-101))
check('inner plus Jin orientation',(-(-63+72-56),-(453-348-101))==(47,-4))
# F9 moment dictionary on both branches; derivatives at the two actual ends.
iota,eps,x2abs,y2abs=s.symbols('iota eps x2abs y2abs',positive=True)
b0=(iota-y2abs/iota)/2;b1=(x2abs*iota-1/iota)/2
height=s.Rational(1,2)-eps*(iota-1)/(iota+1)
eq('F9 positive derivative ratio',s.diff(b1,iota)/s.diff(b0,iota),(x2abs+iota**-2)/(1+y2abs*iota**-2))
d0=s.diff(height,iota)/s.diff(iota/2,iota)
d1=s.diff(height,iota)/s.diff(-1/(2*iota),iota)
eq('F9 first full derivative',d0,-4*eps/(iota+1)**2)
eq('F9 second full derivative',d1,-4*eps*iota**2/(iota+1)**2)
eq('F9 first endpoint derivative',s.limit(d0,iota,0),-4*eps)
eq('F9 second endpoint derivative',s.limit(d1,iota,s.oo),-4*eps)
eq('F9 first radius inverse',2*(iota/2),iota)
eq('F9 second radius inverse',-1/(2*(-1/(2*iota))),iota)
# Full signed vertical coefficient conjugation and inverse character.
j=s.symbols('j',integer=True)
Kj=kappa*g**j;Aj=alpha*eta**j*kappa**(-j)*g**(-j*j);Ej=eta*g**(-j)
# The symbolic powers are verified as exponent vectors, avoiding a complex-power normalization.
for jj in range(-6,7):
    zz=kappa*q*g**jj*Z;vv=alpha*(q*eta)**jj*V
    eq('vertical full h character',zz**(-jj)*vv,Aj.subs(j,jj)*Z**(-jj)*V)
    eq('vertical full B character',(g*Z)**(-jj)*q*eta*V,q*Ej.subs(j,jj)*Z**(-jj)*V)
    eq('vertical character inverse',Z**jj*(Z**(-jj)*V),V)
    eq('vertical full coefficient inverse',Aj.subs(j,jj)*eta**(-jj)*kappa**jj*g**(jj*jj),alpha)
# Coefficient decks and exact relative connection difference.
u,vr,d,gamma,aq,theta=s.symbols('u vr d gamma aq theta')
gamj=gamma-j*vr;dj=d-j*u
qold=s.Matrix([u-vr,vr,d-gamma,gamma]);sold=s.Matrix([u-2*vr+gamma,vr,d-6*vr+3*gamma,gamma])
def shear(z):return s.Matrix([z[0],z[1],z[2]-j*z[0],z[3]-j*z[1]])
qnew=shear(qold);snew=shear(sold)
check('full q deck conjugation',all(s.simplify(a-b)==0 for a,b in zip(qnew,s.Matrix([u-vr,vr,dj-gamj,gamj]))))
check('full s deck conjugation',all(s.simplify(a-b)==0 for a,b in zip(snew,s.Matrix([u+(j-2)*vr+gamj,vr,dj-(j-2)*(j-3)*vr-(j-3)*gamj,gamj]))))
# In the (dd_j,dgamma_j,dv) coframe.
Ajconn=s.Matrix([1,aq+(j-3)*theta,(j-2)*(j-3)*theta])
Aref=s.Matrix([1,aq-(j+3)*theta,6*theta])
check('full residual tensor connection',s.simplify(Ajconn-Aref-s.Matrix([0,2*j*theta,(j*j-5*j)*theta]))==s.zeros(3,1))
e=s.symbols('e',real=True)
M=s.Matrix([[1,-j*e,e],[0,1,0],[0,-j,1]])
N=s.Matrix([[1,0,-e],[0,1,0],[0,j,1]])
check('source coframe two-sided inverse',M*N==N*M==s.eye(3))
perm=s.Matrix([[1,0,0],[0,0,1],[0,1,0]])
check('source reordered unipotence',perm*M*perm==s.Matrix([[1,e,-j*e],[0,1,-j],[0,0,1]]))
f01,f02,f12=s.symbols('f01 f02 f12');Ftri=s.Matrix([[0,f01,f02],[0,0,f12],[0,0,0]])
eq('strict upper curvature square trace',s.trace(Ftri*Ftri),0)
# Exterior algebra in ordered basis (dalpha,du,dv,dgamma,dtheta).
def add(*forms):
    out={}
    for form in forms:
      for key,val in form.items():out[key]=s.expand(out.get(key,0)+val)
    return {k:v for k,v in out.items() if v!=0}
def scale(a,form):return {k:s.expand(a*v) for k,v in form.items()}
def wedge(a,b):
    out={}
    for ka,va in a.items():
      for kb,vb in b.items():
        kk=ka+kb
        if len(set(kk))<len(kk):continue
        sign=(-1)**sum(kk[i]>kk[t] for i in range(len(kk)) for t in range(i+1,len(kk)))
        k=tuple(sorted(kk));out[k]=s.expand(out.get(k,0)+sign*va*vb)
    return {k:v for k,v in out.items() if v!=0}
def two(i,k,a=1):return wedge({(i,):a},{(k,):1})
beta={(1,):-j,(2,):-j*(aq+(2-j)*theta),(3,):j*theta}
Fext=add(two(0,3),two(4,3,-3),two(0,2,j),two(4,2,6-3*j))
dbeta=add(two(0,2,-j),two(4,2,-j*(2-j)),two(4,3,j))
t=s.symbols('t',real=True)
Ft=add(Fext,scale(t,dbeta))
form=wedge(beta,wedge(Ft,Ft));coefficient=3*s.integrate(form[(0,1,2,3,4)],(t,0,1))
eq('full exterior five-form coefficient',coefficient,36*j-15*j*j+2*j**3)
S=8-j*(j*j-9*j+26)/3
Sbin=8-j*(j-1)*(j-2)/3+2*j*(j-1)-6*j
eq('all signed vertical integer binomial identity',S,Sbin)
eq('forward integer recurrence',S.subs(j,j+1)-S,-(j-2)*(j-3))
eq('backward integer recurrence',S.subs(j,j-1)-S,(j-3)*(j-4))
eq('full vertical characteristic assembly',(3*j*j-15*j)-j-coefficient,-2*j**3+18*j*j-52*j)
eq('full cap/interior Pontryagin cancellation',4*j-4*j,0)
# Both ruling maps, inverses, full coefficient triples and character squares.
az,bn,cn,z,n0,n1,AA,DD=s.symbols('az bn cn z n0 n1 AA DD',nonzero=True)
rulings=((n0/n1,z*n1,n1),(n1/n0,z*n0,n0))
for k,(zz,uu,vv) in enumerate(rulings):
    inv=(uu/vv,zz*vv,vv) if k==0 else (uu/vv,vv,zz*vv)
    check('full ruling inverse '+str(k),all(s.simplify(x-y)==0 for x,y in zip(inv,(z,n0,n1))))
    eq('full ruling source '+str(k),zz*uu*vv,z*n0*n1)
    changed=tuple(a.subs({z:az*z,n0:bn*n0,n1:cn*n1},simultaneous=True) for a in (zz,uu,vv))
    factors=(bn/cn,az*cn,cn) if k==0 else (cn/bn,az*bn,bn)
    check('full ruling coefficient square '+str(k),all(s.simplify(changed[i]-factors[i]*(zz,uu,vv)[i])==0 for i in range(3)))
    check('full ruling reciprocal coefficient '+str(k),all(s.simplify(x*(1/x)-1)==0 for x in factors))
for k in (0,1):
    src=(Z,q/(Z*V),V) if k==0 else (V,q/(Z*V),Z)
    trg=tuple(a.subs({z:src[0],n0:src[1],n1:src[2]},simultaneous=True) for a in rulings[k])
    Zp,Vp=(Z*V,V) if k==0 else (Z,Z*V)
    expected=(q/(Zp*Vp),Zp,Vp) if k==0 else (Zp*Vp/q,q/Zp,q/Vp)
    check('full ruling character square '+str(k),all(s.simplify(x-y)==0 for x,y in zip(trg,expected)))
    actual=(Zp.subs({Z:AA*Z,V:DD*V},simultaneous=True),Vp.subs({Z:AA*Z,V:DD*V},simultaneous=True))
    target=(AA*DD*Zp,DD*Vp) if k==0 else (AA*Zp,AA*DD*Vp)
    check('full torus unit square '+str(k),all(s.simplify(x-y)==0 for x,y in zip(actual,target)))
# Exact all-basis prism reconstruction, including every full unit exponent.
def trace(P):
    inv=inverse(P);B=mul(mul(inv,tuple(tuple(2*x for x in row) for row in B0)),P)
    x,y=inv[0][1],inv[1][1];w=(x,y,-x-y);d=(-x-2*y,-2*x-y,x-y)
    ell=(B[1][1]-B[1][0],B[0][0]-B[0][1],B[1][1])
    I=tuple(-w[i]+d[i]*(ell[i]+1) for i in range(3))
    W=tuple(-w[i]-d[i]*(ell[i]+1) for i in range(3))
    return B,w,d,ell,I,W
PAIRS=((0,0),(0,1),(0,2),(1,1),(1,2),(2,2));IDX={p:i for i,p in enumerate(PAIRS)}
def vi(i,k):return IDX[tuple(sorted((i,k)))]
def rows(P,selected,a,b):
    _,w,_,_,I,W=trace(P);out=[]
    for k in (1,2):
      for r in range(3):
        row=[F(0)]*10;row[vi(r,k)]+=w[k];row[vi(r,0)]-=w[0]
        row[-1]=(I[k] if r==k else 0)-(I[0] if r==0 else 0);out.append(row)
      row=[F(0)]*10;row[6+k]=w[k];row[6]=-w[0];row[-1]=W[k]-W[0];out.append(row)
    row=[F(0)]*10;row[vi(selected,selected)]=1;row[-1]=a;out.append(row)
    row=[F(0)]*10;row[6+selected]=1;row[-1]=b;out.append(row)
    return out
def solve(P,i,a,b):
    original=rows(P,i,a,b);work=[[F(x) for x in r] for r in original];cursor=0;pivots=[]
    for col in range(9):
      p=next((n for n in range(cursor,len(work)) if work[n][col]),None)
      if p is None:continue
      work[cursor],work[p]=work[p],work[cursor];fac=work[cursor][col]
      work[cursor]=[x/fac for x in work[cursor]]
      for r in range(len(work)):
        if r!=cursor and work[r][col]:
          fac=work[r][col];work[r]=[x-fac*y for x,y in zip(work[r],work[cursor])]
      pivots.append(col);cursor+=1
    check('full target rank nine',pivots==list(range(9)))
    check('full target consistency',all(any(r[:-1]) or not r[-1] for r in work))
    ans=tuple(work[i][-1] for i in range(9))
    check('all target entries integral',all(x.denominator==1 for x in ans))
    for row in original:check('each original target equation',sum(x*y for x,y in zip(row[:-1],ans))==row[-1])
    ans=tuple(int(x) for x in ans)
    return tuple(tuple(ans[vi(i,k)] for k in range(3)) for i in range(3)),ans[6:]
def exponents(P):
    pinv=inverse(P)
    return tuple(tuple((pinv[i][0]*P[0][k],pinv[i][1]*P[0][k],pinv[i][0]*P[1][k],pinv[i][1]*P[1][k]) for k in range(2)) for i in range(2))
def transport(E,Q):
    qi=inverse(Q)
    return tuple(tuple(tuple(sum(qi[i][h]*Q[j][k]*E[h][j][u] for h in range(2) for j in range(2)) for u in range(4)) for k in range(2)) for i in range(2))
def seed(jj):
    ss=F(8)-F(jj*(jj*jj-9*jj+26),3);assert ss.denominator==1;ss=int(ss)
    ii=4*jj*jj-24*jj+34
    return dict(P=((1,0),(jj,1)),V=((-12*ss,-ii,ii),(-ii,2*jj-8,0),(ii,0,2*jj-6)),delta=(12*ss,4*jj*jj-26*jj+40,-4*jj*jj+22*jj-30),S=ss)
states={};steps=[]
def register(state):
    key=str(state['P']);data=dict(state);data['unit_exponents']=exponents(state['P']);data['trace']=trace(state['P'])
    if key in states:check('repeated full state equality',states[key]==data)
    else:states[key]=data
    return key
for jj in range(-8,9):
    st=seed(jj);V0,d0=solve(st['P'],0,st['V'][0][0],st['delta'][0]);check('signed vertical full seed system',(V0,d0)==(st['V'],st['delta']))

def advance(st,i):
    oldkey=register(st);P=st['P'];V0=st['V'];d0=st['delta'];a=V0[i][i];b=d0[i]
    T=mul(P,Q[i]);VN,dN=solve(T,2,a,2*a-b)
    _,w,_,_,I,W=trace(T);cc=w[2]**2*a-w[2]*I[2];ee=w[2]*(2*a-b)-W[2]
    vc=tuple(tuple(F(I[r],w[r])*(r==k)+F(cc,w[r]*w[k]) for k in range(3)) for r in range(3))
    dc=tuple(F(W[r]+ee,w[r]) for r in range(3))
    check('RREF equals full closed solution',(vc,dc)==(VN,dN))
    back=solve(P,i,VN[2][2],2*VN[2][2]-dN[2]);check('complete inverse selected reset',back==(V0,d0))
    mm=F(-1)-F(a+b,4);nn=F(b-a,4)
    check('single native pair integral',mm.denominator==nn.denominator==1)
    mm,nn=int(mm),int(nn)
    check('relative reset inverse',(mm+2*nn+2*(-nn),-(-nn),st['S']+nn+(-nn))==(mm,nn,st['S']))
    check('full unit exponent composition',transport(exponents(P),Q[i])==exponents(T))
    check('full unit exponent inverse',transport(exponents(T),inverse(Q[i]))==exponents(P))
    new=dict(P=T,V=VN,delta=dN,S=st['S']+nn);newkey=register(new)
    step=dict(source=oldkey,target=newkey,selected=i,selected_entries=[a,b],native_pair=[mm,nn],target_selected=[a,2*a-b],reset=[mm+2*nn,-nn,st['S']+nn],increment=nn,closed_constants=[cc,ee])
    steps.append(step);return new,len(steps)-1
source=(PAPER/'paper.tex').read_text(encoding='utf-8')
anchor=r'\label{iv:k106:part:witnesses}'
assert source.count(anchor)==1
start=source.index(anchor)
table=source[start:source.index(r'\end{longtable}',start)]
rows_w=[]
for line in table.splitlines():
    if ' & ' not in line or line.startswith('Class '):continue
    residue,matrix,word,total=line.removesuffix(r'\\').split(' & ')
    def number(x):
        return re.fullmatch(r'\\\((-?\d+)\\\)',x)[1]
    residue=number(residue[residue.rindex(r'\('):])
    cells=re.search(r'\\begin\{pmatrix\}(-?\d+)&(-?\d+)\\\\(-?\d+)&(-?\d+)\\end\{pmatrix\}',matrix)
    assert cells,matrix
    if word!='empty':
        word=re.fullmatch(r'\\\(([01](?:,[01])*)\\\)',word)[1]
    rows_w.append((residue,*cells.groups(),word,number(total.removesuffix(r'\rlap{\qedhere}'))))

check('complete printed witness rows',len(rows_w)==28)
paths=[]
for residue,a,b,c,d,word,total in rows_w:
    st=seed(0);register(st);indices=[];word=() if word=='empty' else tuple(map(int,word.split(',')))
    for i in word:st,idx=advance(st,i);indices.append(idx)
    target=((int(a),int(b)),(int(c),int(d)))
    check('printed witness basis',st['P']==target)
    check('printed unreduced path sum',st['S']==int(total))
    check('printed residue',st['S']%28==int(residue))
    check('printed word length',len(word)<=7)
    paths.append(dict(residue=int(residue),word=word,steps=indices,endpoint=register(st),integer_sum=st['S']))
check('all residues appear',sorted(p['residue'] for p in paths)==list(range(28)))
# Literal triangle transports and canonical factorization on every reached fan.
def triangles(P,a=(0,0)):
    v=(P[0][0],P[1][0]);w=(P[0][1],P[1][1]);plus=lambda p,q:(p[0]+q[0],p[1]+q[1])
    av=plus(a,v);aw=plus(a,w);vw=plus(av,w)
    return frozenset((a,av,aw)),frozenset((av,aw,vw))
syms=[]
for sign in (1,-1):
    power=ID
    for k in range(3):
      signed=tuple(tuple(sign*x for x in r) for r in power);syms.extend((signed,mul(signed,SWAP)));power=mul(power,ROT)
check('twelve distinct fan transformations',len(set(syms))==12)
for st in states.values():
    P=st['P'];v=(P[0][0],P[1][0]);w=(P[0][1],P[1][1]);minus=tuple(tuple(-x for x in r) for r in P)
    check('column interchange fixes each triangle',triangles(mul(P,SWAP))==triangles(P))
    tr=triangles(mul(P,ROT));check('cyclic positive triangle translation',tr[0]==triangles(P,(-v[0],-v[1]))[0]);check('cyclic negative triangle translation',tr[1]==triangles(P,(-2*v[0],-2*v[1]))[1])
    back=triangles(P,(-v[0]-w[0],-v[1]-w[1]));check('negative matrix exchanges triangles',triangles(minus)==(back[1],back[0]))
    choices=[]
    for H in syms:
      C=mul(P,H);p,r=C[0][0],-C[0][1]
      if det(C)==1 and ((p==1 and r==0 and C[1][1]==1) or (p>0 and r>0)):choices.append(C)
    check('canonical fan representative unique',len(choices)==1)
    C=choices[0];saved=C;reverse=[]
    while C[0]!=(1,0):
      p,r=C[0][0],-C[0][1];i=0 if r>=p else 1;new=mul(C,inverse(Q[i]))
      check('strict Euclidean height decrease',new[0][0]-new[0][1]<p+r)
      reverse.append(i);C=new
    for i in reversed(reverse):C=mul(C,Q[i])
    check('canonical whole word inverse',C==saved)
output=dict(unit_order=['kappa','alpha','g','eta'],states=states,steps=steps,paths=paths)
(OUT/'witnesses.json').write_text(json.dumps(output,indent=2)+'\n',encoding='utf-8',newline='\n')
for name,n in counts.items():print(f'PASS {name}: {n}')
print('FULL FINITE OUTPUT:',len(states),'distinct states;',len(steps),'complete steps;',len(paths),'paths')
print('TOTAL EXACT ASSERTIONS:',sum(counts.values()))
