#!/usr/bin/env python3
"""Two integral presentations of the four families in Theorem 14.4.

The matrices from manifolds_semistable.py are supplied in
manifolds_semistable.json. Compare the orders of the graph blocks, check the
change of basis and its inverse, and count the parameters of that program.
Run manifolds_semistable.py to compute the Smith forms themselves.
"""
from datetime import datetime,timezone
from hashlib import sha256
from itertools import combinations
from math import gcd
from pathlib import Path

import json
import sympy as S

HERE=Path(__file__).resolve().parent
BASE=HERE.parent/'computations/inputs'
RAW=[('code/manifolds_semistable.py','38356600a9684198c42dd71a6f69065def04e429635ccc43cf509b840f1b03c1'),
     ('computations/inputs/manifolds_semistable.json','44c95103bbae48ec694d70a706e955d2dbab11d059dd1267e287873f50a2463b')]


def primary_bytes(rel,digest):
    p=HERE.parent/rel
    data=p.read_bytes()
    assert sha256(data).hexdigest()==digest
    print('SHA256',digest,rel)
    return data


def serial(obj):
    if isinstance(obj,S.MatrixBase):return [[int(v) for v in r] for r in obj.tolist()]
    if isinstance(obj,dict):return {k:serial(v) for k,v in obj.items()}
    if isinstance(obj,list):return [serial(v) for v in obj]
    return obj


def main():
    print('Comparison of graph bases started',datetime.now(timezone.utc).isoformat())
    primary_bytes(*RAW[0])
    reduced_first=json.loads(primary_bytes(*RAW[1]))
    smooth_first=json.loads((BASE/'02KN_linear_maps.json').read_text(encoding='utf-8'))
    inputs=json.loads((BASE/'02KN_marked_inputs.json').read_text(encoding='utf-8'))['rows']
    assert len(reduced_first)==len(smooth_first['rows'])==len(inputs)==4
    records=[];total=zero=0
    m,n,a,b,c=S.symbols('m n a b c',integer=True)
    M=lambda v:S.Matrix(v)
    for reduced,smooth,raw in zip(reduced_first,smooth_first['rows'],inputs):
        p=smooth['P']
        assert reduced['entry']==smooth['OS'] and reduced['P']==p
        assert reduced['types']==raw['fibers']
        assert reduced['A']==smooth['matrices']
        assert reduced['omega']==smooth['omega']
        for aa,gg,pc,qc in zip(raw['elliptic_matrices'],raw['generator_section_cocycle'],
                               reduced['P_components'],reduced['Q_components']):
            N=M(aa)-S.eye(2)
            order=gcd(*(int(v) for v in N))
            col=next(N[:,i] for i in range(2) if N[:,i]!=S.zeros(2,1))
            primitive=col/gcd(*(int(v) for v in col))
            first=next(i for i in range(2) if primitive[i])
            if primitive[first]<0:primitive=-primitive
            coeff=S.Rational(gg[first],primitive[first])
            assert coeff.q==1 and M(gg)==coeff*primitive
            assert pc==([int(p*coeff)%order] if order>1 else [])
            assert qc==([int(coeff)%order] if order>1 else [])
            assert all(v==0 for v in pc)
        T=[M(x) for x in smooth['matrices']]
        D=S.Matrix.hstack(*(x-S.eye(4) for x in T[:5]))
        j5=-S.Matrix.vstack(T[1]*T[2]*T[3]*T[4],T[2]*T[3]*T[4],
                           T[3]*T[4],T[4],S.eye(4))
        assert D*j5==S.eye(4)-T[5].inv()
        Ko,Lo,Bo=(M(reduced[k]) for k in ['primitive_fixed_sweeps','left_inverse','unchanged_normals'])
        W=M(reduced['graph_kernel'])
        assert D*W==S.zeros(4,17) and W.rank()==17
        Kn=M(smooth['graph_K'])
        Ln=M(smooth['graph_complete_inverse'])[3:,:]
        assert abs((Ln*W).det())==1
        assert Lo*Ko==Ln*Kn==S.eye(17)
        assert D*Ko==D*Kn==S.zeros(4,17)
        # The linear maps place the three smooth generators first.
        # The semistable program places the fourteen reduced generators first.
        Q=Lo[:14,:]*Kn[:,3:]
        Qi=Q.inv()
        assert abs(Q.det())==1 and all(v.q==1 for v in Qi)
        assert Bo*Q==Kn[:,3:]
        A=Ln*Ko;Ai=Lo*Kn
        assert A*Ai==Ai*A==S.eye(17)
        assert Kn*A==Ko and Ko*Ai==Kn
        j0=S.zeros(20,4);j0[:4,:]=S.eye(4)
        J=S.Matrix([[1,0,0,0],[0,1,0,0],[0,0,0,1]])
        assert M(reduced['J'])==J and M(reduced['projection'])*j0==J
        assert M(reduced['projection'])*Ko==S.zeros(3,14).row_join(S.eye(3))
        assert (Lo*j0)[14:,:]==J and (Ln*j0)[:3,:]==J
        assert A*Lo*j0==Ln*j0
        form=S.zeros(4);form[0,1]=p;form[1,0]=-p
        form[2,3]=-1;form[3,2]=1
        v=S.Matrix([a,b,c,n])
        fibre=-(form*v).T
        logs_reduced=S.zeros(18,5);logs_reduced[0,:4]=fibre
        logs_reduced[1:,:4]=m*Lo*j0;logs_reduced[1:,4]=Lo*j0*v
        normals_reduced=S.zeros(18,14);normals_reduced[1:15,:]=S.eye(14)
        F_reduced=normals_reduced.row_join(logs_reduced)
        logs_smooth=S.zeros(18,5);logs_smooth[0,:4]=fibre
        logs_smooth[1:,:4]=m*Ln*j0;logs_smooth[1:,4]=Ln*j0*v
        normals_smooth=S.zeros(18,14);normals_smooth[4:,:]=S.eye(14)
        F_smooth=logs_smooth.row_join(normals_smooth)
        target=S.diag(1,A);target_inverse=S.diag(1,Ai)
        source=S.zeros(19);source[:14,5:]=Q;source[14:,:5]=S.eye(5)
        source_inverse=source.inv()
        assert target*target_inverse==S.eye(18)
        assert source*source_inverse==source_inverse*source==S.eye(19)
        assert target*F_reduced*source==F_smooth
        R=S.Matrix([[-p*b,p*a,n,-c,0],[m,0,0,0,a],[0,m,0,0,b],[0,0,0,m,n]])
        assert reduced['C']==str(R) and logs_smooth[:4,:]==R
        minors=[str(S.factor(R[:,ii].det())) for ii in combinations(range(5),4)]
        assert reduced['maximal_minors']==minors
        count=nzero=0
        for mm in range(1,13):
            for nn in (-7,-2,-1,0,1,2,7):
                for aa,bb,cc in [(0,0,0),(1,0,0),(0,1,0),(0,0,1),(2,3,5),
                                 (3,6,2),(-2,4,3),(2,4,1),(1,1,4)]:
                    if gcd(mm,aa,bb,cc,nn)!=1:continue
                    count+=1;nzero+=int(nn==0)
        assert count==reduced['full_smith_cases'] and nzero==reduced['zero_cases']
        total+=count;zero+=nzero
        # The smooth-first local bases have \(\delta\) as their third column.
        for loc in smooth['local'].values():assert M(loc['H'])[:,2]==S.eye(4)[:,2]
        sec=smooth['section'];rel=M(sec['section_relation']);cob=M(sec['coboundary'])
        K,L=M(sec['relation_kernel']),M(sec['relation_kernel_inverse'])
        quotient,section=M(sec['quotient_map']),M(sec['quotient_section_local'])
        assert rel*K==S.zeros(2,3) and L*K==S.eye(3) and K*L*cob==cob
        assert quotient*cob==S.zeros(1,2) and quotient*section==S.ones(1,1)
        # Every relation/coboundary inclusion is primitive in the displayed bases.
        U,V=M(sec['coboundary_target_change']),M(sec['coboundary_source_change'])
        diag=U*L*cob*V
        assert diag==S.Matrix([[1,0],[0,1],[0,0]])
        assert abs(U.det())==abs(V.det())==1
        print('OS',reduced['entry'],': 17-dimensional graph'
              ' isomorphism and 18x19 target/source maps hold symbolically for all m,n,a,b,c.')
        print('  Local component residues',reduced['Q_components'],'; parameter counts',count,nzero)
        print('  Full peripheral identity D j5 = I - T5^-1 checked, including non-fixed columns.')
        records.append(dict(OS=reduced['entry'],reduced_source_map=Q,reduced_source_inverse=Qi,
                            graph_coordinate_map=A,graph_coordinate_inverse=Ai,
                            full_target=target,full_target_inverse=target_inverse,
                            full_source=source,full_source_inverse=source_inverse))
    assert (total,zero)==(2924,388)
    print('All',total,'semistable parameters counted, including',zero,'with n=0.')
    (HERE/'02KN_comparison_maps.json').write_text(json.dumps(serial(records),indent=2)+'\n',encoding='utf-8',newline='\n')
    print('Saved coordinate maps and their inverses.')
    print('Comparison of graph bases completed',datetime.now(timezone.utc).isoformat())


if __name__=='__main__':main()
