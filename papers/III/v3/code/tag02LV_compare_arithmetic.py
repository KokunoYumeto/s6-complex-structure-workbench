#!/usr/bin/env python3
"""The two presentations of the weighted OS45 example in Theorem 24.4.

Compare the integral graph maps, lifts of relations, surface markings and
critical cycles. Transport the cubic, mixed pairings and finite coefficients
by the indicated changes of basis. In the two surface markings use the same
order of the sixteen components.
"""
from contextlib import redirect_stdout, redirect_stderr
from datetime import datetime, timezone
from fractions import Fraction
from hashlib import sha256
from io import StringIO
from itertools import combinations_with_replacement
from pathlib import Path
import json
import runpy
import shutil
import tempfile
import sympy as S

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'results'
(ROOT/'tmp').mkdir(exist_ok=True)
OUT.mkdir(exist_ok=True)
BASE = ROOT / 'code'
names = ['III_OS45_core_independent.py',
         'III_OS45_primitive_cubic_independent.py',
         'III_OS45_annulus_independent.py',
         'III_OS45_boundary_prisms_07.py',
         'III_weighted_OS45_checks.py']
marked = json.loads((ROOT/'computations/inputs/02LV_lattices.json').read_text(encoding='utf-8'))
toric = json.loads((ROOT/'computations/inputs/02LV_toric_coefficients.json').read_text(encoding='utf-8'))
print('START', datetime.now(timezone.utc).isoformat())
with tempfile.TemporaryDirectory(prefix='marked-lattices-', dir=str(ROOT/'tmp')) as td:
    temp=Path(td); (temp/'code/outputs').mkdir(parents=True)
    env={}
    for name in names:
        source=BASE/name
        target=temp/'code'/name
        shutil.copyfile(source,target)
        stdout,stderr=StringIO(),StringIO()
        started=datetime.now(timezone.utc).isoformat()
        try:
            with redirect_stdout(stdout),redirect_stderr(stderr):
                env[name]=runpy.run_path(str(target),run_name='__main__')
        finally:
            (OUT/('02LV_'+name[:-3]+'.out')).write_text(stdout.getvalue(),encoding='utf-8',newline='\n')
            (OUT/('02LV_'+name[:-3]+'.err')).write_text(stderr.getvalue(),encoding='utf-8',newline='\n')
        print('PROGRAM',name,'SHA256',sha256(source.read_bytes()).hexdigest(),'START',started,'EXIT',0)
    core=env[names[0]]
    cubic=env[names[1]]
    annulus=env[names[2]]
    weights=env[names[4]]

    # Exact two-way ambient graph maps and maps of relation columns.
    Mcore=core['M']; Mmarked=S.Matrix(marked['H2quotient']['M'])
    Ko=core['K']; Kro=core['Kplus']; Kn=S.Matrix(marked['graph']); Krn=S.Matrix(marked['graph_reader'])
    J=S.diag(S.eye(6),Kro*Kn); Ji=S.diag(S.eye(6),Krn*Ko)
    assert J*Ji==Ji*J==S.eye(23)
    def relation_lift(U,V,D,X):
        Y=U*X; Z=S.zeros(V.rows,X.cols)
        for i in range(D.rows):
            if D[i,i]:
                assert all(t % D[i,i]==0 for t in Y.row(i))
                Z[i,:]=Y[i,:]/D[i,i]
            else: assert Y.row(i)==S.zeros(1,Y.cols)
        return V*Z
    Un=S.Matrix(marked['H2quotient']['U']); Vn=S.Matrix(marked['H2quotient']['V'])
    Dn=Un*Mmarked*Vn
    A=relation_lift(core['U'],core['V'],core['S'],J*Mmarked)
    B=relation_lift(Un,Vn,Dn,Ji*Mcore)
    assert Mcore*A==J*Mmarked and Mmarked*B==Ji*Mcore
    delta=core['literal_phi']*J-Un[22,:]
    assert all(x%8==0 for x in delta)
    linear_marked=Un[22,6:]*Krn
    assert all(x%8==0 for x in core['literal_extension']-linear_marked)
    print('CORE_SHAPES',list(Mcore.shape),list(Mmarked.shape),'GRAPH_ROW_MAP_IDENTITY',J==S.eye(23))
    print('CORE_RELATION_MAPS', 'Mcore*A=J*Mmarked',A.shape,'Mmarked*B=Ji*Mcore',B.shape,'ROW_MAPS_INVERSE',True)
    print('LITERAL_COCHAIN_DIFFERENCE_OVER8',list((core['literal_extension']-linear_marked)/8))
    print('CUSP_LINEAR_CORE',list(core['literal_cusp']),'MARKED',list(linear_marked[:,:4]))

    # The Cremona/permutation map compares the two actual dP6 markings.
    T=S.Matrix([[2,1,1,1],[-1,-1,-1,0],[-1,0,-1,-1],[-1,-1,0,-1]])
    I=S.diag(1,-1,-1,-1)
    assert abs(T.det())==1 and T.T*I*T==I
    marked_curves=[(1,-1,0,-1),(0,1,0,0),(1,-1,-1,0),(0,0,1,0),(1,0,-1,-1),(0,0,0,1)]
    for i in range(6):assert T*S.Matrix(cubic['boundary'][i])==S.Matrix(marked_curves[i])
    assert T*S.Matrix(cubic['fibre'])==S.Matrix([1,0,-1,0])
    print('SURFACE_MAP',T.tolist(),'INVERSE',T.inv().tolist(),'INTERSECTION_ISOMETRY',True)
    eta_deltas=[]
    for i,row in enumerate(annulus['components']):
        q=T*S.Matrix(row['eta'])-S.Matrix(toric['etas'][i])
        assert all(x%8==0 for x in q)
        eta_deltas.append([int(x/8) for x in q])
    print('COMPONENT_REPRESENTATIVE_DIFFERENCES_OVER8',eta_deltas)
    cmarked={tuple(v[:3]):v[3] for v in toric['cubic_nonzero']}
    for key,value in cubic['primitive'].items():assert value==cmarked.get(tuple(sorted(key)),0)
    for key,value in cmarked.items():assert cubic['primitive'][key]==value
    assert annulus['P'].applyfunc(lambda z:int(z)%8)==S.Matrix(toric['mixed'])
    triples=list(combinations_with_replacement(range(15),3))
    assert len(triples)==680 and len(cmarked)==len(toric['cubic_nonzero'])
    assert set(cmarked)<=set(triples)
    assert all(cubic['primitive'].get(k,0)==cmarked.get(k,0) for k in triples)
    # Opposite wall representatives can differ by multiples of eight.
    P=annulus['P']
    assert P.shape==(15,15) and all(x%8==0 for x in P-P.T)
    print('ALL_CUBICS_AGREE',len(triples),'ALL_MIXED_AGREE',120)

    # Common-character and representative changes, with a polynomial proof.
    L,V=S.symbols('L V',integer=True)
    dmarked=[];lmarked=[];mmarked=[]
    for r in range(8):
        e=4 if r==0 else -4 if r==7 else 0
        for s in range(2):
            dmarked.append(e if s==0 else 3+e)
            lmarked.append(0 if s==0 else -3*r)
            mmarked.append(1 if s==0 else 0)
    assert len(toric['fixed'])==len(weights['rows'])==len(annulus['components'])==16
    for i,row in enumerate(weights['rows']):
        assert (row['r'],row['s'])==divmod(i,2)
        assert toric['fixed'][i]==dict(r=i//2,s=i%2,d=dmarked[i],lam=lmarked[i],w=mmarked[i])
        assert (dmarked[i]-row['d'])%8==0 and lmarked[i]==-row['lam'] and mmarked[i]==row['mu']+1
    polys=[S.expand(-3*sum(d*(L+l)**2 for d,l in zip(dmarked,lmarked))),
           S.expand(-2*sum(d*(L+l)*(V+m) for d,l,m in zip(dmarked,lmarked,mmarked))),
           S.expand(-sum(d*(V+m)**2 for d,m in zip(dmarked,mmarked)))]
    for p,mod in zip(polys,[8,16,8]):assert all(x%mod==0 for x in S.Poly(p,L,V).coeffs())
    # In the core convention the stored lambda has the opposite sign.
    # A common shift of the y-weights leaves (24.76) unchanged modulo 16.
    fixedrows=weights['rows']
    qcore=[v['square']%16 for v in annulus['components'][:14]]
    qcore.append(2*sum(v['d']*v['lam']*v['mu'] for v in fixedrows)%16)
    pcore=-3*sum(v['d']*v['lam']**2 for v in fixedrows)%8
    qmarked=[int((S.Matrix(v).T*I*S.Matrix(v))[0])%16 for v in toric['etas'][:14]]
    qmarked.append(int(polys[1].subs({L:0,V:0}))%16)
    pmarked=int(polys[0].subs(L,0))%8
    assert qcore==qmarked==toric['quadratic']==[7]*14+[0]
    assert pcore==pmarked==toric['pure']==0
    assert int(polys[2].subs(V,0))%8==toric['mixed'][14][14]
    print('QUADRATIC_AGREE',qcore,'PURE_CUBE',pcore)
    print('MARKED_LOCALIZATION_POLYNOMIALS',[(str(p),m) for p,m in zip(polys,[8,16,8])])

    # Both critical preimages represent the same actual specialization class.
    e=S.eye(4);a,b,d,g=(e[:,i] for i in range(4));u=2*a-b
    rcore=a;rmarked=-a+b
    assert S.det(S.Matrix.hstack(u[:2,:],rcore[:2,:]))==S.det(S.Matrix.hstack(u[:2,:],rmarked[:2,:]))==1
    assert rmarked==rcore-u
    wcore=g-8*rcore;wmarked=g-8*rmarked
    A2=core['A'][2]
    assert A2*wcore==wcore and A2*wmarked==wmarked
    R2=core['exterior'](A2)-S.eye(6)
    diff=core['wedge'](d,wcore)-core['wedge'](d,wmarked)
    assert diff==8*R2*core['wedge'](a,d)
    zcore=S.Matrix([-16,8,6,16,0,6]);zmarked=S.Matrix([-16,-8,6,24,0,6])
    assert zcore-zmarked==diff
    print('RANK_ONE_TRANSVERSE_MAP_CORE_TO_MARKED',[[1,-1],[0,1]],'INVERSE',[[1,1],[0,1]])
    print('CRITICAL_CORE_MINUS_MARKED',list(diff),'EXACT_BOUNDARY', '8 T_2(a wedge delta)')

    # Literal source-line coordinate maps, retaining endpoint unit factors.
    aa,bb,cc,dd,h0,h1=S.symbols('a b c d h0 h1',nonzero=True)
    f=aa*dd
    x=h0**6/bb;y=aa*bb;z=h0**-5*dd
    assert S.simplify(x*y*z-h0*f)==0
    assert S.simplify(x**5*y**5*z**6-f**6/aa)==0
    assert S.simplify((h0*f)**6/(y*(f**6/aa))-x)==0
    assert S.simplify((x*y/h0**6)-aa)==0
    assert S.simplify((h0**6/x)-bb)==0
    assert S.simplify(h0**5*z-dd)==0
    X=-h1*cc/aa;Y=aa*bb;W=aa/(1+bb*cc)**6
    assert S.simplify(X*Y-h1*(1-(1+bb*cc)))==0
    assert S.simplify(W*(1+bb*cc)**6-aa)==0
    ainv=W*(1-X*Y/h1)**6
    assert S.simplify(ainv-aa)==0
    assert S.simplify(Y/ainv-bb)==0 and S.simplify(-X*ainv/h1-cc)==0
    print('SOURCE_CHART_FORWARD_INVERSES', 'cusp and I1 exact with h0,h1 retained')

    # Rows and columns of the two relation lifts are indexed from zero.
    def sparse(M):return [[i,j,int(M[i,j])] for i in range(M.rows) for j in range(M.cols) if M[i,j]]
    result=dict(core_row_map=sparse(J),core_row_inverse=sparse(Ji),core_from_marked_relations=sparse(A),
                marked_from_core_relations=sparse(B),relation_shapes=[list(A.shape),list(B.shape)],
                surface_map=T.tolist(),surface_inverse=T.inv().tolist(),eta_differences_over8=eta_deltas,
                ambient_cochain_difference_over8=[int(x/8) for x in core['literal_extension']-linear_marked],
                critical_difference=list(diff),localization_polynomials=[str(p) for p in polys],
                convention='The row maps are inverses. The rectangular matrices lift the relations in each direction.')
    (OUT/'02LV_comparison_maps.json').write_text(json.dumps(result,default=int,indent=2)+'\n',encoding='utf-8',newline='\n')
print('END',datetime.now(timezone.utc).isoformat())
