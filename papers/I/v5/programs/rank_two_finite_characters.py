#!/usr/bin/env python3
"""Exact finite reduction characters for odd saturation primes of two pairs.

Each accepted prime is counted directly. No CM point-count formula or
analytic approximation is used as evidence. Two independent character rows
mod ell rule out ell dividing the index of the rational two-point subgroup.
"""
from pathlib import Path
import json,math,datetime
import sympy as S
from rank_two_index_bound import MODELS

def add(P,Q,p,a):
 if P is None:return Q
 if Q is None:return P
 x,y=P;u,v=Q
 if x==u and (y+v)%p==0:return None
 m=((3*x*x+a)*pow(2*y,-1,p) if P==Q else (v-y)*pow(u-x,-1,p))%p
 z=(m*m-x-u)%p
 return z,(m*(x-z)-y)%p
def mul(n,P,p,a):
 R=None
 while n:
  if n&1:R=add(R,P,p,a)
  P=add(P,P,p,a);n//=2
 return R
def count(p,a3,a,b):
 return p+1+sum(0 if (z:=(a3*a3+4*(x*x*x+a*x+b))%p)==0 else (1 if pow(z,(p-1)//2,p)==1 else -1) for x in range(p))
def char(P,Q,p,a,l):
 if P is None:return (0,1) if Q is not None else (0,0)
 R=None
 for k in range(l):
  if R==Q:return (1,k)
  R=add(R,P,p,a)
 raise AssertionError('not a cyclic ell-torsion image')
def main():
 D=json.loads(Path(__file__).with_name('rank_two_index_bound.json').read_text());out=[]
 for row in D['rows']:
  i=row['row'];a3,a,b,_,points=MODELS[i];delta=-64*a**3-27*(a3*a3+4*b)**2
  for l in row['prime_candidates']:
   if l==2:continue
   witnesses=[]
   for k in range(1,1001):
    p=2*k*l-1
    if p==l or p<3 or delta%p==0 or not S.isprime(p):continue
    n=count(p,a3,a,b)
    if n!=p+1 or n%l or n%(l*l)==0:continue
    PP=[(x%p,(y+a3*pow(2,-1,p))%p) for x,y in points]
    H=[mul(n//l,P,p,a) for P in PP];v=char(*H,p,a,l)
    if v==(0,0):continue
    if witnesses and (witnesses[0]['character'][0]*v[1]-witnesses[0]['character'][1]*v[0])%l==0:continue
    witnesses.append({'p':p,'order':n,'character':v,'images':H})
    if len(witnesses)==2:break
   rr={'row':i,'ell':l,'witnesses':witnesses,'pass':len(witnesses)==2};out.append(rr);print(json.dumps(rr),flush=True)
 result={'identity':'GPT-6 Astra (OpenAI), ChatGPT Pro mode','utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'all_odd_pass':all(z['pass'] for z in out),'status':'exact finite character certificates; dyadic/torsion join and full printed proof still required','rows':out}
 Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
if __name__=='__main__':main()
