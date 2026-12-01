"""Fresh finite-profile and exact Weierstrass checks for IV, tag 02RK.
Exposed-source recomputation, not an independent geometric proof.
"""
from itertools import product, combinations
from pathlib import Path
import json, sympy as S

roots={43:[['III*']],45:[['I8']],46:[['I3*']],47:[['I7'],['I2','III']],
       49:[['IV*'],['I2','III']],50:[['I1*'],['I3','IV']],55:[['I5'],['I4']],
       56:[['I5'],['I3','IV'],['I2','III']]}
e={'III*':9,'IV*':8,'III':3,'IV':4,'II':2,'I3*':9,'I1*':7}
def euler(f): return e[f] if f in e else int(f[1:])
def degree(f):
    if f in ['II','III','IV','IV*','III*']:return 0
    return int(f[1:].replace('*',''))
def cycles(p):
    seen=set();sizes=[]
    for i in range(len(p)):
        if i not in seen:
            a=i;n=0
            while a not in seen:seen.add(a);n+=1;a=p[a]
            sizes.append(n)
    return tuple(sorted(sizes))
def standard(profile):
    p=[];o=0
    for k in profile:p.extend(list(range(o+1,o+k))+[o]);o+=k
    return tuple(p)
def involutions(rem,fix,perm):
    if not rem:
        if fix==0:yield tuple(perm)
        return
    a,*tail=rem
    if fix:
        perm[a]=a
        yield from involutions(tail,fix-1,perm)
    for b in tail:
        perm[a]=b;perm[b]=a
        yield from involutions([x for x in tail if x!=b],fix,perm)
def transitive(ps):
    todo=[0];seen={0}
    while todo:
        x=todo.pop()
        for p in ps:
            if p[x] not in seen:seen.add(p[x]);todo.append(p[x])
    return len(seen)==len(ps[0])
def compose(p,q):return tuple(p[q[i]] for i in range(len(p)))
def inverse(p):
    q=[0]*len(p)
    for i,j in enumerate(p):q[j]=i
    return tuple(q)
def witness(p0,p1,pinf,x):
    d=sum(p0);a=standard(p0);identity=tuple(range(d));fixed=p1.count(1)
    ts=[identity]
    if x==1:
        ts=[]
        for i,j in combinations(range(d),2):
            v=list(identity);v[i],v[j]=v[j],v[i];ts.append(tuple(v))
    for b in involutions(list(range(d)),fixed,[0]*d):
        ab=compose(a,b)
        for c in ts:
            q=compose(ab,c)
            if cycles(q)==pinf and transitive([a,b,c]):
                z=inverse(q)
                assert compose(q,z)==identity
                assert sum(d-len(cycles(v)) for v in [a,b,c,z])==2*d-2
                return [a,b,c,z]
    raise AssertionError(('no witness',p0,p1,pinf,x))

results=[]
for row,choices in roots.items():
    for fixed in product(*choices):
        left=12-sum(map(euler,fixed))
        for ii in range(left//2+1):
            i1=left-2*ii;fs=list(fixed)+['II']*ii+['I1']*i1
            assert sum(map(euler,fs))==12
            d=sum(map(degree,fs));a0=fs.count('II')+fs.count('IV*');b0=fs.count('IV');a1=fs.count('III')+fs.count('III*')
            assert d>0 and (d-a0-2*b0)%3==0 and (d-a1)%2==0
            assert d>=a0+2*b0 and d>=a1
            p0=tuple(sorted([1]*a0+[2]*b0+[3]*((d-a0-2*b0)//3)))
            p1=tuple(sorted([1]*a1+[2]*((d-a1)//2)))
            pi=tuple(sorted(degree(f) for f in fs if degree(f)))
            x=2*d-2-sum(d-len(p) for p in [p0,p1,pi])
            r=dict(row=row,fibres=fs,degree=d,profiles=[p0,p1,pi],excess=x)
            assert x in [-1,0,1]
            if x>=0:r['permutations']=witness(p0,p1,pi,x)
            results.append(r);print(json.dumps(r),flush=True)
assert len(results)==24 and sum(r['excess']>=0 for r in results)==21
assert {tuple(r['fibres']) for r in results if r['excess']<0}=={('I8','II','II'),('I7','III','II'),('I5','IV','III')}
assert {row:sum(r['row']==row and r['excess']>=0 for r in results)for row in roots}=={43:2,45:2,46:2,47:3,49:3,50:3,55:2,56:4}

t,x,s,b,c1,c0=S.symbols('t x s b c1 c0');R=t*t+s;A=R*R+b*t;B=R**3+S.Rational(3,2)*b*t*R+S.Rational(3,8)*b*b
D=S.expand(4*(-3*A)**3+27*(2*B)**2)
one=D.subs({s:1,b:1});two=D.subs({s:3,b:48})
assert S.expand(one-S.Rational(27,16)*(48*t**4+8*t**3+96*t*t+72*t+57))==0
assert S.expand(two-186624*(t+3)**2*(3*t*t-10*t+51))==0
assert S.degree(S.gcd(one,S.diff(one,t)),t)==0
for f in [A,B]:assert S.degree(S.gcd(one,f.subs({s:1,b:1})),t)==0
for f in [A,B]:
    z=f.subs({s:3,b:48});assert z.subs(t,-3)==0 and S.diff(z,t).subs(t,-3)!=0
q=3*t*t-10*t+51
assert S.degree(S.gcd(q,S.diff(q,t)),t)==0 and q.subs(t,-3)!=0
for f in [A,B]:assert S.degree(S.gcd(q,f.subs({s:3,b:48})),t)==0
assert S.degree(A,t)==4 and S.degree(B,t)==6 and S.degree(D,t)==4
cubic=x**3+3*(t*t+s)*x*x-3*b*t*x+S.Rational(3,4)*b*b
assert S.expand(((x+R)**3-3*A*(x+R)+2*B)-cubic)==0
linear=S.Poly(S.expand(cubic.subs(x,c1*t+c0)),t)
assert linear.coeff_monomial(t**4)==3*c1**2
assert S.expand(linear.coeff_monomial(t*t).subs(c1,0))==3*c0**2
quad=S.Poly(S.expand(cubic.subs(x,-3*t*t+c1*t+c0)),t)
assert quad.coeff_monomial(t**5)==9*c1
assert S.expand(quad.coeff_monomial(t**4).subs(c1,0))==9*c0+27*s
assert S.expand(cubic.subs(x,-3*(t*t+s))-(9*b*t*(t*t+s)+S.Rational(3,4)*b*b))==0
print('PASS: 24 profiles; three excluded by RH; 21 exact transitive tuples with product and Euler checks; both A7 Weierstrass models, orders and polynomial-root exclusion.')
(Path(__file__).with_suffix('.json')).write_text(json.dumps(results,indent=2)+'\n')
