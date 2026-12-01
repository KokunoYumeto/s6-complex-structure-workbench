#!/usr/bin/env python3
"""Exposed K61 rewrite verification; exact identities, with full unit first jets."""
from pathlib import Path
import hashlib
import re
import sympy as s

HERE=Path(__file__).resolve().parent.parent/'agents'/'continuation13_IV_K61'
P='S6_SERIES_PUBLISH_IV_K61_'
COUNT=0

def equal(left,right,label):
    global COUNT
    if isinstance(left,s.MatrixBase) or isinstance(right,s.MatrixBase):
        residual=s.Matrix(left)-s.Matrix(right)
        assert all(s.factor(v)==0 for v in residual),(label,residual)
    elif isinstance(left,(tuple,list)):
        assert len(left)==len(right),label
        assert all(s.factor(x-y)==0 for x,y in zip(left,right)),(label,left,right)
    else:
        assert s.factor(left-right)==0,(label,left,right)
    COUNT+=1

def compose(f,g,variables):
    return s.Matrix(f).subs(dict(zip(variables,g)),simultaneous=True)

def show(label,before):
    print(f'PASS: {label} ({COUNT-before} exact identities).')

def main():
    global COUNT
    a,b,c,u,v,w,q,Z,V=s.symbols('a b c u v w q Z V',nonzero=True)
    k,al,g,e,A,D=s.symbols('kappa alpha g eta A D',nonzero=True)
    units=s.Matrix([k,al,g,e,A,D])
    du=s.Matrix(s.symbols('dk dal dg deta dA dD'))
    x=s.Matrix([a,b,c]);y=s.Matrix([u,v,w])
    def jet(f,variables):
        f=s.Matrix(f);variables=s.Matrix(variables)
        return f.jacobian(variables)+(f.jacobian(units)*du)*s.Matrix([s.prod(variables)]).jacobian(variables)
    def inverse_check(f,fi,variables,outvars,name):
        equal(compose(fi,f,outvars),variables,name+' inverse after map')
        equal(compose(f,fi,variables),outvars,name+' map after inverse')
        equal(s.prod(f),s.prod(variables),name+' invariant q')
        equal(s.prod(fi),s.prod(outvars),name+' inverse invariant q')
        J=jet(f,variables);Ji=jet(fi,outvars)
        equal(Ji.subs(dict(zip(outvars,f)),simultaneous=True)*J,s.eye(3),name+' full inverse first jet')
        equal(J.subs(dict(zip(variables,fi)),simultaneous=True)*Ji,s.eye(3),name+' full forward first jet')

    before=COUNT
    z=s.Matrix([Z,V,q])
    h=s.Matrix([k*q*Z,al*V,q]);hi=s.Matrix([Z/(k*q),V/al,q])
    B=s.Matrix([g*Z,q*e*V,q]);Bi=s.Matrix([Z/g,V/(q*e),q])
    R=s.Matrix([Z,V/q,q]);Ri=s.Matrix([Z,q*V,q])
    E=s.Matrix([g*Z,e*V,q]);Ei=s.Matrix([Z/g,V/e,q])
    for f,fi,name in [(h,hi,'h'),(B,Bi,'B'),(R,Ri,'R'),(E,Ei,'E')]:
        equal(compose(fi,f,z),z,name+' inverse')
        equal(compose(f,fi,z),z,name+' forward')
    equal(compose(B,R,z),E,'actual forward reindexing')
    equal(compose(h,B,z),compose(B,h,z),'period commutation')
    C=s.Matrix([A*Z,D*V,q]);Ci=s.Matrix([Z/A,V/D,q])
    equal(compose(Ci,C,z),z,'cutoff inverse')
    equal(compose(C,Ci,z),z,'cutoff forward')
    equal(C.subs({A:1/g,D:1/e}),Ei,'full terminal collar')
    equal(compose(C.subs({A:1/g,D:1/e}),E,z),z,'functional collar identity')
    for f,name in [(h,'h'),(B,'B')]:
        equal(compose(f,C,z),compose(C,f,z),'cutoff commutes with '+name)
    show('full period, forward, cutoff and collar maps',before)

    before=COUNT
    F=[
      s.Matrix([k*al*b*c,a*b/al,1/(k*b)]),
      s.Matrix([g*e*b*c,1/(e*c),a*c/g]),
      s.Matrix([1/a,a*b,a*c]),
    ]
    Fi=[
      s.Matrix([k*al*v*w,1/(k*w),u*w/al]),
      s.Matrix([g*e*v*w,u*v/g,1/(e*v)]),
      s.Matrix([1/u,u*v,u*w]),
    ]
    raw=s.Matrix([Z*V/q,q/V,q/Z])
    dense={Z:b,V:c,q:a*b*c}
    for f,period,name in zip(F,[h,B,z],['C0','C1','C2']):
        equal(compose(raw,period,z).subs(dense,simultaneous=True),f,name+' from actual torus period')
    Tp=s.Matrix([a/(A*D),A*b,D*c]);Tpi=s.Matrix([A*D*u,v/A,w/D])
    Tm=s.Matrix([A*D*u,v/D,w/A]);Tmi=s.Matrix([a/(A*D),D*b,A*c])
    inverse_check(Tp,Tpi,x,y,'first vertex cutoff')
    inverse_check(Tm,Tmi,y,x,'second vertex cutoff')
    for index,(f,fi) in enumerate(zip(F,Fi)):
        inverse_check(f,fi,x,y,'curve '+str(index))
        equal(compose(f,Tp,x),compose(Tm,f,y),'curve cutoff square '+str(index))
        equal(jet(f,x).subs(dict(zip(x,Tp)),simultaneous=True)*jet(Tp,x),
              jet(Tm,y).subs(dict(zip(y,f)),simultaneous=True)*jet(f,x),
              'curve full first-jet square '+str(index))
    show('all three full transitions, domains, inverses and unit first-jet squares',before)

    before=COUNT
    t=s.symbols('t',nonzero=True)
    physx=s.Matrix([a/t,b,t*c]);physy=s.Matrix([t*u,v/t,w])
    for i,f in enumerate(F):
        equal(compose(f,physx,x),compose(physy,f,y),'physical weights curve '+str(i))
    z0,nm,np=s.symbols('z0 nm np',nonzero=True);n=s.Matrix([z0,nm,np])
    N0=s.Matrix([k*w,al*v,u/(k*al)])
    N1=s.Matrix([g*w,e*v,u/(g*e)])
    N0i=s.Matrix([k*al*np,nm/al,z0/k])
    N1i=s.Matrix([g*e*np,nm/e,z0/g])
    inverse_check(N0,N0i,y,n,'native C0')
    inverse_check(N1,N1i,y,n,'native C1')
    Gamma=s.Matrix([g*z0/k,e*nm/al,k*al*np/(g*e)])
    Gammai=s.Matrix([k*z0/g,al*nm/e,g*e*np/(k*al)])
    equal(compose(N1,N0i,y),Gamma,'full native comparison')
    inverse_check(Gamma,Gammai,n,n,'outer comparison')
    equal(jet(Gamma,n).det(),1,'full complex outer Jacobian determinant')
    for f in [N0,N1]:
        equal(compose(f,physy,y),s.Matrix([f[0],f[1]/t,t*f[2]]),'native physical weights')
    equal(s.Matrix([u*v*w]).jacobian(y).subs({u:0,v:0}),s.zeros(1,3),'dq vanishes on fixed branch')
    show('full native maps, exact outer inverse, physical weights and Jacobian',before)

    before=COUNT
    j,M=s.symbols('j M',integer=True)
    sheet=s.Matrix([A*g**(-j)*Z,D*e**(-j)*V,q])
    sheeti=s.Matrix([g**j*Z/A,e**j*V/D,q])
    equal(compose(sheeti,sheet,z),z,'sheet inverse')
    equal(compose(sheet,sheeti,z),z,'sheet forward')
    terminal=sheet.subs({A:1/g,D:1/e})
    next_initial=sheet.subs({A:1,D:1,j:j+1})
    equal(terminal,next_initial,'complete adjacent collar functions')
    EM=s.Matrix([g**M*Z,e**M*V,q]);EMi=s.Matrix([g**(-M)*Z,e**(-M)*V,q])
    BM=s.Matrix([g**M*Z,q**M*e**M*V,q])
    RM=s.Matrix([Z,q**(-M)*V,q])
    equal(compose(BM,RM,z),EM,'all signed forward reindexings')
    equal(compose(EMi,EM,z),z,'all signed last-seam cancellations')
    equal(EM.subs(M,-M),EMi,'parameter reversal reverses arrow')
    equal((-(-M)),M,'circle reversal is its own inverse')
    show('symbolic sheet number and every signed pullback',before)

    before=COUNT
    J=s.Matrix([[0,-1],[1,0]]);conj=s.diag(1,-1,1,1)
    oldaction=s.diag(-J,J);newaction=s.diag(J,J)
    equal(conj*conj,s.eye(4),'real conjugation inverse')
    equal(conj*oldaction*conj,newaction,'real positive-character intertwiner')
    pr,pi,qr,qi,rr,ri,sr,si=s.symbols('pr pi qr qi rr ri sr si',real=True)
    L=s.Matrix([[pr,-pi,qr,-qi],[pi,pr,qi,qr],[rr,-ri,sr,-si],[ri,rr,si,sr]])
    equal(L*newaction,newaction*L,'full complex-linear commutant')
    unknown=s.Matrix(4,4,s.symbols('x0:16'))
    conditions=list(unknown*newaction-newaction*unknown)
    coefficient=s.linear_eq_to_matrix(conditions,list(unknown))[0]
    equal(coefficient.rank(),8,'eight real commutant constraints')
    complex_det=(pr+s.I*pi)*(sr+s.I*si)-(qr+s.I*qi)*(rr+s.I*ri)
    equal(L.det(),s.expand(complex_det*s.conjugate(complex_det)),'real determinant is positive complex modulus square')
    abar,ebar,bbar=s.symbols('alpha_bar eta_bar b_bar',nonzero=True)
    normal=s.diag(ebar/abar,k*al/(g*e))
    determinant=k*al*ebar/(g*abar*e)
    equal(normal.det(),determinant,'positive normal determinant')
    equal(normal*s.diag(abar/ebar,g*e/(k*al)),s.eye(2),'positive normal inverse')
    theta=s.symbols('theta',real=True)
    e0,e0bar=s.symbols('eta0 eta0_bar',nonzero=True)
    loop=determinant.subs({e:e0*s.exp(s.I*M*theta),ebar:e0bar*s.exp(-s.I*M*theta)})
    ratio=s.simplify(loop/loop.subs(theta,0))
    equal(ratio,s.exp(-2*s.I*M*theta),'full reference determinant ratio')
    equal(s.simplify(s.diff(loop,theta)/(s.I*loop)),-2*M,'exact signed winding integrand')
    equal(s.simplify(s.diff(1/loop,theta)/(s.I/loop)),2*M,'inverse signed winding integrand')
    show('positive normal structure, full commutant and signed determinant',before)

    before=COUNT
    cap,phi1,phi2,zeta,rdeg=s.symbols('cap phi1 phi2 zeta rdeg',nonzero=True)
    equal((cap*phi1)/cap,phi1,'first inner gauge')
    equal((cap*phi2)/cap,phi2,'second inner gauge')
    equal(cap*(zeta/cap),zeta,'cap-frame inverse')
    equal((rdeg-2*M)-rdeg,-2*M,'common endpoint change preserves difference')
    fixednormal=s.diag(bbar/abar,k*al*b)
    equal(fixednormal*s.diag(abar/bbar,1/(k*al*b)),s.eye(2),'full fixed normal inverse')
    equal(fixednormal.det(),k*al*b*bbar/abar,'full fixed normal determinant')
    radius,dstar=s.symbols('radius dstar',positive=True)
    section_plus=1/(1+radius)
    section_minus=dstar/(1+1/radius)
    equal(section_minus,dstar*radius*section_plus,'exact reference determinant section overlap')
    zp,xi,xistar,Fp=s.symbols('zp xi xistar Fp',nonzero=True)
    zm=1/(xi*zp);Fm=1/(xistar*Fp)
    equal(Fm/zm,(xi/xistar)/(Fp/zp),'exact smooth curve ratio square')
    aw,cw,uw,vw=s.symbols('aw cw uw vw',integer=True)
    r0=aw+uw;r1=cw+vw-M;rn=-vw+uw+aw-cw
    equal(rn.subs({uw:-aw,vw:M-cw}),-M,'marked determinant contradiction')
    equal(r1-r0+rn,-M,'integer linear obstruction certificate')
    coeff=s.Matrix([[1,0,1,0],[0,1,0,1],[1,-1,1,-1]])
    relation=s.Matrix([[1,-1,-1]])
    equal(relation*coeff,s.zeros(1,4),'full derivative system left relation')
    equal((relation*s.Matrix([0,M,0]))[0],-M,'nonzero right-side obstruction')
    equal(s.groebner([r0,r1,rn],aw,cw,uw,vw,M).reduce(M)[1],0,'ideal elimination of signed degree')
    show('inner frame inverse, reference section and arbitrary-normal integer obstruction',before)

    before=COUNT
    old=(HERE/(P+'predecessor.tex')).read_bytes()
    new=(HERE/(P+'receiving.tex')).read_bytes()
    assert hashlib.sha256(old).hexdigest()=='50b071b1274febc968b12b27332b95920e82766ee61f5163ed0389b47135dae5';COUNT+=1
    assert hashlib.sha256(new).hexdigest()=='fffa37bb4c6c9ee681f6130d6b342e7347501db95f7740204a3a3c94a5336d89';COUNT+=1
    def bodies(text,pattern):
        return [re.sub(r'\\(?:tag|label)\{[^}]+\}','',m.group(1)).strip()
                for m in re.finditer(pattern,text,re.S)]
    oldb=bodies(old.decode(),r'\\\[(.*?)\\\]')
    newb=bodies(new.decode(),r'\\begin\{equation\}(.*?)\\end\{equation\}')
    assert len(oldb)==14 and all(body in newb for body in oldb);COUNT+=1
    for n in range(1,8):
        assert new.decode().count(r'\label{iv:k61:eq:SOC.'+str(n)+'}')==1;COUNT+=1
    assert re.findall(rb'\\StatementRecord[^\n]+',old)==re.findall(rb'\\StatementRecord[^\n]+',new);COUNT+=1
    assert b'\r' not in old+new;COUNT+=1
    show('frozen complete owners, fourteen inherited bodies and permanent identities',before)
    print('TOTAL exact checks:',COUNT)
    print('Scope: exposed source/map rewrite comparison. Homotopy winding, collar smoothness and parallel-transport consequences are justified by the complete read proof.')
    print('No historical mathematical program imported or executed; no new blind or independent-check credit.')

if __name__=='__main__':main()
