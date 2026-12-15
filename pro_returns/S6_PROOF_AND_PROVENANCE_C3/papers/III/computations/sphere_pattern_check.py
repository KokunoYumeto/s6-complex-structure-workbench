#!/usr/bin/env python3
"""Exact bounded audit of Paper III's 59 sphere patterns.

Program by GPT-6 Astra (OpenAI), ChatGPT Pro mode, run S6_PROOF_AND_PROVENANCE_C2,
13 December 2026.

The only mathematical input data read are the actual Q110 elliptic matrices
and cocycles in paper.tex. Cyclic component equations are tested literally;
finite/original cap choices are derived from the receiving proof's explicit
integrality, transitivity, coprimality and b=product(vertical indices) tests.
The resulting full marked set is compared with the literal 59-row table.
The expanded audit also checks the198 general patterns and all102 finite
positions: actual period integrality, explicit quotient covectors, exact norm
matrices, and the small4-by-4 and6-by-6 Smith factors.
It also derives228 zero-Chern and282 general additive patterns,495 combined
kernel patterns and1728 individual choices, and checks all46 additive and120
multiplicative nonzero-Chern boundary normal forms and the four folded matrices.
This checks finite enumeration and local lattice identities, not the geometric
proofs, large graph/cochain Smith calculations, sources or smooth recognition.
No inherited data files or earlier audit programs are imported.
"""
from pathlib import Path
from datetime import datetime, timezone
from itertools import product, combinations
from collections import Counter
import hashlib, json, math, re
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
TEXT=PAPER.read_text()
START=TEXT.index('\\begin{definition}[Ordered elliptic profile data]')
END=TEXT.index('\\begin{proposition}[Degree-one whole-fibre linearizations]',START)
INPUT=TEXT[START:END]
PAT=re.compile(r'^\s*(43|45|46|47|49|50|55|56)&\\mathrm\{(base|II|III|IV)\}&(\d+)&([^&]+)&(-?\d+)&(-?\d+)&(-?\d+)&(-?\d+)&(-?\d+)&(-?\d+)\\\\',re.M)
D={43:2,45:8,46:4,47:14,49:6,50:12,55:20,56:30}
J=sp.Matrix([[0,1],[-1,0]])
PROFILES={}
CHECKS=[]
def check(name,condition,detail=None):
 CHECKS.append({'name':name,'pass':bool(condition),'detail':detail})
def denominator(v):
 return math.lcm(*(int(sp.denom(x)) for x in v))
def integral(v):
 return denominator(v)==1
for m in PAT.finditer(INPUT):
 osid,profile,place,kind=int(m[1]),m[2],int(m[3]),m[4]
 a,b,c,d,x,y=map(int,m.groups()[4:]);A=sp.Matrix([[a,b],[c,d]]);g=sp.Matrix([x,y])
 mult=re.fullmatch(r'I_\{(\d+)\}',kind)
 if mult:
  nu=int(mult[1]);N=A-sp.eye(2);col=next(N[:,i] for i in range(2) if N[:,i]!=sp.zeros(2,1))
  u=col/math.gcd(*map(int,col))
  if next(int(t) for t in u if t)<0:u=-u
  k=next(sp.Rational(g[i],u[i]) for i in range(2) if u[i])
  check(f'{osid}/{profile}/{place}:primitive nodal input',N==nu*u*u.T*J and g==k*u and sp.denom(k)==1)
  local={'place':place,'kind':kind,'nu':nu,'k':int(k),'finite_order':None,'z':None,'q':None}
 else:
  z=(A-sp.eye(2)).inv()*g;power=sp.eye(2);order=None
  for n in range(1,13):
   power=power*A
   if power==sp.eye(2):order=n;break
  local={'place':place,'kind':kind,'nu':None,'k':None,'finite_order':order,'z':z,'q':abs(int((A-sp.eye(2)).det())) if order else None}
 local['matrix']=A;local['cocycle']=g
 PROFILES.setdefault((osid,profile),[]).append(local)
check('21 exact input profiles',len(PROFILES)==21,len(PROFILES))
NATURAL=[];MINIMAL=[];SIMPLE=[];SPHERES=[];GENERAL=[]
finite_all=primitive_all=finite_nonstar=primitive_nonstar=0
for key,entries in sorted(PROFILES.items()):
 entries.sort(key=lambda t:t['place']);osid,profile=key
 is_nonstar=all(e['nu'] is not None or e['finite_order'] is not None for e in entries)
 for selected in entries:
  nu=selected['nu']
  if nu is None or D[osid]%nu:continue
  for a in sp.divisors(D[osid]//nu):
   a=int(a);b=D[osid]//(nu*a);k=selected['k']
   cyclic=[int(j==(a*k)%nu)-int(j==0)-int(j==((a-b)*k)%nu)+int(j==(-b*k)%nu) for j in range(nu)]
   matches=[]
   for h in range(nu):
    col=[-2*int(j==h)+int(j==(h-1)%nu)+int(j==(h+1)%nu) for j in range(nu)]
    if cyclic==col:matches.append(h)
   if not matches or math.gcd(nu,b*k)!=1:continue
   good=True
   for e in entries:
    if e is selected:continue
    if e['nu'] is not None:
     n=e['nu'];c=e['k']
     deg=[int(j==(a*c)%n)-int(j==0)-int(j==((a-b)*c)%n)+int(j==(-b*c)%n) for j in range(n)]
     good &= not any(deg)
    else:good &= integral(a*e['z']) or integral(b*e['z'])
   if not good:continue
   row=(osid,profile,a,b,selected['place']);NATURAL.append(row)
   check(f'{row}:coprime natural pair and selected C0',math.gcd(a,b)==1 and matches==[0])
   for e in entries:
    if e['finite_order'] is None:continue
    finite_all+=1;primitive_all+=integral(b*e['z'])
    if is_nonstar:finite_nonstar+=1;primitive_nonstar+=integral(b*e['z'])
    q=e['q'];gg=denominator(b*e['z']);qv=q//gg;A0=e['matrix'];c=e['cocycle'];z=e['z'];d=e['finite_order']
    check(f'{row}/{e["place"]}:fixed index is1 or q',gg in {1,q})
    beta=-a*c.T*J*A0;T=sp.eye(4);T[:2,:2]=A0;T[:2,3]=b*c;T[2,:2]=beta;T[2,3]=(beta*(b*z))[0]
    check(f'{row}/{e["place"]}:full finite period integral',all(sp.denom(x)==1 for x in T))
    NN=T-sp.eye(4);ss=smith_normal_form(NN,domain=sp.ZZ)
    check(f'{row}/{e["place"]}:full difference two unit factors',sorted(abs(int(ss[i,i])) for i in range(4))==[0,0,1,1])
    ell=sp.Matrix([-gg*b*z[0],-gg*b*z[1],0,gg]);delta=sp.Matrix([0,0,1,0])
    rho=sp.Matrix([[qv*a*z[1],-qv*a*z[0],qv,0]]);chi=sp.Matrix([[0,0,0,1]])
    check(f'{row}/{e["place"]}:explicit primitive quotient covectors',all(sp.denom(x)==1 for x in rho) and math.gcd(*(int(x) for x in rho[:3]))==1 and rho*NN==sp.zeros(1,4) and chi*NN==sp.zeros(1,4))
    power=sp.eye(4);norm=sp.zeros(4)
    for j in range(d):norm+=power;power=power*T
    check(f'{row}/{e["place"]}:finite order and exact norm matrix',power==sp.eye(4) and norm==sp.Rational(d,qv)*delta*rho+sp.Rational(d,gg)*ell*chi)
    pairs=list(combinations(range(4),2));wedge=sp.Matrix([[T.extract(ii,jj).det() for jj in pairs] for ii in pairs]);sw=smith_normal_form(wedge-sp.eye(6),domain=sp.ZZ)
    check(f'{row}/{e["place"]}:wedge difference four unit factors',sorted(abs(int(sw[i,i])) for i in range(6))==[0,0,1,1,1,1])
    sq=smith_normal_form(A0-sp.eye(2),domain=sp.ZZ);aug=(A0-sp.eye(2)).row_join(c)
    content=math.gcd(*(abs(int(aug[:,jj].det())) for jj in combinations(range(3),2)))
    check(f'{row}/{e["place"]}:elliptic cyclic component generator',sorted(abs(int(sq[i,i])) for i in range(2))==[1,q] and content==1)
   if not is_nonstar:continue
   choices=[];general_choices=[]
   for e in entries:
    if e['finite_order'] is None:continue
    opts=[]
    if integral(b*e['z']):opts.append(('L',e['place'],e['q'],e['finite_order']))
    allopts=[('L',e['place'],e['q'],e['finite_order'])]
    if e['kind'] in {'II','III','IV'} and integral(a*e['z']) and denominator(b*e['z'])==e['q']:
     opts.append(('O',e['place'],1,1))
     allopts.append(('O',e['place'],1,1))
    choices.append(opts)
    general_choices.append(allopts)
   for selected_choices in product(*general_choices):
    logs=tuple(c[1] for c in selected_choices if c[0]=='L');orig=tuple(c[1] for c in selected_choices if c[0]=='O');GENERAL.append(row+(logs,orig))
   for selected_choices in product(*choices):
    logs=tuple(c[1] for c in selected_choices if c[0]=='L');orig=tuple(c[1] for c in selected_choices if c[0]=='O')
    orders=[c[3] for c in selected_choices if c[0]=='L'];vertical=math.prod(c[2] for c in selected_choices if c[0]=='L')
    pattern=row+(logs,orig);MINIMAL.append(pattern)
    if len(orders)>2 or any(math.gcd(x,y)>1 for x,y in combinations(orders,2)):continue
    SIMPLE.append(pattern)
    if b==vertical:SPHERES.append(pattern)
check('172 natural initial rows',len(NATURAL)==172,len(NATURAL))
nonstar_rows=[r for r in NATURAL if all(e['nu'] is not None or e['finite_order'] is not None for e in PROFILES[r[:2]])]
check('148 nonstar natural rows',len(nonstar_rows)==148,len(nonstar_rows))
check('94 finite and62 primitive nonstar positions',(finite_nonstar,primitive_nonstar)==(94,62),[finite_nonstar,primitive_nonstar])
check('102 finite and68 primitive all-row positions',(finite_all,primitive_all)==(102,68),[finite_all,primitive_all])
check('164 component-compatible minimal patterns',len(MINIMAL)==164,len(MINIMAL))
check('162 patterns admit simply connected parameters',len(SIMPLE)==162,len(SIMPLE))
check('198 general finite/original minimal patterns',len(GENERAL)==198,len(GENERAL))
check('34 extra patterns have a nonprimitive fixed character',len(set(GENERAL)-set(MINIMAL))==34,len(set(GENERAL)-set(MINIMAL)))
general_counts=Counter(r[:2] for r in GENERAL)
expected_general={(43,'base'):6,(43,'II'):4,(45,'base'):8,(45,'II'):8,(47,'base'):14,(47,'II'):12,(47,'III'):12,(49,'base'):10,(49,'II'):4,(49,'III'):6,(55,'base'):14,(55,'II'):12,(56,'base'):26,(56,'II'):20,(56,'III'):21,(56,'IV'):21}
check('All16 general-pattern profile counts',general_counts==expected_general,{f'{a}/{b}':v for (a,b),v in sorted(general_counts.items())})
check('59 sphere patterns',len(SPHERES)==59,len(SPHERES))
check('50 distinct sphere initial rows',len(set(r[:5] for r in SPHERES))==50,len(set(r[:5] for r in SPHERES)))
TABLE_START=TEXT.index('The following table lists them.',TEXT.index('\\label{maps:src:D.2.26}'))
TABLE_END=TEXT.index('There are $50$ distinct',TABLE_START)
TABLE=TEXT[TABLE_START:TABLE_END]
ROW=re.compile(r'^(43|45|46|47|49|50|55|56)(?:/(II|III|IV))?&(\d+)&(\d+)&(\d+)&([^&]+)&([^\n]+)\\\\',re.M)
def set_numbers(s):return tuple(map(int,re.findall(r'\d+',s)))
PRINTED=[]
for m in ROW.finditer(TABLE):PRINTED.append((int(m[1]),m[2] or 'base',int(m[3]),int(m[4]),int(m[5]),set_numbers(m[6]),set_numbers(m[7])))
check('59 literal printed rows, no duplicates',len(PRINTED)==59 and len(set(PRINTED))==59,len(PRINTED))
check('Exact marked set equals the printed table',set(SPHERES)==set(PRINTED),{'missing':sorted(set(SPHERES)-set(PRINTED)),'extra':sorted(set(PRINTED)-set(SPHERES))})
COUNTS=Counter((r[0],r[1]) for r in SPHERES)
expected={(43,'base'):3,(43,'II'):1,(45,'base'):4,(45,'II'):4,(47,'base'):4,(47,'II'):4,(47,'III'):4,(49,'base'):3,(49,'II'):1,(49,'III'):2,(55,'base'):4,(55,'II'):4,(56,'base'):5,(56,'II'):6,(56,'III'):5,(56,'IV'):5}
check('All16 profile counts',COUNTS==expected,{f'{a}/{b}':v for (a,b),v in sorted(COUNTS.items())})
onefinite={r[:2] for r in SPHERES if len(r[5])==1}
check('All12 additive profiles have one-finite pattern',len(onefinite)==12 and onefinite==set(COUNTS)-{(45,'base'),(47,'base'),(55,'base'),(56,'base')},sorted(onefinite))
twofinite=[r for r in SPHERES if len(r[5])==2]
check('Unique two-finite sphere pattern',twofinite==[(49,'III',1,6,3,(1,2),())],twofinite)
ZERO_ORIGINAL=[];ALL_ORIGINAL=[];zero_mul=zero_add=nonzero_mul=0
nonzero_add_types=Counter();nonzero_mul_types=Counter();combined=Counter();individual=Counter()
defects={'II':0,'III':0,'IV':0,'III^{*}':4,'IV^{*}':2,'I_{1}^{*}':1,'I_{3}^{*}':2}
pairs=list(combinations(range(4),2))
def wedge(T):return sp.Matrix([[T.extract(ii,jj).det() for jj in pairs] for ii in pairs])
for row in NATURAL:
 osid,profile,a,b,selected=row;entries=PROFILES[row[:2]];zero_options=[];all_options=[];nzmul=zmul=nfinite=0
 for e in entries:
  if e['place']==selected:continue
  if e['nu'] is not None:
   nu=e['nu'];kappa=e['k'];narrow=(a*kappa)%nu==0
   if narrow:zero_mul+=1;zmul+=1
   else:
    nonzero_mul+=1;nzmul+=1;nonzero_mul_types[nu]+=1
    check(f'{row}/{e["place"]}:nonzero multiplicative divisibility',b%nu==0 and math.gcd(a*kappa,nu)==1 and nu>1)
    xx,zz,gg=map(int,sp.gcdex(a*kappa,nu));check(f'{row}/{e["place"]}:Bezout short basis',gg==1 and a*kappa*xx+nu*zz==1)
    T=sp.eye(4);T[0,1]=nu;T[2,1]=-a*kappa
    E=sp.Matrix([[nu,0,xx,0],[0,1,0,0],[-a*kappa,0,zz,0],[0,0,0,1]])
    standard=sp.eye(4);standard[0,1]=1
    check(f'{row}/{e["place"]}:multiplicative unimodular normal form',E.det()==1 and E.inv()*T*E==standard)
    Q=sp.zeros(4,6);Q[0,0]=1;Q[1,3]=1;Q[2,2]=a*kappa;Q[2,5]=nu;Q[3,4]=1
    section=sp.zeros(6,4);section[0,0]=1;section[3,1]=1;section[2,2]=xx;section[5,2]=zz;section[4,3]=1
    diff=wedge(T)-sp.eye(6);ss=smith_normal_form(diff,domain=sp.ZZ)
    check(f'{row}/{e["place"]}:multiplicative whole wedge quotient',Q*diff==sp.zeros(4,6) and Q*section==sp.eye(4) and sorted(abs(int(ss[i,i])) for i in range(6))==[0,0,0,0,1,1])
    B=sp.Rational(b*kappa,nu);omega=sp.Matrix([[a,0,-a*B,0,0,-b]])
    check(f'{row}/{e["place"]}:multiplicative fibre kernel pairing',(omega*section[:,2])[0]==-sp.Rational(b,nu))
   continue
  narrow=integral(a*e['z']);finite=e['finite_order'] is not None
  if finite:nfinite+=1
  zero_options.append(([('F',e['place'],0)] if finite else [])+([('O',e['place'],defects[e['kind']])] if narrow else []))
  all_options.append(([('F',e['place'],False)] if finite else [])+[('O',e['place'],not narrow)])
  if narrow:zero_add+=1
  else:
   nonzero_add_types[e['kind']]+=1;z=e['z'];q=denominator(z);A=e['matrix'];c=e['cocycle'];zQ=b*z;beta=-a*c.T*J*A
   check(f'{row}/{e["place"]}:nonzero additive divisibility',integral(zQ) and b%q==0 and math.gcd(a,q)==1)
   T=sp.eye(4);T[:2,:2]=A;T[:2,3]=b*c;T[2,:2]=beta;T[2,3]=(beta*zQ)[0]
   R=sp.eye(4);R[:2,3]=-zQ;T3=sp.eye(3);T3[:2,:2]=A;T3[2,:2]=beta
   check(f'{row}/{e["place"]}:nonzero additive period conjugacy',R.det()==1 and R.inv()*T*R==sp.diag(T3,1))
   rho=sp.Matrix([[q*a*z[1],-q*a*z[0],q]]);ss=smith_normal_form(T3-sp.eye(3),domain=sp.ZZ)
   check(f'{row}/{e["place"]}:additive primitive quotient row',all(sp.denom(x)==1 for x in rho) and math.gcd(*map(int,rho))==1 and rho*(T3-sp.eye(3))==sp.zeros(1,3) and sorted(abs(int(ss[i,i])) for i in range(3))==[0,1,1])
   Q=sp.zeros(2,6);Q[0,0]=1;Q[1,2]=rho[0];Q[1,4]=rho[1];Q[1,5]=rho[2];Q=Q*wedge(R.inv());diff=wedge(T)-sp.eye(6);ss=smith_normal_form(diff,domain=sp.ZZ)
   w=sp.Matrix([[1,0,zQ[1],0,-zQ[0],0]])
   check(f'{row}/{e["place"]}:additive whole wedge quotient',Q[0,:]==w and Q*diff==sp.zeros(2,6) and sorted(abs(int(ss[i,i])) for i in range(6))==[0,0,1,1,1,1])
   check(f'{row}/{e["place"]}:additive fibre kernel pairing',sp.Matrix([[-a*b*z[1],a*b*z[0],-b]])==-sp.Rational(b,q)*rho and math.gcd(b,int(a*zQ[0]),int(a*zQ[1]))==b//q)
 for opts in product(*zero_options):ZERO_ORIGINAL.append(row+(tuple(t[1] for t in opts if t[0]=='O'),sum(t[2] for t in opts)))
 for opts in product(*all_options):ALL_ORIGINAL.append(row+(tuple(t[1] for t in opts if t[0]=='O'),any(t[2] for t in opts)))
 combined[row[:2]]+=2**(nfinite+nzmul);individual[row[:2]]+=2**(nfinite+nzmul+zmul)
check('396 zero-Chern occurrences',(zero_mul,zero_add)==(316,80),[zero_mul,zero_add])
check('228 zero-Chern additive patterns on160 rows',len(ZERO_ORIGINAL)==228 and len(set(t[:5] for t in ZERO_ORIGINAL))==160,[len(ZERO_ORIGINAL),len(set(t[:5] for t in ZERO_ORIGINAL))])
check('30 positive component defects',sum(t[-1]>0 for t in ZERO_ORIGINAL)==30,sum(t[-1]>0 for t in ZERO_ORIGINAL))
check('b=1 free defect set',set(t[-1] for t in ZERO_ORIGINAL if t[3]==1)=={0,1,2,4},sorted(set(t[-1] for t in ZERO_ORIGINAL if t[3]==1)))
check('282 additive patterns,54 nonzero-Chern',len(ALL_ORIGINAL)==282 and sum(t[-1] for t in ALL_ORIGINAL)==54,[len(ALL_ORIGINAL),sum(t[-1] for t in ALL_ORIGINAL)])
check('46 nonzero-Chern additive occurrences',nonzero_add_types==Counter({'III':13,'IV':9,'III^{*}':4,'IV^{*}':8,'I_{1}^{*}':8,'I_{3}^{*}':4}),dict(nonzero_add_types))
check('120 nonzero-Chern multiplicative occurrences',nonzero_mul_types==Counter({8:6,7:14,2:31,3:23,5:38,4:8}),dict(nonzero_mul_types))
check('495 combined kernel patterns and1728 individual choices',(sum(combined.values()),sum(individual.values()))==(495,1728),[sum(combined.values()),sum(individual.values())])
def unit(label):
 start=TEXT.index('\\label{'+label+'}');return TEXT[start:TEXT.index('\\end{proof}',start)]
zero_unit=unit('maps:src:D.2.31');all_unit=unit('maps:src:D.2.32');multi_unit=unit('maps:src:D.2.33')
zparsed={}
for m in re.finditer(r'^(43|45|46|47|49|50|55|56)\s*&\s*(base|II|III|IV)\s*&\s*(\d+)\s*&\s*(\d+)\s*&\s*(\d+)\s*&\s*(\d+)\s*\\\\',zero_unit,re.M):zparsed[(int(m[1]),m[2])]=tuple(map(int,m.groups()[2:]))
aderived={k:(sum(r[:2]==k for r in NATURAL),len(set(r[:5] for r in ZERO_ORIGINAL if r[:2]==k)),sum(r[:2]==k for r in ZERO_ORIGINAL),sum(r[:2]==k and r[-1]>0 for r in ZERO_ORIGINAL)) for k in PROFILES}
check('Exact21 profile rows in zero-Chern table',zparsed==aderived,{'parsed':len(zparsed),'derived':len(aderived)})
aparsed={}
for m in re.finditer(r'^(43|45|46|47|49|50|55|56)\s*&\s*(base|II|III|IV)\s*&\s*(\d+)\s*&\s*(\d+)\s*&\s*(\d+)\s*\\\\',all_unit,re.M):aparsed[(int(m[1]),m[2])]=tuple(map(int,m.groups()[2:]))
aderived={k:(sum(r[:2]==k for r in NATURAL),sum(r[:2]==k for r in ALL_ORIGINAL),sum(r[:2]==k and r[-1] for r in ALL_ORIGINAL)) for k in PROFILES}
check('Exact21 profile rows in general additive table',aparsed==aderived,{'parsed':len(aparsed),'derived':len(aderived)})
mparsed={}
for m in re.finditer(r'^(43|45|46|47|49|50|55|56)&(\\mathrm\{base\}|II|III|IV)&(\d+)&(\d+)&(\d+)&(\d+)\\\\',multi_unit,re.M):mparsed[(int(m[1]),'base' if 'base' in m[2] else m[2])]=tuple(map(int,m.groups()[2:]))
mderived={k:(sum(r[:2]==k for r in NATURAL),sum(1 for r in NATURAL if r[:2]==k for e in PROFILES[k] if e['nu'] is not None and e['place']!=r[4] and (r[2]*e['k'])%e['nu']!=0),combined[k],individual[k]) for k in PROFILES}
check('Exact21 profile rows in multiplicative table',mparsed==mderived,{'parsed':len(mparsed),'derived':len(mderived)})
folded=[('III*',[[-2,1,0,0,0],[1,-2,1,0,0],[0,1,-2,2,0],[0,0,1,-2,1],[0,0,0,1,-2]],[1,2,3,2,1],2),('IV*',[[-2,1,0],[1,-2,3],[0,1,-2]],[1,2,1],3),('I3*',[[-2,2,0],[1,-2,1],[0,1,-1]],[1,1,1],2),('I1*',[[-2,2],[1,-1]],[1,1],-2)]
for name,rows,W,minor in folded:
 Q=sp.Matrix(rows);w=sp.Matrix(W);n=len(W)
 check(f'{name}:folded primitive kernel and rank',Q*w==sp.zeros(n,1) and Q.rank()==n-1 and Q[:n-1,:n-1].det()==minor and math.gcd(*W)==1)
receipt={'run':'S6_PROOF_AND_PROVENANCE_C2','agent':'GPT-6 Astra (OpenAI), ChatGPT Pro mode, run S6_PROOF_AND_PROVENANCE_C2','credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode','recorded_utc':datetime.now(timezone.utc).isoformat(),'scope':__doc__,'paper':str(PAPER),'paper_sha256':hashlib.sha256(PAPER.read_bytes()).hexdigest(),'input_fragment_sha256':hashlib.sha256(INPUT.encode()).hexdigest(),'printed_table_sha256':hashlib.sha256(TABLE.encode()).hexdigest(),'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'passed':sum(c['pass'] for c in CHECKS),'total':len(CHECKS),'checks':CHECKS,'natural_rows':NATURAL,'minimal_patterns':MINIMAL,'general_patterns':GENERAL,'simply_connected_patterns':SIMPLE,'sphere_patterns':SPHERES,'excluded_common_order_patterns':sorted(set(MINIMAL)-set(SIMPLE))}
OUT=_args.receipt;_save_receipt(receipt)
print(json.dumps({'passed':receipt['passed'],'total':receipt['total'],'receipt':(str(OUT) if OUT else None),'counts':{'natural':len(NATURAL),'minimal':len(MINIMAL),'simple':len(SIMPLE),'sphere':len(SPHERES)}},indent=2))
if receipt['passed']!=receipt['total']:
 print(json.dumps([c for c in CHECKS if not c['pass']],indent=2));raise SystemExit(1)
