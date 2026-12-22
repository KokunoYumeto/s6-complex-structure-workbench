#!/usr/bin/env python3
"""Section classes and Poincaré pairings in Theorems 14.2 and 14.4.

Compute the lattice index and change of gauge for eleven section cocycles,
seven in Theorem 14.2 and four in Theorem 14.4. The proofs identify the
pairing with the geometric height.
"""
from pathlib import Path
from datetime import datetime,timezone
import hashlib
import json
import sympy as S

HERE=Path(__file__).resolve().parent
INPUT_ROOT = HERE.parent / 'computations/inputs'
helper=HERE/'tag02KM_section_algebra.py'
assert hashlib.sha256(helper.read_bytes()).hexdigest()=='3ac3f607c05bd12b720543392db30f406fe71f849ecc823517e520a8607c774f'
import tag02KM_section_algebra as K
E=S.eye(4);I=S.eye(2);J=S.Matrix([[0,1],[-1,0]])
k,l,h1,h2,j1,j2=S.symbols('k l h1 h2 j1 j2')
h=S.Matrix([h1,h2]);hh=S.Matrix([j1,j2])

def exact(A,B):
    assert A.shape==B.shape
    assert all(S.cancel(z)==0 for z in A-B)

def pairing(aa,cc,dd):
    total=E
    explicit=S.Integer(0)
    for i,(A,c,d) in enumerate(zip(aa,cc,dd)):
        beta=-c.T*J*A
        z=K.rational_local_solution(A,d)
        explicit-=(beta*z)[0]
        between=I
        for j in range(i+1,len(aa)):
            explicit-=(beta*between*dd[j])[0]
            between=between*aa[j]
        total=total*K.lift(A,c,d,0)
    expected=E.copy();expected[2,3]=-S.expand(explicit)
    exact(total,expected)
    return S.factor(explicit)

def derive(row,label):
    aa=[S.Matrix(x) for x in row['elliptic_matrices']]
    gg=[S.Matrix(x) for x in row['generator_section_cocycle']]
    sec=K.section_generator_check(aa,gg)
    C=S.Matrix(sec['coboundary']);R=S.Matrix(sec['section_relation'])
    N=S.Matrix(sec['relation_kernel_inverse']);Q=S.Matrix(sec['relation_kernel'])
    U=S.Matrix(sec['coboundary_target_change']);V=S.Matrix(sec['coboundary_source_change'])
    gamma=S.Matrix.vstack(*[K.integer_solve(S.Matrix(b),g) for b,g in zip(sec['local_image_bases'],gg)])
    sigma=sec['generator_quotient_coordinate']
    kr=sigma*U[2,:]*N
    hr=V*(U*N*(S.eye(C.rows)-gamma*kr))[:2,:]
    decomposition=S.Matrix.vstack(hr,kr)
    assembly=C.row_join(gamma)
    K.same(decomposition*assembly,S.eye(3))
    K.same(assembly*decomposition*Q,Q)
    K.same(R*assembly,S.zeros(2,3))
    complement=(S.eye(C.rows)-assembly*decomposition)*K.integer_solve(R,S.eye(2),shorten=True)
    K.same(R*complement,S.eye(2));K.same(decomposition*complement,S.zeros(3,2))
    complete=assembly.row_join(complement)
    assert abs(complete.det())==1
    K.same(complete.inv(),S.Matrix.vstack(decomposition,R))
    cc=[k*g+(A-I)*h for A,g in zip(aa,gg)]
    dd=[l*g+(A-I)*hh for A,g in zip(aa,gg)]
    value=pairing(aa,cc,dd)
    denominator=row['P']*row['Q']
    assert S.cancel(value-k*l/denominator)==0
    # Integral changes of elliptic-logarithm lift and generator orientation.
    p,q=row['P'],row['Q']
    gauge=E.copy();gauge[:2,3]=q*h;gauge[2,:2]=-p*h.T*J
    inverse=E.copy();inverse[:2,3]=-q*h;inverse[2,:2]=p*h.T*J
    exact(gauge*inverse,E);exact(inverse*gauge,E)
    for sign in (1,-1):
        flip=S.diag(sign,sign,1,1)
        change=flip*gauge;change_inverse=inverse*flip
        exact(change*change_inverse,E)
        for A,g,w in zip(aa,gg,row['weights']):
            target=K.lift(A,p*g,q*g,w)
            actual=K.lift(A,p*(sign*g+(A-I)*h),q*(sign*g+(A-I)*h),w)
            exact(change_inverse*target*change,actual)
    print(label,'L=Z; c=k*g+d(h) has both integral maps; B(c,c-prime)=k*l/'+str(denominator)+'; both sign/gauge diagrams exact',flush=True)
    return {'case':label,'denominator':denominator,'section':sec,
            'local_generator':gamma.tolist(),'assembly_C_g':assembly.tolist(),
            'decomposition_h_k':decomposition.tolist(),
            'domain_complete_basis':complete.tolist(),
            'domain_complete_inverse':K.integral(complete.inv()).tolist(),
            'symbolic_pairing':str(value),'component_killing_multiple':denominator}

def main():
    print('Section-index calculation started',datetime.now(timezone.utc).isoformat(),flush=True)
    output=[]
    for tag in ('02KM','02KN'):
        path=INPUT_ROOT/(tag+'_marked_inputs.json')
        for row in json.loads(path.read_text(encoding='utf-8'))['rows']:
            label=tag+':'+str(row['row'])+':OS'+str(row['OS'])+':'+row['profile']
            output.append(derive(row,label))
    assert len(output)==11
    (HERE/'02KM_section_index_maps.json').write_text(json.dumps(output,separators=(',',':'),default=int)+'\n', encoding="utf-8", newline="\n")
    print('All eleven section decompositions, pairings and gauge maps agree',datetime.now(timezone.utc).isoformat(),flush=True)

if __name__=='__main__':main()
