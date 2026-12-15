#!/usr/bin/env python3
"""Replay printed model invariants and small-prime orientation checks for IA08.

The all-coefficient proof is the printed CM theorem/conductor argument;
the bounded point counts here are arithmetic checks, not a Sturm proof.
"""
from pathlib import Path
import re, json, hashlib, datetime, math

HERE=Path(__file__).resolve().parent
def legendre(a,p):
    t=pow(a%p,(p-1)//2,p)
    return -1 if t==p-1 else t
def coeff(s,n):
    a=math.isqrt(n)
    ans=legendre(a,s)*a if a*a==n else 0
    for v in range(1,math.isqrt(4*n//s)+1):
        z=4*n-s*v*v
        if z<=0:continue
        u=math.isqrt(z)
        if u*u==z and (u-v)%2==0:
            ans+=legendre((s+1)*u//2,s)*u
    return ans
def main():
    draft=(HERE/'cm_coefficient_proof.tex').read_text()
    rows=[]
    primes=[p for p in range(2,101) if all(p%d for d in range(2,math.isqrt(p)+1))]
    for s,a2,a4,a6,c in re.findall(r'^([0-9]+)&(-?[0-9]+)&(-?[0-9]+)&(-?[0-9]+)&([0-9]+)(?:\\\\)?$',draft,re.M):
        s,a2,a4,a6,c=map(int,(s,a2,a4,a6,c))
        b2,b4,b6,b8=4*a2,2*a4,1+4*a6,4*a2*a6+a2-a4*a4
        c4=b2*b2-24*b4;c6=-b2**3+36*b2*b4-216*b6
        delta=-b2*b2*b8-8*b4**3-27*b6*b6+9*b2*b4*b6
        assert c4==s*c and delta==-s**3
        assert c4**3-c6*c6==1728*delta
        assert c4%s==0 and c4%(s*s)!=0
        assert c6%(s*s)==0 and c6%(s**3)!=0
        checks=[]
        for p in primes:
            # Directly enumerate y, including p=2, with no character routine.
            ycount=[0]*p
            for y in range(p):ycount[(y*y+y)%p]+=1
            npoints=1+sum(ycount[(x**3+a2*x*x+a4*x+a6)%p] for x in range(p))
            ap=p+1-npoints
            # At the additive prime, the raw affine singular point adds one;
            # the standard coefficient is still p+1-total_points = 0.
            assert ap==coeff(s,p),(s,p,ap,coeff(s,p))
            checks.append({'p':p,'ap':ap})
        rows.append({'s':s,'a':[0,a2,1,a4,a6],'c4':c4,'c6':c6,'delta':delta,'j':-c**3,'checks':checks})
    assert len(rows)==4
    out={'identity':'GPT-6 Astra (OpenAI), ChatGPT Pro mode',
         'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
         'draft_sha256':hashlib.sha256(draft.encode()).hexdigest(),
         'status':'PASS: exact printed invariants and 100 prime traces through 97; full coefficient proof is the human CM theorem application',
         'rows':rows}
    (HERE/'cm_character_bridge.json').write_text(json.dumps(out,indent=2)+'\n')
    print(out['status'])
if __name__=='__main__':main()
