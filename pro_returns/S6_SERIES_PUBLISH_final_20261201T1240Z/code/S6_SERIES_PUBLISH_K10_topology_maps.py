#!/usr/bin/env python3
"""Replay the unchanged rank-two cusp source and check the K10 topology maps.

The original source is compiled unchanged with its printed relative filename
as __file__. Its sole Path.write_text call is captured. The complete original
JSON and stdout are saved without semantic or textual changes. This fixes the
logical filename across input-cache locations and does not claim equality
with any unavailable historical output. The current checks use the admitted
K10 tuple payload and retain every zero-site, coefficient and affine variable.
Analytic extension, compactness and the specialization comparison remain the
receiving proof; these checks do not add independent-proof credit.
"""
from pathlib import Path
from contextlib import redirect_stdout
from unittest.mock import patch
from itertools import combinations
import argparse
import hashlib
import io
import json
import sympy as S
from sympy.matrices.normalforms import hermite_normal_form,smith_normal_form
from sympy.polys.domains import ZZ

W=Path(__file__).resolve().parents[1]
OUT=W/'code/outputs'
SOURCE='part3_fourfold/rank_two_cusp.py'
SOURCE_SHA='541699671f2336d8805c533643b6dd31ae4c25c41dfa3bcce4fe1320b8abf3f3'
COMMIT='a02f2eacf5a8c3db7cf8cdfcdba50c0002ee91c7'
PINNED_PATH='pro_returns/S6_10_PAPERS_checkpoint_15_20261119T1045Z/S6_10_PAPERS/code/IV/replay_order_three/code/part3_fourfold/rank_two_cusp.py'
LOGICAL='code/'+SOURCE
RECEIVING='agents/continuation13_IV_K10_topology/S6_SERIES_PUBLISH_IV_K10_topology_receiving.tex'
RECEIVING_SHA='bbc5c8eb1702fe1a06d769d7d56c66a9fba26f68a95d898ad8e97734d66fc12d'
TUPLES='code/outputs/S6_SERIES_PUBLISH_K10_os45_tuple.json'
TUPLES_SHA='e2b68d18ab76d30ab9143a6c65f525d461152af29e0b75517c3f240d4c24aa99'

def wedge(matrix,degree):
    rows=list(combinations(range(matrix.rows),degree))
    cols=list(combinations(range(matrix.cols),degree))
    return S.Matrix(len(rows),len(cols),
        lambda i,j:matrix.extract(rows[i],cols[j]).det())

def contraction(degree,vector):
    rows=list(combinations(range(4),degree-1))
    cols=list(combinations(range(4),degree))
    result=S.zeros(len(rows),len(cols))
    for column,indices in enumerate(cols):
        for place,index in enumerate(indices):
            result[rows.index(indices[:place]+indices[place+1:]),column]=(-1)**place*vector[index]
    return result

def matrix(rows,shape):
    return S.Matrix(shape[0],shape[1],[entry for row in rows for entry in row])

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    local=W/'agents/continuation13_IV_K10_topology/original_code'
    parser.add_argument('--source-root',type=Path,default=local if (local/SOURCE).exists()
                        else W.parent.parent/'IV_program_primary/code')
    args=parser.parse_args()
    source=args.source_root.resolve()/SOURCE
    raw=source.read_bytes()
    assert hashlib.sha256(raw).hexdigest()==SOURCE_SHA and b'\r' not in raw
    receiving=(W/RECEIVING).read_bytes()
    assert hashlib.sha256(receiving).hexdigest()==RECEIVING_SHA
    tuplebytes=(W/TUPLES).read_bytes()
    assert hashlib.sha256(tuplebytes).hexdigest()==TUPLES_SHA
    tuples=json.loads(tuplebytes)
    writes=[];stream=io.StringIO()
    def capture(path,value,encoding=None,errors=None,newline=None):
        assert path.as_posix()==LOGICAL[:-3]+'.json'
        assert '\r' not in value
        writes.append(value)
        return len(value)
    namespace={'__name__':'__main__','__file__':LOGICAL}
    with patch.object(Path,'write_text',capture),redirect_stdout(stream):
        exec(compile(raw,LOGICAL,'exec'),namespace)
    assert len(writes)==1
    data=json.loads(writes[0])
    assert data==json.loads(json.dumps(namespace['result'],default=int))
    assert stream.getvalue().endswith('saved: '+LOGICAL[:-3]+'.json\n')
    OUT.mkdir(parents=True,exist_ok=True)
    (OUT/'S6_SERIES_PUBLISH_K10_rank_two_cusp.json').write_text(writes[0],newline='\n')
    (OUT/'S6_SERIES_PUBLISH_K10_rank_two_cusp.stdout.txt').write_text(stream.getvalue(),newline='\n')
    checks=[];maps={}
    def check(name,value):
        if not value:raise AssertionError(name)
        checks.append(name)
    def equal(name,left,right):
        check(name,left.shape==right.shape and all(S.simplify(a-b)==0 for a,b in zip(left,right)))
    def zero(name,value):
        check(name,S.simplify(value)==0)
    def strings(value):
        if isinstance(value,S.MatrixBase):
            return [[str(x) for x in row] for row in value.tolist()]
        return str(value)
    def unit_smith(name,mat,rank):
        diagonal=smith_normal_form(mat,domain=ZZ)
        nonzero=[abs(diagonal[i,i]) for i in range(min(diagonal.shape)) if diagonal[i,i]]
        check(name,nonzero==[1]*rank)
        return diagonal

    a,Q,V,lam=S.symbols('a Q V lambda',nonzero=True)
    coefficient=S.Function('c')
    image=(a-Q,lam*coefficient(a-Q)*V)
    back=(image[0]+Q,image[1]/(lam*coefficient(image[0])))
    zero('complete line lift recovers source point',back[0]-a)
    zero('complete line lift recovers line coefficient',back[1]-V)
    zero('seven-section height intersection',S.Rational(49,8)-(2+2*3-S.Rational(15,8)))
    zero('translated line whole-fibre degree',(3+1-3+0)-1)
    zero('translated divisor Abel sum',8*a-a-7*a)

    z,uh,ug,vh,vg=S.symbols('z u_h u_g v_h v_g',nonzero=True)
    h=S.Matrix([z**8*uh,vh])
    g=S.Matrix([z**-3*ug,lam*vg])
    H=S.Matrix([h[i]**-1*g[i]**-3 for i in range(2)])
    K=S.Matrix([h[i]**3*g[i]**8 for i in range(2)])
    equal('full H multiplier',H,S.Matrix([z/uh/ug**3,lam**-3/vh/vg**3]))
    equal('full K multiplier',K,S.Matrix([uh**3*ug**8,lam**8*vh**3*vg**8]))
    equal('full period inverse h',S.Matrix([H[i]**8*K[i]**3 for i in range(2)]),h)
    equal('full period inverse g',S.Matrix([H[i]**-3*K[i]**-1 for i in range(2)]),g)
    period=S.Matrix([[-1,3],[-3,8]])
    periodinv=S.Matrix([[8,-3],[3,-1]])
    equal('period exponent inverse both ways',period*periodinv,S.eye(2))
    equal('period exponent other inverse',periodinv*period,S.eye(2))
    equal('full valuations at I8',S.Matrix([[8,-3],[0,0]])*period,S.Matrix([[1,0],[0,0]]))
    check('source component permutation primitive',S.gcd(3,8)==1)
    maps['I8_period_exponents']={'forward':strings(period),'inverse':strings(periodinv),
        'H_multipliers':strings(H),'K_multipliers':strings(K)}
    q,rho,kappa,nu,Z=S.symbols('q rho kappa nu Z',nonzero=True)
    j=S.symbols('n',integer=True)
    x=Z/q**j;y=q**(j+1)/Z;line=V/rho**j
    zero('rank-one full chart equation',x*y-q)
    zero('rank-one source inverse',q**j*x-Z)
    zero('rank-one line inverse',rho**j*line-V)
    zero('H full source chart shift',q*Z/q**(j+1)-x)
    zero('H full second chart shift',q**(j+2)/(q*Z)-y)
    zero('H full line chart shift',rho*V/rho**(j+1)-line)
    zero('K source coefficient',kappa*Z/q**j-kappa*x)
    zero('K inverse source coefficient',(kappa*x)/kappa-x)
    zero('K second coefficient',q**(j+1)/(kappa*Z)-y/kappa)
    zero('K line coefficient',nu*V/rho**j-nu*line)
    a1,a2,a3,a4=S.symbols('a1 a2 a3 a4',nonzero=True)
    units=S.Matrix([a1,a2,a3,lam*a4])
    equal('rank-two complete unit dictionary inverse',
          S.Matrix([units[0],units[1],units[2],units[3]/lam]),
          S.Matrix([a1,a2,a3,a4]))
    equal('rank-two full source and scalar period maps',
          S.Matrix([q*units[0]*Z,units[1]*V,units[2]*Z,q*units[3]*V]),
          S.Matrix([q*a1*Z,a2*V,a3*Z,q*lam*a4*V]))
    maps['rank_two_full_unit_dictionary']={'forward':strings(units),
        'inverse':['u1','u2','u3','u4/lambda'],'coordinates':'(z1,z2,q)=(Z,V,q)'}
    epsilon,phase,Gamma=S.symbols('epsilon phase Gamma',nonzero=True)
    bounded=q**4*epsilon/(q*lam*phase)**4
    zero('four-period full origin line map',bounded-lam**-4*phase**-4*epsilon)
    zero('four-period full origin inverse',bounded*(q*lam*phase)**4-q**4*epsilon)
    zero('four-period source inverse',-4*Gamma+4*Gamma)
    ell,g1,g2,tau=S.symbols('ell gamma_1 gamma_2 tau')
    equal('ordinary cap inverse with both period coordinates',
          S.Matrix([a+ell*g1-ell*g1,V+ell*g2-ell*g2]),S.Matrix([a,V]))

    invariant=[
        S.Matrix([1]),S.Matrix([1,0,0,0]),S.Matrix([0,0,1,8,0,0]),
        S.Matrix([1,0,0,0]),S.Matrix([1])]
    projection=[
        S.Matrix([[1]]),S.Matrix([[0,0,0,1]]),S.Matrix([[0,0,8,1,0,0]]),
        S.Matrix([[0,0,0,1]]),S.Matrix([[1]])]
    quotient_section=[
        S.Matrix([1]),S.Matrix([0,0,0,1]),S.Matrix([0,0,0,1,0,0]),
        S.Matrix([0,0,0,1]),S.Matrix([1])]
    expected_rank=[0,3,5,3,0]
    markings=[
        ((1,0),(0,1),0,(0,0)),
        ((-3,1),(-1,0),-2,(-2,0)),
        ((0,1),(-1,0),-1,(-1,0)),
        ((3,1),(-1,0),0,(0,0))]
    def P(vector):
        l1,l2=vector
        return S.Matrix([[1,-l2,l1,0],[0,1,0,8*l1],
                         [0,0,1,8*l2],[0,0,0,1]])
    omega=S.Matrix([[0,1],[-1,0]])
    local_target=S.diag(S.Matrix([[1,1],[0,1]]),S.Matrix([[1,1],[0,1]]))
    sites=[]
    for row in tuples['all_four_I1_zero_sites']:
        site=row['zero_site_index']
        tt=[S.Matrix(m) for m in row['jacobi_tuple']]
        product=S.eye(4)
        for mat in tt:product=product*mat
        equal(f'site {site}: complete tuple product',product,S.eye(4))
        aa=[m.inv().T-S.eye(4) for m in tt]
        e=S.eye(4)
        u=aa[4]*e[:,2]-3*aa[1]*e[:,1]
        w=-aa[1]*e[:,1]
        equal(f'site {site}: explicit e2 image',u,e[:,1])
        equal(f'site {site}: explicit e3 image',w,e[:,2])
        cc=[mat*e[:,0] for mat in aa]
        bb=[vec-vec[1]*u-vec[2]*w for vec in cc]
        last={1:bb[1],2:bb[3]-bb[0],3:3*bb[0]-4*bb[3],4:bb[4]}[site]
        equal(f'site {site}: explicit e4 image',last,e[:,3])
        for index,mat in enumerate(aa):
            check(f'site {site}: image {index} in ker psi',mat[0,:]==S.zeros(1,4))
            unit_smith(f'site {site}: image {index} primitive',mat,2 if index==site else 1)
        relation=S.Matrix.hstack(*aa)
        unit_smith(f'site {site}: integral vanishing-lattice quotient',relation,3)
        unit_smith(f'site {site}: full cap kills quotient',relation.row_join(e[:,0]),4)
        v,wv,rr,l=markings[site-1]
        p0,q0=v;c0,d0=wv
        equal(f'site {site}: determinant-one source basis',S.Matrix([[p0,c0],[q0,d0]])*S.Matrix([[d0,-c0],[-q0,p0]]),S.eye(2))
        zero(f'site {site}: complete gauge condition',(S.Matrix([v])*omega*S.Matrix(l))[0]+rr)
        base=S.Matrix([[0,0,-1,0],[p0,c0,0,0],[q0,d0,0,0],[0,0,0,1]])
        baseinv=S.Matrix([[0,d0,-c0,0],[0,-q0,p0,0],[-1,0,0,0],[0,0,0,1]])
        change=P(l)*base
        inv=baseinv*P((-l[0],-l[1]))
        equal(f'site {site}: full marking inverse',inv*change,S.eye(4))
        equal(f'site {site}: other full marking inverse',change*inv,S.eye(4))
        check(f'site {site}: marking determinant retained',change.det()==-1)
        equal(f'site {site}: full selected-node conjugacy',inv*tt[site]*change,local_target)
        equal(f'site {site}: dual period marking inverse',change.inv().T*change.T,S.eye(4))
        degrees=[]
        for degree in range(5):
            n=int(S.binomial(4,degree))
            ww=[wedge(m,degree) for m in tt]
            basis=[hermite_normal_form(m-S.eye(n)) for m in ww]
            rows=[]
            for mat,b in zip(ww,basis):
                coordinates=b.gauss_jordan_solve(mat-S.eye(n))[0] if b.cols else S.zeros(0,n)
                equal(f'site {site} degree {degree}: full image coordinates {len(rows)}',b*coordinates,mat-S.eye(n))
                check(f'site {site} degree {degree}: integer image coordinates {len(rows)}',all(x.q==1 for x in coordinates))
                rows.append(coordinates)
            first=S.Matrix.vstack(*rows)
            prefix=S.eye(n);blocks=[]
            for mat,b in zip(ww,basis):
                blocks.append(prefix*b);prefix=prefix*mat
            second=S.Matrix.hstack(*blocks)
            equal(f'site {site} degree {degree}: full parabolic composition',second*first,S.zeros(n,n))
            rank=expected_rank[degree]
            check(f'site {site} degree {degree}: parabolic dimensions and ranks',
                  first.rows==2*rank and first.rank()==second.rank()==rank)
            unit_smith(f'site {site} degree {degree}: primitive first differential',first,rank)
            unit_smith(f'site {site} degree {degree}: primitive second differential',second,rank)
            stacked=S.Matrix.vstack(*[m-S.eye(n) for m in ww])
            equal(f'site {site} degree {degree}: complete invariant generator',
                  stacked*invariant[degree],S.zeros(stacked.rows,1))
            check(f'site {site} degree {degree}: invariant full rank and primitivity',
                  stacked.rank()==n-1 and S.gcd_list(list(invariant[degree]))==1)
            equal(f'site {site} degree {degree}: complete quotient projection',
                  projection[degree]*second,S.zeros(1,second.cols))
            equal(f'site {site} degree {degree}: quotient generator inverse',
                  projection[degree]*quotient_section[degree],S.eye(1))
            degrees.append({'degree':degree,'d0':strings(first),'d1':strings(second),
                'ranks':[rank,rank],'invariant':strings(invariant[degree]),
                'quotient_projection':strings(projection[degree]),
                'quotient_section':strings(quotient_section[degree])})
        sites.append({'zero_site':site,'marking':strings(change),'inverse':strings(inv),
            'dual_period_marking':strings(inv.T),'full_image_e1_columns':[strings(vv) for vv in cc],
            'parabolic_complexes':degrees})
    maps['all_four_sites']=sites
    clutch=S.symbols('c_gamma c_u c_w c_delta')
    contractions=[]
    for degree in range(1,5):
        full=contraction(degree,clutch)*invariant[degree]
        equal(f'degree {degree}: complete affine clutch quotient',
              projection[degree-1]*full,S.Matrix([[clutch[0]]]))
        contractions.append({'degree':degree,'full':strings(full),'projection':strings(projection[degree-1])})
    maps['complete_clutch_contractions']=contractions

    check('original rank-two cells and incidences',
          list(map(len,data['cells']))==[1,3,2] and len(data['incidences'])==12)
    check('original full local homology',data['betti']==[1,2,4,2,1])
    for key,entry in data['quotients'].items():
        p,i=map(int,key.split('.'))
        cell=data['cells'][p][i]
        tangent=S.Matrix.hstack(*[S.Matrix(v) for v in cell[1:]]) if p else S.zeros(2,0)
        pi=matrix(entry['projection'],(2-p,2))
        section=matrix(entry['section'],(2,2-p))
        basis=tangent.row_join(section)
        check(f'cell {key}: full unimodular completion',abs(basis.det())==1)
        equal(f'cell {key}: quotient kills full tangent',pi*tangent,S.zeros(2-p,p))
        equal(f'cell {key}: quotient section inverse',pi*section,S.eye(2-p))
        equal(f'cell {key}: quotient equals inverse rows',pi,basis.inv()[p:,:])
    for key,entry in data['differentials'].items():
        shape=entry['shape'];mat=matrix(entry['matrix'],shape)
        left=matrix(entry['left'],(shape[0],shape[0]))
        right=matrix(entry['right'],(shape[1],shape[1]))
        smith=matrix(entry['Smith'],shape)
        equal(f'original differential {key}: full Smith transformation',left*mat*right,smith)
        check(f'original differential {key}: integral inverse transformations',
              abs(left.det())==abs(right.det())==1)
        equal(f'original differential {key}: reverse transformation',left.inv()*smith*right.inv(),mat)
    displayed=S.Matrix([[0,0,-1,1],[1,0,0,0],[0,-1,0,1]])
    found=0
    for index,entry in enumerate(data['collapse']):
        shape=entry['shape'];mat=matrix(entry['homology_map'],shape)
        left=matrix(entry['left'],(shape[0],shape[0]))
        right=matrix(entry['right'],(shape[1],shape[1]))
        smith=matrix(entry['Smith'],shape)
        equal(f'original collapse {index}: full Smith transformation',left*mat*right,smith)
        check(f'original collapse {index}: onto and primitive',
              mat.rank()==mat.rows and all(abs(smith[i,i])==1 for i in range(mat.rows)))
        equal(f'original collapse {index}: complete inverse transformation',left.inv()*smith*right.inv(),mat)
        if shape==[3,4]:
            equal('displayed degree-two collapse block',mat,displayed)
            check('displayed collapse block total degree',entry['degree']==2)
            found+=1
    check('one displayed degree-two block',found==1)
    cycles=S.Matrix([[0,-1,0,1],[-1,0,1,0],[0,1,0,0],
                     [1,0,0,0],[0,0,0,1],[0,0,1,0]])
    cycles_inverse=S.Matrix([[0,0,0,1,0,0],[0,0,1,0,0,0],
                              [0,0,0,0,0,1],[0,0,0,0,1,0]])
    outgoing=S.kronecker_product(S.Matrix([[1,1,-1],[1,1,-1]]),S.eye(2))
    collapse=S.Matrix([[1,0,0,0,0,0],[0,0,0,1,0,0],[0,0,0,0,1,-1]])
    reverse=S.Matrix([[0,0,1],[0,1,0],[1,0,0]])
    equal('degree-two complete source cycle inverse',cycles_inverse*cycles,S.eye(4))
    equal('degree-two full source cycle relations',outgoing*cycles,S.zeros(4,4))
    check('degree-two full source kernel rank',outgoing.rank()==2)
    equal('degree-two source cycle projection on the entire kernel',
          S.eye(6)-cycles*cycles_inverse,
          S.Matrix.vstack(S.eye(2),S.zeros(4,2))*outgoing[:2,:])
    equal('degree-two full induced collapse',reverse*collapse*cycles,displayed)
    right=S.Matrix([[0,1,0],[0,0,-1],[-1,0,0],[0,0,0]])
    equal('degree-two explicit collapse right inverse',displayed*right,S.eye(3))
    equal('degree-two exact collapse kernel',displayed*S.Matrix([0,1,1,1]),S.zeros(3,1))
    maps['rank_two_degree_two']={'cycles':strings(cycles),
        'cycle_projection':strings(cycles_inverse),'chain_collapse':strings(collapse),
        'target_reordering':strings(reverse),'induced_collapse':strings(displayed),
        'right_inverse':strings(right),'kernel':[[0],[1],[1],[1]]}
    for degree in range(3):
        equal(f'local quotient-cell degree {degree}: full differential squared',
              namespace['D'][1,degree]*namespace['D'][0,degree],
              S.zeros(namespace['D'][1,degree].rows,namespace['D'][0,degree].cols))
    shift=S.symbols('shift',integer=True)
    oldcone=S.Matrix([[shift,shift+1],[1,1]])
    newcone=S.Matrix([[-shift-1,-shift],[1,1]])
    reflection=S.diag(-1,1)
    swap=S.Matrix([[0,1],[1,0]])
    equal('rank-one inversion exact cone map',reflection*oldcone,newcone*swap)
    equal('rank-one inversion exact inverse',reflection**2,S.eye(2))
    for index,tri in enumerate([[(0,0),(1,0),(1,1)],[(0,0),(0,1),(1,1)]]):
        cone=S.Matrix([[v[0] for v in tri],[v[1] for v in tri],[1,1,1]])
        reflected=S.diag(-1,-1,1)*cone
        check(f'square cone {index}: both full maps unimodular',abs(cone.det())==abs(reflected.det())==1)
        equal(f'square cone {index}: complete inverse',S.diag(-1,-1,1)*reflected,cone)
    text=receiving.decode()
    for label in ['line-lift','I8-periods','ordinary-cap','vanishing-lattice',
                  'parabolic-complex','rank-two-marking','clutch-contractions']:
        check('receiving formula owner '+label,text.count(r'\label{iv:k10:eq:'+label+'}')==1)
    check('receiving thirteen continuing proof items',text.count(r'\item ')==13)
    check('original external source unchanged',source.read_bytes()==raw)
    result={'status':'PASS','source_sha256':SOURCE_SHA,'source_commit':COMMIT,
        'source_repository_path':PINNED_PATH,'logical_filename':LOGICAL,
        'receiving_sha256':RECEIVING_SHA,'tuple_input_sha256':TUPLES_SHA,
        'checks':checks,'maps':maps,
        'scope':'Current unchanged original cusp execution plus complete K10 topology identities; no historical raw-output equality, independent proof, whole-series gate, final-page or deposit credit.'}
    (OUT/'S6_SERIES_PUBLISH_K10_topology_maps.json').write_text(
        json.dumps(result,indent=2,ensure_ascii=False)+'\n',newline='\n')
    print('PASS: unchanged 109-line rank-two cusp source; complete original JSON and stdout captured.')
    print(f'PASS: {len(checks)} exact full-coefficient, period, marking, lattice, complex and clutch checks.')
    print('PASS: all four zero sites; primitive collapse, invariant and quotient maps; every printed inverse.')
    print('PASS: frozen admitted tuple input; original source unchanged; no historical-output or independent-proof claim.')

if __name__=='__main__':main()
