"""Derive all natural rows and sphere cap patterns from printed Q110 data.

Independent implementation. No prior checker or saved intermediate array used.
Only the printed matrices, divisor/component criterion and cap criteria are inputs.

Program independently implemented by GPT-6 Astra (OpenAI), ChatGPT Pro mode, run S6_PROOF_AND_PROVENANCE_C2,
13 December 2026. Portable input/output adaptation
by GPT-6 Astra (OpenAI), ChatGPT Pro mode, run S6_PROOF_AND_PROVENANCE_C2 in the same model setting and run. The independent
mathematical implementation and assertions are unchanged.
"""
from pathlib import Path
import sympy as s
import re,itertools,math,json,datetime,collections

import argparse

_parser=argparse.ArgumentParser(description=__doc__)
_parser.add_argument('--paper',type=Path,default=Path(__file__).resolve().parent.parent/'paper.tex',help='Adjacent manuscript by default; the involution program uses explicitly transcribed inputs.')
_parser.add_argument('--receipt',type=Path,help='Optional full JSON receipt; no file is written by default.')
_args=_parser.parse_args()

def _save_receipt(value):
 value['credit']='GPT-6 Astra (OpenAI), ChatGPT Pro mode'
 value['mathematical_implementation_agent']='GPT-6 Astra (OpenAI), ChatGPT Pro mode, run S6_PROOF_AND_PROVENANCE_C2'
 value['portable_adaptation_agent']='GPT-6 Astra (OpenAI), ChatGPT Pro mode, run S6_PROOF_AND_PROVENANCE_C2'
 value['run']='S6_PROOF_AND_PROVENANCE_C2'
 if _args.receipt is not None:
  _args.receipt.write_text(json.dumps(value,indent=2)+'\n')

def _tagged_unit(paper,tag):
 marker='\\hypertarget{tag-'+tag+'}'
 point=paper.index(marker)
 unit=re.compile(r'\\begin\{(?:definition|remark|theorem|proposition|lemma|corollary|maintheorem|claim|statement|test|computed|cited|question|conjecture|example|problem)\}')
 starts=list(unit.finditer(paper))
 first=max(i for i,m in enumerate(starts) if m.start()<=point)
 end=starts[first+1].start() if first+1<len(starts) else len(paper)
 return paper[starts[first].start():end]

_manuscript=_args.paper.read_text()
text=_tagged_unit(_manuscript,'Q110')
profiles=collections.defaultdict(list)
checks=[]
def ck(name,value):
 assert value,name
 checks.append(name)
for line in text.splitlines():
 if not re.match(r'^\d+&\\mathrm',line):continue
 v=line.rstrip('\\').split('&')
 num=int(v[0]);kind=re.search(r'\{([^}]+)\}',v[1]).group(1)
 key=str(num)+('' if kind=='base' else '/'+kind)
 pos=int(v[2]);typ=v[3];a,b,c,d,p,q=map(int,v[4:])
 profiles[key].append({'i':pos,'type':typ,'A':s.Matrix([[a,b],[c,d]]),'g':s.Matrix([p,q])})
den={43:2,45:8,46:4,47:14,49:6,50:12,55:20,56:30}
J=s.Matrix([[0,1],[-1,0]])
def mult(row):
 m=re.fullmatch(r'I_\{(\d+)\}',row['type'])
 return int(m.group(1)) if m else None
def data(row):
 nu=mult(row);N=row['A']-s.eye(2)
 col=next(N[:,i] for i in range(2) if N[:,i]!=s.zeros(2,1))
 g=math.gcd(*map(int,col));u=col/g
 if next(x for x in u if x)!=abs(next(x for x in u if x)):u=-u
 ck('rank-one factor '+str((row['A'],nu)),N==nu*u*u.T*J)
 idx=next(i for i,x in enumerate(u) if x);k=row['g'][idx]/u[idx]
 ck('multiplicative cocycle parallel',row['g']==k*u and k.q==1)
 return u,int(k)
def integral(v):return all(x.q==1 for x in v)
def order(v):return math.lcm(*(int(x.q) for x in v))
def narrow(row,n):
 nu=mult(row)
 if nu:
  _,k=data(row);return (n*k)%nu==0
 return integral(n*(row['A']-s.eye(2)).inv()*row['g'])
def group_row(nu,a,b,k,h):
 lhs=[0]*nu;rhs=[0]*nu
 for x,c in [(a*k,1),(0,-1),((a-b)*k,-1),(-b*k,1)]:lhs[x%nu]+=c
 for x,c in [(h,-2),(h-1,1),(h+1,1)]:rhs[x%nu]+=c
 return lhs==rhs
natural=[]
for key,rows in profiles.items():
 rows.sort(key=lambda r:r['i'])
 product=s.eye(2)
 for r in rows:product=product*r['A']
 ck('elliptic product '+key,product==s.eye(2))
 d=den[int(key.split('/')[0])]
 for selected in rows:
  nu=mult(selected)
  if nu is None or d%nu:continue
  u,k=data(selected)
  for a in s.divisors(d//nu):
   b=d//(nu*a)
   if math.gcd(b*k,nu)!=1:continue
   if any(not(narrow(r,a) or narrow(r,b)) for r in rows if r is not selected):continue
   for h in range(nu):
    if group_row(nu,a,b,k,h):natural.append((key,int(a),int(b),selected['i'],h))
ck('172 complete natural rows',len(natural)==172)
ck('every zero component0',all(r[4]==0 for r in natural))
ck('all natural pairs coprime',all(math.gcd(a,b)==1 for _,a,b,_,_ in natural))
excluded=[r for r in natural if r[0].split('/')[0] in ['46','50']]
ck('8 I3star rows',sum(r[0].startswith('46') for r in excluded)==8)
ck('16 I1star rows',sum(r[0].startswith('50') for r in excluded)==16)
keep=[r for r in natural if r not in excluded]
ck('148 surviving natural rows',len(keep)==148)
typemap={'II':(6,1),'III':(4,2),'IV':(3,3),'III^{*}':(4,2),'IV^{*}':(3,3)}
patterns=[];simple=[];spheres=[]
for key,a,b,zero,h in keep:
 additive=[r for r in profiles[key] if mult(r) is None]
 choices=[]
 for r in additive:
  z=(r['A']-s.eye(2)).inv()*r['g'];d,q=typemap[r['type']]
  opts=[]
  if integral(b*z):opts.append(('log',r['i'],d,q))
  if r['type']=='II' or (r['type'] in ['III','IV'] and integral(a*z) and order(b*z)==q):opts.append(('original',r['i'],1,1))
  choices.append(opts)
 for chosen in itertools.product(*choices):
  L=tuple(c[1] for c in chosen if c[0]=='log');O=tuple(c[1] for c in chosen if c[0]=='original')
  ds=[c[2] for c in chosen if c[0]=='log'];Q=math.prod(c[3] for c in chosen if c[0]=='log')
  row=(key,a,b,zero,L,O);patterns.append(row)
  if any(math.gcd(x,y)>1 for x,y in itertools.combinations(ds,2)):continue
  simple.append(row)
  if b==Q:spheres.append(row)
ck('164 complete cap patterns',len(patterns)==164)
ck('162 coprime-order patterns',len(simple)==162)
ck('59 sphere patterns',len(spheres)==59)
ck('50 distinct sphere initial rows',len({r[:4] for r in spheres})==50)
# Compare each complete printed witness, not just totals.
printed=[]
for line in _tagged_unit(_manuscript,'02L1').splitlines():
 if not re.match(r'^\d+(?:/[IV]+)?&\d+&\d+&\d+&',line):continue
 v=line.rstrip('\\').split('&')
 if len(v)!=6:continue
 def indices(x):return tuple(map(int,re.findall(r'\d+',x)))
 printed.append((v[0],int(v[1]),int(v[2]),int(v[3]),indices(v[4]),indices(v[5])))
ck('all59 printed witnesses exact set',len(printed)==59 and set(printed)==set(spheres))
counts=collections.Counter(r[0] for r in spheres)
expected={'43':3,'43/II':1,'45':4,'45/II':4,'46':0,'46/II':0,'47':4,'47/II':4,'47/III':4,'49':3,'49/II':1,'49/III':2,'50':0,'50/II':0,'50/IV':0,'55':4,'55/II':4,'56':5,'56/II':6,'56/III':5,'56/IV':5}
for key,n in expected.items():ck('profile exact count '+key,counts[key]==n)
onefinite={r[0] for r in spheres if len(r[4])==1}
ck('twelve profiles have onefinite witness',len(onefinite)==12)
ck('exactly four all-multiplicative profiles',set(counts)-onefinite=={'45','47','55','56'})
ck('unique twofinite witness',[r for r in spheres if len(r[4])==2]==[('49/III',1,6,3,(1,2),())])
ck('five excluded profiles',len(set(profiles)-set(counts))==5)
result={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'assertions':len(checks),'result':'pass','natural_rows':natural,'patterns':patterns,'simple_patterns':simple,'sphere_patterns':spheres,'profile_counts':expected,'unbounded_profiles':sorted(onefinite),'checks':checks,'scope':'Exhaustive exact enumeration from the printed marked matrices and proved local/global criteria. The code does not establish those geometric criteria or the source surface realizations.'}
_save_receipt(result)
print(json.dumps({'assertions':len(checks),'natural':len(natural),'patterns':len(patterns),'simple':len(simple),'spheres':len(spheres),'result':'pass'}))
