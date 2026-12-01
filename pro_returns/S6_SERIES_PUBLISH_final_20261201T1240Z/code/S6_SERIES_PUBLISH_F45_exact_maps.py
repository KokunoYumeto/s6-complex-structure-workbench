"""Exact F45 quotient, inverse, wedge, row/column and cyclic-map checks.

The original 121-case program keeps its recorded historical scope. This
entrypoint checks the newly exposed maps against all sixteen unchanged
formula bodies and records only the present computation.
"""
from pathlib import Path
from itertools import combinations
import hashlib
import json
import re
import sympy as s

W=Path(__file__).resolve().parents[1]
OLD=W/'agents/continuation13_IV_sources/S6_SERIES_PUBLISH_f45_predecessor.tex'
NEW=W/'agents/continuation13_IV_sources/S6_SERIES_PUBLISH_f45_receiving.tex'
checks=[]
def check(name,value):
    assert value,name
    checks.append(name)
def equal(name,a,b):
    v=a-b
    check(name,all(s.cancel(q)==0 for q in v) if isinstance(v,s.MatrixBase) else s.cancel(v)==0)

m,n,u,v,la,lb,A,p,r,j,k=s.symbols('m n u v la lb A p r j k')
bez={u:(1-n*v)/m}
def equal_bez(name,a,b):
    diff=(a-b).subs(bez)
    equal(name,diff,s.zeros(*diff.shape) if isinstance(diff,s.MatrixBase) else 0)
Q=s.Matrix([[1,0,-u*la,-v*la],[0,1,-u*lb,-v*lb],[0,0,-n,m]])
section=s.Matrix([[1,0,0],[0,1,0],[0,0,-v],[0,0,u]])
mu=s.Matrix([la,lb,m,n]);ell=s.Matrix([[0,0,u,v]])
equal_bez('smooth quotient section',Q*section,s.eye(3))
equal_bez('smooth exact kernel map',s.eye(4)-section*Q,mu*ell)
equal_bez('smooth primitive meridian killed',Q*mu,s.zeros(3,1))
Dsm=s.Matrix([[0,0,0,1,0,0],[0,0,0,0,1,0],[0,0,0,0,0,1],[-1,v*lb,-v*la,u*lb,-u*la,0],[0,-m,0,n,0,la],[0,0,-m,0,n,lb]])
Psm=s.Matrix([[-n,0,-la,0,1,0],[0,-n,-lb,0,0,1]])
Esm=s.zeros(6,2);Esm[4,0]=1;Esm[5,1]=1
r1,r2,r3,k0,k1,k2=s.symbols('r1 r2 r3 k0 k1 k2')
target=s.Matrix([r1,r2,r3,k0,k1,k2])
c2=(n*r1+la*r3-k1)/m;c3=(n*r2+lb*r3-k2)/m
pre=s.Matrix([v*lb*c2-v*la*c3+u*lb*r1-u*la*r2-k0,c2,c3,r1,r2,r3])
equal('smooth full kernel preimage',Dsm*pre,target)
equal('smooth cokernel representative inverse',Psm*Esm,s.eye(2))
equal('smooth all relation columns',Psm*Dsm,s.Matrix([[0,-m,0,0,0,0],[0,0,-m,0,0,0]]))
equal('smooth exact determinant',Dsm.det(),m*m)
check('smooth lifted residue relations integral',all(s.cancel(q).is_polynomial(m,n,u,v,la,lb) for q in m*Dsm.inv()*Esm))
pairs=[(0,1),(0,3),(1,3),(0,2),(1,2),(2,3)]
wedge2=s.Matrix([[Q.extract(ri,ci).det() for ci in pairs] for ri in combinations(range(3),2)])
equal_bez('smooth complete exterior square',-wedge2,Dsm[3:,:])
triples=[(0,1,2),(0,1,3),(0,2,3),(1,2,3)]
wedge3=s.Matrix([[Q.extract(range(3),ci).det() for ci in triples]])
equal_bez('smooth complete exterior cube',wedge3,s.Matrix([[-n,m,-lb,la]]))
change=s.eye(4);change[0,2]=u*la;change[1,2]=u*lb;change[0,3]=v*la;change[1,3]=v*lb
equal('smooth D1 column change inverse',change*(2*s.eye(4)-change),s.eye(4))
equal('smooth D1 exact elliptic elimination',-Q*change,s.Matrix([[-1,0,0,0],[0,-1,0,0],[0,0,n,-m]]))
D3sm=s.Matrix([[0,0,1,0],[0,0,0,1],[n,-m,lb,-la]])
row=s.eye(3);row[2,0]=-lb;row[2,1]=la
equal('smooth D3 row change inverse',row*(2*s.eye(3)-row),s.eye(3))
equal('smooth D3 exact rim elimination',row*D3sm,s.Matrix([[0,0,1,0],[0,0,0,1],[n,-m,0,0]]))

Qm=s.Matrix([[p,1,r],[-n,0,m]])
Sm=s.Matrix([[0,-v],[1,v*p-u*r],[0,u]])
equal_bez('multiplicative quotient section',Qm*Sm,s.eye(2))
equal_bez('multiplicative full kernel map',s.eye(3)-Sm*Qm,s.Matrix([m,-m*p-n*r,n])*s.Matrix([[u,0,v]]))
Dm=s.Matrix([[0,1,0,0],[0,0,0,1],[-m,A,0,0],[0,0,-m,-A]])
Pm=s.Matrix([[-A,0,1,0],[0,A,0,1]])
Em=s.zeros(4,2);Em[2,0]=1;Em[3,1]=1
tm=s.Matrix([r1,r2,k1,k2]);pm=s.Matrix([(A*r1-k1)/m,r1,(-A*r2-k2)/m,r2])
equal('multiplicative full kernel preimage',Dm*pm,tm)
equal('multiplicative quotient representative inverse',Pm*Em,s.eye(2))
equal('multiplicative all relation columns',Pm*Dm,s.Matrix([[-m,0,0,0],[0,0,-m,0]]))
equal('multiplicative exact determinant',Dm.det(),-m*m)
pairing=s.Matrix([[0,-1,0],[0,0,-1],[1,0,0]])
equal('multiplicative signed dual row',-s.Matrix([[m,j,n]])*pairing,s.Matrix([[-n,m,j]]))
cm=s.eye(3);cm[1,0]=-p;cm[1,2]=-r
equal('multiplicative D1 column change inverse',cm*(2*s.eye(3)-cm),s.eye(3))
equal('multiplicative D1 exact graph elimination',-Qm*cm,s.Matrix([[0,-1,0],[n,0,-m]]))
rm=s.Matrix([[1,0],[j,1]])
equal('multiplicative D3 row change inverse',rm*s.Matrix([[1,0],[-j,1]]),s.eye(2))
equal('multiplicative D3 exact rim elimination',rm*s.Matrix([[0,0,1],[n,-m,-j]]),s.Matrix([[0,0,1],[n,-m,0]]))
Da=s.Matrix([[0,1],[-1,-k]]);Ia=s.Matrix([[-k,-1],[1,0]])
equal('additive inverse forward',Da*Ia,s.eye(2));equal('additive inverse reverse',Ia*Da,s.eye(2))
D6=s.Matrix([[0,-1],[1,1]])
equal('good-II characteristic identity',D6**2-D6+s.eye(2),s.zeros(2))
equal('good-II difference-map inverse',(D6-s.eye(2))*(-D6),s.eye(2))
equal('good-II reverse difference-map inverse',(-D6)*(D6-s.eye(2)),s.eye(2))

def seifert(ms,ns):
    q=len(ms);R=s.zeros(2*q)
    for i in range(q-1):R[i,2*i]=1;R[i,2*q-2]=-1
    for i in range(q):R[q-1,2*i+1]=1;R[q+i,2*i]=ns[i];R[q+i,2*i+1]=-ms[i]
    return R
for q in range(1,6):
    ms=s.symbols('m0:'+str(q));ns=s.symbols('n0:'+str(q));R=seifert(ms,ns)
    det=sum(ns[i]*s.prod(ms[j] for j in range(q) if j!=i) for i in range(q))
    equal('q'+str(q)+' complete signed polynomial determinant',R.det(method='domain-ge'),(-1)**(q*(q+1)//2)*det)
    M,N=s.symbols('M N');R=seifert([1]*(q-1)+[M],list(ns[:-1])+[N]);D=N+M*sum(ns[:-1])
    functional=s.Matrix([[-M*ns[i] for i in range(q-1)]+[M]+[M]*(q-1)+[1]])
    expected=s.zeros(1,2*q);expected[0,2*q-2]=D
    equal('q'+str(q)+' cyclic functional on every column',functional*R,expected)
    relation=s.Matrix([x for i in range(q) for x in (1,ns[i] if i<q-1 else -sum(ns[:-1]))])
    e=s.eye(2*q)[:,-1]
    equal('q'+str(q)+' inverse representative relation',R*relation,D*e)
    equal('q'+str(q)+' representative functional',functional*e,s.ones(1,1))
    xs=s.symbols('x0:'+str(q-1));y=s.symbols('y');zs=s.symbols('z0:'+str(q));t=s.Matrix(list(xs)+[y]+list(zs));L=(functional*t)[0]
    a=L/D
    pre=s.Matrix([x for i in range(q) for x in ((a+xs[i],ns[i]*(a+xs[i])-zs[i]) if i<q-1 else (a,(N*a-zs[-1])/M))])
    equal('q'+str(q)+' nonzero determinant kernel preimage',R*pre,t)
    aa=s.symbols('aa');zlast=-M*y+M*sum(ns[i]*xs[i] for i in range(q-1))-M*sum(zs[:-1])
    zero_sub={N:-M*sum(ns[:-1]),zs[-1]:zlast}
    pre0=s.Matrix([x for i in range(q) for x in ((aa+xs[i],ns[i]*(aa+xs[i])-zs[i]) if i<q-1 else (aa,(N*aa-zs[-1])/M))])
    equal('q'+str(q)+' zero determinant kernel preimage',(R*pre0-t).subs(zero_sub),s.zeros(2*q,1))
    D4=s.eye(q-1).row_join(-s.ones(q-1,1));D0=s.ones(1,q).col_join(-s.eye(q))
    equal('q'+str(q)+' degree-four kernel',D4*s.ones(q,1),s.zeros(q-1,1))
    equal('q'+str(q)+' degree-zero quotient',s.ones(1,q+1)*D0,s.zeros(1,q))

old=OLD.read_text();new=NEW.read_text()
for i in range(1,17):
    ob=[m.group(1) for m in re.finditer(r'(?<!\\)\\\[(.*?)(?<!\\)\\\]',old,re.S) if '\\tag{F45.'+str(i)+'}' in m.group(1)]
    nb=[m.group(1) for m in re.finditer(r'\\begin\{equation\}(.*?)\\end\{equation\}',new,re.S) if '\\label{iv:f45:eq:'+str(i)+'}' in m.group(1)]
    check('formula '+str(i)+' exact body and unique target',len(ob)==len(nb)==1 and ob[0].replace('\\tag{F45.'+str(i)+'}','')==nb[0].replace('\\label{iv:f45:eq:'+str(i)+'}',''))
check('original statement identity retained',re.search(r'\\StatementRecord[^\n]+',old)[0]==re.search(r'\\StatementRecord[^\n]+',new)[0])
result={'status':'PASS','checks':checks,'inputs':{str(x.relative_to(W)):hashlib.sha256(x.read_bytes()).hexdigest() for x in [OLD,NEW]},'scope':'Current exact inverse, kernel, exterior-power, signed duality, integral row/column and cyclic maps. The original 121-case computation remains at historical ce:50d6defa5cc0cb7f009d; general all-orders and arbitrary-q proofs are the complete manuscript arguments. No independent-proof, final-build or page credit.'}
out=W/'code/outputs/S6_SERIES_PUBLISH_F45_exact_maps.json';out.parent.mkdir(exist_ok=True);out.write_text(json.dumps(result,indent=2)+'\n')
print('PASS:',len(checks),'exact F45 quotient, inverse, exterior-power, signed-duality, row/column, cyclic and formula-preservation checks.')
print('PASS: all sixteen inherited displays and the original StatementRecord remain literal under the exact label map.')
print('PASS: signed slopes and all collar variables retained; determinant-zero cyclic sector included; historical computation scope unchanged.')
