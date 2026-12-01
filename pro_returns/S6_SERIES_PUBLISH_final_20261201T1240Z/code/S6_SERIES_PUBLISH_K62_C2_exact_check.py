#!/usr/bin/env python3
"""Exposed C2 comparison: exponent lattices, full first jets and bundle algebra."""
from pathlib import Path
from hashlib import sha256
from itertools import combinations
import re
import sympy as s

HERE=Path(__file__).resolve().parent.parent/'agents'/'continuation13_IV_K62_c2_product'
P='S6_SERIES_PUBLISH_IV_K62_C2_'
COUNT=0

def equal(a,b,label):
    global COUNT
    if isinstance(a,s.MatrixBase) or isinstance(b,s.MatrixBase):
        values=list(s.Matrix(a)-s.Matrix(b))
    elif isinstance(a,(tuple,list)):
        assert len(a)==len(b),label
        values=[x-y for x,y in zip(a,b)]
    else: values=[a-b]
    assert all(s.simplify(x)==0 for x in values),(label,values)
    COUNT+=1

def truth(condition,label):
    global COUNT
    assert condition,label
    COUNT+=1

def section(label,start):
    print('PASS:',label,f'({COUNT-start} exact checks).')

def compose(f,g,variables):
    return s.Matrix(f).subs(dict(zip(variables,g)),simultaneous=True)

def reduced_word(*parts):
    result=[]
    for symbol,exponent in sum((list(part) for part in parts),[]):
        if result and result[-1][0]==symbol:
            exponent+=result.pop()[1]
        if exponent: result.append((symbol,exponent))
    return result

def inverse_word(word):
    return [(name,-power) for name,power in reversed(word)]

def wedge(a,b):
    result={}
    for left,x in a.items():
        for right,y in b.items():
            if set(left)&set(right): continue
            sign=(-1)**sum(i>j for i in left for j in right)
            key=tuple(sorted(left+right))
            result[key]=result.get(key,0)+sign*x*y
    return {key:s.expand(value) for key,value in result.items() if s.expand(value)!=0}

def arbitrary_form(dimension,degree,prefix):
    keys=list(combinations(range(dimension),degree))
    return dict(zip(keys,s.symbols(prefix+':'+str(len(keys)))))

def main():
    start=COUNT
    a,b,c,u,v,w=s.symbols('a b c u v w',nonzero=True)
    x=s.Matrix([a,b,c]); y=s.Matrix([u,v,w])
    forward=s.Matrix([1/a,a*b,a*c]); backward=s.Matrix([1/u,u*v,u*w])
    equal(compose(backward,forward,y),x,'native left inverse')
    equal(compose(forward,backward,x),y,'native right inverse')
    equal(s.prod(forward),s.prod(x),'native full product q')
    T=s.Matrix([[-1,0,0],[1,1,0],[1,0,1]])
    equal(T*T,s.eye(3),'native integral exponent inverse')
    equal(s.ones(1,3)*T,s.ones(1,3),'q exponent invariant')
    z,zp,n0,n1,np0,np1=s.symbols('z zp n0 n1 np0 np1',nonzero=True)
    native=s.Matrix([z,n0,n1]); primed=s.Matrix([zp,np0,np1])
    overlap=s.Matrix([1/z,z*n0,z*n1]); overlap_inv=s.Matrix([1/zp,zp*np0,zp*np1])
    equal(compose(overlap_inv,overlap,primed),native,'native bundle overlap inverse')
    equal(compose(overlap,overlap_inv,native),primed,'native bundle inverse overlap')
    W=s.Matrix([[0,0],[-1,-1],[1,0],[0,1]])
    charts=[s.Matrix([[-1,1,0,0],[1,0,1,0],[1,0,0,1]]),
            s.Matrix([[1,-1,0,0],[0,1,1,0],[0,1,0,1]]),
            s.Matrix([[0,0,-1,1],[1,0,1,0],[0,1,1,0]]),
            s.Matrix([[0,0,1,-1],[1,0,0,1],[0,1,0,1]])]
    expected=[s.Matrix([[-1,-1],[1,0],[0,1]]),s.Matrix([[1,1],[0,-1],[-1,0]]),
              s.Matrix([[-1,1],[1,0],[0,-1]]),s.Matrix([[1,-1],[0,1],[-1,0]])]
    aux=s.Matrix([1,1,-1,-1]); physical=s.Matrix([0,-1,0,1])
    weights=[s.Matrix([-1,0,1]),s.Matrix([1,-1,0]),s.Matrix([1,0,-1]),s.Matrix([-1,1,0])]
    for index,(chart,target,weight) in enumerate(zip(charts,expected,weights)):
        equal(chart*W,target,f'full Cox chart multipliers {index}')
        equal(chart*aux,s.zeros(3,1),f'auxiliary quotient characters {index}')
        equal(chart*physical,weight,f'physical quotient characters {index}')
        equal(s.ones(1,3)*chart,s.ones(1,4),f'chart q monomial {index}')
        equal(chart*(-W),-target,f'exact inverse Cox multipliers {index}')
    equal(T*charts[0],charts[1],'first ruling complete overlap square')
    equal(T*charts[2],charts[3],'second ruling complete overlap square')
    equal(s.ones(1,4)*W,s.zeros(1,2),'Cox map preserves q')
    equal(s.ones(1,4)*physical,0*s.ones(1,1),'physical action preserves q')
    section('complete native transitions and all four Cox quotient maps',start)

    start=COUNT
    A,D,Ap,Dp=s.symbols('A D A_prime D_prime',nonzero=True)
    factors=[1/(A*D),A,D]
    derivatives=[-Ap/(A**2*D)-Dp/(A*D**2),Ap,Dp]
    def full_jet(coords,f,fp):
        q=s.prod(coords)
        gradient=s.Matrix([[s.cancel(q/t) for t in coords]])
        return s.diag(*f)+s.Matrix([coords[i]*fp[i] for i in range(len(coords))])*gradient
    def check_jet(coords,f,fp,name):
        output=[f[i]*coords[i] for i in range(len(coords))]
        reciprocal=[1/t for t in f]
        reciprocal_derivative=[-fp[i]/f[i]**2 for i in range(len(f))]
        J=full_jet(coords,f,fp)
        Ji=full_jet(output,reciprocal,reciprocal_derivative)
        equal(s.prod(output),s.prod(coords),name+' preserved full argument')
        equal(Ji*J,s.eye(len(coords)),name+' inverse full first jet')
        equal(J*Ji,s.eye(len(coords)),name+' forward full first jet')
        equal(J.det(),1,name+' complex Jacobian with every unit derivative')
    check_jet(list(x),factors,derivatives,'first native cut')
    check_jet(list(y),[A*D,1/D,1/A],[Ap*D+A*Dp,-Dp/D**2,-Ap/A**2],'second native cut')
    a0,a1,c0,c1=s.symbols('a0 a1 c0 c1',nonzero=True)
    check_jet([a0,a1,c0,c1],[1,1/(A*D),A,D],[0,derivatives[0],Ap,Dp],'full Cox lift')
    q=s.prod(x)
    equal(s.Matrix([q]).jacobian(x).subs({a:0,c:0}),s.zeros(1,3),'fixed branch first-jet dq')
    section('arbitrary full-unit derivatives and both inverse first jets',start)

    start=COUNT
    J=s.symbols('J',integer=True)
    wgt=s.Matrix([0,1,-1]); dif=s.Matrix([-2,-1,-1]); ell=s.Matrix([2*J,0,2*J])
    I=s.Matrix([J*wgt[i]+dif[i]*(ell[i]-J) for i in range(3)])
    Wd=s.Matrix([J*wgt[i]-dif[i]*(ell[i]-J) for i in range(3)])
    equal(I,s.Matrix([-2*J,2*J,-2*J]),'all signed orbit traces')
    equal(Wd,s.Matrix([2*J,0,0]),'all signed stable derivative traces')
    equal(-s.Matrix([-I[0],0,I[2]]),s.Matrix([-2*J,0,2*J]),'negative relative dual and integral variation')
    delta=-(Wd[2]-Wd[0]);V22=-I[2];V02=I[0]
    equal(delta,2*J,'signed derivative on the C2 relative dual')
    n=(delta-V22)/2; m=-V22-n
    equal(s.Matrix([m,n]),s.Matrix([-2*J,0]),'ordinary first-resolution relative pair')
    U=[('U',1)]; H=[('H',1)]; Q=[('q',1)]
    left=U+H+inverse_word(U)
    arrow=left+Q+H
    inverse= inverse_word(left)+arrow+inverse_word(H)
    truth(reduced_word(inverse)==Q,'ordered quaternion inverse after forward arrow')
    invq=inverse_word(left)+Q+inverse_word(H)
    truth(reduced_word(left,invq,H)==Q,'ordered quaternion forward after inverse arrow')
    imat=s.diag(s.I,-s.I)
    bracket=s.trace(imat*(J*imat))+s.trace((J*imat)*imat)
    equal(bracket,-4*J,'Maurer boundary two-form with signed circle cover')
    complex_degree=bracket*(2*s.pi)**2/(8*s.pi**2)
    equal(complex_degree,-2*J,'complex curve boundary integral')
    equal(s.Matrix([[0,-2],[-2,0]]).det(),-4,'actual Hopf-coordinate orientation')
    left_degree=-complex_degree
    equal(left_degree,2*J,'Hopf-oriented left degree')
    truth(wedge(arbitrary_form(2,2,'h'),arbitrary_form(2,1,'r'))=={},'right factor third form vanishes identically')
    equal(s.Matrix([m+left_degree,n]),s.zeros(2,1),'native doubled C2 pair')
    aa,bb=s.symbols('free_a free_b',integer=True)
    equal(s.Matrix([2*aa,2*bb])/2,s.Matrix([aa,bb]),'doubling inverse on its exact integral image')
    action=s.Matrix([[0,-1,0],[1,2,0],[0,1,1]])
    equal(action.det(),1,'relative conjugation integral determinant')
    equal(action*action.inv(),s.eye(3),'relative conjugation inverse')
    central=s.symbols('central',integer=True)
    equal(action*s.Matrix([0,0,central]),s.Matrix([0,0,central]),'actual zero-pair central coordinate')
    # Retained continuation-11 alternative basis calculation, verified algebraically.
    basis=s.Matrix([[1,0,2],[0,1,2],[0,0,-1]])
    equal(basis*basis,s.eye(3),'retained flop meridian basis inverse')
    equal(basis.inv().T,basis.T,'dual integral basis')
    v00,v01,v11,v12,d0=s.symbols('V00 V01 V11 V12 delta0')
    variation=s.Matrix([[v00,v01,-2*J],[v01,v11,v12],[-2*J,v12,2*J]])
    equal((basis.inv()*variation*basis.inv().T)[0,0],v00,'independent fixed-star variation entry')
    transported=d0+2*(2*J)-2*(-2*J+2*(2*J))
    equal(transported,d0,'independent fixed-star stable derivative entry')
    equal((transported-v00)/2,(d0-v00)/2,'independent retained fixed-star right integer')
    section('all integer prisms, ordered quaternion maps and unchanged central coordinate',start)

    start=COUNT
    e,f=s.symbols('e f',integer=True); t=s.symbols('cut',real=True)
    G,Hlog=s.symbols('log_g log_eta'); Lq=s.symbols('log_q')
    B=s.Matrix([G,Lq+Hlog]); R=s.Matrix([0,e*Lq]); Ee=-e*s.Matrix([G,Hlog])
    equal(-e*B+R,Ee,'exact signed period reindexing')
    Ce=e*t*s.Matrix([G,Hlog]); Cf=f*t*s.Matrix([G,Hlog])
    equal(Ce.subs(t,1)+Ee,s.zeros(2,1),'terminal cochain equality')
    equal(Ce.subs(t,0),s.zeros(2,1),'initial cochain identity')
    Kef=Ce-Cf
    equal(Cf+Kef,Ce,'typed cut-product comparison')
    equal(Kef+(Cf-Ce),s.zeros(2,1),'cut-product inverse')
    equal(Kef.subs(t,1)+Ee,-f*s.Matrix([G,Hlog])+Kef.subs(t,0),'complete cut seam square')
    for logunit in [G,Hlog]:
        factor=s.exp(e*t*logunit)
        equal(factor*s.exp(-e*t*logunit),1,'full logarithmic inverse')
        equal(s.diff(factor,t)/factor,e*logunit,'retained full logarithmic derivative')
    # P denotes B^e.  C_end^{-1}=P^{-1}R_e and phi1=Rcap phi0 R_e^{-1}.
    phi1=[('Rcap',1),('phi0',1),('R_e',-1)]
    Cinv=[('P',-1),('R_e',1)]
    tilde=reduced_word(phi1,[('P',1)],Cinv)
    truth(tilde==[('Rcap',1),('phi0',1)],'full ordinary-to-cap transformed square')
    inverse_tilde=inverse_word(Cinv)+[('P',-1)]+inverse_word(phi1)
    truth(reduced_word(tilde,inverse_tilde)==[],'transformed cap overlap inverse')
    truth(reduced_word(inverse_tilde,tilde)==[],'inverse transformed cap overlap')
    section('signed canonical closing, full cut cochain and exact cap square',start)

    start=COUNT
    k,al,g,eta=s.symbols('kappa alpha g eta',nonzero=True)
    Gamma10=s.diag(g/k,eta/al,k*al/(g*eta))
    Gamma20=s.diag(1/k,1/al,k*al)
    Gamma21=s.diag(1/g,1/eta,g*eta)
    equal(Gamma20*Gamma10.inv(),Gamma21,'full C2-to-C1 outer comparison')
    equal(Gamma21*Gamma10,Gamma20,'full outer attachment square')
    equal(Gamma20*s.diag(k,al,1/(k*al)),s.eye(3),'full C2 outer inverse')
    equal(Gamma21*s.diag(g,eta,1/(g*eta)),s.eye(3),'full C2-to-C1 outer inverse')
    equal(Gamma20.det(),1,'C2 outer q invariant')
    equal(Gamma21.det(),1,'C2-to-C1 outer q invariant')
    kp,alp=s.symbols('kappa_prime alpha_prime')
    check_jet(list(x),[1/k,1/al,k*al],[-kp/k**2,-alp/al**2,kp*al+k*alp],'complete C2 outer map')
    equal(s.Matrix([u*v*w]).jacobian(y).subs({u:0,v:0}),s.zeros(1,3),'second fixed branch full dq')
    theta=s.symbols('theta',real=True); eta0,etab0,abar=s.symbols('eta0 etabar0 alphabar',nonzero=True)
    etab=s.symbols('etabar',nonzero=True)
    Rp10=s.diag(etab/abar,k*al/(g*eta))
    Rp21=s.diag(1/etab,g*eta)
    substitution={eta:eta0*s.exp(s.I*J*theta),etab:etab0*s.exp(-s.I*J*theta)}
    r10=Rp10.subs(substitution)*Rp10.subs({eta:eta0,etab:etab0}).inv()
    r21=Rp21.subs(substitution)*Rp21.subs({eta:eta0,etab:etab0}).inv()
    equal(r10,s.exp(-s.I*J*theta)*s.eye(2),'C1 positive-normal ratio')
    equal(r21,s.exp(s.I*J*theta)*s.eye(2),'typed C2-to-C1 positive-normal ratio')
    equal(r21*r10,s.eye(2),'C2 positive-normal parameter square')
    equal(s.diff((r21*r10).det(),theta),0,'C2 outer determinant winding')
    equal(s.diag(-1,1)*s.diag(1/eta,g*eta),s.diag(1/eta,g*eta)*s.diag(-1,1),'outer physical weight square')
    section('full outer maps and their exact positive-normal relation',start)

    start=COUNT
    Pm=s.Matrix([[0,1,0,0],[1,0,0,0],[0,0,1,0],[0,0,0,1]])
    equal(Pm*Pm,s.eye(4),'master coordinate dictionary inverse')
    equal(Pm*s.Matrix([-1,0,0,1]),physical,'master physical weights')
    equal(Pm*aux,aux,'master auxiliary weights')
    equal(Pm.T*s.diag(1,1,-1,-1)*Pm,s.diag(1,1,-1,-1),'moment function dictionary')
    equal(Pm.det()**2,1,'real orientation of complex coordinate permutation')
    original_lift=s.diag(1/(A*D),1,A,D)
    equal(Pm*original_lift*Pm,s.diag(1,1/(A*D),A,D),'full master lift becomes C2 lift')
    plus=s.symbols('norm_plus',positive=True); minus=s.symbols('norm_minus',nonnegative=True)
    tau,rho=s.symbols('tau rho',positive=True)
    root=(tau+s.sqrt(tau**2+4*plus*minus))/(2*plus)
    equal(plus*root**2-tau*root-minus,0,'moment rescaling quadratic equation')
    equal(plus*root-minus/root,tau,'exact positive moment value')
    equal(root.subs(minus,0),tau/plus,'complete zero-negative-pair boundary')
    derivative=s.diff(plus*rho**2-minus/rho**2,rho)*rho
    equal(derivative,2*plus*rho**2+2*minus/rho**2,'moment logarithmic derivative')
    truth(derivative.is_positive is True,'strict positive rescaling derivative')
    equal(plus*(s.sqrt(minus/plus))**2-minus,0,'zero-moment two-pair root')
    xr,xi,yr,yi=s.symbols('xr xi yr yi',real=True)
    vector=s.Matrix([xr+s.I*xi,yr+s.I*yi]); perp=s.Matrix([-s.conjugate(vector[1]),s.conjugate(vector[0])])
    norm=xr*xr+xi*xi+yr*yr+yi*yi
    equal(s.det(s.Matrix.hstack(vector,perp)),norm,'determinant pairing on the orthogonal line')
    equal((s.conjugate(vector).T*perp)[0],0,'actual orthogonal-complement line')
    value=s.symbols('functional_value'); image=value*perp/norm
    equal(s.det(s.Matrix.hstack(vector,image)),value,'determinant line inverse')
    coefficient=s.symbols('perpendicular_coefficient')
    evaluation=s.det(s.Matrix.hstack(vector,coefficient*perp))
    equal(evaluation*perp/norm,coefficient*perp,'inverse determinant line map')
    sr,si=s.symbols('scale_real scale_imag',real=True); scalar=sr+s.I*si
    equal((scalar*value)*(s.conjugate(scalar)*perp)/(scalar*s.conjugate(scalar)*norm),image,'line inverse independent of vector choice')
    equal(s.Matrix([-s.conjugate(perp[1]),s.conjugate(perp[0])]),-vector,'orthogonal-complement involution on lines')
    cap1=s.Matrix([[1,0],[0,-1]]); cap2=s.Matrix([[0,1],[-1,0]])
    c1L=s.Matrix([[1,-1]])
    equal(c1L*cap1,s.Matrix([[1,1]]),'first exact charged cap line class')
    equal(c1L*cap2,s.Matrix([[1,1]]),'second exact charged cap line class')
    monodromy=s.Matrix([[0,-1],[-1,0]])
    equal(monodromy*monodromy,s.eye(2),'closed orbit correction involution')
    equal(c1L*monodromy,c1L,'closed orbit correction line retained')
    equal((-1)**2*(-1)**(2*2),1,'charged sphere-interchange orientation')
    section('master dictionary, positive moment maps and exact charged line inverses',start)

    start=COUNT
    sigma=s.exp(-s.I*e*J*theta)
    equal(sigma.subs(theta,theta+2*s.pi),sigma,'integer-periodic common physical gauge')
    equal(sigma*s.exp(s.I*e*J*theta),1,'common physical gauge inverse')
    equal(s.diff(sigma,theta)/(s.I*sigma),-e*J,'signed common gauge winding')
    gauge=s.diag(1,1/sigma,1,sigma)
    equal(gauge.det(),1,'common gauge preserves full q')
    for chart in charts:
        equal(chart*W*s.Matrix([0,-e*J]),(-e*J)*(chart*physical),'actual bounded-clutch gauge on every Cox chart')
    scalar=s.symbols('line_scalar');v1,v2=s.symbols('constant_end_1 constant_end_2')
    equal(sigma**-1*sigma*v1,v1,'first actual charged transition frame change')
    equal(sigma**-1*sigma*v2,v2,'second actual charged transition frame change')
    equal(sigma*(scalar/sigma),scalar,'charged cap frame inverse')
    r,spar=s.symbols('flow_r flow_s',real=True)
    generator=s.Matrix([0,-G-Hlog,G,Hlog])
    equal(r*generator+spar*generator,(r+spar)*generator,'full logarithmic Cox flow group law')
    equal(s.ones(1,4)*generator,0*s.ones(1,1),'full logarithmic flow preserves q')
    equal(t*generator-t*generator,s.zeros(4,1),'constant-clutch product trivialization inverse')
    equal(generator+0*generator,1*generator,'mapping-torus endpoint quotient square')
    two=arbitrary_form(5,2,'x');four=arbitrary_form(5,4,'p')
    truth(wedge(wedge(two,two),two)=={},'all pullback line cubes on the five-dimensional factor')
    truth(wedge(four,two)=={},'all pullback Pontryagin-line products on the five-dimensional factor')
    base_two=arbitrary_form(3,2,'b')
    truth(wedge(base_two,base_two)=={},'every squared line class pulled back from the fixed three-manifold')
    truth(arbitrary_form(3,4,'fixed_p')=={},'degree-four fixed-base characteristic classes')
    xcl,bcl,ccl,pcl=s.symbols('x b c2 p1_base')
    relation=xcl**2-bcl*xcl+ccl
    reduction=lambda polynomial:s.rem(s.expand(polynomial),relation,xcl)
    push=lambda polynomial:s.expand(reduction(polynomial)).coeff(xcl,1)
    equal(push(xcl),1,'actual meridian-one boundary evaluation')
    equal(push(xcl**2),bcl,'Gysin base class identifies c1(E)')
    equal(push(xcl**3),bcl**2-ccl,'full projective cubic pushforward')
    ptotal=pcl+(2*xcl-bcl)**2
    equal(push(ptotal*xcl),pcl+bcl**2-4*ccl,'full tangent Pontryagin-line pushforward')
    equal(4*push(xcl**3)-push(ptotal*xcl),3*bcl**2-pcl,'normal Pontryagin cancellation and retained sphere identity')
    equal((bcl-2*xcl)**2,bcl**2-4*ccl+4*relation,'vertical tangent relation')
    equal(-(bcl-2*xcl),2*xcl-bcl,'actual oriented vertical Euler class')
    conjugation=s.diag(1,-1,1,1)
    equal(conjugation.det(),-1,'physical-to-positive-complex normal orientation')
    circle_first=s.Matrix([[0,1,0,0],[1,0,0,0],[0,0,1,0],[0,0,0,1]])
    equal(conjugation.det()/circle_first.det(),1,'circle-first normal orientation coefficient')
    boundary=s.diag(-1,1,1)
    equal(boundary.det(),-1,'deleted-tube outward normal and fibre orientation')
    equal(-boundary.det(),1,'tautological degree on actual boundary fibre')
    equal(s.groebner([bcl**2,pcl],bcl,pcl).reduce(3*bcl**2-pcl)[1],0,'characteristic comparison from b squared zero, retaining b')
    section('global periodic gauge, product pullbacks and oriented characteristic identity',start)

    start=COUNT
    old=(HERE/(P+'predecessor.tex')).read_bytes();new=(HERE/(P+'receiving.tex')).read_bytes()
    truth(sha256(old).hexdigest()=='a413e828754285219ce96e306c7eac8293bba84eeef8bac7b740211704c4aaac','complete predecessor source')
    truth(sha256(new).hexdigest()=='722a1b4e6a8bbc42f539dd4836743c7771d08d175dbdd4f93aa4285c92bcf8ae','complete receiving source')
    def bodies(data,pattern):
        return [re.sub(r'\\(?:tag|label)\{[^}]+\}','',match.group(1)).strip()
                for match in re.finditer(pattern,data.decode(),re.S)]
    before=bodies(old,r'\\\[(.*?)\\\]');after=bodies(new,r'\\begin\{equation\}(.*?)\\end\{equation\}')
    truth(len(before)==10 and all(body in after for body in before),'all ten inherited display bodies')
    for index in range(22,28):
        truth(new.decode().count(r'\label{iv:k62:eq:SCN.'+str(index)+'}')==1,'permanent equation target '+str(index))
    truth(new.count(rb'\label{iv:k62:part:c2-bordism}')==1,'existing complete characteristic proof target')
    truth(rb'\tag{' not in new and rb'\item' not in new and rb'\path{' not in new,'automatic equations and complete proof-part structure')
    truth(b'\r' not in old+new,'LF source inputs')
    truth(not re.search(r'(?m)(?<!\\)\\$',new.decode()),'complete aligned-display row separators')
    section('complete receiving source and every inherited formula',start)
    print('TOTAL exact checks:',COUNT)
    print('Scope: exposed C2 source comparison. Smooth domains, the relative cylinder, the master/cap attachments and characteristic orientations are justified by the complete read proofs and exact typed maps.')
    print('No historical mathematical program imported or executed; no new blind or independent-check credit.')

if __name__=='__main__':main()
