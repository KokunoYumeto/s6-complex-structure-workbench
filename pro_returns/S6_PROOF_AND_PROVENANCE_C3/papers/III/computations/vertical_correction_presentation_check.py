#!/usr/bin/env python3
"""Exact bounded audit of the sixteen III02LS vertical-correction fillings.

Program by GPT-6 Astra (OpenAI), ChatGPT Pro mode, run S6_PROOF_AND_PROVENANCE_C2,
13 December 2026.

Requires Python 3 and SymPy 1.14 or later.

Reads the actual Q110 OS45/default matrices and cocycles, constructs the
singular-first 23-by-59 integer bar presentation from the printed formulas,
and checks its Smith quotient and the primitive vanishing-vector lattice.
No inherited audit or data file is imported. This tests the finite integer
presentations, not the analytic cap realization, tensor-origin comparison,
general vertical-correction theorem, or independent reviewer gate.
"""
from pathlib import Path
from datetime import datetime, timezone
from itertools import combinations
import hashlib, json, math, re
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.matrices import DomainMatrix
from sympy.polys.matrices.normalforms import smith_normal_decomp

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
TEXT=PAPER.read_text()
START=TEXT.index('\\begin{definition}[Ordered elliptic profile data]')
END=TEXT.index('\\begin{proposition}[Degree-one whole-fibre linearizations]',START)
INPUT=TEXT[START:END]
PAT=re.compile(r'^\s*45&\\mathrm\{base\}&(\d+)&I_\{(\d+)\}&(-?\d+)&(-?\d+)&(-?\d+)&(-?\d+)&(-?\d+)&(-?\d+)\\\\',re.M)
PAIRS=list(combinations(range(4),2));J=sp.Matrix([[0,1],[-1,0]])
E=sp.eye(4);W=sp.eye(6);CHECKS=[]
def check(name,truth,detail=None):
    CHECKS.append({'name':name,'pass':bool(truth),'detail':detail})
def smith(M):
    S=smith_normal_form(M,domain=sp.ZZ)
    return [abs(int(S[i,i])) for i in range(min(S.shape)) if S[i,i]]
def wedge(T):
    return sp.Matrix([[T.extract(ii,jj).det() for jj in PAIRS] for ii in PAIRS])
def p(x,y):
    return sp.Matrix([x[i]*y[j] for i,j in PAIRS])
def f(T,x):
    WT=wedge(T);out=sp.zeros(6,1)
    for i in range(4):
        out-=x[i]*(x[i]-1)/2*p(T[:,i],T[:,i])
        for j in range(i+1,4):
            out-=x[i]*x[j]*(p(T[:,i],T[:,j])-WT*p(E[:,i],E[:,j]))
    return out
def bezout(a,b):
    s,t,g=map(int,sp.gcdex(int(a),int(b)))
    assert a*s+b*t==g and g==1
    return s,t
ENTRIES=[]
for m in PAT.finditer(INPUT):
    place,nu,aa,bb,cc,dd,x,y=map(int,m.groups())
    B=sp.Matrix([[aa,bb],[cc,dd]]);g=sp.Matrix([x,y]);N=B-sp.eye(2)
    u=next(N[:,i] for i in range(2) if N[:,i]!=sp.zeros(2,1))
    u=u/math.gcd(*map(int,u))
    if next(int(v) for v in u if v)<0:u=-u
    k=int(next(g[i]/u[i] for i in range(2) if u[i]))
    ss,tt=bezout(u[0],u[1]);v=sp.Matrix([-tt,ss])
    ENTRIES.append((place,nu,B,g,u,v,k))
ENTRIES.sort();check('five actual OS45/default entries',len(ENTRIES)==5)
for a,b in [(2,4),(4,2)]:
  for selected in range(1,5):
    returns=[];Hs=[];fibres=[];fixeds=[];vanishing=[]
    for i,(_,nu,B,g,u,v,k) in enumerate(ENTRIES):
      r=-a*g.T*J*B;T=sp.eye(4);T[:2,:2]=B;T[:2,3]=b*g;T[2,:2]=r
      T[2,3]=-sp.Rational(a*b*k*k,nu)+int(i==selected)
      short=sp.Matrix.hstack(sp.Matrix([u[0],u[1],0,0]),E[:,2])
      long=sp.Matrix.hstack(sp.Matrix([v[0],v[1],0,0]),E[:,3])
      if i==selected:
        C=sp.Matrix([[1,b*k],[-a*k,1-a*b*k*k]])
        H=sp.Matrix.hstack(short*C[:,0],long[:,0],short*C[:,1],long[:,1])
        normal=sp.eye(4);normal[0,1]=normal[2,3]=1
        fibres.append(wedge(H)*sp.Matrix.hstack(W[:,1],W[:,2]+W[:,3]))
        fixeds.append(H[:,[0,2]]);vanishing.extend([H[:,0],H[:,2]])
      else:
        d=math.gcd(nu,a*k);nr=nu//d;A=a*k//d;br=b*k//nr
        theta,sigma=bezout(nr,A);xx,yy=bezout(d,br)
        CS=sp.Matrix([[nr,sigma],[-A,theta]]);CL=sp.Matrix([[xx,-br],[yy,d]])
        H=sp.Matrix.hstack(short*CS[:,0],long*CL[:,0],short*CS[:,1],long*CL[:,1])
        normal=sp.eye(4);normal[0,1]=1
        fibres.append(wedge(H)*sp.Matrix.hstack(W[:,1],W[:,2]))
        fixeds.append(H[:,[0,2,3]]);vanishing.append(H[:,0])
      check(f'{a,b,selected,i}:literal cap normal form',H.det()==1 and H.inv()*T*H==normal)
      returns.append(T);Hs.append(H)
    prod=sp.eye(4)
    for T in returns:prod=prod*T
    check(f'{a,b,selected}:ordered product',prod==sp.eye(4))
    D=sp.Matrix.hstack(*(T-sp.eye(4) for T in returns))
    R=sp.Matrix.hstack(*(wedge(T)-sp.eye(6) for T in returns))
    sd,ud,vd=[z.to_Matrix() for z in smith_normal_decomp(DomainMatrix.from_Matrix(D).convert_to(sp.ZZ))]
    K=vd[:,3:];Ki=vd.inv()[3:,:]
    check(f'{a,b,selected}:primitive graph and fibre input',smith(D)==[1,1,1] and D*K==sp.zeros(4,17) and Ki*K==sp.eye(17) and smith(R)==[1,1,1,1,2])
    basecols=[R.col_join(sp.zeros(17,30)),sp.Matrix.hstack(*fibres).col_join(sp.zeros(17,10))]
    for i,F in enumerate(fixeds):
      for j in range(F.cols):
        u=F[:,j];graph=sp.zeros(20,1);graph[4*i:4*i+4,0]=u
        basecols.append(f(returns[i],u).col_join(Ki*graph))
    suffix=[]
    for i in range(5):
      P=sp.eye(4)
      for T in returns[i+1:]:P=P*T
      suffix.append(P)
    def ordinary(u):
      return (-sum((f(T,P*u) for T,P in zip(returns,suffix)),sp.zeros(6,1)),sp.Matrix.vstack(*(-P*u for P in suffix)))
    check(f'{a,b,selected}:primitive toric vanishing lattice',smith(sp.Matrix.hstack(*vanishing)[:3,:])==[1,1,1])
    for e in [-1,1]:
      cols=basecols.copy();vcl=-e*E[:,3]
      for u in [E[:,j] for j in range(4)]:
        co,go=ordinary(u);cols.append((co-p(u,vcl)+p(vcl,u)).col_join(Ki*go))
      co,go=ordinary(vcl);cols.append(co.col_join(Ki*go))
      M=sp.Matrix.hstack(*cols)
      factors=smith(M)
      check(f'{a,b,selected,e}:full23by59 integer presentation',M.shape==(23,59) and factors==[1]*22+[b],{'shape':M.shape,'nonzero_smith':factors})
      check(f'{a,b,selected,e}:integrality',all(sp.denom(x)==1 for x in M))
RECEIPT={'run':'S6_PROOF_AND_PROVENANCE_C2','agent':'GPT-6 Astra (OpenAI), ChatGPT Pro mode, run S6_PROOF_AND_PROVENANCE_C2','credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode','recorded_utc':datetime.now(timezone.utc).isoformat(),'scope':__doc__,'paper_sha256':hashlib.sha256(PAPER.read_bytes()).hexdigest(),'input_fragment_sha256':hashlib.sha256(INPUT.encode()).hexdigest(),'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'passed':sum(x['pass'] for x in CHECKS),'total':len(CHECKS),'checks':CHECKS}
out=_args.receipt;_save_receipt(RECEIPT)
print(json.dumps({'passed':RECEIPT['passed'],'total':RECEIPT['total'],'receipt':(str(out) if out else None)},indent=2))
if RECEIPT['passed']!=RECEIPT['total']:
    print(json.dumps([x for x in CHECKS if not x['pass']],indent=2));raise SystemExit(1)
