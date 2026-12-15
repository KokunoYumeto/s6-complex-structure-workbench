"""Finite exact local covering tests in Z[sqrt(3)] for manuscript 0016."""
from itertools import product
from pathlib import Path
import json

def add(x,y): return (x[0]+y[0],x[1]+y[1])
def neg(x): return (-x[0],-x[1])
def mul(x,y): return (x[0]*y[0]+3*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def scale(x,c): return (c*x[0],c*x[1])
def power(x,n):
    z=(1,0)
    for _ in range(n): z=mul(z,x)
    return z
def div(x,y):
    z=mul(x,(y[0],-y[1]));norm=y[0]*y[0]-3*y[1]*y[1]
    assert z[0]%norm==z[1]%norm==0,(x,y,z,norm)
    return (z[0]//norm,z[1]//norm)
def unit_mod(x,p): return (x[0]+x[1])%2!=0 if p==2 else x[0]%3!=0

def local(d,A,B,p,k):
    m=p**k
    reduce=lambda x:(x[0]%m,x[1]%m)
    elements=list(product(range(m),repeat=2))
    sq={reduce(mul(x,x)) for x in elements}
    Bd=div(B,d)
    for chart in (0,1):
        for z in elements:
            if chart and unit_mod(z,p): continue
            u,v=(z,(1,0)) if chart==0 else ((1,0),z)
            u2,v2=mul(u,u),mul(v,v)
            val=reduce(add(add(mul(d,mul(u2,u2)),mul(A,mul(u2,v2))),mul(Bd,mul(v2,v2))))
            if val in sq:return {'survives':True,'chart':chart,'coordinate':z,'value':val}
    return {'survives':False}

eps=(2,1);s=(0,1);beta=(1,-2)
curves=[('C',(-9,-6),(45,26),[(-1,0),eps,s]),('Cprime',(18,12),(9,4),[(-1,0),eps,s,beta])]
output={'reader':'GPT-6 Astra Pro; numeric reasoning setting unavailable','ring':'Z[s], s^2=3','cover':'w^2=d*u^4+A*u^2*v^2+(B/d)*v^4','curves':[]}
for name,A,B,gens in curves:
    rows=[]
    for bits in product(range(2),repeat=len(gens)):
        d=(1,0)
        for g,b in zip(gens,bits):
            if b:d=mul(d,g)
        checks={str(p)+'^'+str(k):local(d,A,B,p,k) for p,k in [(2,2),(3,1)]}
        rows.append({'bits':bits,'d':d,'B_over_d':div(B,d),'checks':checks,'survives':all(c['survives'] for c in checks.values())})
    output['curves'].append({'name':name,'A':A,'B':B,'generators':gens,'rows':rows})

points=[((0,0),(3,2)),((4,2),(7,4)),((-3,-2),(0,0)),((1,0),(-1,-1))]
for x,y in points:assert mul(y,y)==add(add(mul(mul(x,x),x),mul((-18,-10),x)),(21,12))
x=(-3,-2);y=(18,10)
assert mul(y,y)==add(add(mul(mul(x,x),x),mul((18,12),mul(x,x))),mul((9,4),x))
output['original_points']=points
output['dual_witness']=[x,y]
pi=(1,1);A=(-18,-10);B=(21,12)
Delta=scale(add(scale(power(A,3),4),scale(power(B,2),27)),-16)
psi5=add(add(power(A,6),scale(mul(power(A,3),power(B,2)),-32)),scale(power(B,4),-256))
assert Delta==neg(mul(mul(mul(power(pi,8),power(s,3)),beta),power(eps,3)))
assert psi5==mul(mul(power(pi,16),power(s,6)),power(eps,2))
assert (6,4)==mul(power(pi,2),s)
assert A==neg(mul(power(pi,3),s))
output['local_identities']={'Delta':Delta,'psi5':psi5,'Delta_factor':'-pi^8*s^3*beta*epsilon^3','psi5_factor':'pi^16*s^6*epsilon^2','shifted_a3':'pi^2*s','shifted_a4':'-pi^3*s'}
output['square_sets']={str(m):sorted({((a*a+3*b*b)%m,(2*a*b)%m) for a,b in product(range(m),repeat=2)}) for m in (4,3)}
counts=[]
for p in (5,7,13,23,37,47):
    for sv in range(p):
        if (sv*sv-3)%p:continue
        A=(-18-10*sv)%p;B=(21+12*sv)%p
        if (4*A**3+27*B**2)%p==0:continue
        residues=[sum((y*y-x**3-A*x-B)%p==0 for y in range(p)) for x in range(p)]
        counts.append({'p':p,'s':sv,'affine_counts':residues,'order':1+sum(residues)})
output['good_counts']=counts
path=Path(__file__).with_suffix('.json');path.write_text(json.dumps(output,indent=2)+'\n')
for curve in output['curves']:
    print(curve['name'])
    for r in curve['rows']:
        print(r['bits'],r['d'],'survives' if r['survives'] else 'excluded',','.join(k for k,v in r['checks'].items() if not v['survives']))
print('good counts',[(c['p'],c['s'],c['order']) for c in counts])
