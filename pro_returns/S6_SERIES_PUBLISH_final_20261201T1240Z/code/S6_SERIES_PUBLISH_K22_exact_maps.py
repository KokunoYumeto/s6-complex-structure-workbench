#!/usr/bin/env python3
"""Exact checks of K22's printed source, cap, sign and cocycle maps.

This is an exposed comparison. The original programs are pinned byte-for-byte;
their current outputs are inputs here, without identity to missing old JSON.
"""
from pathlib import Path
from itertools import combinations
import ast
import hashlib
import json
import sympy as S

HERE=Path(__file__).resolve()
W=HERE.parent.parent if HERE.parent.name=='code' else HERE.parents[2]
A=W/'agents/continuation14_IV_K22'
ORIGINAL=A/'original_code/part3_fourfold'
checks=[]

def check(name,condition):
    assert bool(condition),name
    checks.append(name)

def zero(name,value):
    if isinstance(value,S.MatrixBase):
        check(name,all(S.simplify(x)==0 for x in value))
    else:check(name,S.simplify(value)==0)

for name,expected in [
 ('primitive_source_translation.py','91f6c4617bf49bc03f37adca59b3e2251082f32e88d488fe07c0d5fcbcc23305'),
 ('primitive_orbit_filling.py','9925054a54491b1f869c4fe2ce9161f22cf671b087663d73a52d038f2ed3f181')]:
    check(name+' pinned bytes',hashlib.sha256((ORIGINAL/name).read_bytes()).hexdigest()==expected)

ns=json.loads((ORIGINAL/'primitive_source_translation.json').read_text())
expected_relations={45:[[-1,8],[-1,9]],47:[[-1,7,0],[-1,0,2],[-1,4,1]],
    55:[[-1,5,0],[-1,0,4],[-1,4,1]],
    56:[[-1,5,0,0],[-1,0,3,0],[-1,0,0,2],[-1,1,1,1]]}
source_summary=[]
for c in ns['cases']:
    row,d=c['row'],c['denominator'];gram=S.Matrix(c['gram'])
    T=S.Matrix(c['translation_pushforward']);M=S.Matrix(c['line_divisor_class'])
    F=S.eye(10)[:,1];O=S.eye(10)[:,0]
    R=S.Matrix(c['reduced_relations'])
    check(f'OS{row} printed presentation',R==S.Matrix(expected_relations[row]))
    check(f'OS{row} presentation inverse integral',all(x.q==1 for x in R.inv()))
    zero(f'OS{row} full inverse',R*R.inv()-S.eye(R.rows))
    zero(f'OS{row} directed line class',T*M-M-F)
    phi=(M-S.Rational(d,2)*F)/d
    zero(f'OS{row} Shioda translation',T*phi-phi-F/d)
    zero(f'OS{row} cone comparison',(T-S.eye(10))*(-T.inv())-(T.inv()-S.eye(10)))
    zero(f'OS{row} cone inverse',(-T.inv())*(-T)-S.eye(10))
    zero(f'OS{row} quotient functional',F.T*gram*(T-S.eye(10)))
    check(f'OS{row} quotient inverse',(F.T*gram*O)[0]==1)
    check(f'OS{row} physical-dual index',c['Jin_integer']==1-d//2 and -c['Jin_integer']==d//2-1)
    source_summary.append(dict(OS=row,d=d,det_Gram=int(gram.det()),
        det_relations=int(R.det()),line_square=int((M.T*gram*M)[0]),
        A_U=c['Jin_integer'],A_M=-c['Jin_integer']))

for N in [2,3,4,5,7,8]:
    cartan=S.Matrix(N-1,N-1,lambda i,j:2 if i==j else -1 if abs(i-j)==1 else 0)
    inverse=S.Matrix(N-1,N-1,lambda i,j:min(i+1,j+1)-S.Rational((i+1)*(j+1),N))
    zero(f'A{N-1} exact inverse',cartan*inverse-S.eye(N-1))

s,v,G,C,t,e=S.symbols('s v Gamma C theta eta')
gamma=lambda vv:S.Matrix([G,C+s+vv])
delta=S.Matrix([0,1])
origin=lambda ss,vv:S.Matrix([-G*ss,-C*ss-ss**2/2-ss*vv])
sigma=lambda vv:S.Matrix([G*vv,C*vv+(vv**2-vv)/2])
Phi=lambda vv:sigma(vv)-origin(s,vv)
Xi=lambda vv,tt:tt*gamma(vv)+tt*(tt-1)/2*delta
zero('ordinary scalar deck',origin(s,v+1)-origin(s,v)+s*delta)
zero('cusp scalar deck',sigma(v+1)-sigma(v)+s*delta-gamma(v))
zero('one source deck',origin(s+1,v)-origin(s,v)+gamma(v)+delta/2)
zero('double source deck',origin(s+2,v)-origin(s,v)+2*gamma(v)+2*delta)
zero('complete angular increment',Phi(v+t)-Phi(v)-Xi(v,t))
zero('angular cocycle',Xi(v,t+e)-Xi(v,t)-Xi(v+t,e))
zero('angular inverse',Xi(v,t)+Xi(v+t,-t))
zero('moving period at the scalar seam',Xi(v,t+1)-Xi(v,t)-gamma(v+t))
zero('double source deck retains phase',Xi(v,t).subs(s,s+2)-Xi(v,t)-2*t*delta)
zero('positive endpoint is one period',Xi(v,1)-gamma(v))

m,n,rr,ss,la,lb=S.symbols('m n r s lambda_a lambda_b')
B=S.Matrix([[1,0,la,0],[0,1,lb,0],[0,0,m,-ss],[0,0,n,rr]])
Bi=S.Matrix([[1,0,-la*rr,-la*ss],[0,1,-lb*rr,-lb*ss],
             [0,0,rr,ss],[0,0,-n,m]])
reduce=lambda x:S.simplify(x.subs(rr,(1-ss*n)/m))
zero('full cap basis inverse left',(Bi*B-S.eye(4)).applyfunc(reduce))
zero('full cap basis inverse right',(B*Bi-S.eye(4)).applyfunc(reduce))
Q=Bi.extract([0,1,3],range(4));mu=S.Matrix([la,lb,m,n])
zero('primitive meridian kernel',(Q*mu).applyfunc(reduce))

def wedge(M,k):
    return S.Matrix([[M.extract(i,j).det() for j in combinations(range(M.cols),k)]
                     for i in combinations(range(M.rows),k)])

zero('full degree-three cap row',wedge(Q,3).applyfunc(reduce)-S.Matrix([[-n,m,-lb,la]]))
J=S.diag(-1,-1,1,-1)
check('degree-two boundary parity',wedge(J,2)==S.diag(1,-1,1,-1,1,-1))
check('degree-three boundary parity',wedge(J,3)==S.diag(1,-1,1,1))
relations=S.Matrix([[m,0,0,la],[0,m,0,lb],[0,0,m,-n]])
quotient=S.Matrix([[1,0,ss*la],[0,1,ss*lb]])
factor=S.Matrix([[1,0,ss*la,rr*la],[0,1,ss*lb,rr*lb]])
zero('all quotient relations killed modulo m',(quotient*relations-m*factor).applyfunc(reduce))
zero('quotient inverse on A and B',quotient*S.Matrix([[1,0],[0,1],[0,0]])-S.eye(2))
zero('quotient inverse on C',
     (relations*S.Matrix([0,0,rr,-ss])-S.Matrix([-ss*la,-ss*lb,1])).applyfunc(reduce))

# Use the complete already-read original matrix functions, excluding their
# chosen-case execution and output writes. Their source bytes were checked above.
path=ORIGINAL/'primitive_orbit_filling.py'
tree=ast.parse(path.read_text())
index=next(i for i,x in enumerate(tree.body) if isinstance(x,ast.Assign)
    and any(isinstance(y,ast.Name) and y.id=='chosen' for y in x.targets))
tree.body=tree.body[:index]
env={'__file__':str(path)}
exec(compile(tree,str(path),'exec'),env)
matrices=env['matrices']
data_sets=[[(1,1,0,0)],[(1,-1,2,-3)],[(1,0,7,-2)],
           [(1,1,2,3),(1,-1,-4,5)],[(2,-1,3,1),(3,2,-1,4)]]
for count in range(2,7):
    data_sets.append([(1,1,2,-3)]+[(1,0,2*i-1,3-i) for i in range(1,count)])
determinants=[]
for data in data_sets:
    c=matrices(data);r=len(data);D=c['seifert_determinant']
    D1=S.Matrix(c['mayer_vietoris']['D1']);D3=S.Matrix(c['mayer_vietoris']['D3'])
    check(f'D1 exact sign for {data}',D1.det()==(-1)**(r*(r-1)//2+1)*D)
    check(f'D3 exact sign for {data}',D3.det()==-D)
    if D==0:
        check(f'D=0 kernels for {data}',len(D1.nullspace())==len(D3.nullspace())==1)
    determinants.append(dict(data=data,D=D,det_D1=int(D1.det()),det_D3=int(D3.det())))

original=json.loads((ORIGINAL/'primitive_orbit_filling.json').read_text())
check('original finite scope retained',original['primitive_two_cap_checks']==196)
one=original['cases'][0]
printed_D1=S.Matrix([[0,0,0,1],[-1,0,0,0],[0,-1,0,0],[0,0,1,-1]])
check('printed one-cap D1',printed_D1==S.Matrix(one['mayer_vietoris']['D1']))
check('D25 exact counterexample',printed_D1.det()==-1 and one['seifert_determinant']==1)

result=dict(scope='Exposed K22 current source comparison; no independent complete proof credit.',
    checks=checks,source_rows=source_summary,determinants=determinants,
    D25=dict(statement='det D1 = D in the printed basis',data=[[1,1,0,0]],det_D1=-1,D=1,
        refinement='iv:k22:eq:determinants',theorem_conclusions='unchanged'))
(A/'S6_SERIES_PUBLISH_IV_K22_math_checks.json').write_text(json.dumps(result,indent=2)+'\n')
print('PASS:',len(checks),'exact source, inverse, parity, cocycle and determinant comparisons.')
print('PASS: four primitive NS cases; original 196-case cap scope retained; signed and zero determinant endpoints checked.')
print('D25: printed one-cap det(D1)=-1 while D=+1; complete basis-sign refinement leaves sphere and index conclusions unchanged.')
