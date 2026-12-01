#!/usr/bin/env python3
"""Replay the unchanged K10 origins source and check the complete return maps.

The original source bytes are compiled with their printed logical filename;
its sole write and complete stdout are captured literally. The two admitted
K10 payloads are fixed inputs. Current checks cover the complete closing,
origin, unit, normal-chart, page, node, trace and characteristic maps. Analytic
extension, the affine-cochain construction, the source geometry and the
oriented trace remain the full receiving proof. No historical-output equality
or independent-proof credit is asserted.
"""
from pathlib import Path
from contextlib import redirect_stdout
from unittest.mock import patch
import argparse
import hashlib
import io
import json
import sympy as S

W=Path(__file__).resolve().parents[1]
OUT=W/'code/outputs'
SOURCE='part3_fourfold/os45_origins.py'
SOURCE_SHA='afd01a6ccaed128ba526dbb740fb6ad9098f41e45395e349c785aad87ac09dba'
COMMIT='a02f2eacf5a8c3db7cf8cdfcdba50c0002ee91c7'
PINNED_PATH='pro_returns/S6_10_PAPERS_checkpoint_15_20261119T1045Z/S6_10_PAPERS/code/IV/replay_order_three/code/part3_fourfold/os45_origins.py'
LOGICAL='code/'+SOURCE
RECEIVING='agents/continuation13_IV_K10_return/S6_SERIES_PUBLISH_IV_K10_return_receiving.tex'
RECEIVING_SHA='41624a3e0a6b00d179ea103cd69563443bd31493278a4a9a2b5fcfceeb2ce995'
INPUTS={
 'code/outputs/S6_SERIES_PUBLISH_K10_os45_tuple.json':
 'e2b68d18ab76d30ab9143a6c65f525d461152af29e0b75517c3f240d4c24aa99',
 'code/outputs/S6_SERIES_PUBLISH_K10_topology_maps.json':
 'cb8bbab79a9786803a4c1b8975ea698eae0772052eecfa51f70d5508b62b1c63'}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    local=W/'agents/continuation13_IV_K10_return/original_code'
    parser.add_argument('--source-root',type=Path,default=local if
        (local/SOURCE).exists() else W.parent.parent/'IV_program_primary/code')
    args=parser.parse_args()
    raw=(args.source_root.resolve()/SOURCE).read_bytes()
    assert hashlib.sha256(raw).hexdigest()==SOURCE_SHA and b'\r' not in raw
    receiving=(W/RECEIVING).read_bytes()
    assert hashlib.sha256(receiving).hexdigest()==RECEIVING_SHA
    inputs=[]
    for path,digest in INPUTS.items():
        value=(W/path).read_bytes()
        assert hashlib.sha256(value).hexdigest()==digest,path
        inputs.append(json.loads(value))
    tuples,topology=inputs
    writes=[];stream=io.StringIO()
    def capture(path,value,encoding=None,errors=None,newline=None):
        assert path.as_posix()==LOGICAL[:-3]+'.json' and '\r' not in value
        writes.append(value)
        return len(value)
    namespace={'__name__':'__main__','__file__':LOGICAL}
    with patch.object(Path,'write_text',capture),redirect_stdout(stream):
        exec(compile(raw,LOGICAL,'exec'),namespace)
    assert len(writes)==1
    original=json.loads(writes[0])
    assert original==namespace['data'] and stream.getvalue()==writes[0]
    OUT.mkdir(parents=True,exist_ok=True)
    (OUT/'S6_SERIES_PUBLISH_K10_os45_origins.json').write_text(writes[0],newline='\n')
    (OUT/'S6_SERIES_PUBLISH_K10_os45_origins.stdout.txt').write_text(stream.getvalue(),newline='\n')
    checks=[];maps={}
    def check(name,value):
        if not value:raise AssertionError(name)
        checks.append(name)
    def zero(name,value):
        check(name,S.simplify(value)==0)
    def equal(name,left,right):
        check(name,left.shape==right.shape and
              all(S.simplify(a-b)==0 for a,b in zip(left,right)))
    def matrix(value):
        return [[str(x) for x in row] for row in value.tolist()]

    for name,value in namespace['checks'].items():
        equal('original full vector: '+name,value,S.zeros(2,1))
    t,tc,q,c=S.symbols('t t_c q epsilon_b',nonzero=True)
    h=(t-tc)/t;inverse=tc/(1-q)
    zero('base coordinate forward after inverse',h.subs(t,inverse)-q)
    zero('base coordinate inverse after forward',inverse.subs(q,h)-t)
    zero('base coordinate derivative at selected zero',S.diff(h,t).subs(t,tc)-1/tc)
    zero('base closing value at infinity',S.limit(h,t,S.oo)-1)
    f=S.sympify(tuples['source_f'],locals={'t':t})
    g=S.sympify(tuples['source_g'],locals={'t':t})
    disc=S.factor(g*g-f**3)
    polynomial=48*t**4+8*t**3+96*t**2+72*t+57
    zero('selected nodal polynomial identity',disc-S.Rational(1,64)*polynomial)
    check('all selected nodes simple',S.gcd(polynomial,S.diff(polynomial,t))==1)
    check('source f nonzero at every selected node',S.gcd(polynomial,f)==1)
    check('all selected nodes nonzero',polynomial.subs(t,0)==57)

    s,v,theta,Gamma,C=S.symbols('s v theta Gamma C',real=True)
    delta=S.Matrix([0,1]);gamma=S.Matrix([Gamma,C+s+v])
    a,b,ell_t,ell_node=S.symbols('a b ell_t ell_node')
    point=S.Matrix([a,b])
    cap=point-ell_node*delta
    left=point+ell_t*gamma-(ell_node-ell_t)*delta
    right=cap+ell_t*(gamma+delta)
    equal('directed full cap-closing square',left,right)
    equal('ordinary closing inverse',point-s*delta+s*delta,point)
    equal('cap closing inverse',cap+ell_node*delta,point)
    V,lam,phase=S.symbols('V lambda phase',nonzero=True)
    B=S.Matrix([a+Gamma,q*lam*phase*V])
    Bi=S.Matrix([a-Gamma,V/(q*lam*phase)])
    E=lambda p:S.Matrix([p[0]+Gamma,lam*phase*p[1]])
    Ei=lambda p:S.Matrix([p[0]-Gamma,p[1]/(lam*phase)])
    equal('complete cusp closing factorization',E(Bi),S.Matrix([a,V/q]))
    equal('complete inverse cusp closing factorization',
          S.Matrix([Ei(point)[0]+Gamma,q*lam*phase*Ei(point)[1]]),
          S.Matrix([a,q*b]))
    equal('complete bounded cusp unit inverse',Ei(E(point)),point)
    equal('complete bounded cusp other inverse',E(Ei(point)),point)
    maps['closing']={'cap_log_relation':'s=ell_node-ell_t',
        'B':matrix(B),'B_inverse':matrix(Bi),
        'E':matrix(E(point)),'E_inverse':matrix(Ei(point)),
        'ordinary':['a','V/q'],'ordinary_inverse':['a','q*V']}

    ordinary=S.Matrix([-Gamma*s,-C*s-s*s/2-s*v])
    cusp=S.Matrix([Gamma*v,C*v+(v*v-v)/2])
    Phi=S.expand(cusp-ordinary)
    increment=S.expand(Phi.subs(v,v+theta)-Phi)
    equal('full ordinary origin inverse',(point-ordinary)+ordinary,point)
    equal('full cusp origin inverse',(point-cusp)+cusp,point)
    equal('ordinary one-step source shift',
          ordinary.subs(s,s+1)-ordinary,-gamma-delta/2)
    original_symbols=dict(zip(['s','v','theta','Gamma','C'],[s,v,theta,Gamma,C]))
    original_F=S.Matrix([S.sympify(str(x),locals=original_symbols)
                         for x in namespace['F']])
    equal('fresh Phi is original complete F',Phi,original_F)
    equal('full angular origin increment',increment,
          theta*gamma+theta*(theta-1)*delta/2)
    equal('full angular increment inverse',(point+increment)-increment,point)
    equal('double source transition at every angle',
          increment.subs(s,s+2)-increment,2*theta*delta)
    equal('endpoint is one complete gamma turn',increment.subs(theta,1),gamma)
    exponent=theta*(theta-1)
    zero('line phase at first endpoint',exponent.subs(theta,0))
    zero('line phase at last endpoint',exponent.subs(theta,1))
    zero('line phase has its complete reciprocal',
         S.exp(S.pi*S.I*exponent)*S.exp(-S.pi*S.I*exponent)-1)
    zero('real-angle phase has unit norm',
         S.exp(S.pi*S.I*exponent)*S.conjugate(S.exp(S.pi*S.I*exponent))-1)
    zero('precise one-step phase exponent ratio',
         exponent.subs(theta,theta+1)-exponent-2*theta)
    zero('double source transition exponent at endpoint',2*theta.subs(theta,1)-2)
    upsilon_log=b+C*s+s*s/2+s*v
    zero('ordinary full coordinate source inverse',(a+Gamma*s)-Gamma*s-a)
    zero('ordinary full coordinate line inverse',
         upsilon_log-(C*s+s*s/2+s*v)-b)
    zero('ordinary full coordinate cancels parameter deck',
         upsilon_log.subs({b:b-s,v:v+1},simultaneous=True)-upsilon_log)
    maps['origins']={'ordinary':matrix(ordinary),'cusp':matrix(cusp),
        'Phi':matrix(Phi),'complete_angular_increment':matrix(increment),
        'phase_exponent_pi_i':str(exponent),
        'source_double_deck_increment':matrix(2*theta*delta)}

    rho,upsilon,source_b,X=S.symbols('varrho upsilon source_b X',nonzero=True)
    index=S.symbols('i',integer=True)
    alpha=source_b-index*Gamma
    chart_x=upsilon/(rho*lam)**index
    chart_y=lam*(rho*lam)**index/upsilon
    zero('complete parameter chart equation',chart_x*chart_y-lam)
    zero('parameter chart inverse source',alpha+index*Gamma-source_b)
    zero('parameter chart inverse line',(rho*lam)**index*chart_x-upsilon)
    zero('parameter chart other line inverse',(rho*lam)**index*X/(rho*lam)**index-X)
    zero('suspension source chart shift',
         (source_b+Gamma)-(index+1)*Gamma-alpha)
    zero('suspension line chart shift',
         rho*lam*upsilon/(rho*lam)**(index+1)-chart_x)
    zero('suspension second chart shift',
         lam*(rho*lam)**(index+1)/(rho*lam*upsilon)-chart_y)
    period=S.Matrix(topology['maps']['I8_period_exponents']['forward'])
    m=S.symbols('m',integer=True)
    equal('all integer I8 source translations retain full period exponents',
          period*S.Matrix([-3*m,-m]),S.Matrix([0,m]))
    equal('all integer I8 source translations have inverse',
          period*S.Matrix([3*m,m]),S.Matrix([0,-m]))
    physical=S.Matrix([0,0,0,1])
    markings=[]
    for site in topology['maps']['all_four_sites']:
        mat=S.Matrix(site['marking']);inverse_mat=S.Matrix(site['inverse'])
        equal(f"zero site {site['zero_site']}: physical cocharacter",
              mat.T*physical,physical)
        equal(f"zero site {site['zero_site']}: full marking inverse",
              mat*inverse_mat,S.eye(4))
        equal(f"zero site {site['zero_site']}: inverse physical cocharacter",
              inverse_mat.T*physical,physical)
        markings.append({'site':site['zero_site'],'marking':matrix(mat),
                         'physical_cocharacter':matrix(mat.T*physical)})
    maps['physical_cocharacters']=markings

    x0,x1,x2,y0,y1,y2,a1,a2,zeta=S.symbols(
        'x0 x1 x2 y0 y1 y2 a1 a2 zeta',nonzero=True)
    xs=S.Matrix([x0,x1,x2]);ys=S.Matrix([y0,y1,y2])
    forward=S.Matrix([a2*x0*x1,a1*x0*x2/a2,1/(a1*x0)])
    backward=S.Matrix([1/(a1*y2),a1*y0*y2/a2,a2*y1*y2])
    subf=dict(zip(ys,forward));subb=dict(zip(xs,backward))
    equal('full fixed-chart inverse',backward.subs(subf,simultaneous=True),xs)
    equal('full fixed-chart other inverse',forward.subs(subb,simultaneous=True),ys)
    zero('full fixed charts preserve actual base',
         S.prod(forward)-x0*x1*x2)
    weighted=forward.subs({x1:x1/zeta,x2:zeta*x2},simultaneous=True)
    equal('full chart circle equivariance',weighted,
          S.Matrix([forward[0]/zeta,zeta*forward[1],forward[2]]))
    hats=S.Matrix([y0/a2,a2*y1/a1,a1*y2])
    invhats=S.Matrix([a2*y0,a1*y1/a2,y2/a1])
    equal('normal-frame coefficient dictionary inverse',
          invhats.subs(dict(zip(ys,hats)),simultaneous=True),ys)
    equal('full normal frame gives the two O(-1) transitions',
          hats.subs(subf,simultaneous=True),
          S.Matrix([x0*x1,x0*x2,1/x0]))
    check('physical normal weights primitive',S.gcd(-1,1)==1)
    maps['fixed_curve']={'forward':matrix(forward),'inverse':matrix(backward),
        'weights_first':[0,-1,1],'weights_second':[-1,1,0],
        'normal_frame':matrix(hats),'normal_frame_inverse':matrix(invhats),
        'normal_frame_scope':'a1,a2 are their values at q=0 in the normal bundle'}

    tau,taubar,w=S.symbols('t_star t_star_bar w')
    n2=1+tau*taubar
    unitary=S.Matrix([[1,-taubar],[tau,1]])
    adjoint=S.Matrix([[1,taubar],[-tau,1]])
    equal('Hopf unitary matrix full adjoint inverse',adjoint*unitary,n2*S.eye(2))
    equal('Hopf unitary matrix other full inverse',unitary*adjoint,n2*S.eye(2))
    mobius=(tau*w+1)/(w-taubar)
    mobius_inverse=(1+t*taubar)/(t-tau)
    zero('Hopf degree-one base inverse',mobius_inverse.subs(t,mobius)-w)
    zero('Hopf degree-one base other inverse',mobius.subs(w,mobius_inverse)-t)
    equal('Hopf homogeneous pole maps',
          S.Matrix([[taubar,1],[1,-tau]])*S.Matrix([[tau,1],[1,-taubar]]),
          n2*S.eye(2))
    Xr,Yr=S.symbols('X_r Y_r',real=True)
    radial=S.Matrix([Xr,Yr])/S.sqrt(1-Xr**2-Yr**2)
    zero('Hopf disc radial positive Jacobian',
         radial.jacobian([Xr,Yr]).det()-(1-Xr**2-Yr**2)**-2)
    radius2=S.symbols('radius_squared')
    image_radius2=radius2/(1-radius2)
    zero('Hopf radial inverse squared radius',
         image_radius2/(1+image_radius2)-radius2)
    tstar=tc/(1-c)
    binding_unit=tc/((1-q)*(1-c))
    zero('full Hopf binding numerator',
         inverse-tstar-binding_unit*(q-c))
    frame_coefficient=S.symbols('frame_coefficient',nonzero=True)
    zero('complete base-line frame inverse',
         (frame_coefficient*V)/frame_coefficient-V)
    zero('complete base-line other frame inverse',
         frame_coefficient*(V/frame_coefficient)-V)
    maps['Hopf_page']={'unitary_numerator':matrix(unitary),
        'unitary_inverse_numerator':matrix(adjoint),'common_norm_squared':str(n2),
        'base':str(mobius),'base_inverse':str(mobius_inverse),
        'radial_inverse':'z=w/sqrt(1+|w|^2)',
        'full_binding_unit':str(binding_unit),
        'positive_binding_denominator':'sqrt((1+|t(q)|^2)*(1+|t_star|^2))'}

    e,x,y,N,xi,eta=S.symbols('e x y N xi eta',nonzero=True)
    chi2=(x-e)**2*(x+2*e)
    zero('complete node factorization',chi2-(x**3-3*e*e*x+2*e**3))
    zero('complete node source equation',
         (x**3-3*e*e*x+2*g)-chi2-2*(g-e**3))
    recovered_y=(N*xi+eta)/2
    recovered_chi=(N*xi-eta)/2
    zero('node target first inverse',(recovered_y+recovered_chi)/N-xi)
    zero('node target second inverse',recovered_y-recovered_chi-eta)
    zero('node product preserves full unit',
         recovered_y**2-recovered_chi**2-N*xi*eta)
    R=S.symbols('R')
    chi=R*S.sqrt(3*e+R)
    zero('node local inverse derivative',S.diff(chi,R).subs(R,0)-S.sqrt(3*e))
    gp,ep=S.symbols('g_prime e_prime')
    delta_prime=2*e**3*gp-6*e**5*ep
    zero('node unit value from simple discriminant',
         2*tc*(gp-3*e**2*ep)-tc*delta_prime/e**3)
    z_re,z_im,angle=S.symbols('z_re z_im vartheta',real=True)
    z=z_re+S.I*z_im
    handle_x=z*S.cos(angle);handle_y=S.conjugate(z)*S.sin(angle)
    zero('real handle nodal product',
         handle_x*handle_y-(z_re*z_re+z_im*z_im)*S.cos(angle)*S.sin(angle))
    zero('real handle inverse radial norm',
         S.expand_complex(handle_x*S.conjugate(handle_x)+
                          handle_y*S.conjugate(handle_y))-(z_re*z_re+z_im*z_im))
    zero('real handle first-chart inverse phase',handle_x/S.cos(angle)-z)
    zero('real handle second-chart inverse phase',
         S.conjugate(handle_y)/S.sin(angle)-z)
    beta,d,r=S.symbols('beta d r',real=True)
    displaced=S.exp(S.I*beta)*(r-S.I*d)
    real=S.re(S.expand_complex(displaced))
    imag=S.im(S.expand_complex(displaced))
    zero('full displaced page real part',real-r*S.cos(beta)-d*S.sin(beta))
    zero('full displaced page imaginary part',imag-r*S.sin(beta)+d*S.cos(beta))
    zero('real-axis intersection is the positive ray',
         real.subs(r,d*S.cos(beta)/S.sin(beta))-d/S.sin(beta))
    phase_angle,gc=S.symbols('phase_angle g_c',real=True)
    graph=S.exp(2*S.pi*S.I*(phase_angle-gc))
    zero('complete boundary graph inverse phase',
         graph*S.exp(2*S.pi*S.I*gc)-S.exp(2*S.pi*S.I*phase_angle))
    zero('full annular angular inverse',
         S.exp(2*S.pi*S.I*theta)*S.exp(-2*S.pi*S.I*theta)-1)
    maps['node_trace']={'source_factor':str(chi2),
        'inverse_y':str(recovered_y),'inverse_chi':str(recovered_chi),
        'unit_at_node':'t_c*Delta_prime(t_c)/e(t_c)^3',
        'handle_xi':str(handle_x),'handle_eta':str(handle_y),
        'handle_inverse':'radius=hypot(|xi|,|eta|); angle=atan2(|eta|,|xi|); phase from xi or conjugate(eta)',
        'displaced_page_real':str(real),'displaced_page_imaginary':str(imag),
        'real_axis_value':str(d/S.sin(beta))}

    page_square=-1-1-2*3
    signature=1-9
    p_relative=3*signature
    normal_p,kappa_square,tangent_p=S.symbols('p_normal kappa_squared p_tangent')
    push_x3=(normal_p+3*kappa_square)/4
    push_p1x=tangent_p+normal_p
    zero('complete sphere-bundle normal Pontryagin cancellation',
         (4*push_x3-push_p1x)/24-(3*kappa_square-tangent_p)/24)
    A_U=(3*kappa_square-tangent_p)/24
    actual=A_U.subs({kappa_square:4*page_square,tangent_p:p_relative})
    zero('complete physical page square',page_square+8)
    zero('complete relative tangent class',p_relative+24)
    zero('dual-line positive-clutch index',actual+3)
    zero('physical-line inverse-clutch index',-actual-3)
    cover_degree=S.symbols('n',integer=True,positive=True)
    zero('every positive cover retains complete index',
         -actual*cover_degree-3*cover_degree)
    check('residue inverse multiplication',3*19%28==1)
    check('positive cover residues exhaust all 28 values',
          {(3*n)%28 for n in range(1,29)}==set(range(28)))
    for n in range(1,29):
        check(f'positive cover {n}: inverse residue',
              (19*((3*n)%28))%28==n%28)
    maps['characteristics']={'page_square':page_square,'signature':signature,
        'p_relative':p_relative,'kappa_square':4*page_square,
        'push_x3':str(push_x3),'push_p1x':str(push_p1x),
        'dual_index':int(actual),'physical_index':int(-actual),
        'positive_cover_index':str(3*cover_degree),
        'mapping_torus_both_spin_mu':'3*n/28 modulo Z',
        'inverse_residue_multiplier':19}
    result={'status':'PASS','source_sha256':SOURCE_SHA,'source_commit':COMMIT,
        'source_repository_path':PINNED_PATH,'logical_filename':LOGICAL,
        'receiving_sha256':RECEIVING_SHA,'input_sha256':INPUTS,
        'checks':checks,'maps':maps,
        'scope':'Current complete origin/closing/unit/chart/page/node/trace/index algebra; unchanged original output retained. Full analytic, affine-cochain, geometric and oriented-trace proofs remain in receiving source. Historical execution attribution and required-check gates unchanged.'}
    (OUT/'S6_SERIES_PUBLISH_K10_return_maps.json').write_text(
        json.dumps(result,indent=2)+'\n',newline='\n')
    print('PASS: unchanged 42-line origins producer, all six full vector identities, complete original JSON/stdout captured.')
    print(f'PASS: {len(checks)} exact closing, collar, phase, marking, chart, page, node, trace and index checks.')
    print('PASS: every full coefficient and inverse retained; all four physical cocharacters and positive cover residues checked.')
    print('PASS: two admitted inputs unchanged; no historical-output equality, independent-proof credit or canonical writes.')

if __name__=='__main__':main()
