"""Finite arithmetic checks for the monodromy and elliptic-configuration tables.
GPT-6 Astra (OpenAI), ChatGPT Pro mode. No inherited script/data imports.
Reads actual manuscript tables; exact integer/rational arithmetic only.
This does not certify geometric realization, source foundations, or infinite
Möbius vanishing beyond the bounded samples printed in the receipt.
"""
from pathlib import Path
import re, json, hashlib, datetime, itertools, math
import sympy as sp

PAPER=Path(__file__).resolve().parents[1]/'paper.tex'
OUT=Path(__file__).with_name('exact_tables_receipt.json')
text=PAPER.read_text()
x=sp.symbols('x')
def passage(tag):
    pos=text.index(r'\hypertarget{tag-'+tag+'}')
    begin=text.rfind(r'\begin{',0,pos)
    next_section=re.search(r'\\(?:subsection|section)\b',text[pos+1:])
    stop=pos+1+next_section.start() if next_section else len(text)
    return text[begin:stop]
def key(cell):
    return tuple(sorted((int(d),int(m or 1)) for d,m in re.findall(r'\\Phi_\{(\d+)\}(?:\^\{(\d+)\})?',cell)))
def companion(d):
    co=sp.Poly(sp.cyclotomic_poly(d,x),x).all_coeffs(); n=len(co)-1
    A=sp.zeros(n)
    for i in range(1,n):A[i,i-1]=1
    for i in range(n):A[i,n-1]=-co[n-i]
    return A
f1=passage('01CO'); tab=f1[f1.index(r'\begin{tabular}'):f1.index(r'\end{tabular}')]
rows={}
for line in tab.splitlines():
    if r'\Phi_' not in line:continue
    a,b,c=line.split('&')
    rows[key(a)]=(int(b.strip()),{int(n):int(v)for n,v in re.findall(r'a_\{(\d+)\}=(-?\d+)',c)})
assert len(rows)==19
orders=[d for d in range(1,13) if sp.totient(d)<=4]
enumerated=set()
def enum(i,remain,ls):
    if i==len(orders):
        if remain==0:
            poly=sp.Poly(sp.prod(sp.cyclotomic_poly(d,x)**m for d,m in ls),x)
            if poly.TC()==1:enumerated.add(tuple(ls))
        return
    d=orders[i];deg=int(sp.totient(d))
    for m in range(remain//deg+1):
        enum(i+1,remain-m*deg,ls+([(d,m)]if m else []))
enum(0,4,[])
assert set(rows)==enumerated
f2=passage('01DI'); jrows={}
for line in f2.splitlines():
    if r'\Phi_' not in line or line.count('&')!=3:continue
    a,b,c,e=line.split('&')
    jrows[key(a)]=(int(b.strip()),int(c.strip()),int(re.match(r'\s*(\d+)',e).group(1)))
assert set(jrows)==set(rows)
checks=[]
for k,(M,expected)in rows.items():
    A=sp.diag(*[companion(d)for d,m in k for _ in range(m)])
    assert A.shape==(4,4) and A.det()==1
    assert M==sp.ilcm(*[d for d,m in k]) if len(k)>1 else M==k[0][0]
    D={n:int((sp.eye(4)-A**n).det())for n in range(1,2*M+1)}
    actual={n:sp.Rational(sum(int(sp.mobius(n//q))*D[q] for q in sp.divisors(n)),n)for n in range(1,2*M+1)}
    assert all(v.q==1 for v in actual.values())
    assert {n:int(v)for n,v in actual.items()if v}==expected,(k,actual,expected)
    j=sp.Rational(sum(D[n]for n in range(1,M+1)),M)
    assert (M,j,j/2)==jrows[k],(k,j,jrows[k])
    checks.append(dict(cyclotomic_factors=k,M=M,determinants_first_period=[D[n]for n in range(1,M+1)],a_n_nonzero=expected,checked_n_max=2*M,j=int(j),zero_index=int(j/2)))
pairs=list(itertools.combinations(range(4),2)); Q=sp.zeros(6)
for i,(a,b)in enumerate(pairs):
    for j,(c,d)in enumerate(pairs):
        q=[a,b,c,d]
        if len(set(q))==4:
            inv=sum(q[u]>q[v]for u in range(4)for v in range(u+1,4))
            Q[i,j]=(-1)**inv
wedge=[]
for rank,eps,want in [(0,0,(3,3,0)),(1,0,(1,1,2)),(2,1,(1,2,1)),(2,-1,(2,1,1))]:
    N=sp.zeros(4)
    if rank:N[0,1]=1
    if rank==2:N[2,3]=eps
    assert N*N==sp.zeros(4)
    A=sp.eye(4)+N
    W=sp.Matrix(6,6,lambda i,j:A[pairs[i][0],pairs[j][0]]*A[pairs[i][1],pairs[j][1]]-A[pairs[i][0],pairs[j][1]]*A[pairs[i][1],pairs[j][0]])
    K=sp.Matrix.hstack(*(W-sp.eye(6)).nullspace()); G=K.T*Q*K
    eig=G.eigenvals()
    sig=(sum(m for a,m in eig.items()if a.is_positive),sum(m for a,m in eig.items()if a.is_negative),sum(m for a,m in eig.items()if a==0))
    assert sig==want,(rank,eps,sig)
    wedge.append(dict(rank=rank,epsilon=eps,invariant_dimension=K.cols,gram=[list(map(str,G.row(i)))for i in range(G.rows)],signature=list(map(int,sig))))
types={(2,1):('I0*',6),(3,1):('IV',4),(3,2):('IV*',8),(4,1):('III',3),(4,3):('III*',9),(6,1):('II',2),(6,5):('II*',10)}
def local(h,a):
    a%=h
    if not a:return None
    g=math.gcd(h,a)
    return types[(h//g,a//g)]
configs={}
def add(base,d,a,hs,signs):
    vals=[local(h,a*sgn)for h,sgn in zip(hs,signs)]
    vals=[v for v in vals if v]
    if vals:
        ks=tuple(sorted(t for t,e in vals));e=sum(e for t,e in vals)
        configs.setdefault(ks,dict(e=e,coherent_euler=e//12,witnesses=[]))['witnesses'].append(dict(base_genus=base,order=d,character=a,branch_indices=hs))
for d in [2,3,4,6]:
    for a in range(1,d):
        if math.gcd(d,a)==1:add(0,d,a,[d,d],[1,-1])
for d,hs in [(2,[2,2,2,2]),(3,[3,3,3]),(4,[4,4,2]),(6,[6,3,2])]:
    for a in range(1,d):add(1,d,a,hs,[1]*len(hs))
f3=passage('01DC'); printed={}
f3=f3[f3.index(r'\begin{array}'):f3.index(r'\end{array}')]
for line in f3.splitlines():
    if not re.match(r'\s*[12]&',line):continue
    chi,formula,e=line.split('&')
    formula=formula.replace(r'\mathrm I_0^*','I0*')
    formula=re.sub(r'\\mathrm\{(I+V?|IV)\}',r'\1',formula).replace('^*','*')
    vals=[]
    for term in formula.split('+'):
        m=re.match(r'(\d*)(I0\*|III\*?|II\*?|IV\*?)',term.strip())
        assert m,(line,term)
        vals += [m.group(2)]*int(m.group(1)or 1)
    printed[tuple(sorted(vals))]=(int(chi),int(re.match(r'\s*(\d+)',e).group(1)))
assert len(printed)==len(configs)==11
assert {k:(v['coherent_euler'],v['e'])for k,v in configs.items()}==printed
receipt=dict(credit='GPT-6 Astra (OpenAI), ChatGPT Pro mode',time_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),manuscript_sha256=hashlib.sha256(text.encode()).hexdigest(),script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),sympy_version=sp.__version__,cyclotomic=checks,exterior_square=wedge,elliptic_configurations=[dict(types=k,**v)for k,v in sorted(configs.items())],result='PASS',scope='Actual nineteen cyclotomic/Mobius rows through n=2M, all nineteen finite trace averages, four wedge-pairing cases, and eleven cyclic elliptic configuration rows. No geometric realization or external source proof certification.')
OUT.write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({'result':'PASS','cyclotomic_rows':len(checks),'j_rows':len(jrows),'wedge_cases':len(wedge),'elliptic_configurations':len(configs),'receipt':str(OUT)}))
