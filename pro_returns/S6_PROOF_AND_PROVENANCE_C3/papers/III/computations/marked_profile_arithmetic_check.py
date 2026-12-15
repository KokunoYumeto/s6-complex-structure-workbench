#!/usr/bin/env python3
"""Bounded fresh C2 checks of the printed marked-profile and reciprocal formulas.
Author/checker: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Program by GPT-6 Astra (OpenAI), ChatGPT Pro mode, run S6_PROOF_AND_PROVENANCE_C2.
The literal inputs below were transcribed from the actual receiving manuscript.
This checks exact algebra and finite passports, not analytic realization, source
foundations, the large stored cochain tables, or the whole paper.
"""
from pathlib import Path
import hashlib, json, itertools, datetime
import sympy as S
import argparse

_parser = argparse.ArgumentParser(description=__doc__)
_parser.add_argument("--paper", type=Path, default=Path(__file__).resolve().parent.parent / "paper.tex")
_parser.add_argument("--receipt", type=Path, help="Optional path for the full check receipt; no file is written by default.")
_args = _parser.parse_args()

def _save_receipt(value):
    if _args.receipt is not None:
        _args.receipt.write_text(json.dumps(value, indent=2) + "\n")

BASE=Path(__file__).resolve().parent
PAPER = _args.paper
checks=[]
def check(name,condition,detail=None):
 assert bool(condition),name
 checks.append({'name':name,'passed':True,'detail':detail})
t=S.symbols('t'); P=81*t**3-9*t**2-53*t-27; Q=729*t**5-1215*t**4-1350*t**3-350*t**2-675*t-243
models={50:(3*t*(t+8),t*(t**2-20*t-8),1728*t**2*(t-1)**3),56:(3*(t-3)*P,(t-3)*Q,-2**14*3**4*t**3*(t-3)**2*(9*t+5)**2),49:(3*t,S.Rational(1,2)*t*(t+1),-S.Rational(27,4)*t**2*(t-1)**2)}
for j,(f,h,disc) in models.items():check(f'{j}:discriminant',S.expand(f**3-27*h*h-disc)==0)
for j,n,d,expected in [(50,t*(t+8)**3,64*(t-1)**3,64*(t-1)**2*(t+8)**2*(t**2-20*t-8)),(56,-(t-3)*P**3,49152*t**3*(9*t+5)**2,-245760*t**2*(9*t+5)*P**2*Q)]:
 check(f'{j}:derivative numerator',S.expand(S.diff(n,t)*d-n*S.diff(d,t)-expected)==0)
 check(f'{j}:coprime J numerator denominator',S.degree(S.gcd(n,d),t)==0)
for name,f in [('P',P),('Q',Q),('quadratic50',t*t-20*t-8)]:check(name+':squarefree',S.degree(S.gcd(f,S.diff(f,t)),t)==0)
M=S.Matrix; I=S.eye(2); Om=M([[0,1],[-1,0]])
data={50:([M([[3,7],[-1,-2]]),M([[7,12],[-3,-5]]),M([[-2,-1],[1,0]])],[M([-5,2]),M([-8,4]),M([0,1])],S.Rational(1,12)),56:([M([[5,8],[-2,-3]]),M([[27,37],[-19,-26]]),M([[61,80],[-45,-59]]),M([[4,3],[-3,-2]])],[M([-2,1]),M([0,0]),M([4,-3]),M([1,-1])],S.Rational(1,30)),49:([M([[1,1],[-1,0]]),M([[0,-1],[1,-1]]),M([[1,2],[0,1]])],[M([0,0]),M([0,-1]),M([1,0])],S.Rational(1,6))}
def wedge(a,b):return (a.T*Om*b)[0]
for j,(aa,cc,want) in data.items():
 pref=I; charges=[]; local=0
 for a,c in zip(aa,cc):
  check(f'{j}:matrix determinant {len(charges)}',a.det()==1)
  charges.append(pref*c);pref=pref*a
  z,par=(a-I).gauss_jordan_solve(c);z=z.subs({v:0 for v in par});local+=wedge(z,c)
 check(f'{j}:product one',pref==I)
 check(f'{j}:closed cocycle',sum(charges,S.zeros(2,1))==S.zeros(2,1))
 height=-local+sum(wedge(charges[i],charges[k]) for i in range(len(charges)) for k in range(i+1,len(charges)))
 check(f'{j}:exact generator height',height==want,str(height))
x,y,w=S.symbols('x y w');a49,c49,_=data[49];h=M([-x-y,x]);k=-3*x-y-w
check('49:integral quotient inverse',all((a-I)*h+k*q==v for a,q,v in zip(a49,c49,[M([x,y]),M([y,w]),M([-x-y-w,0])])))
check('49:unimodular quotient basis',M([[0,1,0],[-1,-1,0],[1,-2,-1]]).det()==-1)
x=S.symbols('x');yy=S.symbols('yy');u=2*t+6*x+1
check('49:rational parameter identity',S.expand(u*u+8*(4*x**3-3*t*x-S.Rational(1,2)*t*(t+1))-(2*x+1)**2*(8*x+1))==0)
def matchings(v):
 if not v:yield ();return
 a=v[0]
 for j in range(1,len(v)):
  b=v[j]
  for tail in matchings(v[1:j]+v[j+1:]):yield ((a,b),)+tail
def cycles(p):
 seen=set();out=[]
 for i in range(len(p)):
  if i not in seen:
   k=i;n=0
   while k not in seen:seen.add(k);n+=1;k=p[k]
   out.append(n)
 return sorted(out)
def canonical(a,b):
 out=[]
 for root in range(len(a)):
  order=[root];lab={root:0}
  for u in order:
   for v in [a[u],b[u]]:
    if v not in lab:lab[v]=len(order);order.append(v)
  if len(order)!=len(a):return None
  out.append(tuple((lab[a[u]],lab[b[u]]) for u in order))
 return min(out)
for size,a,widths,total,retained in [(4,(1,2,0,3),[1,3],3,3),(10,(1,2,0,4,5,3,7,8,6,9),[2,3,5],945,162)]:
 count=0;keep=0;classes=set()
 for mm in matchings(tuple(range(size))):
  count+=1;b=list(range(size))
  for u,v in mm:b[u]=v;b[v]=u
  if cycles(tuple(b[a[i]] for i in range(size)))!=widths:continue
  c=canonical(a,b)
  if c is not None:keep+=1;classes.add(c)
 check(f'passport{size}:matching count',count==total,count)
 check(f'passport{size}:retained count',keep==retained,keep)
 check(f'passport{size}:one class',len(classes)==1,len(classes))
As={'II':M([[1,1],[-1,0]]),'III':M([[0,1],[-1,0]]),'IV':M([[-1,1],[-1,0]]),'IIIs':M([[0,-1],[1,0]]),'IVs':M([[0,-1],[1,-1]])}
rows=[('IIIs',4,1,(S.Rational(1,2),)*2,(1,0,-1,0)),('II',6,0,(0,0),(0,0,0,0)),('II',6,0,(0,0),(0,0,0,0)),('III',4,3,(S.Rational(1,2),)*2,(0,-1,-1,0)),('IVs',3,1,(S.Rational(1,3),)*2,(1,0,-1,0)),('IVs',3,1,(S.Rational(1,3),)*2,(1,0,-1,0)),('IV',3,2,(S.Rational(1,3),)*2,(0,-1,-1,0)),('IV',3,2,(S.Rational(2,3),)*2,(0,-2,0,0))]
for j,(typ,d,r,chi,want) in enumerate(rows,1):
 A=As[typ];T=S.eye(4);T[:2,:2]=A;T[2,:2]=M([chi])*(I-A);R=T.inv();b=M([chi[1],-chi[0],0,0]);a0=M([0,0,S.Rational(r,d),0]);nu=(S.eye(4)-R)*b-2*a0
 check(f'IIIJ08 row{j}:integral origin',nu==M(want),str(tuple(nu)))
 N=sum((T**k for k in range(d)),S.zeros(4));check(f'IIIJ08 row{j}:normal kernel',N*nu==-2*d*a0)
text=PAPER.read_text();fragments={}
for tag in ['02OG','IIIJ01','IIIJ08']:
 start=text.index('\\hypertarget{tag-'+tag+'}')
 end=text.index('\\end{proof}',start)+len('\\end{proof}')
 fragments[tag]=hashlib.sha256(text[start:end].encode()).hexdigest()
receipt={'run':'S6_PROOF_AND_PROVENANCE_C2','agent':'GPT-6 Astra (OpenAI), ChatGPT Pro mode, run S6_PROOF_AND_PROVENANCE_C2','credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode','utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'paper_sha256':hashlib.sha256(PAPER.read_bytes()).hexdigest(),'fragment_sha256':fragments,'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'literal_inputs':'Transcribed from the actual printed equations; fragment hashes pin the receiving text.','scope':'Discriminants, derivative numerators, squarefreeness, three matrix/cocycle/height calculations, OS49 quotient inverse/rationality identity, exhaustive passports4/10, eight reciprocal origin/normal-kernel identities.','limit':'Primary editor fresh calculation. Does not verify analytic realization, the large integral cochain tables, whole-paper proof or independent review.','checks':checks,'passed':True}
_save_receipt(receipt)
print(json.dumps({'passed':True,'checks':len(checks),'receipt':str(_args.receipt) if _args.receipt else None},indent=2))
