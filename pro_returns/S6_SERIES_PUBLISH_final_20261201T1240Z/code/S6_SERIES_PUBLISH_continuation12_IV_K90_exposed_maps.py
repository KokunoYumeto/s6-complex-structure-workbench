"""Exposed K90 all-basis implementation and exact source-map comparisons.

The complete printed theorem, proof, suppliers and numerical claims were read.
This is one exposed evidence group with zero independent-check credit.
Canonical source/tables and every frozen K89 artifact are read only.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
from hashlib import sha256
import json
import re
import sympy as sy

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"agents/continuation12_IV_K90_text"
NAME="S6_SERIES_PUBLISH_IV_K90_exposed_maps"
I=(1,0,0,1);E=(0,1,1,0);R=(-1,-1,1,0)
Q=((1,-1,0,1),(1,0,-1,1))
def det(A):return A[0]*A[3]-A[1]*A[2]
def mm(A,B):return tuple(sum(A[2*i+h]*B[2*h+j] for h in range(2)) for i in range(2) for j in range(2))
def inv(A):
    d=det(A);assert d in (-1,1)
    return (A[3]//d,-A[1]//d,-A[2]//d,A[0]//d)
def neg(A):return tuple(-x for x in A)
def power(A,n):
    assert n>=0
    r=I
    for _ in range(n):r=mm(r,A)
    return r
assert power(R,3)==I
def canonical(P):
    swap=det(P)<0
    B=mm(P,E) if swap else P
    found=[]
    for turn in range(3):
        for sign in (1,-1):
            C=mm(B,power(R,turn))
            if sign<0:C=neg(C)
            vertical=C[0]==1 and C[1]==0 and C[3]==1
            positive=C[0]>0 and C[1]<0
            if vertical or positive:found.append((C,swap,turn,sign))
    assert len(found)==1,(P,found)
    return found[0]
def factor(C):
    assert det(C)==1
    B=C;back=[]
    while B[1]:
        u,r=B[0],-B[1];assert u>0 and r>0
        letter=0 if r>=u else 1
        D=mm(B,inv(Q[letter]))
        assert D[0]-D[1]<u+r
        back.append(letter);B=D
    assert B[0]==B[3]==1
    j=B[2];word=tuple(reversed(back))
    assert not word or word[0]==0
    rebuilt=(1,0,j,1)
    for letter in word:rebuilt=mm(rebuilt,Q[letter])
    assert rebuilt==C
    return j,word

def integer(x):
    x=F(x);assert x.denominator==1,x
    return x.numerator
def binom2(j):return j*(j-1)//2
def polynomial(b,j):return 2*b*(j+1)*j*(j-1)//6+(3-b)*(j+1)*j//2
def params(a,p,k):
    assert a in (1,2) and p>=1 and k>=0
    b=3-a;m=4*p-a+1;N=k*m;t=N-1;mu=2-a+6*p*k
    return b,m,N,t,mu
def degrees(a,p,k,P):
    b,m,N,t,mu=params(a,p,k)
    W=(1,b,-a,N-2)
    BP=tuple(2*x for x in mm(mm(inv(P),W),P))
    x,y=inv(P)[1],inv(P)[3]
    w=(x,y,-x-y)
    ell=(BP[3]-BP[2],BP[0]-BP[1],BP[3])
    d=(-x-2*y,-2*x-y,x-y)
    AA=tuple(t*w[i]+d[i]*(ell[i]-t) for i in range(3))
    BB=tuple(t*w[i]-d[i]*(ell[i]-t) for i in range(3))
    assert BP[0]+BP[3]==2*t
    return dict(P=P,B=BP,w=w,ell=ell,d=d,I=AA,J=BB,t=t)
def verify(st):
    V,D,w,AA,BB=st["V"],st["Delta"],st["w"],st["I"],st["J"]
    assert all(V[i][j]==V[j][i] for i in range(3) for j in range(3))
    for i in (1,2):
        for r in range(3):
            assert w[i]*V[r][i]-w[0]*V[r][0]==(AA[i] if r==i else 0)-(AA[0] if r==0 else 0)
        assert w[i]*D[i]-w[0]*D[0]==BB[i]-BB[0]
    assert all(isinstance(x,int) for row in V for x in row)
    assert all(isinstance(x,int) for x in D)
    return st
def seed(a,p,k,j):
    b,m,N,t,mu=params(a,p,k)
    index=polynomial(b,j)+k*(a-1)*(3*p-1)-N*binom2(j)
    z=degrees(a,p,k,(1,0,j,1))
    c=2*t-2*mu-12*index;e=2*t-2*mu+12*index
    AA,BB=z["I"],z["J"]
    z.update(V=((c,-AA[0],AA[0]),(-AA[0],AA[1],0),(AA[0],0,-AA[2])),
             Delta=(e,BB[1]-BB[0],BB[0]-BB[2]),S=index,selected=None)
    return verify(z)
def step(a,p,k,old,letter):
    c=old["V"][letter][letter];e=old["Delta"][letter]
    rho=integer(F(e-c,4));mu=integer(old["t"]-F(c+e,4))
    z=degrees(a,p,k,mm(old["P"],Q[letter]))
    w,AA,BB=z["w"],z["I"],z["J"];assert all(w)
    C=w[2]*w[2]*c-w[2]*AA[2]
    D=w[2]*(2*c-e)-BB[2]
    V=tuple(tuple(integer((F(AA[r],w[r]) if r==s else 0)+F(C,w[r]*w[s])) for s in range(3)) for r in range(3))
    Delta=tuple(integer(F(BB[r]+D,w[r])) for r in range(3))
    z.update(V=V,Delta=Delta,S=old["S"]+rho,
             selected=dict(curve=letter,c=c,e=e,rho=rho,mu=mu))
    assert V[2][2]==c and Delta[2]==2*c-e
    rho_back=integer(F(Delta[2]-V[2][2],4))
    mu_target=integer(z["t"]-F(V[2][2]+Delta[2],4))
    assert rho_back==-rho and mu_target==mu+2*rho
    assert z["S"]+rho_back==old["S"] and 2*c-Delta[2]==e
    return verify(z)
cache={}
def state(a,p,k,C):
    key=(a,p,k,C)
    if key in cache:return cache[key]
    j,word=factor(C)
    st=seed(a,p,k,j);cache[(a,p,k,st["P"])]=st
    for letter in word:
        target=mm(st["P"],Q[letter]);sub=(a,p,k,target)
        if sub in cache:st=cache[sub]
        else:st=step(a,p,k,st,letter);cache[sub]=st
    assert st["P"]==C
    return st

# A separate exact row-reduction route solves all nine variables from the
# full prism equations and selected entries; it imports no target formula.
pairs=[(0,0),(0,1),(0,2),(1,1),(1,2),(2,2)]
def linear_rows(st,selected,c,e):
    w,AA,BB=st["w"],st["I"],st["J"];rows=[]
    def vi(r,s):return pairs.index(tuple(sorted((r,s))))
    for i in (1,2):
        for r in range(3):
            row=[F(0)]*10
            row[vi(r,i)]+=w[i];row[vi(r,0)]-=w[0]
            row[9]=(AA[i] if r==i else 0)-(AA[0] if r==0 else 0);rows.append(row)
        row=[F(0)]*10;row[6+i]=w[i];row[6]-=w[0];row[9]=BB[i]-BB[0];rows.append(row)
    row=[F(0)]*10;row[vi(selected,selected)]=1;row[9]=c;rows.append(row)
    row=[F(0)]*10;row[6+selected]=1;row[9]=e;rows.append(row)
    return rows
def gauss(rows):
    M=[[F(x) for x in row] for row in rows];pivot=0
    for col in range(9):
        chosen=next((r for r in range(pivot,len(M)) if M[r][col]),None)
        assert chosen is not None,(col,M)
        M[pivot],M[chosen]=M[chosen],M[pivot]
        z=M[pivot][col];M[pivot]=[x/z for x in M[pivot]]
        for r in range(len(M)):
            if r!=pivot and M[r][col]:
                z=M[r][col];M[r]=[x-z*y for x,y in zip(M[r],M[pivot])]
        pivot+=1
    assert all(not any(row[:9]) and row[9]==0 for row in M[pivot:])
    answer=[integer(M[r][9]) for r in range(9)]
    return answer
def verify_gauss(st,selected,c,e):
    got=gauss(linear_rows(st,selected,c,e))
    expected=[st["V"][r][s] for r,s in pairs]+list(st["Delta"])
    assert got==expected
    return got

# Full multiplier exponent maps, with exact inverse on all four independent
# coefficient logarithms, before any winding substitution.
def exponent(P):
    B=inv(P)
    return [[B[2*i+h]*P[2*j+s] for h in range(2) for j in range(2)]
            for i in range(2) for s in range(2)]
def mm4(A,B):return [[sum(A[i][h]*B[h][j] for h in range(4)) for j in range(4)] for i in range(4)]

symbolic=[]
def eq(name,left,right):
    residue=sy.simplify(left-right)
    assert residue==0,(name,residue)
    symbolic.append(dict(name=name,left=str(left),right=str(right),residue="0"))
    print("PASS",name)
A,D,z,n0,n1=sy.symbols("A D z n0 n1",nonzero=True)
src=(z,n0,n1)
R0=lambda x:(x[1]/x[2],x[0]*x[2],x[2])
R1=lambda x:(x[2]/x[1],x[0]*x[1],x[1])
L0=(A*z,n0/(A*D),D*n1)
L1=(D*z,n0/(A*D),A*n1)
for i,(r,l,coeff) in enumerate([(R0,L0,(1/(A*D**2),A*D,D)),(R1,L1,(A**2*D,1/A,1/(A*D))) ]):
    for s in range(3):eq(f"ruling{i} full coefficient{s}",r(l)[s],coeff[s]*r(src)[s])
    eq(f"ruling{i} complete source height",sy.prod(r(l)),z*n0*n1)
u,v,w=sy.symbols("u v w",nonzero=True)
for i,reverse in enumerate([(v/w,u*w,w),(v/w,w,u*w)]):
    image=(R0 if i==0 else R1)(reverse)
    for s in range(3):eq(f"ruling{i} inverse coordinate{s}",image[s],(u,v,w)[s])
tt,mu,rho,c,e=sy.symbols("t mu rho c e")
oldc=2*tt-2*mu-2*rho;olde=2*tt-2*mu+2*rho
eq("native ordinary inverse rho",(olde-oldc)/4,rho)
eq("native ordinary inverse mu",tt-(oldc+olde)/4,mu)
eq("selected variation under reset",2*tt-2*(mu+2*rho)-2*(-rho),oldc)
eq("selected derivative under reset",2*tt-2*(mu+2*rho)+2*(-rho),2*oldc-olde)

matrices=[P for P in product(range(-18,19),repeat=4) if det(P) in (-1,1)]
assert len(matrices)==6504
fan_keys=set()
for P in matrices:
    C,swap,turn,sign=canonical(P);fan_keys.add(C)
    reconstructed=mm(mm(P,E) if swap else P,power(R,turn))
    if sign<0:reconstructed=neg(reconstructed)
    assert reconstructed==C
    back=mm(C,power(R,(3-turn)%3))
    if sign<0:back=neg(back)
    if swap:back=mm(back,E)
    assert back==P
    factor(C)
    assert mm4(exponent(P),exponent(inv(P)))==[[int(i==j) for j in range(4)] for i in range(4)]
assert len(fan_keys)==814
print("ALL_BASIS_DOMAIN",len(matrices),"CANONICAL_FANS",len(fan_keys))
inputs=[(a,p,k) for a in (1,2) for p,k in [(1,0),(1,1),(1,2),(2,1),(3,2)]]
summaries=[];coupled_witnesses=[];digest_all=sha256()
for a,p,k in inputs:
    residues={};endpoints=0
    for P in matrices:
        C,*_=canonical(P);st=state(a,p,k,C);res=st["S"]%28
        endpoints+=1
        key=(max(map(abs,P)),sum(map(abs,P)),P)
        if res not in residues or key<residues[res][0]:residues[res]=(key,P,C,st["S"])
        digest_all.update(json.dumps([a,p,k,P,C,st["V"],st["Delta"],st["S"]],separators=(",",":")).encode()+b"\n")
    assert endpoints==6504 and set(residues)==set(range(28))
    summaries.append(dict(a=a,p=p,k=k,inputs=endpoints,canonical_fans=814,residues=sorted(residues)))
    for res,(key,P,C,S) in sorted(residues.items()):
        j,word=factor(C)
        coupled_witnesses.append(dict(a=a,p=p,k=k,residue=res,input_basis=P,canonical_basis=C,
            vertical_j=j,word="".join(map(str,word)),integer_S=S))
    for j in range(-30,31):verify(seed(a,p,k,j))
    print("INPUT_CASE",a,p,k,"PASS",endpoints,"RESIDUES",len(residues),"VERTICAL",61)

# Exact row-reduction comparison in the historical stated parameter domain,
# with freshly generated complete states and an explicit counted-step domain.
audited_states={};audit_paths=[];seed_count=target_count=0
audit_words=[(0,)+tail for length in (1,2,3) for tail in product((0,1),repeat=length-1)]
for a,p,k,j in product((1,2),(1,2),(0,1,3),range(-2,3)):
    initial=seed(a,p,k,j)
    verify_gauss(initial,0,initial["V"][0][0],initial["Delta"][0]);seed_count+=1
    stem=f"{a}:{p}:{k}:{j}"
    audited_states[stem+":seed"]=initial
    for word in audit_words:
        st=initial;ids=[stem+":seed"];prefix=""
        for letter in word:
            c=st["V"][letter][letter];e=st["Delta"][letter]
            st=step(a,p,k,st,letter);verify_gauss(st,2,c,2*c-e)
            prefix+=str(letter);key=stem+":"+prefix
            if key in audited_states:assert audited_states[key]==st
            else:audited_states[key]=st
            ids.append(key);target_count+=1
        audit_paths.append(dict(a=a,p=p,k=k,j=j,word="".join(map(str,word)),state_ids=ids))
assert seed_count==60 and target_count==1020 and len(audit_paths)==420 and len(audited_states)==480
print("EXACT_GAUSS_SEEDS",seed_count,"TARGETS",target_count,"PATHS",len(audit_paths),"DISTINCT_STATES",len(audited_states))

# Compare every fixed-scalar witness to the unchanged complete supplying table.
K88=(OUT/"S6_SERIES_PUBLISH_IV_K90_supplier_K88.tex").read_text()
tables=re.findall(r"\\begin\{longtable\}[\s\S]*?\\end\{longtable\}",K88)
fixed=[]
for branch,table in enumerate(tables,1):
    rows=re.findall(r"(\d+) & \\\(\\mathtt\{([01]+)\}\\\) & \\\(\((-?\d+),(-?\d+);(-?\d+),(-?\d+)\)\\\) & (-?\d+)\\\\",table)
    assert len(rows)==28
    for residue,word,*numbers in rows:
        P=tuple(map(int,numbers[:4]));expected=int(numbers[4]);st=seed(branch,1,0,0)
        for letter in map(int,word):st=step(branch,1,0,st,letter)
        assert st["P"]==P and st["S"]==expected and expected%28==int(residue)
        fixed.append(dict(a=branch,residue=int(residue),word=word,P=P,integer_S=expected))
print("FIXED_TABLE_WITNESSES",len(fixed))
result=dict(evidence_group="C12-IV-K90-exposed-source",independent_credit=0,
    scope="Complete local algebra and finite all-basis implementation checks; geometric all-input proof is the receiving text.",
    symbolic_checks=symbolic,matrix_domain=dict(bound=18,condition="det=+1 or-1",matrices=6504,canonical_fans=814),
    input_cases=summaries,endpoint_comparisons=65040,endpoint_stream_sha256=digest_all.hexdigest(),
    vertical_seed_comparisons=610,full_multiplier_inverse_checks=6504,
    row_reduction=dict(seeds=60,target_steps=1020,paths=420,distinct_states=480,
        count_definition="Target step=(a,p,k,j,word,position), position1..len(word), for words beginning0 of lengths1..3. Repeated prefixes are counted once per path."),
    audited_states=audited_states,audit_paths=audit_paths,range_witnesses=coupled_witnesses,fixed_witnesses=fixed,
    historical_limit="The supplied historical65,040/60/1,020/420 claims are compared at their stated finite domains. This is exposed newly generated output; its byte layout and digest are not identified with the historical98996-code-unit/FNV output.")
(OUT/(NAME+".json")).write_text(json.dumps(result,indent=2)+"\n")
print("ENDPOINT_STREAM_SHA256",digest_all.hexdigest())
print("SYMBOLIC_IDENTITIES",len(symbolic),"FULL_INTEGER_INPUTS",65040)
print("SCOPE one exposed group; zero independent or historical replay credit")
