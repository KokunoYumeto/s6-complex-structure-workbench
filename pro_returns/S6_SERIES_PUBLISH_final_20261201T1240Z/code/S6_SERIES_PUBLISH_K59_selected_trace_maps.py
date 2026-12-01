#!/usr/bin/env python3
"""Exact formal identities for K59's selected update and full trace kernels."""
from pathlib import Path
import argparse
import hashlib
import json
import sympy as S

ROOT=next(p for p in [*Path(__file__).resolve().parents,Path.cwd()] if (p/'S6_SERIES_PUBLISH_IV.tex').exists())
A=ROOT/'agents/continuation14_root_K59';P='S6_SERIES_PUBLISH_K59_selected_trace_'
EXPECTED='2a344a641b68def4225b41c297ede50efabc6bd0b813180c25f5c6adb95187ca'

def main(out):
    raw=(A/(P+'receiving.tex')).read_bytes()
    assert hashlib.sha256(raw).hexdigest()==EXPECTED and len(raw.splitlines())==330
    checks=[]
    def equal(name,actual,expected):
        values=list(actual-expected) if isinstance(actual,S.MatrixBase) else [actual-expected]
        assert all(S.cancel(x)==0 for x in values),name
        checks.append(name)
    add=S.eye(4);add[0,3]=6;remove=S.eye(4);remove[0,3]=-6
    flop=S.Matrix([[0,-1,0,0],[1,2,0,0],[0,1,1,0],[0,0,0,1]])
    reset=S.Matrix([[0,1,0,0],[1,0,0,0],[0,0,1,0],[0,0,0,1]])
    full=S.Matrix([[1,2,0,0],[0,-1,0,0],[0,1,1,0],[0,0,0,1]])
    equal('ordinary/native inverse left',add*remove,S.eye(4))
    equal('ordinary/native inverse right',remove*add,S.eye(4))
    equal('full directed flop/reset with both cylinder maps',add*reset*flop*remove,full)
    equal('ordinary triple inverse including central coordinate',full*full,S.eye(4))
    frame=S.Matrix([[-1,-1,0],[-1,1,0],[0,0,1]])
    inverse=S.Matrix([[-S.Rational(1,2),-S.Rational(1,2),0],[-S.Rational(1,2),S.Rational(1,2),0],[0,0,1]])
    selected=S.Matrix([[1,0,0],[2,-1,0],[-S.Rational(1,2),S.Rational(1,2),1]])
    equal('full selected frame inverse left',frame*inverse,S.eye(3))
    equal('full selected frame inverse right',inverse*frame,S.eye(3))
    equal('selected diagonal/derivative/return conjugation',frame*full[:3,:3]*inverse,selected)
    equal('selected parity-map inverse',selected*selected,S.eye(3))
    m,n,s=S.symbols('m n s',integer=True)
    point=frame*S.Matrix([m,n,s])
    equal('parity difference is twice the native right integer',point[1]-point[0],2*n)
    equal('selected integral increment',((selected*point)[2]-point[2]),n)
    weights=S.symbols('w0:3',nonzero=True)
    I=S.symbols('I0:3');W=S.symbols('W0:3');a,b=S.symbols('a b')
    r=S.Matrix([1/w for w in weights]);D=S.diag(*[I[j]/weights[j] for j in range(3)])
    basis=S.eye(3)
    for selected_index in range(3):
        c=weights[selected_index]**2*a-weights[selected_index]*I[selected_index]
        e=weights[selected_index]*(2*a-b)-W[selected_index]
        V=D+c*r*r.T;delta=S.Matrix([(W[j]+e)/weights[j] for j in range(3)])
        equal(f'nonzero target{selected_index} symmetry',V,V.T)
        equal(f'nonzero target{selected_index} selected diagonal',V[selected_index,selected_index],a)
        equal(f'nonzero target{selected_index} selected derivative',delta[selected_index],2*a-b)
        for j,k in [(1,0),(2,0),(2,1)]:
            h=weights[j]*basis[:,j]-weights[k]*basis[:,k]
            equal(f'nonzero target{selected_index} complete prism{j}{k}',V*h,I[j]*basis[:,j]-I[k]*basis[:,k])
            equal(f'nonzero target{selected_index} derivative prism{j}{k}',
                  weights[j]*delta[j]-weights[k]*delta[k],W[j]-W[k])
            equal(f'nonzero target{selected_index} matrix kernel{j}{k}',r*r.T*h,S.zeros(3,1))
        equal(f'nonzero target{selected_index} inverse c evaluation',
              (V[selected_index,selected_index]-I[selected_index]/weights[selected_index])*weights[selected_index]**2,c)
        equal(f'nonzero target{selected_index} inverse e evaluation',
              weights[selected_index]*delta[selected_index]-W[selected_index],e)
        equal(f'nonzero target{selected_index} kernel evaluation determinant',
              S.diag(r[selected_index]**2,r[selected_index]).det(),1/weights[selected_index]**3)
    u00,u11,u22,u01,u02,u12,d0,d1,d2=S.symbols('u00 u11 u22 u01 u02 u12 d0 d1 d2')
    variables=[u00,u11,u22,u01,u02,u12,d0,d1,d2]
    unknown=S.Matrix([[u00,u01,u02],[u01,u11,u12],[u02,u12,u22]])
    unknown_delta=S.Matrix([d0,d1,d2])
    alpha,beta=S.symbols('alpha beta')
    for zero in range(3):
        nonzero=[j for j in range(3) if j!=zero]
        for sign in [-1,1]:
            w=[S.Integer(0)]*3;w[nonzero[0]]=S.Integer(sign);w[nonzero[1]]=S.Integer(-sign)
            V=S.zeros(3);delta=S.zeros(3,1);V[zero,zero]=alpha;delta[zero]=beta
            for j in nonzero:
                V[j,j]=I[j]/w[j];V[zero,j]=V[j,zero]=-I[zero]/w[j]
                delta[j]=(W[j]-W[zero])/w[j]
            equations=[]
            for j in [1,2]:
                h=w[j]*basis[:,j]-w[0]*basis[:,0]
                equal(f'zero{zero} sign{sign} complete prism{j}',V*h,I[j]*basis[:,j]-I[0]*basis[:,0])
                equal(f'zero{zero} sign{sign} derivative prism{j}',w[j]*delta[j]-w[0]*delta[0],W[j]-W[0])
                equations.extend(unknown*h)
                equations.append(w[j]*unknown_delta[j]-w[0]*unknown_delta[0])
            matrix,_=S.linear_eq_to_matrix(equations,variables)
            assert matrix.rank()==7
            checks.append(f'zero{zero} sign{sign} full homogeneous rank seven')
            free_matrix=basis[:,zero]*basis[:,zero].T
            free_column=basis[:,zero]
            for target in range(3):
                evaluations=S.diag(free_matrix[target,target],free_column[target])
                expected=S.eye(2) if target==zero else S.zeros(2)
                equal(f'zero{zero} sign{sign} target{target} two kernel evaluations',evaluations,expected)
    result=dict(result='PASS',count=len(checks),checks=checks,source_sha256=EXPECTED,source_lines=330,
        scope='Exact formal affine, parity, complete trace-prism and kernel-evaluation identities. Six zero-weight sign/location cases exhaust the primitive zero-weight pattern. The geometric family, full collar maps, relative isotopies, cap and initial physical return are supplied by the written proofs; this checker supplies no geometric, original-program or independent credit.')
    out.mkdir(parents=True,exist_ok=True)
    (out/(P+'maps.json')).write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(result='PASS',count=len(checks),source_sha256=EXPECTED,source_lines=330,
        exact_zero_weight_cases=6,geometric_credit=False),sort_keys=True))

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--out-dir',type=Path,default=A)
    main(p.parse_args().out_dir)
