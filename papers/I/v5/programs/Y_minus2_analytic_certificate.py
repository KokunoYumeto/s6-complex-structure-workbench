#!/usr/bin/env python3
"""Finite interval control for analytic rank one of y^2=x^3-2x.
The mathematical certificate uses Tate III at 2, modularity, Fricke, and
explicit coefficient/kernel sums; the output alone is not that proof.
"""
from pathlib import Path
import sys, math, json, hashlib, datetime
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'V/agent_boundary/height_replay/vendor'))
from flint import arb,ctx
ctx.prec=512
M=165; N=256
P=[p for p in range(2,M+1) if all(p%d for d in range(2,math.isqrt(p)+1))]
ap={2:0}; counts={}
for p in P[1:]:
    counts[p]=1+sum(sum((y*y-x*x*x+2*x)%p==0 for y in range(p)) for x in range(p))
    ap[p]=p+1-counts[p]
coef=[0]*(M+1);coef[1]=1
for n in range(2,M+1):
    p=next(p for p in P if n%p==0);q=n//p
    coef[n]=ap[p]*coef[q]-(p*coef[q//p] if q%p==0 and p!=2 else 0)
pi=arb.pi(); gamma=arb.const_euler();c=pi/8;r=(-c).exp()
def E1(x):
    total=-x.log()-gamma;term=-x;total-=term
    for k in range(1,400):
        term=-term*x*k/((k+1)**2);total-=term
    error=x**401/(401*math.factorial(401))
    assert x<66
    return total+arb(0,error)
C=sum((coef[n]*(c*n-1)*(-c*n).exp() for n in range(1,M+1)),arb(0))
mm=M+1
S1=r**mm*(mm/(1-r)+r/(1-r)**2)
S2=r**mm*(mm*mm/(1-r)+2*mm*r/(1-r)**2+r*(1+r)/(1-r)**3)
Ctail=2*(c*S2+S1);C+=arb(0,Ctail)
Lprime=sum((2*coef[n]*E1(c*n)/n for n in range(1,M+1) if coef[n]),arb(0))
Ltail=4*r**mm/(c*mm*(1-r));Lprime+=arb(0,Ltail)
assert C>arb('-1.282') and C<arb('-1.281')
assert Lprime>arb('1.342') and Lprime<arb('1.343')
out={'identity':'GPT-6 Astra (OpenAI), ChatGPT Pro mode','utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'model':[0,0,0,-2,0],'N':N,'M':M,'prime_point_counts':counts,'ap':ap,'nonzero_coefficients':[[n,a] for n,a in enumerate(coef) if a],'Fricke_C_ball':str(C),'Fricke_tail':str(Ctail),'Lprime_ball':str(Lprime),'Lprime_tail':str(Ltail),'e1_terms':400,'precision_bits':ctx.prec,'status':'finite intervals PASS; Fricke nonzero forces root number -1; positive derivative forces analytic rank1 when joined with modularity/conductor proof'}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
