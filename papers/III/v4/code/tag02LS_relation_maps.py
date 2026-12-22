r"""Theorem 20.9. Compare the marked OS45 presentations with \(70\) and \(59\)
columns.

Reconstruct the \(70\) columns in the order used by the Mumford examples.
Give the Nielsen map and both integral inclusions of the relation lattices.
The two vertical twists differ by an invariant divisor.
"""
from pathlib import Path
from datetime import datetime, timezone
from hashlib import sha256
import json
import sympy as S
from sympy.polys.matrices import DomainMatrix
from sympy.polys.matrices.normalforms import smith_normal_decomp

from tag02LS_os45_bar import (
    bezout, exterior, f_poly, f_word, factor_record, ints, inverse, multiply,
    p, power, smith, solve_from_factor, sparse, wedge,
)

W=Path(__file__).resolve().parents[1]
LANE = W / 'results'

tables59=json.loads((W / 'computations/inputs/02LS_os45_data.json').read_text(encoding='utf-8'))
tables70=json.loads((W / 'computations/inputs/fourfolds_Mumford_vertical_twists.json').read_text(encoding='utf-8'))
PAIRS=[(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
I4,I6=S.eye(4),S.eye(6)

def mat(obj):
    A=S.zeros(*obj['shape'])
    for i,j,x in obj['entries']:A[i,j]=x
    return A

def smith70(A):
    D,U,V=smith_normal_decomp(DomainMatrix.from_Matrix(A).convert_to(S.ZZ))
    D,U,V=[x.to_Matrix() for x in (D,U,V)]
    assert U*A*V==D and abs(U.det())==abs(V.det())==1
    rank=sum(bool(D[i,i]) for i in range(min(D.shape)))
    return D,U,V,rank

def group(A):
    ds=smith(A)[-1]
    return dict(free=A.rows-len(ds),torsion=[d for d in ds if d>1])

def emit(label,obj):
    print(label+'='+json.dumps(obj,separators=(',',':')),flush=True)

print('START',datetime.now(timezone.utc).isoformat(),flush=True)
print('MUMFORD_SHA256',sha256((W / 'computations/inputs/fourfolds_Mumford_vertical_twists.json').read_bytes()).hexdigest(),flush=True)
results=[]
assert len(tables70) == len(tables59) == 16
assert {(z['a'], z['b'], z['zero'], z['e']) for z in tables59} == {
    (a, b, site, sign)
    for a, b in ((2, 4), (4, 2)) for site in range(1, 5) for sign in (-1, 1)
}
for row70,row59 in zip(tables70,tables59):
    a,b,zero,e=row59['a'],row59['b'],row59['zero'],row59['e']
    assert (row70['P'],row70['Q'],row70['weights'].index(1),row70['e'])==(a,b,zero,e)
    Ts=[mat(x['T']) for x in row59['local_maps']];As=[I4]+Ts;count=6
    R=mat(row59['exterior']['R']);K=mat(row59['exterior']['K']);Ki=mat(row59['exterior']['K_inverse'])
    B59=mat(row59['full']['B']);Jlast=mat(row59['exterior']['J_last'])
    D70=S.Matrix.hstack(*[T-I4 for T in As[:-1]])
    diagonal70,left70,right70,rank=smith70(D70);Ko=right70[:,rank:];Koi=ints(right70.inv())[rank:,:]
    assert Ko.cols==17 and Koi*Ko==S.eye(17)
    raw70=[];suffix=[]
    for i in range(5):
        inj=S.zeros(20,4);inj[4*i:4*i+4,:]=I4;raw70.append(inj)
        suf=I4.copy()
        for T in As[i+1:-1]:suf=suf*T
        suffix.append(suf)
    raw70.append(-S.Matrix.vstack(*suffix))
    def c70(i,u):
        if i<5:return f_poly(As[i],u)
        return -sum((f_poly(As[j],suffix[j]*As[i]*u) for j in range(5)),S.zeros(6,1))
    def graph70(i,u):
        x=raw70[i]*u;assert D70*x==S.zeros(4,1)
        z=Koi*x;assert Ko*z==x
        return z
    suffix59=[]
    for i in range(5):
        suf=I4.copy()
        for T in Ts[i+1:]:suf=suf*T
        suffix59.append(suf)
    def last_c(u):
        return -sum((f_poly(Ts[i],suffix59[i]*u) for i in range(5)),S.zeros(6,1))
    graph_change=Jlast.row_join(S.Matrix.vstack(I4.row_join(S.zeros(4,12)),S.zeros(16,16))) if False else S.zeros(20,20)
    graph_change[:,:4]=Jlast
    for i in range(4):graph_change[4*i:4*i+4,4*(i+1):4*(i+2)]=I4
    assert mat(row59['exterior']['graph_D'])*graph_change==D70
    Q=ints(Ki*graph_change*Ko);Qi=ints(Q.inv());assert abs(Q.det())==1
    linear_c=S.Matrix.hstack(*[last_c(I4[:,i]) for i in range(4)])
    shift=linear_c*Ko[:4,:]
    M=I6.row_join(shift).col_join(S.zeros(17,6).row_join(Q))
    Mi=I6.row_join(-shift*Qi).col_join(S.zeros(17,6).row_join(Qi))
    assert M*Mi==Mi*M==S.eye(23)
    # Reconstruct each column in the order of the 70-column presentation.
    fibre=S.Matrix.hstack(*[exterior(T)-I6 for T in As])
    columns=[fibre[:,j].col_join(S.zeros(17,1)) for j in range(fibre.cols)]
    labels=[['fibre',i,j] for i in range(6) for j in range(6)]
    v=-e*I4[:,3]
    for i in range(4):
        u=I4[:,i];columns.append((-wedge(u,v)).col_join(graph70(0,u)));labels.append(['ordinary',i])
    columns.append(S.zeros(6,1).col_join(graph70(0,v)));labels.append(['ordinary_root'])
    local_maps=[];vertical=[]
    h1=[(T-I4)[:,j].col_join(S.zeros(5,1)) for T in As for j in range(4)]
    def base(i):return S.eye(5)[:,i] if i<5 else -S.ones(5,1)
    h1.append((-v).col_join(base(0)))
    finite_h1=S.Matrix.hstack(*h1)
    assert group(finite_h1)==row70['exterior_H1']==dict(free=5,torsion=[])
    for i,(lc,nc) in enumerate(zip(row70['local'],row59['local_maps'])):
        F2=S.Matrix(lc['fibre_kernel']);fixed=S.Matrix(lc['normal_vectors']);F1=S.Matrix(lc['pi1_kernel'])
        Nk=mat(nc['fibre_kernel']);Nf=mat(nc['fixed_basis']);nf=smith(Nk);of=smith(F2)
        into59=solve_from_factor(Nk,F2,nf);into70=solve_from_factor(F2,Nk,of)
        assert mat(nc['f2'])*F2==S.zeros(4,F2.cols)
        fixed_change=solve_from_factor(Nf,fixed,smith(Nf));assert abs(fixed_change.det())==1
        assert (Ts[i]-I4)*fixed==S.zeros(4,fixed.cols)
        assert mat(nc['f1'])*F1==S.zeros(mat(nc['f1']).rows,F1.cols)
        assert lc['site']==i and lc['type']==('I8' if i==0 else 'I1') and lc['components']==1
        assert (lc['P_component'],lc['Q_component'])==((3*a%8,3*b%8) if i==0 else (0,0))
        assert lc['kind']==('rank_two_mumford' if i==zero else 'rank_one_mumford')
        for j in range(fixed.cols):
            u=fixed[:,j];columns.append(c70(i+1,u).col_join(graph70(i+1,u)));labels.append(['normal',i,j])
        start=len(columns)
        for j in range(F2.cols):columns.append(F2[:,j].col_join(S.zeros(17,1)));labels.append(['cap_fibre',i,j])
        for j in range(F1.cols):h1.append(F1[:,j].col_join(S.zeros(5,1)))
        h1.append(S.zeros(4,1).col_join(base(i+1)))
        vertical.extend([F1[:,j] for j in range(F1.cols)])
        local_maps.append(dict(site=i,fibre_kernel70=sparse(F2),to59_from70=sparse(into59),to70_from59=sparse(into70),fixed_basis_change=sparse(fixed_change),fixed_basis_change_inverse=sparse(ints(fixed_change.inv())),column_start=start,columns70=F2.cols,columns59=Nk.cols))
    B70=S.Matrix.hstack(*columns)
    assert B70==S.Matrix(row70['H2_matrix']) and B70.shape==(23,70)
    assert S.Matrix.hstack(*h1)==S.Matrix(row70['H1_matrix'])
    assert group(S.Matrix.hstack(*h1))==dict(free=0,torsion=[])
    assert group(fibre)==row70['regular_coinvariant_H2']==dict(free=1,torsion=[2])
    ff=smith(B59);hf=smith(B70)
    to59_from70=solve_from_factor(B59,M*B70,ff)
    to70_from59=solve_from_factor(B70,Mi*B59,hf)
    assert B59*to59_from70==M*B70 and B70*to70_from59==Mi*B59
    assert hf[-1]==ff[-1]==[1]*22+[b]
    assert row70['entry']==45 and row70['profile']=='default' and row70['original_sites']==[]
    assert row70['euler']==2 and row70['relative_free_rank']==0
    expected=[dict(free=1,torsion=[]),dict(free=0,torsion=[]),dict(free=0,torsion=[b]),dict(free=0,torsion=[b]),dict(free=0,torsion=[]),dict(free=0,torsion=[]),dict(free=1,torsion=[])]
    assert row70['homology']==expected
    fp=row70['fundamental_group']
    assert fp['fibre_generators']==['e1','e2','delta','gamma'] and fp['fibre_abelian'] is True
    assert fp['base_generators']==['t'+str(i) for i in range(6)] and fp['conjugation_matrices']==[x.tolist() for x in As]
    assert fp['base_product']=='1' and fp['finite_power_relations']==[dict(site=0,m=1,v=list(map(int,v)))]
    assert fp['unchanged_caps']==[dict(site=i+1,killed_vectors=lc['pi1_kernel'],base_loop_killed=True) for i,lc in enumerate(row70['local'])]
    assert fp['vertical_normal_closure']==S.eye(4)[:,:3].tolist() and fp['vertical_quotient']==dict(free=0,torsion=[])
    vf=smith(S.Matrix.hstack(*vertical)[:3,:]);assert vf[-1]==[1,1,1]
    assert row70['boundary_marking']=='Use the marking in (20.17), with no extra affine boundary translations and with ordinary clutch e in the base-circle direction.'
    d0=row70['chosen_I8_vertical_correction'];C8=S.zeros(8)
    for i in range(8):C8[i,i]-=2;C8[i,(i-1)%8]+=1;C8[i,(i+1)%8]+=1
    raw_d=S.Matrix(d0['vertical_coefficients']);physical70=S.Matrix([raw_d[-i%8] for i in range(8)])
    physical59=S.Matrix(row59['vertical']['d']);difference=physical70-physical59
    sigma=mat(row59['vertical']['S']);assert sigma*difference==difference
    assert d0['kind']=='I8' and (d0['p'],d0['q'])==(3*a%8,3*b%8) and d0['exists']
    mp=S.eye(8)[:,3*a%8]-S.eye(8)[:,0]
    assert d0['initial_multidegree']==list(map(int,mp)) and d0['twisted_multidegree']==list(map(int,mp+C8*raw_d))
    KK=S.Matrix.hstack(*map(S.Matrix,d0['all_correction_kernel_columns']));assert all(d==1 for d in smith(KK)[-1]) and KK.cols==(8 if b%8==0 else __import__('math').gcd(8,3*b))
    assert all(difference[i]==difference[(i-3*b)%8] for i in range(8)) and difference[0]==-1
    result=dict(a=a,b=b,zero=zero,e=e,shape70=list(B70.shape),shape59=list(B59.shape),labels70=labels,K70=sparse(Ko),K70_inverse=sparse(Koi),graph_change=sparse(graph_change),graph_basis_change=sparse(Q),graph_basis_inverse=sparse(Qi),central_shift=sparse(shift),marked_generator_map=sparse(M),marked_generator_inverse=sparse(Mi),relation_preimages59=sparse(to59_from70),relation_preimages70=sparse(to70_from59),local_maps=local_maps,smith70=factor_record(hf),smith_diagonal=hf[-1],physical_D70=list(map(int,physical70)),physical_D59=list(map(int,physical59)),invariant_difference=list(map(int,difference)),meridian_shear=int(difference[0]),mumford_row=row70)
    results.append(result)
    emit('EXACT_PRESENTATION_COMPARISON',result)
    print('PASS_ROW',a,b,zero,e,'70=59+6_zero+5_cusp_redundancies','M_and_inverse_integral','both_relation_preimages_verified',flush=True)
out=LANE/'02LS_relation_maps.json'
out.write_text(json.dumps(results,indent=2)+'\n', encoding="utf-8", newline="\n")
print('DATA',out.relative_to(W),'SHA256',sha256(out.read_bytes()).hexdigest(),flush=True)
print('PASS all 16 pairs of presentations, the marked generator maps and both integral relation-lattice inclusions.',flush=True)
print('COMPLETE',datetime.now(timezone.utc).isoformat(),flush=True)
