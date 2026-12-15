#!/usr/bin/env python3
"""Exact bounded audit of the weighted OS45 manuscript unit III02LV.

Program by GPT-6 Astra (OpenAI), ChatGPT Pro mode, run S6_PROOF_AND_PROVENANCE_C2,
13 December 2026.

Requires Python 3 and SymPy 1.14 or later.

Reads actual Q110 data; derives the nonprimitive cusp kernel from its full
sixteen-cell group-ring presentation; constructs the complete23by59 integer
bar matrix and checks the printed cyclic cochain. Checks the complete critical
bivector/prism identity, support and component values, primitive cubic and
finite localization sums. No inherited audit/data is imported. Geometric
realization, source proofs, the equivariant link and whole classification are
outside these finite checks.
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
# The cusp period quotient has sixteen cells, with x=-e1 and y=delta.
Dcell=16;Id=sp.eye(Dcell);Z=sp.zeros(Dcell)
def shift(a,b):
 return sp.Matrix.hstack(*(Id[:,2*((r+a)%8)+(t+b)%2] for r in range(8) for t in range(2)))
Xm=shift(1,0)-Id;Ym=shift(0,1)-Id
HB=sp.BlockMatrix([[-Ym,Z],[Xm,-Ym],[Z,Xm]]).as_explicit()
def geom(a,axis):
 if a>=0:return sum((shift(j,0) if axis==0 else shift(0,j) for j in range(a)),sp.zeros(Dcell))
 return -sum((shift(j,0) if axis==0 else shift(0,j) for j in range(a,0)),sp.zeros(Dcell))
def ann(a,b,p0,q0):
 sx=geom(p0,0)*Id[:,0];sy=shift(p0,0)*geom(q0,1)*Id[:,0]
 return sp.Matrix.vstack(a*sx,b*sx+a*sy,b*sy)
Ann=sp.Matrix.hstack(ann(-1,0,-8,-6),ann(-1,0,-24,-16),-ann(0,1,-8,-6),ann(0,1,-24,-16))
CC=Ann.row_join(-HB)
dd,uu,vv=[a.to_Matrix() for a in smith_normal_decomp(DomainMatrix.from_Matrix(CC).convert_to(sp.ZZ))]
rank=sum(bool(dd[i,i]) for i in range(min(dd.shape)));ker=vv[:4,rank:]
kg=sp.Matrix([24,-8,16,6])
check('complete nonprimitive cusp mixed kernel',rank==33 and ker.rank()==1 and smith(ker)==[2] and all(kg.row_join(ker[:,j]).rank()==1 for j in range(ker.cols)))
a,b=2,8;returns=[];fibres=[];fixeds=[]
for i,(_,nu,B,g,u,v,k) in enumerate(ENTRIES):
 beta=-a*g.T*J*B;T=sp.eye(4);T[:2,:2]=B;T[:2,3]=b*g;T[2,:2]=beta
 T[2,3]=-sp.Rational(a*b*k*k,nu)+2*int(i==0)
 short=sp.Matrix.hstack(sp.Matrix([u[0],u[1],0,0]),E[:,2]);long=sp.Matrix.hstack(sp.Matrix([v[0],v[1],0,0]),E[:,3])
 if i==0:
  fibres.append(sp.Matrix.hstack(W[:,1],sp.Matrix([24,0,-8,16,0,6])))
  fixeds.append(E[:,[0,2]])
 else:
  nd=math.gcd(nu,a*k);nr=nu//nd;ak=a*k//nd;br=b*k//nr
  theta,sigma=bezout(nr,ak);xx,yy=bezout(nd,br)
  CS=sp.Matrix([[nr,sigma],[-ak,theta]]);CL=sp.Matrix([[xx,-br],[yy,nd]])
  H=sp.Matrix.hstack(short*CS[:,0],long*CL[:,0],short*CS[:,1],long*CL[:,1])
  normal=sp.eye(4);normal[0,1]=1
  check(f'primitive other cap{i}',H.det()==1 and H.inv()*T*H==normal)
  fibres.append(wedge(H)*sp.Matrix.hstack(W[:,1],W[:,2]));fixeds.append(H[:,[0,2,3]])
 returns.append(T)
prod=sp.eye(4)
for T in returns:prod=prod*T
check('weighted full ordered product and cusp matrix',prod==sp.eye(4) and returns[0]==sp.Matrix([[1,8,0,24],[0,1,0,0],[0,-6,1,-16],[0,0,0,1]]))
D=sp.Matrix.hstack(*(T-sp.eye(4) for T in returns));R=sp.Matrix.hstack(*(wedge(T)-sp.eye(6) for T in returns))
sd,ud,vd=[z.to_Matrix() for z in smith_normal_decomp(DomainMatrix.from_Matrix(D).convert_to(sp.ZZ))]
K=vd[:,3:];Ki=vd.inv()[3:,:]
check('primitive core kernel with index-two graph image',smith(D)==[1,1,2] and D*K==sp.zeros(4,17) and Ki*K==sp.eye(17))
cols=[R.col_join(sp.zeros(17,30)),sp.Matrix.hstack(*fibres).col_join(sp.zeros(17,10))]
for i,F in enumerate(fixeds):
 for j in range(F.cols):
  u=F[:,j];graph=sp.zeros(20,1);graph[4*i:4*i+4,0]=u
  cols.append(f(returns[i],u).col_join(Ki*graph))
suffix=[]
for i in range(5):
 P0=sp.eye(4)
 for T in returns[i+1:]:P0=P0*T
 suffix.append(P0)
def ordinary(u):
 return (-sum((f(T,P0*u) for T,P0 in zip(returns,suffix)),sp.zeros(6,1)),sp.Matrix.vstack(*(-P0*u for P0 in suffix)))
vcl=-E[:,3]
for u in [E[:,j] for j in range(4)]:
 co,go=ordinary(u);cols.append((co-p(u,vcl)+p(vcl,u)).col_join(Ki*go))
co,go=ordinary(vcl);cols.append(co.col_join(Ki*go));M=sp.Matrix.hstack(*cols)
check('complete weighted23by59 presentation',M.shape==(23,59) and smith(M)==[1]*22+[8])
theta=sp.Matrix([[0,4,0,12,0,0,0,0,0,7,0,4,5,0,0,4,1,6,0,0]])
rgr=sp.Matrix([[0,6,0,17]+[0]*16]);theta+=8*rgr
phi=sp.Matrix([[1,0,0,0,0,0]]).row_join(theta*K)
check('printed complete cyclic cochain',all(v%8==0 for v in phi*M) and list(theta[:,:4])==[0,52,0,148])
qv=[sp.Matrix(v) for v in [(48,0,-16,0,2,0),(0,0,0,8,2,0),(-2,-52,-8,0,0,0),(0,0,2,0,0,0),(0,0,0,0,0,0)]]
z=sp.Matrix([-16,8,6,16,0,6])
check('complete critical prism identity',sum(((wedge(T)-sp.eye(6))*q for T,q in zip(returns,qv)),sp.zeros(6,1))+10*W[:,5]==z)
check('source sphere two exact prism relations',(wedge(returns[0])-sp.eye(6))*(W[:,0]+W[:,3])==2*W[:,1] and (wedge(returns[1])-sp.eye(6))*W[:,3]==W[:,1] and all(v%2==0 for v in wedge(returns[0])-sp.eye(6)))
def psi(r,s):return 4*(r//8)+3*(r%8)*(s//2)
rays=[(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)]
def wall(r,s,j):
 a0,b0=rays[j];aa,bb=rays[(j-1)%6];cc,dd=rays[(j+1)%6]
 return psi(r,s)+psi(r+a0,s+b0)-psi(r+aa,s+bb)-psi(r+cc,s+dd)
eta=[];fix=[]
for r0 in range(8):
 for s0 in range(2):
  ds=[wall(r0,s0,j) for j in range(6)];H0=ds[0]+ds[1]+ds[2];ec=[-ds[0],-ds[2],-ds[4]]
  i=2*r0+s0;square=H0**2-sum(x*x for x in ec);uy=(-1)**s0*(H0+ec[0]);eta.append((H0,*ec))
  check(f'component{i}: full square and half-class pairing',square%16==(7 if i<14 else 15) and uy%8==(4 if i in (0,1,14,15) else 0))
  fix.append((ds[1]%8,-3*r0 if s0 else 0,-1 if s0 else 0))
check('fixed degree table',[(fix[2*r][0],fix[2*r+1][0]) for r in range(8)]==[(4,7) if r in (0,7) else (0,3) for r in range(8)])
check('four exact fixed-point sums',[sum(d for d,l,m in fix),sum(d*l for d,l,m in fix),sum(d*l*l for d,l,m in fix),sum(fix[2*r+1][0] for r in range(8))]==[40,-336,5544,32])
check('full localization values',[-3*sum(d*l*l for d,l,m in fix),-2*sum(d*l*m for d,l,m in fix),-sum(d*m*m for d,l,m in fix)]==[-16632,-672,-32])
for r0 in range(-16,17):
 for s0 in range(-4,5):
  check(f'support periods{r0,s0}',(psi(r0+8,s0-6)-psi(r0,s0)+r0-4)%8==0 and (psi(r0+24,s0-16)-psi(r0,s0)-4)%8==0)
def cubic(i,j,k):
 vals=[i,j,k]
 if i==j==k:return 6
 if len(set(vals))==2:
  repeated=next(v for v in vals if vals.count(v)==2);other=next(v for v in vals if v!=repeated)
  rr,ss=divmod(repeated,2);r2,s2=divmod(other,2)
  return -2 if rr==r2 else (-1 if (r2-rr)%8 in (1,7) else 0)
 S=set(vals)
 return int(any(S.issubset({2*r,2*r+1,2*((r+1)%8),2*((r+1)%8)+1}) for r in range(8)))
for i in range(16):
 for j in range(i,16):
  ri,si=divmod(i,2);rj,sj=divmod(j,2)
  want=(-1)**si*(int(si==sj and (rj-ri)%8==1)+int(si==sj and (ri-rj)%8==1)-2*int(i==j))
  check(f'primitive half cubic{i,j}',sum(cubic(i,j,k) for k in range(1,16,2))==2*want and sum(cubic(i,j,k) for k in range(16))==0)
for i in range(16):check(f'primitive y square{i}',sum(cubic(i,j,k) for j in range(1,16,2) for k in range(1,16,2))==0)
RECEIPT={'run':'S6_PROOF_AND_PROVENANCE_C2','agent':'GPT-6 Astra (OpenAI), ChatGPT Pro mode, run S6_PROOF_AND_PROVENANCE_C2','credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode','recorded_utc':datetime.now(timezone.utc).isoformat(),'scope':__doc__,'paper_sha256':hashlib.sha256(PAPER.read_bytes()).hexdigest(),'input_fragment_sha256':hashlib.sha256(INPUT.encode()).hexdigest(),'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'passed':sum(x['pass'] for x in CHECKS),'total':len(CHECKS),'checks':CHECKS}
out=_args.receipt;_save_receipt(RECEIPT)
print(json.dumps({'passed':RECEIPT['passed'],'total':RECEIPT['total'],'receipt':(str(out) if out else None)},indent=2))
if RECEIPT['passed']!=RECEIPT['total']:
 print(json.dumps([x for x in CHECKS if not x['pass']],indent=2));raise SystemExit(1)
