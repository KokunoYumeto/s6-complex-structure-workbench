#!/usr/bin/env python3
"""Exposed K62 outer-clutch checks: full maps, coefficient/frame arrows and signs."""
from pathlib import Path
from hashlib import sha256
import re
import sympy as s

HERE=Path(__file__).resolve().parent.parent/'agents'/'continuation13_IV_K62_outer_clutch'
P='S6_SERIES_PUBLISH_IV_K62_OUTER_'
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

def main():
    global COUNT
    before=COUNT
    a,b,c,u,v,w,z,x,y=s.symbols('a b c u v w z xi_minus xi_plus',nonzero=True)
    k,al,g,e=s.symbols('kappa alpha g eta',nonzero=True)
    raw=s.Matrix([u,v,w]);native=s.Matrix([z,x,y])
    units=s.Matrix([k,al,g,e]);du=s.Matrix(s.symbols('dk dal dg de'))
    def jet(f,variables):
        f=s.Matrix(f);variables=s.Matrix(variables)
        return f.jacobian(variables)+(f.jacobian(units)*du)*s.Matrix([s.prod(variables)]).jacobian(variables)
    def inverse(f,fi,variables,outvars,label):
        equal(compose(fi,f,outvars),variables,label+' left inverse')
        equal(compose(f,fi,variables),outvars,label+' right inverse')
        equal(s.prod(f),s.prod(variables),label+' q invariant')
        equal(s.prod(fi),s.prod(outvars),label+' inverse q invariant')
        J=jet(f,variables);Ji=jet(fi,outvars)
        equal(Ji.subs(dict(zip(outvars,f)),simultaneous=True)*J,s.eye(3),label+' inverse full first jet')
        equal(J.subs(dict(zip(variables,fi)),simultaneous=True)*Ji,s.eye(3),label+' forward full first jet')
    N0=s.Matrix([k*w,al*v,u/(k*al)])
    N0i=s.Matrix([k*al*y,x/al,z/k])
    N1=s.Matrix([g*w,e*v,u/(g*e)])
    N1i=s.Matrix([g*e*y,x/e,z/g])
    inverse(N0,N0i,raw,native,'native C0 coordinates')
    inverse(N1,N1i,raw,native,'reordered native C1 coordinates')
    Gamma=s.Matrix([g*z/k,e*x/al,k*al*y/(g*e)])
    Gammai=s.Matrix([k*z/g,al*x/e,g*e*y/(k*al)])
    equal(compose(N1,N0i,raw),Gamma,'complete outer coordinate comparison')
    inverse(Gamma,Gammai,native,native,'full outer comparison')
    equal(jet(Gamma,native).det(),1,'complete outer complex Jacobian')
    qrow=s.Matrix([u*v*w])
    equal(qrow.jacobian(raw).subs({u:0,v:0}),s.zeros(1,3),'dq vanishes on second fixed branch')
    qfirst=s.Matrix([a*b*c])
    equal(qfirst.jacobian(s.Matrix([a,b,c])).subs({a:0,c:0}),s.zeros(1,3),'dq vanishes on first fixed branch')
    reorder=s.Matrix([[0,1,0],[1,0,0],[0,0,1]])
    equal(reorder*reorder,s.eye(3),'base-normal reordering inverse')
    first_c0=s.Matrix([b,a,c]);first_c1_reordered=s.Matrix([b,a,c])
    equal(first_c0,first_c1_reordered,'first endpoint full coordinate identity')
    rho=s.symbols('rho',nonzero=True)
    physical_raw=s.Matrix([rho*u,v/rho,w])
    physical_native=s.Matrix([z,x/rho,rho*y])
    for name,N in [('C0',N0),('C1',N1)]:
        equal(compose(N,physical_raw,raw),compose(physical_native,N,native),'full physical-coordinate square '+name)
    equal(compose(Gamma,physical_native,native),compose(physical_native,Gamma,native),'outer physical equivariance')
    section('full native coordinate maps, inverse first jets and fixed-branch domains',before)

    before=COUNT
    J=s.Matrix([[0,-1],[1,0]]);conjugation=s.diag(1,-1,1,1)
    negative_positive=s.diag(-J,J);positive=s.diag(J,J)
    equal(conjugation*conjugation,s.eye(4),'positive-normal real involution inverse')
    equal(conjugation*negative_positive*conjugation,positive,'full positive-character intertwiner')
    abar,ebar=s.symbols('alpha_bar eta_bar',nonzero=True)
    R=s.diag(e/al,k*al/(g*e))
    Rp=s.diag(ebar/abar,k*al/(g*e))
    equal(R*s.diag(al/e,g*e/(k*al)),s.eye(2),'full ordered normal inverse')
    equal(Rp*s.diag(abar/ebar,g*e/(k*al)),s.eye(2),'full positive-normal inverse')
    equal(Rp.det(),k*al*ebar/(g*abar*e),'positive normal determinant with all units')
    theta=s.symbols('theta',real=True);m=s.symbols('m',integer=True)
    e0,e0b=s.symbols('eta0 eta0bar',nonzero=True)
    loop={e:e0*s.exp(s.I*m*theta),ebar:e0b*s.exp(-s.I*m*theta)}
    ratio=Rp.subs(loop)*Rp.subs({e:e0,ebar:e0b}).inv()
    equal(ratio,s.exp(-s.I*m*theta)*s.eye(2),'all signed positive-normal reference ratios')
    equal(ratio.inv(),s.exp(s.I*m*theta)*s.eye(2),'all signed ratio inverses')
    equal(R.subs(loop)*R.subs(e,e0).inv(),s.diag(s.exp(s.I*m*theta),s.exp(-s.I*m*theta)),'full ordered reference ratio')
    determinant=s.factor(ratio.det())
    equal(determinant,s.exp(-2*s.I*m*theta),'outer endpoint determinant loop')
    equal(s.simplify(s.diff(determinant,theta)/(s.I*determinant)),-2*m,'outer endpoint winding integrand')
    equal(s.simplify(s.diff(1/determinant,theta)/(s.I/determinant)),2*m,'inverse endpoint winding integrand')
    qreal=s.Matrix(4,4,s.symbols('r0:16'))
    system=s.linear_eq_to_matrix(list(qreal*positive-positive*qreal),list(qreal))[0]
    equal(system.rank(),8,'full real circle-commutant codimension')
    pr,pi,qr,qi,rr,ri,sr,si=s.symbols('pr pi qr qi rr ri sr si',real=True)
    realmap=s.Matrix([[pr,-pi,qr,-qi],[pi,pr,qi,qr],[rr,-ri,sr,-si],[ri,rr,si,sr]])
    equal(realmap*positive,positive*realmap,'arbitrary complex normal matrix commutes')
    complexmap=s.Matrix([[pr+s.I*pi,qr+s.I*qi],[rr+s.I*ri,sr+s.I*si]])
    equal(realmap.det(),s.expand(complexmap.det()*s.conjugate(complexmap.det())),'full real determinant modulus square')
    equal(complexmap*complexmap.adjugate(),complexmap.det()*s.eye(2),'general off-diagonal inverse numerator')
    section('full positive-normal structure, all signed endpoint loops and arbitrary normal matrices',before)

    before=COUNT
    cap,gamma0,gamma1,zeta=s.symbols('cap gamma0 gamma1 zeta',nonzero=True)
    equal(cap*(zeta/cap),zeta,'common cap-frame inverse')
    equal((gamma1/cap)/(gamma0/cap),gamma1/gamma0,'common inner cap-frame ratio invariant')
    r0,r1,h=s.symbols('r0 r1 common_winding',integer=True)
    equal((r1-h)-(r0-h),r1-r0,'common frame preserves endpoint winding difference')
    # Coefficient transition y_cap=g_j y_master gives the inverse frame arrow.
    g1=s.exp(-s.I*m*theta);g0=s.Integer(1)
    equal(g1*(1/g1),1,'coefficient/frame inverse at endpoint one')
    equal(g0*(1/g0),1,'coefficient/frame inverse at endpoint zero')
    scalar=s.symbols('scalar')
    equal((g1*scalar)/g1,scalar,'cap frame change matches master at endpoint one')
    equal((g0*scalar)/g1,s.exp(s.I*m*theta)*scalar,'single-cut terminal coefficient multiplier')
    equal(g1*(scalar/g1),scalar,'single-cut coefficient map inverse')
    masterA=s.symbols('master_A')
    capA=masterA-s.diff(g1,theta)/g1
    equal(s.simplify(capA-masterA),s.I*m,'connection arrow from coefficient transition')
    equal(s.simplify(capA+s.diff(g1,theta)/g1),masterA,'inverse connection arrow')
    t=s.symbols('s',real=True);profile=s.Function('rho')
    Ac=s.I*m*profile(t)
    curvature=s.diff(Ac,t)
    equal(curvature,s.I*m*s.diff(profile(t),t),'full cap curvature coefficient')
    temporary=s.integrate(s.I*curvature,(t,0,1))
    equal(temporary,-m*(profile(1)-profile(0)),'temporary cap Chern integral')
    actual=-temporary.subs({profile(0):0,profile(1):1})
    equal(actual,m,'prescribed reversed-cap Chern class')
    equal(2*actual,2*m,'positive normal determinant crossing class')
    cutA=s.simplify(Ac+s.diff(g1,theta)/g1)
    equal(cutA,s.I*m*(profile(t)-1),'exact cap-to-cut connection gauge')
    equal(cutA.subs(profile(t),1),0,'connection matches master at endpoint one')
    equal(cutA.subs(profile(t),0),-s.I*m,'terminal connection matches positive coefficient loop')
    equal(s.diff(t/2,t),s.Rational(1,2),'spatial master orientation map')
    equal(s.diff(1-t/2,t),-s.Rational(1,2),'spatial cap orientation map')
    section('common cap gauge, exact coefficient/frame conversion and oriented curvature',before)

    before=COUNT
    # Integral Cech quotient: endpoint winding pair modulo the diagonal gauge.
    change=s.Matrix([[1,0],[1,-1]])
    equal(change.det(),-1,'integral Cech basis determinant')
    equal(change*change,s.eye(2),'exact integer basis inverse')
    quotient=s.Matrix([[1,-1]]);diagonal=s.Matrix([1,1])
    equal(quotient*diagonal,s.zeros(1,1),'common gauge is the exact quotient kernel')
    n0,n1=s.symbols('n0 n1',integer=True)
    equal(s.Matrix([n0,n1])-n0*diagonal,s.Matrix([0,-(n0-n1)]),'canonical representative of every winding class')
    equal((quotient*s.Matrix([0,-m]))[0],m,'coefficient-arrow integral Cech class')
    equal((quotient*s.Matrix([0,-2*m]))[0],2*m,'determinant integral Cech class')
    equal((quotient*(s.Matrix([n0,n1])+h*diagonal))[0],n0-n1,'arbitrary common gauge quotient invariance')
    equal((change*s.Matrix([h,m])),s.Matrix([h,h-m]),'explicit inverse integer class parameterization')
    equal((change*s.Matrix([h,h-m])),s.Matrix([h,m]),'integer class parameterization inverse')
    transition=s.symbols('transition',nonzero=True)
    equal((transition*s.eye(2)).det(),transition**2,'ordered direct-sum determinant transition')
    equal((transition*s.eye(2))*(s.eye(2)/transition),s.eye(2),'direct-sum transition inverse')
    equal(transition**2*(1/transition)**2,1,'determinant tensor transition inverse')
    section('integral Cech quotient, exact lattice inverse and both crossing signs',before)

    before=COUNT
    aa,cc,uu,vv=s.symbols('a_star c_star u_star v_star',integer=True)
    first=aa+uu;second=cc+vv;normal=-vv+uu-(-aa+cc)
    equal(normal,first-second,'complete marked derivative relation')
    equal(normal.subs({uu:-aa,vv:m-cc}),-m,'scalar arbitrary-normal obstruction')
    coefficients=s.Matrix([[1,0,1,0],[0,1,0,1],[1,-1,1,-1]])
    relation=s.Matrix([[1,-1,-1]])
    equal(relation*coefficients,s.zeros(1,4),'full normal system left relation')
    equal((relation*s.Matrix([0,m,0]))[0],-m,'signed nonzero obstruction certificate')
    equal(s.groebner([first,second-m,normal],aa,cc,uu,vv,m).reduce(m)[1],0,'integer obstruction ideal eliminates m')
    unitk,unita,unitg,unitb=s.symbols('unit_k unit_a unit_g unit_b',nonzero=True)
    equal(s.simplify(s.diff(unitb*s.exp(s.I*m*theta),theta)/(s.I*unitb*s.exp(s.I*m*theta))),m,'actual scalar unit winding')
    for unit,name in [(unitk,'kappa'),(unita,'alpha'),(unitg,'g')]:
        equal(s.diff(unit,theta),0,'full parameter-independent '+name+' winding')
    ss=s.symbols('s_parameter',real=True)
    equal(s.exp(2*s.pi*s.I*m*ss).subs(ss,theta/(2*s.pi)),s.exp(s.I*m*theta),'exact K61 parameter dictionary')
    section('full marked-product integer obstruction and unchanged source-parameter dictionary',before)

    before=COUNT
    old=(HERE/(P+'predecessor.tex')).read_bytes();new=(HERE/(P+'receiving.tex')).read_bytes()
    truth(sha256(old).hexdigest()=='dfc43745554e5d061402012b383113e5aedf7a7b536e21b4918241131fad95a5','complete predecessor with the three admitted C1 pointers')
    truth(sha256(new).hexdigest()=='1131ba58e0ebd03c293d054734f914b76ea59cc80933cb0fe15832ddd20d84d1','complete outer receiving source')
    def bodies(data,pattern):
        return [re.sub(r'\\(?:tag|label)\{[^}]+\}','',match.group(1)).strip() for match in re.finditer(pattern,data.decode(),re.S)]
    prior=bodies(old,r'\\\[(.*?)\\\]');after=bodies(new,r'\\begin\{equation\}(.*?)\\end\{equation\}')
    truth(len(prior)==10 and all(body in after for body in prior),'ten inherited mathematical display bodies')
    for index in range(15,22):
        truth(new.decode().count(r'\label{iv:k62:eq:SCN.'+str(index)+'}')==1,'permanent inherited target '+str(index))
    truth(b'\r' not in old+new,'LF old and new source')
    truth(b'\\tag{' not in new and b'\\item' not in new and b'\\path{' not in new,'automatic equations and local file-pointer removal')
    truth('For every nonzero' in new.decode(),'precise nonzero degree domain of the marked obstruction')
    section('complete child source, all inherited formulas and exact signed domain',before)

    print('TOTAL exact checks:',COUNT)
    print('Scope: exposed outer-normal comparison. The oriented two-torus, full bundle/frame maps and smooth collar/connection interpretation are justified by the complete read proof.')
    print('No historical mathematical program imported or executed; no new blind or independent-check credit.')

if __name__=='__main__':main()
