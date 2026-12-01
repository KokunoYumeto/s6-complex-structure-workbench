#!/usr/bin/env python3
"""Execute the exact F39 inputs and verify every new integral/field quotient map.

The fixed star-boundary source is executed once for this current computation.
The other two source-boundary inputs are the exact F38 outputs already made.
The unchanged smooth-cap producer then runs on those three exact inputs. All
final JSON fields and complete stdout are saved; no old-output equality or
independent-proof credit is asserted. No canonical source/table is written.
"""
from pathlib import Path
from contextlib import redirect_stdout
from unittest.mock import patch
import argparse
import hashlib
import io
import itertools
import json
import re
import runpy
import sympy as S
from sympy.polys.matrices import DomainMatrix
from sympy.polys.matrices.normalforms import smith_normal_decomp
from sympy.polys.domains import ZZ

W=Path(__file__).resolve().parents[1]
OUT=W/'code/outputs'
PREFIX='pro_returns/S6_10_PAPERS_checkpoint_15_20261119T1045Z/S6_10_PAPERS/code/IV/replay_order_three/code/part3/'
COMMIT='a02f2eacf5a8c3db7cf8cdfcdba50c0002ee91c7'
SOURCES={
 'star':('i1star_boundary.py','0b1edb9b18416907e83e25d6c91acc2b0a675e18019059a6a9d5c782468b072f'),
 'smooth':('i1star_smooth_caps.py','2e0d6cd546d05c58f4fc11f4945c4dd93b409a48308d0643a347238875e02787'),
}
INPUTS={
 'i1star_iv_boundary.json':('S6_SERIES_PUBLISH_F38_good_boundary.json','efd868440025c232ed00b60db50991d0264276c195928252980e530cf73d14db'),
 'i1star_iv_reduced_boundary.json':('S6_SERIES_PUBLISH_F38_reduced_boundary.json','b33cc2e0217de18cffdbd0005c8612d08dce312f895557cf0771799b9b93e05b'),
}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source-root',type=Path,default=W.parent.parent/'IV_program_primary/code/part3')
    args=parser.parse_args();root=args.source_root.resolve();OUT.mkdir(parents=True,exist_ok=True)
    supplied={};input_identities={}
    for oldname,(newname,digest) in INPUTS.items():
        path=OUT/newname;raw=path.read_bytes()
        assert hashlib.sha256(raw).hexdigest()==digest
        supplied[oldname]=raw.decode()
        input_identities[oldname]={'path':str(path.relative_to(W)),'sha256':digest}
    namespaces={};identities={}
    for name,(basename,digest) in SOURCES.items():
        source=root/basename
        assert hashlib.sha256(source.read_bytes()).hexdigest()==digest,basename
        writes=[];reads=[];stream=io.StringIO()
        original_read=Path.read_text
        def capture_write(path,text,encoding=None,errors=None,newline=None):
            assert path.resolve()==source.with_suffix('.json')
            assert '\r' not in text
            writes.append(text);return len(text)
        def capture_read(path,*args,**kwargs):
            if path.resolve().parent==root and path.name in supplied:
                reads.append(path.name);return supplied[path.name]
            return original_read(path,*args,**kwargs)
        with patch.object(Path,'write_text',capture_write),patch.object(Path,'read_text',capture_read),redirect_stdout(stream):
            namespaces[name]=runpy.run_path(str(source),run_name='__main__')
        result=json.loads(writes[-1])
        assert result['all_pass'] is True
        if name=='star':
            assert len(writes)==3 and not reads and result==namespaces[name]['result']
            stem='S6_SERIES_PUBLISH_F39_star_boundary'
            supplied['i1star_boundary.json']=writes[-1]
        else:
            assert len(writes)==1 and set(reads)==set(supplied) and len(reads)==3
            assert result==namespaces[name]['out']
            stem='S6_SERIES_PUBLISH_F39_smooth_caps'
        (OUT/(stem+'.json')).write_text(writes[-1],newline='\n')
        (OUT/(stem+'.stdout.txt')).write_text(stream.getvalue(),newline='\n')
        identities[name]={'repository_path':PREFIX+basename,'commit':COMMIT,'source_sha256':digest,
                          'generated_json':stem+'.json','generated_json_sha256':hashlib.sha256(writes[-1].encode()).hexdigest(),
                          'stdout':stem+'.stdout.txt','stdout_sha256':hashlib.sha256(stream.getvalue().encode()).hexdigest()}
    star=namespaces['star'];smooth=namespaces['smooth']['out']
    records={};checks=[]
    def check(name,value):
        if not value:raise AssertionError(name)
        checks.append(name)
    def zero(name,value):check(name,S.expand(value)==0)
    m,n,u,v,la,lb,x,y,z,w=S.symbols('m n u v la lb x y z w',integer=True)
    bez=m*u+n*v-1
    reduction=S.groebner([bez],u,v,m,n,la,lb,x,y,z,w)
    def reduced_zero(value):return reduction.reduce(S.expand(value))[1]==0
    def equal_mod(name,left,right):check(name,left.shape==right.shape and all(reduced_zero(a-b) for a,b in zip(left,right)))
    def matrix_strings(matrix):return [[str(q) for q in row] for row in matrix.tolist()]

    expected=[S.Matrix([[1,2],[0,-1]]),S.Matrix([[-1,216,138],[0,-1,0],[0,0,-1]]),S.Matrix([[-11,120,2],[0,-1,0],[0,0,-1]])]
    for record,matrix,order in zip(smooth['source_inversions'],expected,[2,2,6]):
        actual=S.Matrix(record['inversion'])
        check(record['core']+' complete source inversion',actual==matrix)
        difference=actual**2-S.eye(actual.rows)
        check(record['core']+' involution on mixed torsion/free group',all(int(q)%order==0 for q in difference[0,:]) and difference[1:,:]==S.zeros(actual.rows-1,actual.cols))
        check(record['core']+' all free classes odd',actual[1:,1:]==-S.eye(actual.rows-1))
    check('original supplemental field count',smooth['supplementary_field_checks']==592)
    # The star complement is the cone with all six component inclusions.
    # This verifies the H1 freeness needed for the universal-coefficient map.
    B=star['B'];e=lambda i:S.eye(10)[:,i]
    red_input=json.loads(supplied['i1star_iv_reduced_boundary.json'])
    good_input=json.loads(supplied['i1star_iv_boundary.json'])
    check('same complete marked NS Gram input',B==S.Matrix(red_input['NS_gram'])==S.Matrix(good_input['NS_gram']))
    projection=S.zeros(4,10)
    for row,col in enumerate([0,9,7,8]):projection[row,col]=1
    positive=S.Matrix(red_input['translation_plus2'])
    check('exact full NS-to-star quotient translation map',projection*positive==star['T']*projection)
    check('exact quotient inverse translation map',projection*positive.inv()==star['T'].inv()*projection)
    L0=e(1)-2*e(2)-2*e(3)-e(4)-e(5)-e(6)
    Lstar=S.Matrix.hstack(L0,e(4),e(5),e(6),e(2),e(3))
    D,P,Q=smith_normal_decomp(DomainMatrix.from_Matrix(Lstar.T*B).convert_to(ZZ))
    D,P,Q=[a.to_Matrix() for a in (D,P,Q)]
    check('star source H1 component map surjective',D==P*(Lstar.T*B)*Q and all(abs(D[i,i])==1 for i in range(6)))
    for oldname in INPUTS:
        data=json.loads(supplied[oldname])
        check(oldname+' exterior H1 free',data['exterior_homology']['1']==[0,0])

    q1,q2=S.symbols('q1 q2',real=True)
    angular=S.Matrix([[1,0,-q1],[0,1,-q2],[0,0,1]])
    angular_inverse=S.Matrix([[1,0,q1],[0,1,q2],[0,0,1]])
    check('full smooth source mapping-torus coordinate inverse',angular*angular_inverse==angular_inverse*angular==S.eye(3))
    check('source inversion in product coordinates',angular*(-S.eye(3))*angular_inverse==-S.eye(3))
    check('source exterior orientation',(-S.eye(3)).det()==-1)
    boundary_involution=S.diag(-1,-1,1,-1)
    pairs4=list(itertools.combinations(range(4),2))
    def exterior2(matrix):
        rp=list(itertools.combinations(range(matrix.rows),2));cp=list(itertools.combinations(range(matrix.cols),2))
        return S.Matrix([[matrix.extract(rows,cols).det() for cols in cp] for rows in rp])
    exterior=exterior2(boundary_involution)
    check('all boundary core columns even',all(exterior[i,i]==1 for i in [0,2,4]))
    check('all boundary rim columns odd',all(exterior[i,i]==-1 for i in [1,3,5]))
    j=S.symbols('j');plus=(1+j)/2;minus=(1-j)/2
    for title,expression in [('sum',plus+minus-1),('even idempotent',plus**2-plus),('odd idempotent',minus**2-minus),('orthogonality',plus*minus)]:
        check('eigenspace '+title,S.rem(S.together(expression),j*j-1,j)==0)
    orbit=S.Matrix([[0,1],[-1,0]])
    check('orbit degree-two map and inverse',orbit*S.Matrix([[0,-1],[1,0]])==S.eye(2))

    mu=S.Matrix([la,lb,m,n]);functional=S.Matrix([[0,0,u,v]])
    basis=S.Matrix([[1,0,la,0],[0,1,lb,0],[0,0,m,-v],[0,0,n,u]])
    basis_inverse=S.Matrix([[1,0,-u*la,-v*la],[0,1,-u*lb,-v*lb],[0,0,u,v],[0,0,-n,m]])
    zero('integral meridian-basis determinant',basis.det()-1-bez)
    equal_mod('integral meridian basis inverse right',basis*basis_inverse,S.eye(4))
    equal_mod('integral meridian basis inverse left',basis_inverse*basis,S.eye(4))
    rho=basis_inverse[[0,1,3],:]
    split=basis[:,[0,1,3]]
    equal_mod('full cap quotient kills marked meridian',rho*mu,S.zeros(3,1))
    equal_mod('full cap quotient and section',rho*split,S.eye(3))
    equal_mod('full cap kernel projection',split*rho,S.eye(4)-mu*functional)
    tau=exterior2(rho);section=exterior2(split)
    equal_mod('exterior-square cap quotient and section',tau*section,S.eye(3))
    def wedge(a,b):return S.Matrix([a[i]*b[j]-a[j]*b[i] for i,j in pairs4])
    unit=[S.eye(4)[:,i] for i in range(4)]
    mu_wedge=S.Matrix.hstack(*(wedge(mu,a) for a in unit))
    contraction=S.Matrix.hstack(*(functional[0,i]*unit[j]-functional[0,j]*unit[i] for i,j in pairs4))
    equal_mod('complete exterior-square direct-sum decomposition',mu_wedge*contraction+section*tau,S.eye(6))
    equal_mod('whole exterior-square meridian kernel',tau*mu_wedge,S.zeros(3,4))
    ordered=S.Matrix.hstack(wedge(unit[0],mu),wedge(unit[1],mu),wedge(mu,unit[3]),wedge(unit[2],mu))
    rim=S.zeros(3,6)
    for i,j in enumerate([1,3,5]):rim[i,j]=1
    R=S.Matrix([[m,0,0,-la],[0,m,0,-lb],[0,0,m,n]])
    check('all signed rim-kernel columns',rim*ordered==R)
    check('full original rim matrix',S.Matrix(smooth['smooth_rim_kernel_matrix']).subs({'lambda_a':la,'lambda_b':lb,'m':m,'n':n})==R)
    omega=S.eye(3).row_join(rim*section)
    mv=rim.col_join(-tau)
    kernel=S.eye(6)-section*tau
    equal_mod('smooth target elimination retains exact MV signs',omega*mv,rim*kernel)
    equal_mod('smooth elimination correction is a kernel vector',tau*kernel,S.zeros(3,6))
    equal_mod('smooth elimination kernel projector inverse identity',kernel*kernel,kernel)
    check('smooth target quotient inverse fixes rims',omega[:,:3]==S.eye(3))

    # These identities hold in Z[lambda_a,lambda_b,n,n^-1] and therefore over
    # every selected prime field; the old 592 samples remain supplemental.
    vector=S.Matrix([-la,-lb,n])
    quotient=S.Matrix([[1,0,la/n],[0,1,lb/n]])
    inverse=S.Matrix([[1,0],[0,1],[0,0]])
    check('universal prime-field rim quotient kills kernel line',all(S.cancel(q)==0 for q in quotient*vector))
    check('universal prime-field quotient inverse',quotient*inverse==S.eye(2))
    check('universal prime-field complementary projection',inverse*quotient==S.eye(3)-vector*S.Matrix([[0,0,1/n]]))
    check('prime-field first three columns vanish',R.subs(m,0)[:,:3]==S.zeros(3))
    check('prime-field last coordinate is the unit numerator',R.subs(m,0)[2,3]==n)
    records['meridian']={'basis':matrix_strings(basis),'inverse':matrix_strings(basis_inverse),'Bezout':'u*m+v*n=1','quotient':matrix_strings(rho),'section':matrix_strings(split)}
    records['rim']={'ordered_generators':['a wedge mu','b wedge mu','mu wedge gamma','alpha wedge mu'],
                    'matrix':matrix_strings(R),'quotient':matrix_strings(quotient),'inverse':matrix_strings(inverse),
                    'domain':'every field with n invertible; the theorem gives p|m and p not dividing n'}

    ks,kv=S.symbols('ks kv',integer=True)
    cap_matrices=[('star',S.Matrix(star['result']['H2_MV_symbolic']).subs({'kappa':ks})),
                  ('reduced',S.Matrix(json.loads(supplied['i1star_iv_reduced_boundary.json'])['H2_MV']).subs({'kappa_star':ks,'kappa_IV':kv})),
                  ('good',S.Matrix(json.loads(supplied['i1star_iv_boundary.json'])['H2_MV']).subs({'kappa_star':ks,'kappa_IV':kv}))]
    for name,full in cap_matrices:
        F=full[1:,1:];d=F.rows
        check(name+' full additive free map integral unit',F.det() in [-1,1])
        G=S.Matrix(3,d,S.symbols('g0:'+str(3*d)))
        change=S.eye(3).row_join(-G*F.inv()).col_join(S.zeros(d,3).row_join(F.inv()))
        reverse=S.eye(3).row_join(G).col_join(S.zeros(d,3).row_join(F))
        check(name+' complete additive graph inverse',all(S.expand(q)==0 for q in change*reverse-S.eye(3+d)) and all(S.expand(q)==0 for q in reverse*change-S.eye(3+d)))
        check(name+' graph projection preserves each rim',change[:3,:3]==S.eye(3) and change[3:,:3]==S.zeros(d,3))
    # A finite symbolic check of the displayed determinant complements its
    # arbitrary-size last-row expansion in the receiving proof.
    b0=S.symbols('b0',integer=True)
    for count in range(1,5):
        orders=S.symbols('m0:'+str(count));nums=S.symbols('n0:'+str(count))
        T=S.diag(*orders).row_join(S.Matrix(nums)).col_join(S.ones(1,count).row_join(S.Matrix([[-b0]])))
        determinant=b0*S.prod(orders)+sum(nums[i]*S.prod(orders[j] for j in range(count) if j!=i) for i in range(count))
        zero('signed Seifert determinant '+str(count),T.det()+determinant)

    receiving=W/'agents/continuation13_IV_F39/S6_SERIES_PUBLISH_IV_F39_receiving.tex'
    tex=receiving.read_text()
    check('complete printed meridian and elliptic collar factors',r'\mu_i=m_i\alpha_i+n_i\gamma+\lambda_{ai}a_i+\lambda_{bi}b_i.' in tex)
    bodies=re.findall(r'\\begin\{pmatrix\}(.*?)\\end\{pmatrix\}',tex,re.S)
    assert len(bodies)==4
    def display(body):
        txt=re.sub(r'\s+','',body)
        for a,b in [(r'\lambda_{ai}','la'),(r'\lambda_{bi}','lb'),('m_i','m'),('n_i','n'),('u_i','u'),('v_i','v')]:txt=txt.replace(a,b)
        return S.Matrix([[S.sympify(q,locals={'la':la,'lb':lb,'m':m,'n':n,'u':u,'v':v}) for q in row.split('&')] for row in txt.split(r'\\')])
    for index,(body,matrix) in enumerate(zip(bodies,[orbit,orbit.inv(),basis,R]),1):
        check('complete receiving matrix '+str(index),display(body)==matrix)
    records['receiving_source']={'path':str(receiving.relative_to(W)),'sha256':hashlib.sha256(receiving.read_bytes()).hexdigest(),'displayed_matrices':4}
    result={'status':'PASS','checks':checks,'records':records,'original_sources':identities,'F38_inputs':input_identities,
            'source_inversions':smooth['source_inversions'],'original_supplementary_samples':592,
            'scope':'Current exact star-boundary and smooth-cap execution, using the two exact F38 inputs. Full mathematical outputs retained; no equality to old raw outputs or independent-proof increment. Complete meridian/exterior-square/graph/rim identities hold with every collar coefficient and the displayed Bezout relation.'}
    (OUT/'S6_SERIES_PUBLISH_F39_exact_maps.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',newline='\n')
    print('PASS: unchanged pinned star-boundary and smooth-cap producers; exact F38 boundary inputs, all final JSON fields and complete stdout retained.')
    print('PASS:',len(checks),'exact source/involution/meridian/exterior-square/graph/rim/display identities; original 592 finite-field samples remain supplemental.')
    print('PASS: explicit quotient and inverse over every selected prime field, full collar coefficients and all four printed matrices.')
    print('PASS: current F39 execution only; no historical-raw-output equality, independent-proof increment or canonical writes.')

if __name__=='__main__':main()
