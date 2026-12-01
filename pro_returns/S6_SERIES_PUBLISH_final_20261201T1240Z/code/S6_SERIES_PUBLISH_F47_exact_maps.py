#!/usr/bin/env python3
"""Run the fixed E7 joint-cone producer and verify the full receiving maps.

The original source and its integer-chain helper are read at their preserved
identities. Its one output and complete stdout are captured without changing
the source or its historical output directory. Additional exact identities
check the displayed roots, Cartier maps, mixed-group inverses, all-parameter
Smith operations and cyclic group maps. No historical-output equality or
additional independent-proof credit is asserted; no canonical file is written.
"""
from pathlib import Path
from contextlib import redirect_stdout
from unittest.mock import patch
import argparse
import hashlib
import io
import json
import re
import runpy
import sys
import sympy as S
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

W=Path(__file__).resolve().parents[1]
OUT=W/'code/outputs'
PREFIX='pro_returns/S6_10_PAPERS_checkpoint_15_20261119T1045Z/S6_10_PAPERS/code/IV/replay_order_three/code/'
COMMIT='a02f2eacf5a8c3db7cf8cdfcdba50c0002ee91c7'
SOURCE='part3_root/iii_star_ii_joint.py'
SOURCE_SHA='2b3c075239a0d35737a7a1bd9b8b316f7f2df49b792bed9f43f9eea77b38a62a'
HELPER='part3/integer_chain.py'
HELPER_SHA='62bf70818752ac9b1e382f800924f919e14c3d148552c32dc5bbc66fd52ea3c2'

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source-root',type=Path,default=W.parent.parent/'IV_program_primary/code')
    args=parser.parse_args();root=args.source_root.resolve()
    source=root/SOURCE;helper=root/HELPER
    assert hashlib.sha256(source.read_bytes()).hexdigest()==SOURCE_SHA
    assert hashlib.sha256(helper.read_bytes()).hexdigest()==HELPER_SHA
    writes=[];stream=io.StringIO()
    def capture(path,text,encoding=None,errors=None,newline=None):
        assert path.resolve()==source.with_suffix('.json')
        assert '\r' not in text
        writes.append(text);return len(text)
    with patch.object(Path,'write_text',capture),redirect_stdout(stream):
        original=runpy.run_path(str(source),run_name='__main__')
    assert Path(sys.modules['integer_chain'].__file__).resolve()==helper
    assert len(writes)==1
    data=json.loads(writes[0]);assert data==original['result'] and data['status']=='PASS'
    OUT.mkdir(parents=True,exist_ok=True)
    stem='S6_SERIES_PUBLISH_F47_joint_cone'
    (OUT/(stem+'.json')).write_text(writes[0],newline='\n')
    (OUT/(stem+'.stdout.txt')).write_text(stream.getvalue(),newline='\n')
    checks=[];maps={}
    def check(name,condition):
        if not condition:raise AssertionError(name)
        checks.append(name)
    def zero(name,value):check(name,S.cancel(S.expand(value))==0)
    def equal(name,left,right):
        check(name,left.shape==right.shape and all(S.expand(a-b)==0 for a,b in zip(left,right)))
    def strings(matrix):return [[str(v) for v in row] for row in matrix.tolist()]
    def mixed_equal(name,left,right,order):
        diff=(left-right).applyfunc(S.expand)
        check(name,all(S.simplify(v/order).is_integer for v in diff[0,:]) and diff[1:,:]==S.zeros(diff.rows-1,diff.cols))

    x,y,t,z,l,k=S.symbols('x y t z l k')
    source_equation=y*y-x**3-t*x+t
    zero('rational source chart and inverse',source_equation.subs(t,(y*y-x**3)/(x-1)))
    roots=[]
    for name,m,r,exponents,section in [
        ('star_reduced',4*l+3,3*l+2,(1,2*l+3),(2*l+2,3*l+3)),
        ('star_good',4*l,3*l,(0,2*l),(2*l,3*l))]:
        zero(name+' X coefficient',3*m-4*r-exponents[0])
        zero(name+' constant coefficient',5*m-6*r-exponents[1])
        zero(name+' marked X coordinate',2*m-2*r-section[0])
        zero(name+' marked Y coordinate',3*m-3*r-section[1])
        roots.append(dict(name=name,order=str(m),scale=str(r),coefficient_exponents=[str(v) for v in exponents],section_exponents=[str(v) for v in section]))
    for name,m,exponents in [('II_reduced',6*k+1,(2*k+1,1)),('II_good',6*k,(2*k,0))]:
        zero(name+' X coefficient',m-4*k-exponents[0])
        zero(name+' constant coefficient',m-6*k-exponents[1])
        roots.append(dict(name=name,order=str(m),scale=str(k),coefficient_exponents=[str(v) for v in exponents]))
    zero('star full deck action on X',-6*l/(4*l)+S.Rational(3,2))
    zero('star full deck action on Y',-9*l/(4*l)+S.Rational(9,4))
    zero('II section formal parameter',-z**(-2*k)/z**(-3*k)+z**k)
    X,Y,u,v=S.symbols('X Y u v')
    for power in (3,5,9):
        polynomial=Y**2-X**3-z*X+z**power
        zero(f'reduced star z blowup {power}',S.expand(polynomial.subs({X:z*u,Y:z*v})/z**2)-(v*v-z*u**3-u+z**(power-2)))
        zero(f'reduced star X blowup {power}',S.expand(polynomial.subs({Y:X*v,z:X*u})/X**2)-(v*v-X-u+X**(power-2)*u**power))
    # Every cone and Cartier coefficient of the fourth-root correspondence.
    rays=[(1,0),(3,1),(2,1),(1,1),(1,2),(1,3),(0,1)]
    qrays=[(S.Rational(4-j,4),S.Rational(j,4)) for j in range(5)]
    cone_maps=[]
    for j in range(6):
        Bs=S.Matrix.hstack(S.Matrix(rays[j]),S.Matrix(rays[j+1]))
        check(f'fourth-root smooth cone {j}',Bs.det()==1)
        matches=[]
        for h in range(4):
            Bt=S.Matrix.hstack(S.Matrix(qrays[h]),S.Matrix(qrays[h+1]));E=Bt.inv()*Bs
            if all(q>=0 for q in E):matches.append((h,Bt,E))
        check(f'fourth-root containing quotient cone {j}',len(matches)==1)
        h,Bt,E=matches[0]
        check(f'fourth-root integral exponent map {j}',all(q.q==1 for q in E) and E.det()==4)
        equal(f'fourth-root lattice map and inverse {j}',Bt*E,Bs)
        equal(f'fourth-root punctured inverse {j}',E*E.inv(),S.eye(2))
        cone_maps.append(dict(root_cone=j,quotient_cone=h,exponents=strings(E),punctured_inverse=strings(E.inv())))
    check('complete fourth-root Cartier coefficients',[min(a,3*b) for a,b in rays[1:-1]]==[3,2,1,1,1])
    w,c=S.symbols('w c')
    zero('full sixth-root Cartier generator',S.cancel((w/(w-v*c)).subs(w,v*u)-u/(u-c)))
    zero('full sixth-root inverse Cartier generator',S.cancel(((w-v*c)/w).subs(w,v*u)-(u-c)/u))
    central=S.Matrix([[-1,1,1,1],[1,-6,0,0],[1,0,-3,0],[1,0,0,-2]])
    contractions=[]
    for index,expected in [(0,S.Matrix([[-5,1,1],[1,-2,1],[1,1,-1]])),(2,S.Matrix([[-4,2],[2,-1]])),(1,S.Matrix([[0]]))]:
        keep=[j for j in range(central.rows) if j!=index]
        pull=S.zeros(central.rows,len(keep))
        for j,q in enumerate(keep):pull[q,j]=1;pull[index,j]=central[index,q]
        projection=S.zeros(len(keep),central.rows)
        for j,q in enumerate(keep):projection[j,q]=1
        equal('sixth-root contraction orthogonality '+str(central.rows),central[index,:]*pull,S.zeros(1,len(keep)))
        equal('sixth-root contraction pullback/projection '+str(central.rows),projection*pull,S.eye(len(keep)))
        equal('sixth-root complete contracted intersection '+str(central.rows),pull.T*central*pull,expected)
        contractions.append(dict(source=strings(central),pullback=strings(pull),projection=strings(projection),target=strings(expected)))
        central=expected

    Q=original['B'];U=original['Tp'];phi=original['phi'];O,F=original['O'],original['F'];omega=original['rr']
    equal('positive source translation inverse',Q.inv()*U.T*Q,U.inv())
    check('primitive inverse Cartan column',list(omega[2:9,0])==[1,2,3,S.Rational(5,2),2,S.Rational(3,2),S.Rational(3,2)])
    h=S.symbols('h',integer=True)
    def section(j,parity):return O+(j*j/S.Integer(2)+(S.Rational(3,2) if parity else 0))/2*F+j*phi-(omega if parity else S.zeros(10,1))
    for parity in (0,1):
        j=2*h+parity;P=section(j,parity)
        check('all-index section integrality parity '+str(parity),all(all(a.q==1 for a in S.Poly(S.expand(v),h).all_coeffs()) for v in P))
        zero('all-index section square parity '+str(parity),(P.T*Q*P)[0]+1)
        local=S.Rational(3,2) if parity else 0
        zero('complete old section coefficient parity '+str(parity),1+(j*j/S.Integer(2)-2+local)/2-(j*j/S.Integer(2)+local)/2)
        equal('all-index positive section translation parity '+str(parity),U*P,section(j+1,1-parity))
    for case in data['cases']:
        a,b=case['a'],case['b'];T=S.Matrix(case['source_action']);M=S.Matrix(case['line'])
        equal(f'pair {a},{b} complete pullback Hom line',T.inv()*M-M,F)
        check(f'pair {a},{b} complete exterior groups',case['exterior_groups']==({'1':[0,0],'2':[0,0],'3':[0,0],'4':[0]} if b==1 else {'1':[0,0],'2':[2,0,0],'3':[0,0],'4':[0]}))
        X1=S.Matrix(case['physical_H1_change']);X3=S.Matrix(case['physical_H3_change'])
        check(f'pair {a},{b} physical H1 and H3 changes',abs(X1.det())==abs(X3.det())==1)
        for boundary,sign in [('IIIstar',1),('II',-1)]:
            marked=case['boundaries'][boundary]['marked_exterior']
            equal(f'pair {a},{b} {boundary} marked base loop',X1.inv()*S.Matrix(marked['alpha']),S.Matrix([sign,0]))
            equal(f'pair {a},{b} {boundary} marked gamma loop',X1.inv()*S.Matrix(marked['gamma']),S.Matrix([0,1]))
            equal(f'pair {a},{b} {boundary} marked source 3-class',X3.inv()*S.Matrix(marked['N']),S.Matrix([sign,0]))
            equal(f'pair {a},{b} {boundary} marked fibre trace',X3.inv()*S.Matrix(marked['Fgamma']),S.Matrix([0,1]))

    ks,ki=S.symbols('kappa_star kappa_II',integer=True)
    m,n,M,N,u,v=S.symbols('m n M N u v',integer=True)
    epsilon,theta=S.symbols('epsilon theta',integer=True)
    locals_={'kappa_star':ks,'kappa_II':ki,'m_star':m,'n_star':n,'m_II':M,'n_II':N,'c_star':epsilon,'d_star':theta}
    parse=lambda rows:S.Matrix([[S.sympify(q,locals=locals_) for q in row] for row in rows])
    red=S.Matrix([[0,-1,0,0],[0,-2,0,1],[-1,-ks,0,0],[0,0,-1,-ki]])
    ri=S.Matrix([[ks,0,-1,0],[-1,0,0,0],[2*ki,-ki,0,-1],[-2,1,0,0]])
    good=S.Matrix([[1,1,1,1,0],[0,0,1,0,0],[0,0,1,0,1],[0,-1,-ks,0,0],[0,0,0,-1,-ki]])
    gi=S.Matrix([[1,ks-1-ki,ki,1,1],[0,-ks,0,-1,0],[0,1,0,0,0],[0,ki,-ki,0,-1],[0,-1,1,0,0]])
    equal('full reduced middle map from source cone',parse(data['cases'][0]['complete_D2']),red)
    equal('full good mixed middle map from source cone',parse(data['cases'][1]['complete_D2']),good)
    equal('all-collar reduced inverse right',red*ri,S.eye(4));equal('all-collar reduced inverse left',ri*red,S.eye(4))
    equal('all-collar good inverse right',good*gi,S.eye(5));equal('all-collar good inverse left',gi*good,S.eye(5))
    raw=parse(data['cases'][1]['raw_complete_D2'])
    mixed_equal('raw-to-printed whole mixed-group map',raw,good,2)
    mixed_equal('raw full mixed-group inverse right',raw*gi,S.eye(5),2)
    mixed_equal('raw full mixed-group inverse left',gi*raw,S.eye(5),2)
    check('good order-two relation and inverse',list(good[:,0])==[1,0,0,0,0] and list(gi[:,0])==[1,0,0,0,0])
    V4=S.Matrix([[0,1],[-1,0]]);V6=S.Matrix([[0,-1],[1,1]])
    equal('star odd-power image lattice factor',V4.inv()-S.eye(2),-V4.inv()*(V4-S.eye(2)))
    equal('star odd-power image lattice inverse',(-V4.inv())*(-V4),S.eye(2))
    check('star complete elliptic quotient',smith_normal_form(V4-S.eye(2),domain=ZZ).diagonal().applyfunc(abs)==S.Matrix([[1,2]]))
    equal('II first-power complete inverse',(V6-S.eye(2))*S.Matrix([[0,1],[-1,-1]]),S.eye(2))
    equal('II fifth-power complete inverse',(V6**5-S.eye(2))*S.Matrix([[-1,-1],[1,0]]),S.eye(2))
    full=S.Matrix([[0,1,0,-1,0],[0,0,1,0,1],[-1,-epsilon,-theta,0,0],[0,n,-m,0,0],[0,0,0,N,-M]])
    equal('full arbitrary-path degree-one source matrix',parse(data['cases'][1]['D1_full']),full)
    torsion=S.eye(5);torsion[0,1]=-epsilon;torsion[0,2]=-theta
    inverse_torsion=S.eye(5);inverse_torsion[0,1]=epsilon;inverse_torsion[0,2]=theta
    equal('complete torsion path shear inverse',torsion*inverse_torsion,S.eye(5))
    decoupled=full*torsion
    check('torsion shear isolates exact finite isomorphism',list(decoupled[2,:])==[-1,0,0,0,0] and list(decoupled[:,0])==[0,0,-1,0,0])
    outer=S.Matrix([[1,0,-1,0],[0,1,0,1],[n,-m,0,0],[0,0,N,-M]])
    equal('torsion-free outer block',decoupled.extract([0,1,3,4],[1,2,3,4]),outer)
    for case in data['cases']:
        equal('physical degree-one matrix pair '+str(case['a']),parse(case['D1_free']),outer)
        equal('physical degree-three matrix pair '+str(case['a']),parse(case['D3']),outer)
    D=M*n+m*N;varpi=N*u-M*v
    dom=S.Matrix([[1,0,u,-m],[0,1,-v,-n],[0,0,u,-m],[0,0,v,n]])
    dom_inverse=S.Matrix([[1,0,-1,0],[0,1,0,1],[0,0,n,m],[0,0,-v,u]])
    target=S.Matrix([[1,0,0,0],[0,1,0,0],[-n,m,1,0],[varpi*n,-varpi*m,-varpi,1]])
    target_inverse=S.Matrix([[1,0,0,0],[0,1,0,0],[n,-m,1,0],[0,0,varpi,1]])
    gb=S.groebner([n*u+m*v-1],u,v,m,n,M,N)
    def mod_equal(name,left,right):
        check(name,left.shape==right.shape and all(gb.reduce(S.expand(a-b))[1]==0 for a,b in zip(left,right)))
    mod_equal('universal integral domain inverse right',dom*dom_inverse,S.eye(4))
    mod_equal('universal integral domain inverse left',dom_inverse*dom,S.eye(4))
    equal('universal target inverse right',target*target_inverse,S.eye(4))
    equal('universal target inverse left',target_inverse*target,S.eye(4))
    mod_equal('universal full signed Smith identity',target*outer*dom,S.diag(1,1,1,-D))
    mod_equal('universal determinant-one domain map',S.Matrix([[dom.det()]]),S.Matrix([[1]]))
    zero('all-parameter signed outer determinant',outer.det()+D)
    quotient=target[3,:]
    mod_equal('full cokernel map kills all relations modulo D',quotient*outer,S.Matrix([[0,0,v*D,-u*D]]))
    equal('cokernel lift is a section',quotient*S.Matrix([0,0,0,1]),S.Matrix([1]))
    equal('zero-determinant kernel generator',outer*S.Matrix([-m,-n,-m,n]),S.Matrix([0,0,0,-D]))
    mod_equal('cyclic first residual exponent',S.Matrix([[-m*varpi-M]]),S.Matrix([[-u*D]]))
    mod_equal('cyclic second residual exponent',S.Matrix([[-n*varpi+N]]),S.Matrix([[v*D]]))
    row4=S.Matrix([[1,-1]]);inc0=S.Matrix([[1,1],[-1,0],[0,-1]])
    equal('degree-four right inverse',row4*S.Matrix([1,0]),S.Matrix([1]))
    equal('degree-four primitive kernel',row4*S.Matrix([1,1]),S.zeros(1,1))
    equal('degree-zero full quotient',S.Matrix([[1,1,1]])*inc0,S.zeros(1,2))
    check('degree-zero inclusion primitive',inc0.extract([1,2],[0,1]).det()==1)
    check('original supplementary Smith cases',data['supplementary_Smith_cases']==1681)

    # The monodromy trace and its integral inverse basis, for arbitrary cycles.
    a,b=S.symbols('a b');cycle=S.Matrix([a,b]);J=S.Matrix([[0,1],[-1,0]])
    trans=S.eye(2)+cycle*(cycle.T*J)
    zero('rank-one monodromy trace identity',S.trace(V4.inv()*trans.inv())-(cycle.T*J*V4*cycle)[0])
    basis=cycle.row_join(V4*cycle);pair=(cycle.T*J*V4*cycle)[0]
    inverse=S.Matrix.vstack((V4*cycle).T*(-J),cycle.T*J)/pair
    equal('full elliptic basis inverse',S.simplify(inverse*basis),S.eye(2))

    receiving=W/'agents/continuation13_IV_F47/S6_SERIES_PUBLISH_IV_F47_receiving.tex'
    text=receiving.read_text()
    def display(number):
        end=text.index('\\label{iv:f47:eq:'+str(number)+'}')
        begin=text.rfind('\\begin{equation}',0,end)
        return text[begin:end]
    def printed_matrix(number,replacements):
        body=re.search(r'\\begin\{pmatrix\}(.*?)\\end\{pmatrix\}',display(number),re.S).group(1)
        for old,new in replacements.items():body=body.replace(old,new)
        return S.Matrix([[S.sympify(v.strip(),locals=locals_) for v in row.split('&')] for row in re.split(r'\\\\',body) if row.strip()])
    replacements={r'\kappa_*':'kappa_star',r'\kappa_0':'kappa_II',r'\epsilon':'c_star',r'\vartheta':'d_star','n_*':'n_star','m_*':'m_star','n_0':'n_II','m_0':'m_II'}
    equal('complete printed reduced middle matrix',printed_matrix(12,replacements),red)
    equal('complete printed mixed middle matrix',printed_matrix(13,replacements),good)
    equal('complete printed mixed degree-one matrix',printed_matrix(14,replacements),full)
    equal('complete printed signed outer matrix',printed_matrix(15,replacements),outer)
    check('fifteen original automatic display owners',set(re.findall(r'\\label\{(iv:f47:eq:\d+)\}',text))=={f'iv:f47:eq:{j}' for j in range(1,16)})
    check('all fourteen numerical chart and map bodies retained',all(token in text for token in [r'Y^2=X^3+zX-z^{2l+3}',r"G'=(z^{2l+2},z^{3l+3})",r'Y^2=X^3+X-z^{2l}',r"G'=(z^{2l},z^{3l})",r'Y^2&=X^3+z^{2k+1}X-z',r'Y^2&=X^3+z^{2k}X-1',r'(3,2,1,1,1)',r'6C+D_6+2D_3+3D_2',r'\beta^*N_0\cong\pi^*\alpha^*M',r't^{k_0}(t-t_c)^{-(k_*+k_0)}',r'v=(2,3,4,3,2,1,2)^t',r'd_4=(1,1)^t',r'\Omega_4=(1,-1)',r'\mathbb Z(m_i\alpha_i+n_i\gamma)']))
    check('complete zero-endpoint identity scope',r'k=0,m_0=1' in text and r'n_0=0' in text)
    check('all delimiters separate their commands',not re.search(r'\\(?:langle|rangle|left|right)[A-Za-z]',text))
    maps.update(root_equations=roots,fourth_root_cones=cone_maps,sixth_root_contractions=contractions,
        source_gram=strings(Q),positive_translation=strings(U),
        reduced_middle=strings(red),reduced_middle_inverse=strings(ri),
        good_middle=strings(good),good_middle_inverse=strings(gi),
        raw_good_middle=strings(raw),full_degree_one=strings(full),
        torsion_domain_change=strings(torsion),torsion_domain_inverse=strings(inverse_torsion),
        outer=strings(outer),domain_change=strings(dom),domain_inverse=strings(dom_inverse),
        target_change=strings(target),target_inverse=strings(target_inverse),
        signed_diagonal=strings(S.diag(1,1,1,-D)),cokernel_map=strings(quotient))
    result=dict(status='PASS',checks=checks,exact_check_count=len(checks),maps=maps,
        original_source=dict(repository_path=PREFIX+SOURCE,commit=COMMIT,sha256=SOURCE_SHA),
        integer_chain_helper=dict(repository_path=PREFIX+HELPER,commit=COMMIT,sha256=HELPER_SHA),
        original_output=dict(path='code/outputs/'+stem+'.json',sha256=hashlib.sha256(writes[0].encode()).hexdigest()),
        original_stdout=dict(path='code/outputs/'+stem+'.stdout.txt',sha256=hashlib.sha256(stream.getvalue().encode()).hexdigest()),
        receiving_sha256=hashlib.sha256(text.encode()).hexdigest(),
        scope='Current exact unchanged producer execution and bounded complete-map verification; historical event scopes unchanged; no historical raw-output equality claim.')
    (OUT/'S6_SERIES_PUBLISH_F47_exact_maps.json').write_text(json.dumps(result,indent=2)+'\n',newline='\n')
    print('PASS: unchanged 155-line joint E7 source-cone producer and exact 42-line integer-chain helper; one complete JSON and stdout captured.')
    print(f'PASS: {len(checks)} exact root/Cartier/source/torsion/collar/Smith/group/display checks; original 1681 Smith cases remain supplementary.')
    print('PASS: both full source pairs, every symbolic collar coefficient, signed determinants and determinant-zero maps; no canonical or derived writes.')

if __name__=='__main__':main()
