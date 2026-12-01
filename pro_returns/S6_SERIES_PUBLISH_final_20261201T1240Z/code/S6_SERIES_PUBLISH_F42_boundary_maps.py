#!/usr/bin/env python3
"""Exact six-sector source/boundary and additive cap maps for F42.

The NS mathematical body and six-case boundary body come from the exact
user-listed pinned primitive_source_translation.py and ordinary_additive_boundary.py.
The integer_chain functions are literal. No historical output identity or
new source-construction credit is inferred. This entrypoint has no source
editing, admission, log-append, scheduling or network operation.
"""
from pathlib import Path
from math import prod
import argparse
import json
import sympy as sp
import sympy as S
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.matrices import DomainMatrix
from sympy.polys.matrices.normalforms import smith_normal_decomp
from sympy.polys.domains import ZZ

ROOT=Path(__file__).resolve().parents[1]

def dec(M):
    D,U,V=smith_normal_decomp(DomainMatrix.from_Matrix(M).convert_to(ZZ))
    D,U,V=[x.to_Matrix() for x in (D,U,V)]
    assert D==U*M*V
    return D,U,V

def ints(M):
    assert all(x.q==1 for x in M)
    return [[int(x) for x in row] for row in M.tolist()]

def hom(d,up):
    assert d*up==S.zeros(d.rows,up.cols)
    D,U,V=dec(d);r=d.rank();K=V[:,r:]
    relation=(V.inv()*up)[r:,:]
    assert K*relation==up
    E,L,R=dec(relation);rr=relation.rank()
    inds=[i for i in range(K.cols) if i>=rr or abs(E[i,i])!=1]
    orders=[0 if i>=rr else abs(int(E[i,i])) for i in inds]
    reps=K*L.inv()[:,inds]
    project=(L*V.inv()[r:,:])[inds,:]
    assert project*reps==S.eye(len(inds))
    return orders,reps,project

def cone(ds,fs,dimensions):
    dims={j:dimensions.get(j,0)+dimensions.get(j-1,0) for j in range(7)}
    out={}
    for j in range(1,7):
        top=ds.get(j,S.zeros(dimensions.get(j-1,0),dimensions.get(j,0))).row_join(
            fs.get(j-1,S.zeros(0))-S.eye(dimensions.get(j-1,0)))
        bottom=S.zeros(dimensions.get(j-2,0),dimensions.get(j,0)).row_join(
            -ds.get(j-1,S.zeros(dimensions.get(j-2,0),dimensions.get(j-1,0))))
        out[j]=top.col_join(bottom)
        assert out[j].shape==(dims[j-1],dims[j])
    for j in range(2,7):
        assert out[j-1]*out[j]==S.zeros(dims[j-2],dims[j])
    return out,dims


def source_inputs():
    CASES=[
        (45,8,[(8,3)],4),
        (47,14,[(7,2),(2,1)],3),
        (55,20,[(5,2),(4,1)],3),
        (56,30,[(5,1),(3,1),(2,1)],2),
    ]
    PROFILES={
    45:['I8+4I1','I8+II+2I1'],
    47:['I7+I2+3I1','I7+I2+II+I1','I7+III+2I1'],
    55:['I5+I4+3I1','I5+I4+II+I1'],
    56:['I5+I3+I2+2I1','I5+I3+III+I1','I5+IV+I2+I1'],
    }

    def integer_matrix(A):
        assert all(v.q==1 for v in A)
        return [[int(v) for v in row] for row in A.tolist()]

    def cartan(n):
        return sp.Matrix(n,n,lambda i,j:2 if i==j else -1 if abs(i-j)==1 else 0)

    outputs=[]
    for row,d,components,nodal in CASES:
        assert sum(N-1 for N,k in components)==7
        assert prod(N for N,k in components)==d
        names=['O','F']
        blocks=[]
        for number,(N,k) in enumerate(components):
            start=len(names)
            names += [f'I{N}_{number}_C{j}' for j in range(1,N)]
            blocks.append((N,k,start))
        names += ['G']
        rank=len(names)
        assert rank==10
        eye=sp.eye(rank)
        O,F,G=eye[:,0],eye[:,1],eye[:,-1]
        gram=sp.zeros(rank)
        gram[0,0]=gram[-1,-1]=-1
        gram[0,1]=gram[1,0]=gram[-1,1]=gram[1,-1]=1
        corrections={}
        for N,k,start in blocks:
            C=cartan(N-1)
            gram[start:start+N-1,start:start+N-1]=-C
            gram[-1,start+k-1]=gram[start+k-1,-1]=1
            corrections[N,start]=C.inv()
        assert gram.det()==-1
        height=sp.Rational(1,d)
        def correction(n):
            ans=sp.zeros(rank,1)
            local=sp.Rational(0)
            for N,k,start in blocks:
                j=n*k%N
                if j:
                    coeff=corrections[N,start][:,j-1]
                    ans[start:start+N-1,0]=coeff
                    local+=sp.Rational(j*(N-j),N)
            return ans,local
        corr1,loc1=correction(1)
        assert loc1==2-height
        phi=G-O-F+corr1
        assert (phi.T*gram*phi)[0]==-height
        def section(n):
            corr,loc=correction(n)
            intersection=(n*n*height-2+loc)/2
            assert intersection.q==1 and intersection>=0
            P=O+(intersection+1)*F+n*phi-corr
            integer_matrix(P)
            assert (P.T*gram*P)[0]==-1
            assert (P.T*gram*O)[0]==intersection
            return P,int(intersection)
        P2,intersection2=section(2)
        T=sp.zeros(rank)
        T[:,0]=G
        T[:,1]=F
        T[:,-1]=P2
        for N,k,start in blocks:
            for j in range(1,N):
                target=(j+k)%N
                T[:,start+j-1]=(eye[:,start+target-1] if target else
                                F-sum((eye[:,start+r-1] for r in range(1,N)),sp.zeros(rank,1)))
        integer_matrix(T)
        assert T.T*gram*T==gram
        assert abs(T.det())==1
        Pd,POd=section(d)
        M=Pd-O
        assert T*M-M==F
        assert (M.T*gram*M)[0]==-d
        assert POd==(d-2)//2
        Ti=T.inv()
        A=T-sp.eye(rank)
        S=smith_normal_form(A,domain=ZZ)
        smith=[abs(int(S[i,i])) for i in range(rank)]
        assert smith==[1]*9+[0]
        null=A.nullspace()
        assert null==[F]
        assert (F.T*gram*O)[0]==1

        # Fully reduced component/section presentation after G=O and all
        # components in each translated cycle are identified.
        relations=sp.zeros(len(blocks)+1)
        for i,(N,k,start) in enumerate(blocks):
            relations[i,0]=-1
            relations[i,i+1]=N
        relations[-1,0]=intersection2-1
        corr2,_=correction(2)
        for i,(N,k,start) in enumerate(blocks):
            relations[-1,i+1]=sum((2*corr1-corr2)[start+j,0] for j in range(N-1))
        integer_matrix(relations)
        assert abs(relations.det())==1
        schur=relations[-1,0]+sum(sp.Rational(relations[-1,i+1],N)
                                for i,(N,k,start) in enumerate(blocks))
        assert schur==height
        # The exact root reflection in G-O turns the actual translation
        # into an automorphism fixing O and F.  Export its E8 restriction;
        # no realization by a chosen local Dehn twist is assumed here.
        r=G-O
        assert (r.T*gram*r)[0]==-2
        reflection=sp.eye(rank)+r*(r.T*gram)
        K=reflection*T
        assert K*O==O and K*F==F
        basis_change=sp.Matrix.hstack(O,F,*[eye[:,j] for j in range(2,9)],G-O-F)
        reduced_K=basis_change.inv()*K*basis_change
        KE8=reduced_K[2:,2:]
        assert reduced_K[:2,2:]==sp.zeros(2,8)
        charE8=sp.factor(KE8.charpoly().as_expr())
        outputs.append(dict(row=row,height=str(height),denominator=d,
                            source_fibres=[f'I{N}' for N,k in components]+['I1']*nodal,
                            all_profiles=PROFILES[row],
                            basis=names,gram=integer_matrix(gram),
                            translation_pushforward=integer_matrix(T),
                            translation_minus_identity=integer_matrix(A),
                            actual_suspension_translation=integer_matrix(Ti),
                            actual_wang_d3=integer_matrix(Ti-sp.eye(rank)),
                            smith=smith,kernel_basis=integer_matrix(F),
                            section_2G=integer_matrix(P2),intersection_2G_O=intersection2,
                            line_section_dG=integer_matrix(Pd),line_divisor_class=integer_matrix(M),
                            line_square=-d,line_section_intersection_O=POd,
                            page_chi=1,page_signature=-8,Jin_integer=1-d//2,Theta7_class=(1-d//2)%28,
                            reduced_relations=integer_matrix(relations),
                            reduced_determinant=int(relations.det()),
                            reduced_schur_complement=str(schur),
                            reflection_G_minus_O=integer_matrix(reflection),
                            reflection_times_translation_E8=integer_matrix(KE8),
                            E8_characteristic_polynomial=str(charE8),
                            E8_det_minus_identity=int((KE8-sp.eye(8)).det()),
                            cokernel='Z generated by [O]',kernel='Z generated by F',
                            assertions_passed=True))

    result=dict(all_pass=True,cases=outputs,
                scope='Exact integral source NS action. Filled orbit/threefold homology requires its actual gluing computation.')
    return result


def boundary_maps(inputs):
    data = {x['row']: x for x in inputs['cases']}
    outputs = []
    for row, p, block, kind in [(47, 2, 1, 'III'), (56, 2, 2, 'III'),
                                (56, 3, 1, 'IV')]:
        a = data[row]
        gram = S.Matrix(a['gram'])
        T0 = S.Matrix(a['actual_suspension_translation'])
        eye = S.eye(10)
        F = eye[:, 1]
        ri = [i for i, name in enumerate(a['basis'])
              if name.startswith(f'I{p}_{block}_C')]
        roots = eye[:, ri]
        L = S.Matrix.hstack(F-sum((roots[:, j] for j in range(p-1)),
                                 S.zeros(10, 1)), roots)
        Lleft = (L.T*L).inv()*L.T
        for b in [1, p]:
            T = T0**b
            Pc = Lleft*T*L
            assert L*Pc == T*L
            assert Pc.T*Pc == S.eye(p)
            pdims = {0: 1, 1: p, 2: 10, 3: 1, 4: 1}
            pd = {1: S.zeros(1, p), 2: L.T*gram, 3: S.zeros(10, 1),
                  4: S.ones(1, 1), 5: S.zeros(1, 0)}
            pf = {0: S.eye(1), 1: Pc.inv().T, 2: T,
                  3: S.eye(1), 4: S.eye(1)}
            wd, wdims = cone(pd, pf, pdims)
            WH = {j: hom(wd[j], wd[j+1]) for j in range(1, 5)}
            ndims = {0: 1, 1: p, 2: p, 3: 1}
            nd = {1: S.zeros(1, p), 2: L.T*gram*L,
                  3: S.zeros(p, 1), 4: S.zeros(1, 0)}
            nf = {0: S.eye(1), 1: Pc.inv().T, 2: Pc, 3: S.eye(1)}
            ed, edims = cone(nd, nf, ndims)
            EH = {j: hom(ed[j], ed[j+1]) for j in range(1, 5)}
            inc = {0: S.eye(1), 1: S.eye(p), 2: L,
                   3: S.eye(1), 4: S.zeros(1, 0)}
            iw = {j: S.diag(inc.get(j, S.zeros(pdims.get(j, 0), ndims.get(j, 0))),
                            inc.get(j-1, S.zeros(pdims.get(j-1, 0), ndims.get(j-1, 0))))
                  for j in range(1, 5)}
            for j in range(2, 5):
                assert wd[j]*iw[j] == iw[j-1]*ed[j]
            maps = {j: WH[j][2]*iw[j]*EH[j][1] for j in range(1, 5)}
            fibre = EH[2][2]*S.ones(p, 1).col_join(S.zeros(p, 1))
            Lcycle = EH[3][2]*S.Matrix([1]+[0]*p)
            # A source fibre traced in the actual suspension direction.
            Fgamma = EH[3][2]*S.Matrix([0]+[1]*p)
            record = dict(row=row, kind=kind, b=b, line_multiple=a['denominator']//b,
                          source_gram=ints(gram), component_columns=ints(L),
                          translation=ints(T), component_permutation=ints(Pc),
                          source_differentials={str(j): ints(x) for j, x in pd.items()},
                          boundary_differentials={str(j): ints(x) for j, x in nd.items()},
                          exterior_cone={str(j): ints(x) for j, x in wd.items()},
                          boundary_cone={str(j): ints(x) for j, x in ed.items()},
                          exterior_homology={str(j): WH[j][0] for j in WH},
                          boundary_homology={str(j): EH[j][0] for j in EH},
                          boundary_representatives={str(j): ints(EH[j][1]) for j in EH},
                          exterior_representatives={str(j): ints(WH[j][1]) for j in WH},
                          boundary_maps={str(j): ints(maps[j]) for j in maps},
                          boundary_F=ints(fibre), exterior_F=ints(maps[2]*fibre),
                          boundary_L=ints(Lcycle), boundary_Fgamma=ints(Fgamma))
            outputs.append(record)
            print(f'OS{row} {kind}: b={b}, a={a["denominator"]//b}')
            print(' H(W)=',record['exterior_homology'],'H(E)=',record['boundary_homology'])
            print(' H2 map=',record['boundary_maps']['2'],'F=',record['boundary_F'])
            print(' H3 map=',record['boundary_maps']['3'],
                  'L=',record['boundary_L'],'Fgamma=',record['boundary_Fgamma'])

    return outputs


def finite_cap_maps():
    m,n,kappa=S.symbols('m n kappa',integer=True)
    D2=S.Matrix([[0,1],[-1,-kappa]]);D2i=S.Matrix([[-kappa,-1],[1,0]])
    assert D2*D2i==D2i*D2==S.eye(2)
    D13=S.Matrix([[0,1],[n,-m]]);U=S.Matrix([[1,0],[m,1]]);V=S.Matrix([[0,1],[1,0]])
    assert U*D13*V==S.diag(1,n) and U.det()==1 and V.det()==-1
    weighted=[]
    for p,a,eps in [(2,7,-1),(2,15,-1),(3,10,-2)]:
        ei=pow(eps,-1,p)
        # Forward (eta,y,z)->(eps*eta-a*y+eps*z modp,z,-y-kappa*z).
        C=S.Matrix([[eps,-a,eps],[0,0,1],[0,-1,-kappa]])
        Ci=S.Matrix([[ei,-ei*a*kappa-1,-ei*a],[0,-kappa,-1],[0,1,0]])
        for residual in [Ci*C-S.eye(3),C*Ci-S.eye(3)]:
            assert residual[1:,:]==S.zeros(2,3)
            assert all(S.Poly(x,kappa).all_coeffs()==[0] or all(int(c)%p==0 for c in S.Poly(x,kappa).all_coeffs()) for x in residual[:1,:])
        weighted.append({'p':p,'a':a,'torsion_unit':eps,'torsion_unit_inverse_mod_p':ei,'forward_matrix':C.tolist(),'inverse_matrix':Ci.tolist(),'domain':'First coordinate is Z/p; remaining two are Z. Every kappa is retained.'})
    deck=[]
    for order,p,E,exponents in [(4,2,S.Matrix([[0,-1],[1,0]]),[1,3]),(3,3,S.Matrix([[0,-1],[1,-1]]),[1,2])]:
        assert E**order==S.eye(2) and abs((E-S.eye(2)).det())==p
        rows=[]
        for u in exponents:
            F=sum((E**j for j in range(u)),S.zeros(2))
            assert (E-S.eye(2))*F==E**u-S.eye(2) and abs(F.det())==1 and F*F.inv()==S.eye(2)
            rows.append({'u_mod_order':u,'factor':F.tolist(),'inverse':F.inv().tolist()})
        deck.append({'order':order,'p':p,'E':E.tolist(),'connecting_inverse':(E-S.eye(2)).inv().tolist(),'unit_factors':rows,'connecting_map':'[v] -> [(E-I)v]; inverse [lambda] -> [(E-I)^-1 lambda] modulo the integral elliptic lattice'})
    def blowdown(Q,index):
        keep=[j for j in range(Q.rows) if j!=index]
        assert Q[index,index]==-1
        columns=[]
        for j in keep:
            v=S.eye(Q.rows)[:,j]+Q[index,j]*S.eye(Q.rows)[:,index]
            assert (Q[index,:]*v)[0]==0;columns.append(v)
        P=S.Matrix.hstack(*columns);R=S.eye(Q.rows)[keep,:]
        assert R*P==S.eye(len(keep))
        reduced=P.T*Q*P
        assert reduced==Q.extract(keep,keep)+Q.extract(keep,[index])*Q.extract([index],keep)
        return reduced,{'original_intersection':Q.tolist(),'contracted_index':index,'pullback':P.tolist(),'inverse_on_orthogonal_image':R.tolist(),'remaining_intersection':reduced.tolist()}
    III=S.Matrix([[-1,1,1,1],[1,-4,0,0],[1,0,-4,0],[1,0,0,-2]])
    first,a=blowdown(III,0);last,b=blowdown(first,2)
    assert first==S.Matrix([[-3,1,1],[1,-3,1],[1,1,-1]]) and last==S.Matrix([[-2,2],[2,-2]])
    IV=S.Matrix([[-1,1,1,1],[1,-3,0,0],[1,0,-3,0],[1,0,0,-3]])
    last_iv,c=blowdown(IV,0);assert last_iv==S.Matrix([[-2,1,1],[1,-2,1],[1,1,-2]])
    return {'middle_map':D2.tolist(),'middle_inverse':D2i.tolist(),'degree_one_three':D13.tolist(),'unimodular_left':U.tolist(),'unimodular_right':V.tolist(),'reduced_matrix':S.diag(1,n).tolist(),'weighted_middle_maps':weighted,'central_deck_and_torsion_maps':deck,'good_III_contractions':[a,b],'good_IV_contraction':c,'local_source_maps':'Blowup chart w=z*u and its inverse u=w/z on z!=0; invariant quotient (u,z)->(u,q=z^r), r=4 or3, with inverse on the prescribed root sheet; section coefficients contribute z at P and z^-1 at O. Further roots retain the complete base change and its deck characters.'}


def calculate():
    inputs=source_inputs();cases=boundary_maps(inputs)
    expected=[(47,'III',1),(47,'III',2),(56,'III',1),(56,'III',2),(56,'IV',1),(56,'IV',3)]
    assert [(x['row'],x['kind'],x['b']) for x in cases]==expected
    weighted={47:[[-1,-7,-1],[0,0,1]],56:[[-1,-15,-1],[0,0,1]]}
    for x in cases:
        p=2 if x['kind']=='III' else 3
        if x['b']==1:
            assert x['boundary_maps']['2']==[[0,1]] and x['boundary_F']==[[p],[0]]
            assert x['exterior_homology']=={'1':[0],'2':[0],'3':[0],'4':[]}
            assert x['boundary_homology']=={'1':[0,0],'2':[0,0],'3':[0,0],'4':[0]}
        else:
            target=weighted[x['row']] if x['kind']=='III' else [[-2,-10,-2],[0,0,1]]
            assert x['boundary_maps']['2']==target and x['boundary_F']==[[0],[1],[0]]
            assert x['exterior_homology']=={'1':[0],'2':[p,0],'3':[0],'4':[]}
            assert x['boundary_homology']=={'1':[p,0,0],'2':[p,0,0],'3':[0,0],'4':[0]}
        assert x['boundary_maps']['3']==[[0,1]] and x['boundary_L']==[[1],[0]] and x['boundary_Fgamma']==[[0],[1]]
    fields=['row','basis','gram','denominator','actual_suspension_translation','line_divisor_class','translation_pushforward','section_2G']
    return {'scope':'Exact printed NS input construction and six current finite boundary calculations, with full quotient/contraction/torsion maps. Historical output-file identity and historical input-construction credit are not assigned. Original F42 root/norm and one-cap domains remain.','source_inputs':[{k:x[k] for k in fields} for x in inputs['cases'] if x['row'] in [47,56]],'boundary_cases':cases,'finite_cap_maps':finite_cap_maps()}


def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--out',type=Path,default=ROOT/'code/outputs/S6_SERIES_PUBLISH_F42_boundary_maps.json');args=parser.parse_args();data=calculate();args.out.parent.mkdir(parents=True,exist_ok=True);args.out.write_text(json.dumps(data,indent=2,default=str)+'\n')
    print('PASS: all six F42 matrices, homology groups and marked fibre/source traces match the printed values.')
    print('PASS: every kappa retained in explicit middle inverse; integral degree-one/three reduction diag(1,n).')
    print('PASS: full weighted torsion inverse, deck-lattice factor inverses and both additive contraction diagrams.')
    print('SCOPE: current exact printed-input computation; no historical output-file identity or new independent-proof credit.')


if __name__=='__main__':main()
