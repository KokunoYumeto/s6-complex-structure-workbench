#!/usr/bin/env python3
"""Exact bounded check of the actual 02KY normal-closure tables.

GPT-6 Astra (OpenAI), ChatGPT Pro mode, run S6_PROOF_AND_PROVENANCE_C2,
13 December 2026.
Reads actual Q110 and 02KY TeX rows. Checks every displayed Bezout witness,
its natural-row count, the primitive cusp matrices for every accepted pair,
and both exceptional odd-star bases and square monodromies. This is not a
check of local geometric cap realizations, source foundations, or all III.
"""
from pathlib import Path
import re,json,math,hashlib
from datetime import datetime,timezone
import sympy as s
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
text=PAPER.read_text(); J=s.Matrix([[0,1],[-1,0]]); checks=[]
def check(name,condition,data=None):checks.append({'name':name,'pass':bool(condition),'data':data})
def frag(a,b):
 i=text.index(a);return text[i:text.index(b,i)]
profile=frag(r'\begin{definition}[Ordered elliptic profile data]',r'\begin{proposition}[Degree-one whole-fibre linearizations]')
block=frag(r'\begin{theorem}[Fundamental groups for all logarithmic orders]',r'\begin{definition}[The two-component OS56 family]')
pat=re.compile(r'^\s*(43|45|46|47|49|50|55|56)&\\mathrm\{(base|II|III|IV)\}&(\d+)&([^&]+)&(-?\d+)&(-?\d+)&(-?\d+)&(-?\d+)&(-?\d+)&(-?\d+)\\\\',re.M)
profiles={}
for m in pat.finditer(profile):
 nums=list(map(int,m.groups()[4:]));profiles.setdefault((int(m[1]),m[2]),[]).append((int(m[3]),m[4],s.Matrix(2,2,nums[:4]),s.Matrix(nums[4:])))
for v in profiles.values():v.sort()
den={43:2,45:8,46:4,47:14,49:6,50:12,55:20,56:30}
def mult(kind):
 m=re.fullmatch(r'I_\{(\d+)\}',kind);return int(m[1]) if m else None
def order(A,g,kind):
 n=mult(kind)
 if n:
  B=A-s.eye(2);u=next(B[:,i] for i in range(2) if B[:,i]!=s.zeros(2,1));u=u/math.gcd(*map(int,u));k=next(g[i]/u[i] for i in range(2) if u[i]);return n//math.gcd(n,int(k))
 return int(s.ilcm(*[int(s.denom(x)) for x in (A-s.eye(2)).inv()*g]))
def vec(x):return s.Matrix(list(map(int,x.split(','))))
pat2=re.compile(r'^\s*(43|45|46|47|49|50|55|56)&\\mathrm\{(base|II|III|IV)\}&(\d+)&\(([^)]+)\)&\(([^)]+)\)&\(([^)]+)\)&(\d+)&(\d+)\\\\',re.M)
accepted_total=ordinary_total=0;rows=0
for m in pat2.finditer(block):
 rows+=1;key=(int(m[1]),m[2]);pos=int(m[3]);u,v=vec(m[4]),vec(m[5]);ts=list(map(int,m[6].split(',')));det,h=int(m[7]),int(m[8]);entries=profiles[key];_,kind,A,g=entries[pos-1];n=mult(kind)
 check(f'{key}/{pos}:sum witness',len(ts)==len(entries) and sum((c*e[2]*u for c,e in zip(ts,entries)),s.zeros(2,1))==v)
 check(f'{key}/{pos}:det witness',s.Matrix.hstack(u,v).det()==det)
 check(f'{key}/{pos}:transvection',n is not None and A-s.eye(2)==n*u*u.T*J)
 k=next(g[i]/u[i] for i in range(2) if u[i]);check(f'{key}/{pos}:section direction',g==k*u and s.denom(k)==1)
 orders=[order(e[2],e[3],e[1]) for e in entries]; pairs=[]
 for a in s.divisors(den[key[0]]//n):
  b=den[key[0]]//(n*a)
  if (n==1 or (a*k-b*k)%n==0 and a*k%n in {1%n,-1%n}) and all(a%o==0 or b%o==0 for i,o in enumerate(orders) if i!=pos-1):pairs.append((a,b))
 check(f'{key}/{pos}:natural count',len(pairs)==h,len(pairs));accepted_total+=h
 if det==1:ordinary_total+=h
 for a,b in pairs:
  C=s.Matrix([[n,b*k],[-a*k,(1-a*b*k*k)/n]])
  Ci=s.Matrix([[(1-a*b*k*k)/n,-b*k],[a*k,n]])
  check(f'{key}/{pos}/{a},{b}:primitive cusp inverse',all(s.denom(x)==1 for x in C) and C*Ci==s.eye(2) and C.det()==1)
check('52 table positions',rows==52,rows)
check('172 natural rows',accepted_total==172,accepted_total)
check('170 unit-determinant rows',ordinary_total==170,ordinary_total)
e=s.eye(4)
for a,b,w,H,Hi in [(1,4,s.Matrix([2,0,1,0]),s.Matrix.hstack(s.Matrix([2,0,1,0]),e[:,1],-e[:,0],2*e[:,1]+e[:,3]),s.Matrix([[0,0,1,0],[0,1,0,-2],[-1,0,2,0],[0,0,0,1]])),(4,1,s.Matrix([1,0,2,0]),s.Matrix.hstack(s.Matrix([1,0,2,0]),-e[:,3],e[:,2],e[:,1]+2*e[:,3]),s.Matrix([[1,0,0,0],[0,2,0,-1],[-2,0,1,0],[0,1,0,0]]))]:
 T=s.Matrix([[-1,-3,0,b],[0,-1,0,b],[-a,-2*a,1,3],[0,0,0,1]])
 E=s.eye(4);E[0,1]=3
 check(f'odd star{a}:inverse basis',H*Hi==s.eye(4) and H.det()==1)
 check(f'odd star{a}:square',Hi*T*T*H==E)
 check(f'odd star{a}:new relation kills residual Z3',math.gcd(3,int(w[0]))==1)
receipt={'run':'S6_PROOF_AND_PROVENANCE_C2','agent':'GPT-6 Astra (OpenAI), ChatGPT Pro mode, run S6_PROOF_AND_PROVENANCE_C2','credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode','recorded_utc':datetime.now(timezone.utc).isoformat(),'paper_sha256':hashlib.sha256(PAPER.read_bytes()).hexdigest(),'fragment_sha256':hashlib.sha256(block.encode()).hexdigest(),'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'passed':sum(c['pass'] for c in checks),'total':len(checks),'scope':__doc__,'checks':checks}
p=_args.receipt;_save_receipt(receipt)
print(json.dumps({'passed':receipt['passed'],'total':receipt['total'],'rows':rows,'receipt':(str(p) if p else None)}))
if receipt['passed']!=receipt['total']:
 print(json.dumps([c for c in checks if not c['pass']],indent=2));raise SystemExit(1)
