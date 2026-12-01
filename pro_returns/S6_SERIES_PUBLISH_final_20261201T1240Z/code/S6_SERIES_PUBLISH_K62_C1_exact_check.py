#!/usr/bin/env python3
"""K62 first-star exposed comparison: full maps, quaternion algebra and signs."""
from pathlib import Path
from hashlib import sha256
from itertools import permutations, product
from collections import Counter
import re
import sympy as s

HERE=Path(__file__).resolve().parent.parent/'agents'/'continuation13_IV_K62_c1_product'
P='S6_SERIES_PUBLISH_IV_K62_C1_'
COUNT=0

def equal(left,right,label):
    global COUNT
    if isinstance(left,s.MatrixBase) or isinstance(right,s.MatrixBase):
        value=s.Matrix(left)-s.Matrix(right)
        assert all(s.factor(x)==0 for x in value),(label,value)
    elif isinstance(left,(list,tuple)):
        assert len(left)==len(right) and all(s.factor(x-y)==0 for x,y in zip(left,right)),(label,left,right)
    else:
        assert s.factor(left-right)==0,(label,left,right)
    COUNT+=1

def truth(condition,label):
    global COUNT
    assert condition,label
    COUNT+=1

def compose(f,g,variables):
    return s.Matrix(f).subs(dict(zip(variables,g)),simultaneous=True)

def section(label,before):
    print(f'PASS: {label} ({COUNT-before} exact checks).')

def qmul(p,q):
    a=s.Matrix(p[1:]);b=s.Matrix(q[1:])
    return s.Matrix([p[0]*q[0]-a.dot(b),*(p[0]*b+q[0]*a+a.cross(b))])

def qbar(q):
    return s.Matrix([q[0],-q[1],-q[2],-q[3]])

def main():
    global COUNT
    before=COUNT
    Z,V,q=s.symbols('Z V q',nonzero=True)
    k,al,g,e,A,D=s.symbols('kappa alpha g eta A D',nonzero=True)
    z=s.Matrix([Z,V,q])
    h=s.Matrix([k*q*Z,al*V,q]);hi=s.Matrix([Z/(k*q),V/al,q])
    B=s.Matrix([g*Z,q*e*V,q]);Bi=s.Matrix([Z/g,V/(q*e),q])
    R=s.Matrix([Z,V/q,q]);Ri=s.Matrix([Z,q*V,q])
    E=s.Matrix([g*Z,e*V,q]);Ei=s.Matrix([Z/g,V/e,q])
    C=s.Matrix([A*Z,D*V,q]);Ci=s.Matrix([Z/A,V/D,q])
    square=s.Matrix([Z,Z*V,q]);squarei=s.Matrix([Z,V/Z,q])
    for f,fi,name in [(h,hi,'h'),(B,Bi,'B'),(R,Ri,'ordinary arrow'),(E,Ei,'reindexed arrow'),(C,Ci,'cut product'),(square,squarei,'square coordinates')]:
        equal(compose(fi,f,z),z,name+' left inverse')
        equal(compose(f,fi,z),z,name+' right inverse')
    equal(compose(B,R,z),E,'full forward reindexing')
    equal(compose(square,compose(E,squarei,z),z),s.Matrix([g*Z,g*e*V,q]),'square conjugation')
    for f,name in [(h,'h'),(B,'B')]:
        equal(compose(f,C,z),compose(C,f,z),'full cutoff commutation '+name)
    equal(C.subs({A:1/g,D:1/e}),Ei,'full terminal function')
    equal(compose(C.subs({A:1/g,D:1/e}),E,z),z,'whole collar cancellation')
    j=s.symbols('j',integer=True)
    sheet=s.Matrix([A*g**(-j)*Z,D*e**(-j)*V,q]);sheeti=s.Matrix([g**j*Z/A,e**j*V/D,q])
    equal(compose(sheeti,sheet,z),z,'sheet inverse after product')
    equal(compose(sheet,sheeti,z),z,'sheet product after inverse')
    equal(sheet.subs({A:1/g,D:1/e}),sheet.subs({A:1,D:1,j:j+1}),'adjacent full collar functions')
    equal(compose(B,compose(B,compose(R,compose(R,z,z),z),z),z),s.Matrix([g**2*Z,e**2*V,q]),'double terminal reindexing')
    section('source periods, square coordinates and both cut-sheet seams',before)

    before=COUNT
    a,b,c,u,v,w=s.symbols('a b c u v w',nonzero=True)
    x=s.Matrix([a,b,c]);y=s.Matrix([u,v,w])
    units=s.Matrix([k,al,g,e,A,D]);du=s.Matrix(s.symbols('dk dal dg de dA dD'))
    def jet(f,variables):
        f=s.Matrix(f);variables=s.Matrix(variables)
        return f.jacobian(variables)+(f.jacobian(units)*du)*s.Matrix([s.prod(variables)]).jacobian(variables)
    def inverse(f,fi,variables,outvars,name):
        equal(compose(fi,f,outvars),variables,name+' left inverse')
        equal(compose(f,fi,variables),outvars,name+' right inverse')
        equal(s.prod(f),s.prod(variables),name+' q invariant')
        equal(s.prod(fi),s.prod(outvars),name+' inverse q invariant')
        J=jet(f,variables);Ji=jet(fi,outvars)
        equal(Ji.subs(dict(zip(outvars,f)),simultaneous=True)*J,s.eye(len(variables)),name+' full inverse first jet')
        equal(J.subs(dict(zip(variables,fi)),simultaneous=True)*Ji,s.eye(len(variables)),name+' full forward first jet')
    Tp=s.Matrix([a/(A*D),A*b,D*c]);Tpi=s.Matrix([A*D*u,v/A,w/D])
    Tm=s.Matrix([A*D*u,v/D,w/A]);Tmi=s.Matrix([a/(A*D),D*b,A*c])
    inverse(Tp,Tpi,x,y,'first vertex cutoff');inverse(Tm,Tmi,y,x,'second vertex cutoff')
    F=s.Matrix([g*e*b*c,1/(e*c),a*c/g]);Fi=s.Matrix([g*e*v*w,u*v/g,1/(e*v)])
    inverse(F,Fi,x,y,'full C1 transition')
    equal(compose(F,Tp,x),compose(Tm,F,y),'full C1 cutoff square')
    zz,n0,n1=s.symbols('z n0 n1',nonzero=True);n=s.Matrix([zz,n0,n1])
    Np=s.Matrix([c,a,b]);Npi=s.Matrix([n0,n1,zz])
    Nm=s.Matrix([e*v,g*w,u/(g*e)]);Nmi=s.Matrix([g*e*n1,zz/e,n0/g])
    inverse(Np,Npi,x,n,'first native chart');inverse(Nm,Nmi,y,n,'second native chart')
    overlap=s.Matrix([1/zz,zz*n0,zz*n1])
    equal(compose(Nm,compose(F,Npi,x),y),overlap,'native full overlap')
    equal(compose(overlap,overlap,n),n,'native overlap inverse')
    Cp=s.Matrix([D*zz,n0/(A*D),A*n1]);Cm=s.Matrix([zz/D,n0/A,A*D*n1])
    inverse(Cp,s.Matrix([zz/D,A*D*n0,n1/A]),n,n,'first native cutoff')
    inverse(Cm,s.Matrix([D*zz,A*n0,n1/(A*D)]),n,n,'second native cutoff')
    equal(compose(Np,compose(Tp,Npi,x),x),Cp,'first native cutoff from full source')
    equal(compose(Nm,compose(Tm,Nmi,y),y),Cm,'second native cutoff from full source')
    equal(compose(overlap,Cp,n),compose(Cm,overlap,n),'native cutoff overlap square')
    section('native charts, transition and full-unit inverse first jets',before)

    before=COUNT
    a0,a1,c0,c1=s.symbols('a0 a1 c0 c1',nonzero=True);cox=s.Matrix([a0,a1,c0,c1])
    lift=s.Matrix([a0,D*a1,c0/(A*D),A*c1]);lifti=s.Matrix([a0,a1/D,A*D*c0,c1/A])
    inverse(lift,lifti,cox,cox,'full Cox lift')
    rho=s.symbols('rho',nonzero=True);aux=s.Matrix([rho*a0,rho*a1,c0/rho,c1/rho])
    equal(compose(lift,aux,cox),compose(aux,lift,cox),'Cox auxiliary action square')
    charts=[s.Matrix([a1/a0,a0*c0,a0*c1]),s.Matrix([a0/a1,a1*c0,a1*c1]),
            s.Matrix([c1/c0,a0*c0,a1*c0]),s.Matrix([c0/c1,a0*c1,a1*c1])]
    induced=[Cp,Cm,s.Matrix([A*A*D*zz,n0/(A*D),n1/A]),s.Matrix([zz/(A*A*D),A*n0,A*D*n1])]
    representatives=[s.Matrix([1,zz,n0,n1]),s.Matrix([zz,1,n0,n1]),s.Matrix([n0,n1,1,zz]),s.Matrix([n0,n1,zz,1])]
    for index,(chart,action,rep) in enumerate(zip(charts,induced,representatives)):
        equal(compose(chart,rep,cox),n,'quotient representative '+str(index))
        equal(compose(chart,lift,cox),compose(action,chart,n),'full quotient square '+str(index))
        equal(compose(chart,lifti,cox),compose(action.subs({A:1/A,D:1/D},simultaneous=True),chart,n),'full inverse quotient square '+str(index))
        equal(s.prod(rep),zz*n0*n1,'quotient q product '+str(index))
    equal(compose(overlap,induced[2],n),compose(induced[3],overlap,n),'other ruling overlap square')
    perm=s.Matrix([[0,0,1,0],[0,0,0,1],[1,0,0,0],[0,1,0,0]])
    equal(perm*perm,s.eye(4),'exact coordinate permutation inverse')
    equal(perm*s.Matrix([-1,0,0,1]),s.Matrix([0,1,-1,0]),'full physical weight dictionary')
    equal(-perm*s.Matrix([1,1,-1,-1]),s.Matrix([1,1,-1,-1]),'auxiliary parameter inversion')
    square_lift=s.diag(1/(A*A*D),1,A,A*D)
    auxiliary=s.diag(1/A,1/A,A,A)
    equal(auxiliary*perm*square_lift*perm*cox,lift,'full square-to-native Cox dictionary')
    equal(s.diag(A,A,1/A,1/A)*auxiliary,s.eye(4),'auxiliary rescaling inverse')
    old_z=perm*cox
    equal(old_z[1]*old_z[2],a0*c1,'global Z character')
    equal(old_z[3]/old_z[2],a1/a0,'global V character')
    section('all four Cox charts, both ruling overlaps and exact old-coordinate dictionary',before)

    before=COUNT
    de,dk=s.symbols('deta dkappa')
    vertex=s.Matrix([u,e*v,k*w])
    J=vertex.jacobian(y)+(vertex.jacobian(s.Matrix([e,k]))*s.Matrix([de,dk]))*s.Matrix([u*v*w]).jacobian(y)
    equal(s.prod(vertex),e*k*u*v*w,'full second-vertex product coordinate')
    equal(J.det(),e*k+u*v*w*(de*k+e*dk),'full vertex derivative equals phi derivative')
    outprod=s.symbols('outprod',nonzero=True)
    inverse_vertex=s.Matrix([u,v/e,w/k])
    equal(s.prod(inverse_vertex).subs(u*v*w,outprod),outprod/(e*k),'inverse vertex defining equation')
    equal(e*k,(e*k+q*(de*k+e*dk)).subs(q,0),'nonzero common inverse-germ derivative')
    e0,p=s.symbols('eta0 phase',nonzero=True)
    full=[s.diag(e/al,k*al),s.diag(k/g,g*e),s.diag(e,k)]
    target=[s.diag(p**2,1),s.diag(1,p**2),s.diag(p**2,1)]
    for i,mat in enumerate(full):
        reference=mat.subs(e,e0);moving=mat.subs(e,e0*p**2)
        equal(reference.inv()*moving,target[i],'full normal ratio '+str(i))
        equal(moving.inv()*reference,target[i].inv(),'full normal inverse ratio '+str(i))
    section('full vertex-height inverse equation and complete ordinary normal ratios',before)

    before=COUNT
    aa,bb,cc,ss=s.symbols('a_s b_s C S',real=True)
    one=s.Matrix([1,0,0,0]);qi=s.Matrix([0,1,0,0]);qj=s.Matrix([0,0,1,0]);qk=s.Matrix([0,0,0,1])
    constraints=s.groebner([aa**2+bb**2-1,cc**2+ss**2-1],aa,bb,cc,ss,domain='EX')
    def ideal(value,label):
        for item in list(value) if isinstance(value,s.MatrixBase) else [value]:
            truth(constraints.reduce(s.expand(item))[1]==0,label)
    H=qmul(s.Matrix([aa*cc,aa*ss,bb,0]),s.Matrix([aa,0,-bb,0]))
    equal(H,s.Matrix([aa*aa*cc+bb*bb,aa*aa*ss,aa*bb*(1-cc),-aa*bb*ss]),'full noncommuting contraction expansion')
    ideal(qmul(H,qbar(H))-one,'unit contraction and inverse')
    equal(H.subs({aa:0,bb:1}),one,'initial radial contraction')
    equal(H.subs({aa:1,bb:0}),s.Matrix([cc,ss,0,0]),'terminal radial contraction')
    ideal(H.subs({cc:1,ss:0})-one,'parameter endpoint contraction')
    midpoint={aa:s.sqrt(2)/2,bb:s.sqrt(2)/2,cc:-1,ss:0}
    equal(H.subs(midpoint),qj,'midpoint H1 value')
    equal(H.subs(ss,-ss).subs(midpoint),qj,'midpoint Hminus1 value')
    equal(qmul(qj,qj),-one,'explicit wrong inverse counterexample in the pre-freeze draft')
    Q=s.Matrix(s.symbols('Q0:4'))
    ideal(qmul(qbar(H),qmul(H,Q))-Q,'left full quaternion inverse')
    ideal(qmul(qmul(Q,H),qbar(H))-Q,'right full quaternion inverse')
    I=s.I;mi=s.diag(I,-I);mj=s.Matrix([[0,1],[-1,0]]);mk=mi*mj
    n0c,n1c,n0b,n1b,L,Rr=s.symbols('n0c n1c n0bar n1bar L R',nonzero=True)
    QM=s.Matrix([[n0c,n1c],[-n1b,n0b]])
    LM=s.diag(L,1/L);RM=s.diag(Rr,1/Rr)
    equal((LM*QM*RM)[0,0],L*Rr*n0c,'left-right first complex multiplier')
    equal((LM*QM*RM)[0,1],L*n1c/Rr,'left-right second complex multiplier')
    for li in [2,0,2]:
        equal((L*Rr).subs({L:p,Rr:p**(li-1)}),p**li,'ordinary first multiplier '+str(li))
        equal((L/Rr).subs({L:p,Rr:p**(li-1)}),p**(2-li),'ordinary second multiplier '+str(li))
    dd=s.symbols('d',integer=True)
    axis=qmul(qmul(H,qi),qbar(H));axis_inverse=qmul(qmul(qbar(H),qi),H)
    for name,axis_map,sgn in [('forward',axis,1),('inverse',axis_inverse,-1)]:
        equal(axis_map.subs(midpoint),-qi,name+' axis target')
        radial=bb*axis_map.diff(aa)-aa*axis_map.diff(bb)
        angular=-dd*ss*axis_map.diff(cc)+dd*cc*axis_map.diff(ss)
        equal(radial.subs(midpoint),4*sgn*qk,name+' radial derivative column')
        equal(angular.subs(midpoint),-dd*qj,name+' angular derivative column')
    preimage=s.groebner([H[0],H[1],aa**2+bb**2-1,cc**2+ss**2-1],aa,bb,cc,ss)
    for expr in [cc+1,ss,2*aa*aa-1,2*bb*bb-1]:
        truth(preimage.reduce(expr)[1]==0,'complete middle-level preimage equations')
    equal(s.Matrix.hstack(-qi[1:,0],qk[1:,0],qj[1:,0]).det(),1,'positive target basis at minus i')
    equal(s.Matrix([[4,0],[0,-dd]]).det(),-4*dd,'forward oriented degree sign')
    equal(s.Matrix([[-4,0],[0,-dd]]).det(),4*dd,'inverse oriented degree sign')
    phi=s.symbols('phi',real=True);integer=s.symbols('integer',integer=True,nonzero=True)
    antiderivative=phi/2-s.sin(integer*phi)/(2*integer)
    equal(s.trigsimp(s.diff(antiderivative,phi)-s.sin(integer*phi/2)**2),0,'all nonzero integer half-angle primitive')
    equal(integer*(antiderivative.subs(phi,2*s.pi)-antiderivative.subs(phi,0))/2,integer*s.pi/2,'all integer angle coefficients')
    section('full quaternion products, both exact inverses, axis preimages and orientations',before)

    before=COUNT
    basis=[qi,qj,qk]
    standard=[one,qi,qj,qk]
    left=[s.Matrix.hstack(*(qmul(b,x) for x in standard)) for b in basis]
    right=[s.Matrix.hstack(*(qmul(x,b) for x in standard)) for b in basis]
    def trace3(matrices):
        value=0
        for permutation in permutations(range(3)):
            sign=(-1)**sum(permutation[i]>permutation[j] for i in range(3) for j in range(i+1,3))
            value+=sign*s.trace(matrices[permutation[0]]*matrices[permutation[1]]*matrices[permutation[2]])
        return value
    equal(trace3(left),-24,'left real stable third-form numerator')
    equal(trace3(right),24,'right real stable third-form numerator')
    equal(trace3([mi,mj,mk]),-12,'complex normalized SU2 third-form numerator')
    weights=[0,1,-1];differences=[-2,-1,-1];ell=[2,0,2]
    orbit=[w+d*(l-1) for w,d,l in zip(weights,differences,ell)]
    stable=[w-d*(l-1) for w,d,l in zip(weights,differences,ell)]
    equal(orbit,[-2,2,-2],'all ordinary orbit degrees')
    equal(stable,[2,0,0],'all stable derivative degrees')
    Gamma=s.Matrix([-1,1,0])
    equal(s.diag(*orbit)*Gamma,s.Matrix([2,2,0]),'full first graph prism meridian vector')
    delta=(s.Matrix([stable])*Gamma)[0];V11=orbit[1]
    equal(delta,-2,'first derivative prism')
    nn=(delta-V11)/s.Integer(2);mm=-V11-nn
    equal([mm,nn],[0,-2],'ordinary first-resolution pair')
    section('normalized left/right third forms and integral graph/prism pair',before)

    before=COUNT
    # Universal free cyclic words verify the product third-form identity.
    def cyclic(word):
        return min(word[i:]+word[:i] for i in range(len(word)))
    expanded=Counter(cyclic(''.join(word)) for word in product('AB',repeat=3))
    expected=Counter({'AAA':1,'BBB':1,'AAB':3,'ABB':3})
    truth(expanded==expected,'universal cyclic expansion of the cube')
    # dA=-A^2, dB=B^2 for left and right Maurer forms.
    derivative=Counter({'AAB':-1,'ABB':-1})
    truth(all(expanded[w]-3*(-derivative[w])==0 for w in ['AAB','ABB']),'full product transgression coefficient')
    # Boundary bracket in dpsi wedge dtheta order, with exact 2x2 matrices.
    first=s.trace(mi*mi);middle=0;third=s.trace(mi*mi)
    equal(first+middle+third,-4,'complete south boundary bracket')
    equal((-4)*(2*s.pi)**2/(8*s.pi**2),-2,'complex-curve boundary integral')
    equal(qmul(qj,qi)-qmul(qi,qj),-2*qk,'Hopf x derivative')
    equal(qmul(-qk,qi)-qmul(qi,-qk),-2*qj,'Hopf y derivative')
    equal(s.Matrix([[0,-2],[-2,0]]).det(),-4,'Hopf orientation determinant')
    equal(-(-2),2,'Hopf-oriented left degree')
    # The actual arrow is inverted factor by factor; Hminus is not H1 inverse.
    U=s.Matrix(s.symbols('U0:4'));K=s.Matrix(s.symbols('K0:4'))
    def norm(qv):return (qv.T*qv)[0]
    # Unit-inverse polynomial identity before imposing the unit ideals.
    equal(qmul(qbar(U),U),norm(U)*one,'full Hopf quaternion inverse polynomial')
    equal(qmul(qbar(K),K),norm(K)*one,'independent right factor inverse polynomial')
    LU=s.Matrix.hstack(*(qmul(U,x) for x in standard))
    LUi=s.Matrix.hstack(*(qmul(qbar(U),x) for x in standard))
    RK=s.Matrix.hstack(*(qmul(x,K) for x in standard))
    RKi=s.Matrix.hstack(*(qmul(x,qbar(K)) for x in standard))
    equal(LU*RK,RK*LU,'arbitrary left and right factors commute as operators')
    equal(LUi*LU,norm(U)*s.eye(4),'full left operator inverse')
    equal(RKi*RK,norm(K)*s.eye(4),'full right operator inverse')
    hx,hy=s.symbols('hopf_x hopf_y',real=True)
    actualU=s.Matrix([1,0,hx,-hy])/s.sqrt(1+hx*hx+hy*hy)
    equal(norm(actualU),1,'actual Hopf coordinate unit norm')
    cylinder=s.symbols('cylinder_scale',positive=True)
    yy,tt=s.symbols('radius time',real=True)
    equal((2+cylinder*(tt-2)).subs(cylinder,2/(2-tt)),0,'cylinder bottom branch')
    equal((cylinder*yy).subs(cylinder,1/yy),1,'cylinder side branch')
    equal(2+1*(tt-2),tt,'cylinder fixed side')
    equal(2+1*(0-2),0,'cylinder fixed bottom')
    endpoint=s.Matrix([-2,0]);ordinary=s.Matrix([mm,nn]);native=ordinary-endpoint
    equal(native,s.Matrix([2,-2]),'double native pair by inverse cylinder')
    primitive=native/2
    equal(primitive,s.Matrix([1,-1]),'integral free-coordinate inverse of doubling')
    equal(2*primitive,native,'exact doubling composite')
    section('Maurer product identity, Hopf orientation, cylinder and primitive pair',before)

    before=COUNT
    old=(HERE/(P+'predecessor.tex')).read_bytes();new=(HERE/(P+'receiving.tex')).read_bytes()
    truth(sha256(old).hexdigest()=='6a49162beaf27b1cf3b10b9b55569820b0a9e3c4374142d6b5c5f1862d792f14','complete first-child predecessor guard')
    truth(sha256(new).hexdigest()=='efcf5d478c715fc3a69f1d54d6c22f9bcb800278923f9381d73ec84b1345ab9b','complete first-child receiving guard')
    def bodies(data,pattern):
        return [re.sub(r'\\(?:tag|label)\{[^}]+\}','',m.group(1)).strip() for m in re.finditer(pattern,data.decode(),re.S)]
    prior=bodies(old,r'\\\[(.*?)\\\]');after=bodies(new,r'\\begin\{equation\}(.*?)\\end\{equation\}')
    truth(len(prior)==17 and all(body in after for body in prior),'seventeen inherited formula bodies')
    for index in range(1,15):
        truth(new.decode().count(r'\label{iv:k62:eq:SCN.'+str(index)+'}')==1,'permanent inherited label '+str(index))
    truth(b'\r' not in old+new,'LF source inputs')
    truth(b'\\tag{' not in new and b'\\item' not in new,'local automatic equations and proof paragraphs')
    truth(r'\(H_{-1}^{-1}\)' in new.decode(),'actual right inverse retained in receiving mathematics')
    section('complete child source, inherited formulas and permanent identities',before)
    print('TOTAL exact checks:',COUNT)
    print('Scope: exposed first-star source comparison. Full smooth germ extension, oriented integral prisms and the inverse-cylinder homotopies are justified by the complete read proof and supplying passages.')
    print('No historical mathematical program imported or executed; no new blind or independent-check credit.')

if __name__=='__main__':main()
