"""Prism systems, canonical fan factorizations and fourteen witnesses of 02T8.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from fractions import Fraction as F
from pathlib import Path
from collections import Counter
import hashlib
import itertools
import json
import sympy as sp

OUT = Path(__file__).resolve().parents[2]/'results'/'selected_caps'
checks=Counter()
def check(name,value):
    if not bool(value):
        raise AssertionError(name)
    checks[name]+=1
def equal(name,a,b):
    check(name,sp.simplify(a-b)==0)
def matmul(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(len(B)))
                       for j in range(len(B[0]))) for i in range(len(A)))
def det(P):
    return P[0][0]*P[1][1]-P[0][1]*P[1][0]
def inv(P):
    d=det(P)
    assert d in (-1,1)
    return ((P[1][1]//d,-P[0][1]//d),(-P[1][0]//d,P[0][0]//d))
ID=((1,0),(0,1))
Q=(((1,-1),(0,1)),((1,0),(-1,1)))
ROT=((-1,-1),(1,0))
SWAP=((0,1),(1,0))
symmetries=[]
for sign in (1,-1):
    power=ID
    for k in range(3):
        S=tuple(tuple(sign*x for x in row) for row in power)
        symmetries.extend([S,matmul(S,SWAP)])
        power=matmul(power,ROT)
check('twelve exact fan symmetries',len(set(symmetries))==12)
for S in symmetries:
    check('fan symmetry inverse',matmul(S,inv(S))==ID)

def canonical(P):
    candidates=[]
    for S in symmetries:
        C=matmul(P,S)
        if det(C)!=1:
            continue
        p,r=C[0][0],-C[0][1]
        vertical=(p==1 and r==0 and C[1][1]==1)
        if vertical or (p>0 and r>0):
            candidates.append((C,S))
    check('canonical representative unique',len(candidates)==1)
    return candidates[0]

def word(C):
    reverse=[]
    while C[0]!=(1,0):
        p,r=C[0][0],-C[0][1]
        assert p>0 and r>0 and det(C)==1
        i=0 if r>=p else 1
        parent=matmul(C,inv(Q[i]))
        pp,rr=parent[0][0],-parent[0][1]
        check('strict Euclidean height decrease',pp+rr<p+r)
        reverse.append(i)
        C=parent
    check('vertical endpoint form',C[1][1]==1)
    return C[1][0],tuple(reversed(reverse))

def trace(P,scale):
# Scale four describes the double of 02T8, and scale three the single of 02VJ.
    Pinv=inv(P)
    W=((-2*scale,0),(0,0))
    B=matmul(matmul(Pinv,W),P)
    x,y=Pinv[0][1],Pinv[1][1]
    w=(x,y,-x-y)
    d=(-x-2*y,-2*x-y,x-y)
    ell=(B[1][1]-B[1][0],B[0][0]-B[0][1],B[1][1])
    t=-scale
    I=tuple(t*w[i]+d[i]*(ell[i]-t) for i in range(3))
    J=tuple(t*w[i]-d[i]*(ell[i]-t) for i in range(3))
    return B,w,d,ell,I,J

def seed(j,scale):
    P=((1,0),(j,1))
    if scale==4:
        V=((24*j*(j-1),8-16*j,16*j-8),(8-16*j,0,0),(16*j-8,0,0))
        delta=(-24-24*j*(j-1),16*j-16,-16*j)
        S=-1-2*j*(j-1)
    else:
        V=((18*j*(j-1),6-12*j,12*j-6),(6-12*j,0,0),(12*j-6,0,0))
        delta=(-12-18*j*(j-1),12*j-12,-12*j)
        S=-1-3*j*(j-1)
    return dict(P=P,V=V,delta=delta,S=S)

PAIRS=((0,0),(0,1),(0,2),(1,1),(1,2),(2,2))
INDEX={pair:i for i,pair in enumerate(PAIRS)}
def vidx(a,b):
    return INDEX[tuple(sorted((a,b)))]
def equations(P,scale,selected,c,e):
    _,w,_,_,I,J=trace(P,scale)
    rows=[]
    for i in (1,2):
        for r in range(3):
            row=[F(0)]*10
            row[vidx(r,i)]+=w[i]
            row[vidx(r,0)]-=w[0]
            row[-1]=(I[i] if r==i else 0)-(I[0] if r==0 else 0)
            rows.append(row)
        row=[F(0)]*10
        row[6+i]=w[i]
        row[6]=-w[0]
        row[-1]=J[i]-J[0]
        rows.append(row)
    row=[F(0)]*10
    row[vidx(selected,selected)]=1
    row[-1]=c
    rows.append(row)
    row=[F(0)]*10
    row[6+selected]=1
    row[-1]=e
    rows.append(row)
    return rows

def solve(P,scale,selected,c,e):
    original=equations(P,scale,selected,c,e)
    rows=[[F(x) for x in r] for r in original]
    pivots=[]
    cursor=0
    for col in range(9):
        p=next((i for i in range(cursor,len(rows)) if rows[i][col]),None)
        if p is None:
            continue
        rows[cursor],rows[p]=rows[p],rows[cursor]
        factor=rows[cursor][col]
        rows[cursor]=[x/factor for x in rows[cursor]]
        for r in range(len(rows)):
            if r!=cursor and rows[r][col]:
                factor=rows[r][col]
                rows[r]=[a-factor*b for a,b in zip(rows[r],rows[cursor])]
        pivots.append(col)
        cursor+=1
    check('ten-equation rank nine',pivots==list(range(9)))
    check('ten-equation consistency',all(any(r[:-1]) or not r[-1] for r in rows))
    answer=tuple(rows[i][-1] for i in range(9))
    for row in original:
        check('every original prism equation',sum(a*b for a,b in zip(row[:-1],answer))==row[-1])
    check('all nine target entries integral',all(x.denominator==1 for x in answer))
    answer=tuple(int(x) for x in answer)
    V=tuple(tuple(answer[vidx(i,j)] for j in range(3)) for i in range(3))
    delta=answer[6:]
    return V,delta

states={}
def advance(state,i,scale):
    P,V,delta,S=state['P'],state['V'],state['delta'],state['S']
    c,e=V[i][i],delta[i]
    target=matmul(P,Q[i])
    Vnew,dnew=solve(target,scale,2,c,2*c-e)
    _,w,_,_,I,J=trace(target,scale)
    C=w[2]**2*c-w[2]*I[2]
    E=w[2]*(2*c-e)-J[2]
    closed=tuple(tuple(F(I[r],w[r])*(r==s)+F(C,w[r]*w[s])
                       for s in range(3)) for r in range(3))
    dclosed=tuple(F(J[r]+E,w[r]) for r in range(3))
    check('RREF equals complete closed solution',closed==Vnew and dclosed==dnew)
    denominator=4 if scale==4 else 2
    increment=F(e-c,denominator)
    check('native right integer',increment.denominator==1)
    # Reverse selected entries and resolve the complete old system.
    Vold,dold=solve(P,scale,i,Vnew[2][2],2*Vnew[2][2]-dnew[2])
    check('full selected inverse',Vold==V and dold==delta)
    result=dict(P=target,V=Vnew,delta=dnew,S=S+int(increment))
    key=(scale,target)
    if key in states:
        check('repeated complete target',states[key]==result)
    else:
        states[key]=result
    return result

def affine(a,b):
    P=a['P']
    check('affine same target basis',P==b['P'])
    check('full affine variation',all(F(a['V'][i][j])*3==F(b['V'][i][j])*4
                                     for i in range(3) for j in range(3)))
    _,w,_,_,I,J=trace(P,4)
    _,_,_,_,I6,J6=trace(P,3)
    check('full trace scaling',all(3*I[i]==4*I6[i] and 3*J[i]==4*J6[i] for i in range(3)))
    if w[0]==0:
        difference=(-8,0,0)
    else:
        D=w[0]*w[1]*w[2]
        difference=tuple(F(8*D,z) for z in w)
    check('full affine derivative',all(F(a['delta'][i])-F(4,3)*b['delta'][i]==difference[i]
                                      for i in range(3)))
    N=w[0]**2+w[0]*w[1]+w[1]**2
    check('integer affine return',F(a['S'])==F(2,3)*(b['S']+1)-N)
    check('affine inverse on integral image',F(3,2)*(a['S']+N)-1==b['S'])
    check('divisible affine numerator',(b['S']+1)%3==0)
    check('odd image',a['S']%2==1)

eps,Delta,xe,ye,te,qe=sp.symbols('eps Delta xe ye te qe',nonzero=True)
Delta0=1-3*eps**2
xo,yo,to=eps**2/Delta0**2*xe,eps**3/Delta0**3*ye,eps**4/Delta0**3*te
r=eps**2*(3*eps**2-2)/Delta0**2
equal('original/native polynomial square',
      (yo**2-xo**3-r*xo**2-to*xo-to**2)*Delta0**6/eps**6,
      ye**2-xe**3-(3*eps**2-2)*xe**2-Delta0*te*xe-eps**2*te**2)
equal('half-rotation original x',xo.subs(eps,-eps),xo)
equal('half-rotation original y',yo.subs({eps:-eps,ye:-ye},simultaneous=True),yo)
equal('half-rotation original height',to.subs(eps,-eps),to)
Z,v,q,kappa,alpha,g,eta=sp.symbols('Z v q kappa alpha g eta',nonzero=True)
for j in range(-5,6):
    Kj=kappa*g**j
    Aj=alpha*eta**j*kappa**(-j)*g**(-j*j)
    Ej=eta*g**(-j)
    # H B^j followed by the exact character shear.
    zz=kappa*q*g**j*Z
    vv=alpha*(q*eta)**j*v
    equal('full shear H source',zz,Kj*q*Z)
    equal('full shear H line',zz**(-j)*vv,Aj*Z**(-j)*v)
    equal('full shear B line',(g*Z)**(-j)*q*eta*v,q*Ej*Z**(-j)*v)
    equal('shear character inverse',Z**j*(Z**(-j)*v),v)

j,a=sp.symbols('j a',real=True)
S=sp.Matrix([[1,a,-j*a],[0,1,-j],[0,0,1]])
Sinv=sp.Matrix([[1,-a,0],[0,1,j],[0,0,1]])
check('coframe matrix two-sided inverse',S*Sinv==Sinv*S==sp.eye(3))
M=Sinv*S.diff(a)
check('full Maurer nilpotence',M*M==sp.zeros(3))
u,b,gam,T,G,da,dT,dG,du,db,dgam=sp.symbols('u b gam T G da dT dG du db dgam')
omega=du+T*db+G*dgam
dz=omega+b*dT+gam*dG
dzprime=dz+(gam-j*b)*da+a*(dgam-j*db)
omegaprime=sp.expand(dzprime-b*(dT+j*dG)-(gam-j*b)*(dG+da))
equal('full coframe differential including base columns',omegaprime,omega+a*dgam-j*a*db)

def wedge(A,B):
    out={}
    for ia,va in A.items():
        for ib,vb in B.items():
            if set(ia)&set(ib):
                continue
            seq=ia+ib
            sign=(-1)**sum(seq[r]>seq[s] for r in range(len(seq)) for s in range(r+1,len(seq)))
            key=tuple(sorted(seq))
            out[key]=sp.expand(out.get(key,0)+sign*va*vb)
    return {k:sp.simplify(v) for k,v in out.items() if sp.simplify(v)!=0}
def add(A,B):
    keys=set(A)|set(B)
    return {k:sp.simplify(A.get(k,0)+B.get(k,0)) for k in keys
            if sp.simplify(A.get(k,0)+B.get(k,0))!=0}
aq,theta,s=sp.symbols('aq theta s')
beta={(1,):-j,(2,):-j*aq+4*j*theta}
Fext={(0,3):1,(0,2):j}
dbeta={(0,2):-j,(2,4):-4*j}
check('collar F square',wedge(Fext,Fext)=={})
check('collar difference square',wedge(dbeta,dbeta)=={})
product=wedge(wedge(beta,Fext),dbeta)
equal('oriented triple product',product[(0,1,2,3,4)],4*j*j)
curv=add(Fext,{k:s*v for k,v in dbeta.items()})
cube=wedge(beta,wedge(curv,curv))
equal('complete outward cubic transgression',
      -3*sp.integrate(cube[(0,1,2,3,4)],(s,0,1)),-12*j*j)

A,B,C,D,z,n0,n1=sp.symbols('A B C D z n0 n1',nonzero=True)
forward=(n0/n1,z*n1,n1)
inverse=(forward[1]/forward[2],forward[0]*forward[2],forward[2])
check('first ruling inverse',tuple(map(sp.simplify,inverse))==(z,n0,n1))
forward2=(n1/n0,z*n0,n0)
inverse2=(forward2[1]/forward2[2],forward2[2],forward2[0]*forward2[2])
check('second ruling inverse',tuple(map(sp.simplify,inverse2))==(z,n0,n1))
for az,bn,cn in [(A,1/(A*D),D),(D,1/(A*D),A),(1/(A*D),A,D)]:
    moved=(az*z,bn*n0,cn*n1)
    target=(moved[1]/moved[2],moved[0]*moved[2],moved[2])
    lifted=(bn/cn*forward[0],az*cn*forward[1],cn*forward[2])
    check('full first ruling coefficient square',all(sp.simplify(x-y)==0 for x,y in zip(target,lifted)))
    target2=(moved[2]/moved[1],moved[0]*moved[1],moved[1])
    lifted2=(cn/bn*forward2[0],az*bn*forward2[1],bn*forward2[2])
    check('full second ruling coefficient square',all(sp.simplify(x-y)==0 for x,y in zip(target2,lifted2)))
    equal('full normal height',moved[0]*moved[1]*moved[2],z*n0*n1)

X,Y=sp.symbols('X Y')
w=(X,Y,-X-Y)
Dprod=sp.prod(w)
N=X*X+X*Y+Y*Y
for edge,wp in enumerate(((X+Y,Y,-X-2*Y),(X,X+Y,-2*X-Y))):
    equal('all-range affine selected arrow',sp.prod(wp)/wp[2],-Dprod/w[edge])
    equal('all-range quadratic increment',wp[0]**2+wp[0]*wp[1]+wp[1]**2-N,-2*Dprod/w[edge])

for j0 in range(-40,41):
    s4,s3=seed(j0,4),seed(j0,3)
    for scale,state in ((4,s4),(3,s3)):
        got=solve(state['P'],scale,0,state['V'][0][0],state['delta'][0])
        check('full signed vertical seed',got==(state['V'],state['delta']))
    affine(s4,s3)

witness_input=[
(1,((6,-7),(-5,6)),'0111110',-17639),
(3,((3,-1),(-2,1)),'011',-165),
(5,((9,-5),(-7,4)),'011101',-21415),
(7,((5,-4),(-1,1)),'00001',-385),
(9,((1,-2),(0,1)),'00',-19),
(11,((4,-1),(-3,1)),'0111',-465),
(13,((2,-1),(-1,1)),'01',-43),
(15,((3,-5),(-1,2)),'0010',-601),
(17,((7,-3),(-2,1)),'00011',-991),
(19,((1,-3),(0,1)),'000',-37),
(21,((1,-1),(0,1)),'0',-7),
(23,((1,-4),(0,1)),'0000',-61),
(25,((7,-10),(-2,3)),'000110',-6667),
(27,((1,-7),(0,1)),'0000000',-169)]
witnesses=[]
for residue,P,letters,total in witness_input:
    s4,s3=seed(0,4),seed(0,3)
    path=[dict(double=s4,single=s3)]
    for letter in letters:
        s4=advance(s4,int(letter),4)
        s3=advance(s3,int(letter),3)
        affine(s4,s3)
        path.append(dict(double=s4,single=s3))
    check('full displayed witness',s4['P']==P and s4['S']==total and total%28==residue)
    witnesses.append(dict(residue=residue,word=letters,path=path))

# All bounded inputs are mapped through the exact same-fan orbit;
# each distinct canonical fan is then solved by its complete word.
inputs=[]
fans={}
for aa,bb,cc,dd in itertools.product(range(-18,19),repeat=4):
    P=((aa,bb),(cc,dd))
    if det(P) not in (-1,1):
        continue
    C,change=canonical(P)
    Pinv,Cinv=inv(P),inv(C)
    x,y=Pinv[0][1],Pinv[1][1]
    xx,yy=Cinv[0][1],Cinv[1][1]
    check('identical-fan norm',x*x+x*y+y*y==xx*xx+xx*yy+yy*yy)
    inputs.append(dict(P=P,canonical=C,change=change))
    fans[C]=None
for C in sorted(fans):
    j0,letters=word(C)
    s4,s3=seed(j0,4),seed(j0,3)
    for edge in letters:
        s4=advance(s4,edge,4)
        s3=advance(s3,edge,3)
        affine(s4,s3)
    affine(s4,s3)
    check('canonical word reconstructs basis',s4['P']==C)
    fans[C]=dict(seed=j0,word=''.join(map(str,letters)),double=s4,single=s3)

record=dict(
            inputs=inputs,fans=[fans[C] for C in sorted(fans)],
            complete_states=[states[k] | {'scale':k[0]} for k in sorted(states)],
            witnesses=witnesses,check_groups=dict(checks))
path=OUT/'words.json'
encoded=json.dumps(record,indent=2,sort_keys=True)+'\n'
path.write_text(encoded,encoding='utf-8',newline='\n')
for name,n in checks.items():
    print(f'PASS {name}: {n}')
print('bounded GL2 inputs:',len(inputs))
print('canonical fans:',len(fans))
print('distinct complete target states across both systems:',len(states))
print('full fourteen witness paths:',len(witnesses))
print('exact checked assertions:',sum(checks.values()))
print('witness JSON SHA256:',hashlib.sha256(encoded.encode()).hexdigest())
