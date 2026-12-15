#!/usr/bin/env python3
"""Exact bounded checks of the finite arithmetic in III 02LL.

Program by GPT-6 Astra (OpenAI), ChatGPT Pro mode, run S6_PROOF_AND_PROVENANCE_C2,
13 December 2026.

Reads the actual ordered profile definition. Derives the seven critical-cycle
degrees from its rank-one data and the stated geometric degree formulas;
derives the four integral character representatives by exact rational Green
inversion. Also checks the printed cusp wall matrices and five explicit
physical bivectors. This does not certify geometric realization, characteristic
bordism, stable framing, source foundations, or the whole classification.
"""
from pathlib import Path
from datetime import datetime, timezone
from fractions import Fraction
import hashlib, json, math, re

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
start=TEXT.index('\\begin{definition}[Ordered elliptic profile data]')
end=TEXT.index('\\begin{proposition}[Degree-one whole-fibre linearizations]',start)
INPUT=TEXT[start:end]
PAT=re.compile(r'^\s*(45|55)&\\mathrm\{base\}&(\d+)&I_\{(\d+)\}&(-?\d+)&(-?\d+)&(-?\d+)&(-?\d+)&(-?\d+)&(-?\d+)\\\\',re.M)
profiles={};checks=[]
def check(name,condition,detail=None):
 checks.append(dict(name=name,pass_=bool(condition),detail=detail))
for m in PAT.finditer(INPUT):
 osid,i,nu,aa,bb,cc,dd,x,y=map(int,m.groups())
 N=((aa-1,bb),(cc,dd-1))
 col=next((N[0][j],N[1][j]) for j in range(2) if N[0][j] or N[1][j])
 g=math.gcd(*col);u=tuple(v//g for v in col)
 if next(v for v in u if v)<0:u=tuple(-v for v in u)
 k=next(Fraction(v,w) for v,w in zip((x,y),u) if w)
 check(f'{osid}/{i}: literal primitive rank-one data',k.denominator==1 and (x,y)==tuple(int(k)*v for v in u) and N==((-nu*u[0]*u[1],nu*u[0]*u[0]),(-nu*u[1]*u[1],nu*u[0]*u[1])))
 # Q110 has one-based places; D44.13 explicitly uses the zero-based i_0.
 profiles.setdefault(osid,[]).append((i-1,nu,int(k)))
for osid,a,c,selected,expected in [(45,1,8,(1,2,3,4),(-32,24,24,-32)),(55,5,4,(2,3,4),(72,-28,72))]:
 for i0,want in zip(selected,expected):
  degrees=[]
  for i,nu,k in profiles[osid]:
   degree=a-a*c*k-c+a*c*c*k*k if i==i0 else Fraction(-c*math.gcd(nu,a*k)**2,nu)
   degrees.append(degree)
  total=sum(degrees)
  check(f'{osid}/{i0}: critical degree and integral linking',total==want and (total/c).denominator==1,dict(degrees=[str(v) for v in degrees],total=str(total),linking=str(-total/c)))
for c,r,D,t,want in [(4,0,25,1,[0,-9,-12,-9]),(4,2,5,1,[0,1,3,1]),(8,4,1,3,[0,1,1,1,2,1,1,1]),(8,0,-7,3,[0,4,6,7,8,7,6,4])]:
 q=[Fraction(-j*(c-j),2*c) for j in range(c)]
 lap=[2*q[j]-q[(j-1)%c]-q[(j+1)%c] for j in range(c)]
 check(f'{c}/{r}/{D}/{t}: exact Green identity',lap==[Fraction(int(j==0))-Fraction(1,c) for j in range(c)])
 value=[Fraction(0) for _ in range(c)]
 for j in range(c):
  value[(j+r)%c]+=D*q[j]
  value[(t*j)%c]-=q[j]
 value=[v-value[0] for v in value]
 check(f'{c}/{r}/{D}/{t}: integral character representative',value==want,dict(vector=[str(v) for v in value],augmentation=str(sum(value)),refined=str((-6*sum(value))%c)))
M=[[1,0,0],[-1,-1,1],[0,1,0]];Mi=[[1,0,0],[0,0,1],[1,1,1]]
check('cusp wall inverse in both directions',all(sum(A[i][k]*B[k][j] for k in range(3))==int(i==j) for A,B in [(M,Mi),(Mi,M)] for i in range(3) for j in range(3)))
bivectors=[(0,0,0,-12,0,5),(3,0,1,-12,0,4),(5,-24,-8,0,4,-19),(0,0,0,0,0,1),(0,4,0,0,0,1)]
values=[5*v[0]-4*v[5] for v in bivectors]
check('five explicit physical preimages have printed degrees',values==[-20,-1,101,-4,-4] and sum(values)==72,values)
receipt=dict(run='S6_PROOF_AND_PROVENANCE_C2',agent='GPT-6 Astra (OpenAI), ChatGPT Pro mode, run S6_PROOF_AND_PROVENANCE_C2',credit='GPT-6 Astra (OpenAI), ChatGPT Pro mode',recorded_utc=datetime.now(timezone.utc).isoformat(),scope=__doc__,paper_sha256=hashlib.sha256(PAPER.read_bytes()).hexdigest(),input_fragment_sha256=hashlib.sha256(INPUT.encode()).hexdigest(),script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),passed=sum(c['pass_'] for c in checks),total=len(checks),checks=checks)
out=_args.receipt
_save_receipt(receipt)
print(json.dumps({k:receipt[k] for k in ['passed','total']}))
if receipt['passed']!=receipt['total']:
 print(json.dumps([c for c in checks if not c['pass_']],indent=2));raise SystemExit(1)
