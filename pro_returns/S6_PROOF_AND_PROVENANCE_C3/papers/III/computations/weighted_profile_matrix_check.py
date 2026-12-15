#!/usr/bin/env python3
"""Bounded exact input and polynomial checks for III02LA/02LD/02LH.

Program by GPT-6 Astra (OpenAI), ChatGPT Pro mode, run S6_PROOF_AND_PROVENANCE_C2,
13 December 2026.

Reads actual Q110 matrices/cocycles, derives natural rows from literal component
equations, checks the21 universal primitive profile images and172 weight-one
graph/wedge images and complete weight-one fixed-normal graph images, then
checks the displayed weighted Engel polynomial maps.
It also derives the495/459 starred-cap pattern scopes. General-weight proofs,
cap geometry, source foundations, torsion splitting and large cochain matrices
are not certified by these finite/polynomial checks. No inherited audit/data is
imported.
"""
from pathlib import Path
from datetime import datetime, timezone
from itertools import combinations
from collections import Counter
import hashlib,json,math,re
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form

import argparse

_parser = argparse.ArgumentParser(description=__doc__)
_parser.add_argument("--paper", type=Path, default=Path(__file__).resolve().parent.parent / "paper.tex")
_parser.add_argument("--receipt", type=Path, help="Optional path for the full check receipt; no file is written by default.")
_args = _parser.parse_args()

def _save_receipt(value):
    if _args.receipt is not None:
        _args.receipt.write_text(json.dumps(value, indent=2) + "\n")

HERE=Path(__file__).resolve().parent
PAPER = _args.paper
TEXT=PAPER.read_text();start=TEXT.index('\\begin{definition}[Ordered elliptic profile data]');end=TEXT.index('\\begin{proposition}[Degree-one whole-fibre linearizations]',start);INPUT=TEXT[start:end]
PAT=re.compile(r'^\s*(43|45|46|47|49|50|55|56)&\\mathrm\{(base|II|III|IV)\}&(\d+)&([^&]+)&(-?\d+)&(-?\d+)&(-?\d+)&(-?\d+)&(-?\d+)&(-?\d+)\\\\',re.M)
J=sp.Matrix([[0,1],[-1,0]]);D={43:2,45:8,46:4,47:14,49:6,50:12,55:20,56:30};PROFILES={};CHECKS=[];pairs=list(combinations(range(4),2))
def check(name,condition,detail=None):CHECKS.append({'name':name,'pass':bool(condition),'detail':detail})
def integral(v):return all(sp.denom(x)==1 for x in v)
def wedge(T):return sp.Matrix([[T.extract(ii,jj).det() for jj in pairs] for ii in pairs])
def smith(M):
 S=smith_normal_form(M,domain=sp.ZZ)
 return [abs(int(S[i,i])) for i in range(min(S.shape)) if S[i,i]]
for m in PAT.finditer(INPUT):
 osid,profile,place,kind=int(m[1]),m[2],int(m[3]),m[4];aa,bb,cc,dd,x,y=map(int,m.groups()[4:]);A=sp.Matrix([[aa,bb],[cc,dd]]);g=sp.Matrix([x,y]);mul=re.fullmatch(r'I_\{(\d+)\}',kind)
 if mul:
  nu=int(mul[1]);N=A-sp.eye(2);u=next(N[:,i] for i in range(2) if N[:,i]!=sp.zeros(2,1));u=u/math.gcd(*map(int,u))
  if next(int(v) for v in u if v)<0:u=-u
  k=int(next(g[i]/u[i] for i in range(2) if u[i]));z=None
 else:nu=None;k=None;z=(A-sp.eye(2)).inv()*g
 PROFILES.setdefault((osid,profile),[]).append({'place':place,'kind':kind,'A':A,'g':g,'nu':nu,'k':k,'z':z,'u':u if nu is not None else None})
NATURAL=[];broad=Counter();star_original=Counter();norm_counts=Counter()
for key,entries in PROFILES.items():
 entries.sort(key=lambda e:e['place']);U2=sp.Matrix.hstack(*(e['A']-sp.eye(2) for e in entries[:-1]));U3=sp.Matrix.hstack(*((e['A']-sp.eye(2)).col_join(-e['g'].T*J*e['A']) for e in entries[:-1]))
 check(f'{key}:two universal primitive profile images',smith(U2)==[1,1] and smith(U3)==[1,1,1])
 for selected in entries:
  nu=selected['nu']
  if nu is None or D[key[0]]%nu:continue
  for aa in sp.divisors(D[key[0]]//nu):
   a=int(aa);b=D[key[0]]//(nu*a);k=selected['k'];cyclic=[int(j==a*k%nu)-int(j==0)-int(j==(a-b)*k%nu)+int(j==-b*k%nu) for j in range(nu)]
   matches=[h for h in range(nu) if cyclic==[-2*int(j==h)+int(j==(h-1)%nu)+int(j==(h+1)%nu) for j in range(nu)]]
   if not matches or math.gcd(nu,b*k)!=1:continue
   good=True
   for e in entries:
    if e is selected:continue
    if e['nu'] is not None:
     n=e['nu'];c=e['k'];good &= all(int(j==a*c%n)-int(j==0)-int(j==(a-b)*c%n)+int(j==-b*c%n)==0 for j in range(n))
    else:good &= integral(a*e['z']) or integral(b*e['z'])
   if not good:continue
   row=key+(a,b,selected['place']);NATURAL.append(row);returns=[];nfinite=nstar=nmul=0
   for e in entries:
    A=e['A'];g=e['g'];beta=-a*g.T*J*A;T=sp.eye(4);T[:2,:2]=A;T[:2,3]=b*g;T[2,:2]=beta
    if e['nu'] is not None:
     T[2,3]=sp.Rational(-a*b*e['k']**2+int(e is selected),e['nu'])
     if e is not selected and a*e['k']%e['nu']:nmul+=1
    else:
     T[2,3]=(beta*(b*e['z']))[0];power=sp.eye(2);h=None
     for j in range(1,13):
      power=power*A
      if power==sp.eye(2):h=j;break
     if h:
      nfinite+=1;nstar+=e['kind'] in {'III^{*}','IV^{*}'};q=abs(int((A-sp.eye(2)).det()));g0=math.lcm(*(int(sp.denom(v)) for v in b*e['z']));norm_counts[q,g0]+=1
    returns.append(T)
   check(f'{row}:integral marked returns',all(integral(T) for T in returns))
   prod=sp.eye(4)
   for T in returns:prod=prod*T
   check(f'{row}:ordered marked product',prod==sp.eye(4))
   G=sp.Matrix.hstack(*(T-sp.eye(4) for T in returns[:-1]))[:3,:]
   E=sp.Matrix.hstack(*(wedge(T)-sp.eye(6) for T in returns[:-1]))
   check(f'{row}:weight-one graph and wedge primitive images',smith(G)==[1,1,1] and smith(E)==[1,1,1,1,1])
   fixed=[];delta=sp.eye(4)[:,2];fixed_ok=True
   for e,T in zip(entries,returns):
    if e['nu'] is not None:
     u=e['u'];uu=sp.Matrix([u[0],u[1],0,0])
     if e is selected:F=sp.Matrix.hstack(delta,uu)
     else:
      ss,tt,gg=map(int,sp.gcdex(int(u[0]),int(u[1])));r=sp.Matrix([-tt,ss]);nu0=e['nu'];kk=e['k']
      if a*kk%nu0==0:ell=sp.Matrix([-b*kk*r[0],-b*kk*r[1],0,nu0])
      else:ell=sp.Matrix([-sp.Rational(b*kk,nu0)*r[0],-sp.Rational(b*kk,nu0)*r[1],0,1])
      F=sp.Matrix.hstack(delta,uu,ell)
    else:
     zQ=b*e['z'];g0=math.lcm(*(int(sp.denom(v)) for v in zQ));ell=sp.Matrix([-g0*zQ[0],-g0*zQ[1],0,g0]);F=sp.Matrix.hstack(delta,ell)
    fixed_ok &= integral(F) and T*F==F and F.cols==4-(T-sp.eye(4)).rank() and smith(F)==[1]*F.cols;fixed.append(F)
   N=len(entries);blocks=[];delta_relation=[]
   for i,F in enumerate(fixed):
    B=sp.zeros(4*(N-1),F.cols)
    if i<N-1:B[4*i:4*i+4,:]=F
    else:
     for j in range(N-1):
      suffix=sp.eye(4)
      for k0 in range(j+1,N-1):suffix=suffix*returns[k0]
      B[4*j:4*j+4,:]=-suffix*F
    blocks.append(B);delta_relation.extend([1]+[0]*(F.cols-1))
   B=sp.Matrix.hstack(*blocks)
   check(f'{row}:complete primitive fixed-normal graph image',fixed_ok and G*B==sp.zeros(3,B.cols) and smith(B)==[1]*(4*N-7) and B.cols==4*N-6 and B*sp.Matrix(delta_relation)==sp.zeros(4*(N-1),1))
   broad[key]+=2**(nfinite+nmul);star_original[key]+=2**(nfinite-nstar+nmul)
check('172 literal natural rows',len(NATURAL)==172,len(NATURAL))
check('495 broad and459 all-star-original patterns',(sum(broad.values()),sum(star_original.values()))==(495,459),[sum(broad.values()),sum(star_original.values())])
check('Exact36 excluded pattern distribution',{k:broad[k]-star_original[k] for k in broad if broad[k]!=star_original[k]}=={(43,'base'):6,(43,'II'):4,(49,'base'):14,(49,'II'):4,(49,'III'):8})
check('Five norm-coordinate position counts',norm_counts==Counter({(1,1):34,(2,1):17,(2,2):17,(3,1):17,(3,3):17}),{str(k):v for k,v in norm_counts.items()})
d=sp.Symbol('d',integer=True,positive=True);I=sp.eye(4);delta,a,b,gamma=[I[:,i] for i in range(4)]
A0=sp.Matrix([[1,-1,0,2*d],[0,-1,-1,6*d],[0,1,0,0],[0,0,0,1]])
A1=sp.Matrix([[1,0,1,-3*d],[0,0,1,0],[0,-1,0,6*d],[0,0,0,1]])
Ai=sp.Matrix([[1,0,0,d],[0,1,1,0],[0,0,1,0],[0,0,0,1]])
check('Weighted Engel polynomial orders and product',A0**3==I and A1**4==I and sp.simplify(A0*A1*Ai)==I)
u0=gamma+2*d*(a+b);u1=gamma+3*d*(a+b)
cols=[(-delta).col_join(-delta),b.col_join(-a),delta.col_join(sp.zeros(4,1)),u0.col_join(sp.zeros(4,1)),sp.zeros(4,1).col_join(u1)]
G=sp.Matrix.hstack(A0-I,A1-I);K=sp.Matrix.hstack(*cols)
check('Weighted Engel five graph columns and primitive minor',sp.simplify(G*K)==sp.zeros(4,5) and sp.expand(K.extract([0,2,3,4,7],range(5)).det())==-1)
E0=wedge(A0)-sp.eye(6);E1=wedge(A1)-sp.eye(6);s=[sp.eye(6)[:,i] for i in range(6)]
p1=E0*s[3];p2=E1*s[3];p5=-E0*s[4]-E1*s[5]-d*p1+4*d*p2;p6=2*d*p1-E0*s[5]-p5;p3=E1*s[5]-p5+p6-3*d*p1-6*d*p2
check('Weighted Engel five displayed wedge preimages',all(sp.simplify(x-y)==sp.zeros(6,1) for x,y in [(p1,s[0]),(p2,s[1]),(p5,s[4]),(p6,s[5]),(p3,s[2]+6*d*s[3])]))
T=sp.eye(4);T[0,1]=1;T[2,3]=d;E=wedge(T)-sp.eye(6);Q=sp.Matrix([[1,0,0,0,0,0],[0,0,-d,1,0,0],[0,0,0,0,1,0],[0,0,0,0,0,1]]);section=sp.Matrix.hstack(s[0],s[3],s[4],s[5])
check('All-weight cusp quotient and exact relation preimages',Q*section==sp.eye(4) and sp.simplify(Q*E)==sp.zeros(4,6) and E*s[3]==s[1] and sp.simplify(E*(s[4]-d*s[3]))==s[2]+d*s[3])
receipt={'run':'S6_PROOF_AND_PROVENANCE_C2','agent':'GPT-6 Astra (OpenAI), ChatGPT Pro mode, run S6_PROOF_AND_PROVENANCE_C2','credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode','recorded_utc':datetime.now(timezone.utc).isoformat(),'scope':__doc__,'paper_sha256':hashlib.sha256(PAPER.read_bytes()).hexdigest(),'input_fragment_sha256':hashlib.sha256(INPUT.encode()).hexdigest(),'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'passed':sum(c['pass'] for c in CHECKS),'total':len(CHECKS),'checks':CHECKS}
out=_args.receipt;_save_receipt(receipt);print(json.dumps({'passed':receipt['passed'],'total':receipt['total'],'receipt':(str(out) if out else None)},indent=2))
if receipt['passed']!=receipt['total']:
 print(json.dumps([c for c in CHECKS if not c['pass']],indent=2));raise SystemExit(1)
