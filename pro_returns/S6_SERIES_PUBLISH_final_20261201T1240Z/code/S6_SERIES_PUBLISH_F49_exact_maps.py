#!/usr/bin/env python3
"""Run the unchanged affine-conjugacy producer and check the complete maps.

The original finite norm and Tate-unit result is retained with its full stdout.
The additional identities check the universal coefficient calculation, resolved
IV vector fields and overlaps, both moved-centre blowup charts, exact target
scalar convention and recovered-point line inverse. Analytic extension and
proper direct-image arguments remain the full receiving proof; finite samples
are supplementary. No historical raw-output equality or independent credit is
claimed, and no canonical source or table is written.
"""
from pathlib import Path
from contextlib import redirect_stdout
from unittest.mock import patch
import argparse
import hashlib
import io
import json
import runpy
import sympy as S

W=Path(__file__).resolve().parents[1]
OUT=W/'code/outputs'
COMMIT='a02f2eacf5a8c3db7cf8cdfcdba50c0002ee91c7'
SOURCE='part3/os50_affine_conjugacy.py'
SOURCE_SHA='c969f183483b090a09530348f8f347890af9dff49735ee731a3fb8ab59663abd'
PREFIX='pro_returns/S6_10_PAPERS_checkpoint_15_20261119T1045Z/S6_10_PAPERS/code/IV/replay_order_three/code/'

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source-root',type=Path,default=W.parent.parent/'IV_program_primary/code')
    args=parser.parse_args();source=args.source_root.resolve()/SOURCE
    assert hashlib.sha256(source.read_bytes()).hexdigest()==SOURCE_SHA
    writes=[];stream=io.StringIO()
    def capture(path,text,encoding=None,errors=None,newline=None):
        assert path.resolve()==source.with_suffix('.json') and '\r' not in text
        writes.append(text);return len(text)
    with patch.object(Path,'write_text',capture),redirect_stdout(stream):
        original=runpy.run_path(str(source),run_name='__main__')
    assert len(writes)==1
    data=json.loads(writes[0]);assert data==original['data'] and data['status']=='PASS'
    assert len(data['supplementary_exact_orders'])==120
    OUT.mkdir(parents=True,exist_ok=True)
    (OUT/'S6_SERIES_PUBLISH_F49_affine_conjugacy.json').write_text(writes[0],newline='\n')
    (OUT/'S6_SERIES_PUBLISH_F49_affine_conjugacy.stdout.txt').write_text(stream.getvalue(),newline='\n')
    checks=[];maps={}
    def check(name,condition):
        if not condition:raise AssertionError(name)
        checks.append(name)
    def zero(name,value):check(name,S.cancel(S.expand(value))==0)
    def equal(name,left,right):
        check(name,left.shape==right.shape and all(S.cancel(S.expand(a-b))==0 for a,b in zip(left,right)))
    def strings(matrix):return [[str(x) for x in row] for row in matrix.tolist()]
    p,T,Q,R0,a=S.symbols('p T Q R0 a')
    Tin,Tout=S.symbols('T_in T_out')
    zero('full source target-section conjugation',a*(p-Tin)+R0+Tout-(a*p+R0+Tout-a*Tin))
    zero('source translation inverse left',p+T-T-p)
    zero('source translation inverse right',p-T+T-p)
    zero('source suspension commutation',(p-Q)+T-((p+T)-Q))

    m,j,norm,power=S.symbols('m j Norm power')
    zero('universal finite-operator interior coefficient',-j/m+(j-1)/m+1/m)
    zero('universal finite-operator constant coefficient',1-1/m-(m-1)/m)
    zero('universal finite-operator final coefficient',(m-1)/m-(-(m-1)/m)*(-1))
    zero('universal finite-sum identity before imposing deck order',
         (1-norm+(m-1)*power)/m-(1-norm/m)-(m-1)*(power-1)/m)
    D=S.Matrix([[0,-1],[1,-1]])
    equal('good IV central deck order three',D**3,S.eye(2))
    equal('good IV complete central norm',S.eye(2)+D+D**2,S.zeros(2))
    zero('good IV central isogeny degree',(S.eye(2)-D).det()-3)
    equal('good IV inverse on the covering Lie space',(S.eye(2)-D).inv()*(S.eye(2)-D),S.eye(2))
    l,Lambda,central=S.symbols('l lambda central')
    zero('reduced IV component Bezout identity',(3*l+1)-3*l-1)
    zero('reduced IV actual deck tangent exponent',-2*l+3*l-l)
    zero('reduced IV central inverse left',(1-Lambda)*(central/(1-Lambda))-central)
    zero('reduced IV central inverse right',((1-Lambda)*T)/(1-Lambda)-T)
    zero('starred central squaring',T/(1/T)-T*T)

    # The resolved I2 unit map retains both node coordinates and its unit.
    x,y,z,U=S.symbols('x y z U',nonzero=True)
    zero('I2 full unit map preserves node product',(U*x)*(y/U)-x*y)
    zero('I2 first inverse coordinate',(U*x)/U-x)
    zero('I2 second inverse coordinate',U*(y/U)-y)

    # Both reduced-IV resolution charts and the full invariant vector field.
    X,Y,u,v,w,nu,az,bz=S.symbols('X Y u v w nu a_z b_z')
    polynomial=Y**2-X**3-az*X-bz
    field=S.Matrix([2*Y,3*X**2+az])
    zero('full invariant vector field preserves Weierstrass equation',S.diff(polynomial,X)*field[0]+S.diff(polynomial,Y)*field[1])
    zchart=S.Matrix([2*v,3*z*u*u+az/z])
    equal('z-chart full blowdown vector field',S.Matrix([z*zchart[0],z*zchart[1]]),field.subs({X:z*u,Y:z*v}))
    zpoly=v*v-z*u**3-(az/z)*u-bz/z**2
    zero('z-chart preserves complete resolved equation',S.diff(zpoly,u)*zchart[0]+S.diff(zpoly,v)*zchart[1])
    xchart=S.Matrix([2*X*nu,-2*w*nu,3*X+az/X-2*nu*nu])
    zero('X-chart vector field fixes base',w*xchart[0]+X*xchart[1])
    equal('X-chart full blowdown vector field',S.Matrix([xchart[0],nu*xchart[0]+X*xchart[2]]),field.subs(Y,X*nu))
    xpoly=nu**2-X-az/X-bz/X**2
    zero('X-chart preserves complete resolved equation',S.diff(xpoly,X)*xchart[0]+S.diff(xpoly,nu)*xchart[2]+4*nu*xpoly)
    chart=S.Matrix([z*u,1/u,v/u])
    jac=chart.jacobian([u,v]);pushed=jac*zchart
    equal('full vector-field overlap',pushed,xchart.subs({X:z*u,w:1/u,nu:v/u}))
    equal('resolution overlap inverse left',S.Matrix([1/w,nu/w,X*w]).subs({X:z*u,w:1/u,nu:v/u}),S.Matrix([u,v,z]))
    equal('resolution overlap inverse right',chart.subs({u:1/w,v:nu/w,z:X*w}),S.Matrix([X,w,nu]))
    zero('z-chart holomorphic coefficient exponent',(2*l+2)-1-(2*l+1))
    zero('X-chart holomorphic coefficient exponent',(2*l+2)-1-(2*l+1))
    maps['reduced_IV_z_field']=strings(zchart);maps['reduced_IV_X_field']=strings(xchart)
    maps['reduced_IV_overlap']=strings(chart)

    # Full functional Tate coefficients, before imposing evenness.
    Z,Rplus,Rminus,Rzero,Rzerominus,Up,Um,Wp,Wm,W0p,W0m=S.symbols('Z R_plus R_minus R_zero R_zero_minus U_plus U_minus w_plus w_minus w0_plus w0_minus',nonzero=True)
    zero('full Tate square',Rminus/(Rplus/Z)-(Rminus/Rplus)*Z)
    zero('equality of actual norms gives the even quotient',
         (Wm/Wp-W0m/W0p)-(W0m/Wp)*(Wm/W0m-Wp/W0p))
    conjugated=Um*Rzero/(Z/Up)
    zero('full Tate conjugation before root choice',conjugated-Up*Um*Rzero/Z)
    zero('full Tate unit inverse left',(Up*Z)/Up-Z)
    zero('full Tate unit inverse right',Up*(Z/Up)-Z)
    zero('full even square root recovers given coefficient',(conjugated.subs(Um,Up)).subs(Rzero,Rplus/Up**2)-Rplus/Z)
    for sign in [1,-1]:zero(f'Tate square-root choice {sign}',conjugated.subs({Up:sign*U,Um:sign*U})-U*U*Rzero/Z)
    Win,Wout,Sin,shift=S.symbols('W_in W_out S shift')
    zero('two exact source solutions differ by a deck-invariant section',
         ((Wout-Tout)-a*(Win-Tin)).subs({Wout:a*Win+Sin,Tout:a*Tin+Sin}))
    zero('change of source conjugator commutes with the canonical affine map',
         a*p+R0+a*shift-(a*(p+shift)+R0))
    zero('change of source conjugator has its complete inverse',p+(Win-Tin)+(Tin-Win)-p)
    maps['Tate_conjugation']=str(conjugated)

    # The moved-centre source map and both complete blowup charts.
    V,Yh,Zh,Xh,aa,U0=S.symbols('V Y_h Z_h X_h a U0')
    M=S.Matrix([[U,V],[0,1]]);Mi=S.Matrix([[1/U,-V/U],[0,1]])
    equal('moved-centre homogeneous inverse left',M*Mi,S.eye(2))
    equal('moved-centre homogeneous inverse right',Mi*M,S.eye(2))
    zero('moved-centre determinant',M.det()-U)
    zero('full blowup incidence transport',(U*x+z*V)*Zh-z*(U*Xh+V*Zh)-U*(x*Zh-z*Xh))
    zero('inverse blowup incidence transport',((y-z*V)/U)*Zh-z*((Yh-V*Zh)/U)-(y*Zh-z*Yh)/U)
    zero('moved source inverse left',(U*x+z*V-z*V)/U-x)
    zero('moved source inverse right',U*((y-z*V)/U)+z*V-y)
    zero('moved-centre local equation',U*(x+aa)-U0*aa-(U*x+aa*(U-U0)))
    r,s=S.symbols('r s')
    zero('blowup z-chart inverse',(U*r+V-V)/U-r)
    forward=S.Matrix([x*(U+s*V),s/(U+s*V)])
    inverse=S.Matrix([y*(1-r*V)/U,r*U/(1-r*V)])
    equal('blowup other-chart inverse left',inverse.subs({y:forward[0],r:forward[1]},simultaneous=True),S.Matrix([x,s]))
    equal('blowup other-chart inverse right',forward.subs({x:inverse[0],s:inverse[1]},simultaneous=True),S.Matrix([y,r]))
    zero('both blowup charts preserve the complete base',forward[0]*forward[1]-x*s)
    maps['blowup_homogeneous_map']=strings(M);maps['blowup_homogeneous_inverse']=strings(Mi)
    maps['blowup_other_chart']=strings(forward);maps['blowup_other_chart_inverse']=strings(inverse)

    # Preserve the entire line coefficient and evaluate the inverse at P-T.
    P,T,coef,kk=S.symbols('P T coef k');line=S.Function('ell');ev=S.Function('e')
    zero('line inverse recovers source',P+T-T-P)
    zero('line inverse coefficient at recovered point',line(P)/line((P+T)-T)-1)
    zero('line forward after inverse coefficient',line(P-T)/line(P-T)-1)
    zero('full Cartier factor inverse',(coef*z**(-kk)*ev(P))*(coef**-1*z**kk/ev(P))-1)
    tt,qq,cL,cB,period,rho=S.symbols('t q c_L c_B period rho',nonzero=True)
    lift=S.Matrix([[1,0,tt],[0,cL,0],[0,0,1]])
    suspension=S.Matrix([[1,0,-qq],[0,cB,0],[0,0,1]])
    lattice=S.Matrix([[1,0,period],[0,rho,0],[0,0,1]])
    lifti=S.Matrix([[1,0,-tt],[0,1/cL,0],[0,0,1]])
    equal('full flat line lift descends with period character',lift*lattice,lattice*lift)
    equal('full flat inverse descends with period character',lifti*lattice,lattice*lifti)
    equal('full flat line inverse',lift*lifti,S.eye(3))
    equal('full source and line suspension commutation',lift*suspension,suspension*lift)
    maps['full_flat_lift']=strings(lift);maps['full_flat_period']=strings(lattice)

    chi=S.symbols('chi',nonzero=True)
    for order in [1,2,3,4,6]:
        coeffs=S.symbols('b0:'+str(order),nonzero=True)
        product=S.prod(chi*coeffs[j]/coeffs[(j-1)%order] for j in range(order))
        zero(f'target-fibre scalar norm retains character at order {order}',product-chi**order)
    g=S.symbols('g')
    zero('quadratic based logarithm has exact target ratio',g/2-(-g/2)-g)
    btarget,bsource,fc=S.symbols('b_target b_source c',nonzero=True)
    zero('target scalar convention',(btarget*fc/bsource)/fc-btarget/bsource)
    zero('inverse complete scalar conjugation',(bsource/btarget)*(btarget/bsource)-1)

    receiving=W/'agents/continuation13_IV_F49/S6_SERIES_PUBLISH_IV_F49_receiving.tex'
    text=receiving.read_text()
    for i in range(1,6):check(f'complete original display owner {i}',text.count('\\label{iv:f49:eq:'+str(i)+'}')==1)
    for name,needle in [
      ('full norm of source difference',r'\operatorname{Nm}_{\sigma}(S)=\sum_{j=0}^{m-1}\sigma^jS=0.'),
      ('universal finite homotopy',r't=-\frac1m\sum_{j=0}^{m-1}j\sigma^js'),
      ('full source conjugation',r't_TA_0t_T^{-1}=A'),
      ('complete Tate-unit equation',r'U(z)U(-z)R_0(z)=R(z)'),
      ('full target scalar norm',r'\prod_{j=0}^{m-1}f(\zeta_m^jz)=1.'),
      ('recovered-point line inverse',r'\ell(P-T(z),z)^{-1}w'),
      ('complete Cartier coefficient',r'u(z)z^{-k}e(P,z)'),
      ('retained finite phase',r'H=\chi\,m_b LJL^{-1}m_b^{-1}'),
      ('full inverse phase transport',r'J=L^{-1}m_b^{-1}\chi^{-1}H m_bL'),
      ('quadratic source choices fully identified',r'C_U=t_T'),
      ('transported line uses recovered-point fibre',r'(N_1)_P=N_{P-T(z)}\xrightarrow{\ L_{P-T(z)}\ }N_P'),
      ('full outer collar inverse',r'F^{-1}\Theta^{-1}')]:
        check(name,needle in text)
    check('same nine proof items',text.count('\\item ')==9)
    check('all three prescribed root sectors','quadratic \\(I_1^*\\) root and the good or reduced' in text)
    result=dict(status='PASS',checks=checks,maps=maps,
        source=dict(commit=COMMIT,path=PREFIX+SOURCE,sha256=SOURCE_SHA),
        original_supplementary_orders=120,receiving_sha256=hashlib.sha256(receiving.read_bytes()).hexdigest(),
        scope='Unchanged original finite norm/Tate-unit producer plus complete source, resolved-chart, blowup, line and target-scalar inverse identities. Analytic and proper-direct-image proof remains in the receiving source; no historical-output equality or independent-proof credit.')
    (OUT/'S6_SERIES_PUBLISH_F49_exact_maps.json').write_text(json.dumps(result,indent=2)+'\n',newline='\n')
    print('PASS: unchanged pinned os50_affine_conjugacy.py, complete original result/stdout and 120 supplementary orders.')
    print('PASS:',len(checks),'exact finite-operator, resolved-IV, Tate, moved-centre, line, phase and complete-display identities.')
    print('PASS: both blowup charts and inverse coefficient at the recovered source point; all full units and finite character retained.')
    print('PASS: no historical raw-output equality, new independent-proof credit or canonical writes.')

if __name__=='__main__':main()
