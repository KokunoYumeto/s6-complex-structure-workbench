from pathlib import Path
import json,re,math,hashlib,datetime
from mpmath import iv
from fractions import Fraction
from sympy import bernoulli
iv.dps=100
root=Path(__file__).resolve().parent
p=root/'Y_MINUS2_BASELINE_DRAFT.tex';s=p.read_text();printed={}
for line in s.splitlines():
 if re.match(r'^\d+&-?\d+&',line):
  nums=[int(x) for x in re.findall(r'-?\d+',line)]
  assert len(nums)==6
  printed.update(zip(nums[::2],nums[1::2]))
primes=[n for n in range(2,166) if all(n%d for d in range(2,math.isqrt(n)+1))]
ap={2:0}
for p0 in primes[1:]:
 terms=[pow((x*x*x-2*x)%p0,(p0-1)//2,p0) for x in range(p0)]
 ap[p0]=-sum(-1 if x==p0-1 else x for x in terms)
a=[0]*166;a[1]=1
for n in range(2,166):
 left=n;value=1
 for p0 in primes:
  exponent=0
  while left%p0==0:exponent+=1;left//=p0
  if not exponent:continue
  if p0==2:value=0;break
  a0,a1=1,ap[p0]
  for j in range(1,exponent):a0,a1=a1,ap[p0]*a1-p0*a0
  value*=a1
  if left==1:break
 a[n]=value
assert {n:v for n,v in enumerate(a) if v}==printed
# Independent Euler constant enclosure from harmonic numbers and the
# alternating Euler--Maclaurin remainder, rather than a library constant.
def q(x):return iv.mpf(x.numerator)/x.denominator
h=sum((Fraction(1,j) for j in range(1,201)),Fraction())
gamma=q(h)-iv.log(200)-iv.mpf(1)/400
for k in range(1,8):gamma+=q(Fraction(bernoulli(2*k))/(2*k*200**(2*k)))
err=q(abs(Fraction(bernoulli(16))/(16*200**16)))
gamma+=iv.mpf([-1,1])*err
c=iv.pi/8;r=iv.exp(-c);M=120;m=M+1
C=sum((a[n]*(c*n-1)*r**n for n in range(1,M+1)),iv.mpf(0))
Ctail=2*(c*m*m+m)*r**m*(1+r)/(1-r)**3
C+=iv.mpf([-1,1])*Ctail
# Direct rational coefficient series, independent of the writer recurrence.
def eone(x):
 total=-gamma-iv.log(x)
 for k in range(1,351):total-=(-x)**k/(k*math.factorial(k))
 return total+iv.mpf([-1,1])*x**351/(351*math.factorial(351))
L=sum((2*a[n]*eone(c*n)/n for n in range(1,M+1) if a[n]),iv.mpf(0))
Ltail=4*r**m/(c*(1-r));L+=iv.mpf([-1,1])*Ltail
assert C>iv.mpf('-1.282') and C<iv.mpf('-1.281')
assert L>iv.mpf('1.342') and L<iv.mpf('1.343')
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
out={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'reader':'root, GPT-6 Astra (OpenAI), ChatGPT Pro mode; independent of writer','draft_sha256':sha(p),'script_sha256':sha(Path(__file__)),'method':'Independent Legendre-symbol point counts; prime-power factorization rather than writer recurrence; all165 printed coefficients compared. Different interval library and direct power-series evaluation; Euler constant bounded by rational harmonic Euler--Maclaurin sum; different truncation120 and conservative tail inequalities.','Fricke_C_interval':str(C),'Lprime_interval':str(L),'Fricke_tail':str(Ctail),'Lprime_tail':str(Ltail),'Euler_constant_interval':str(gamma),'verdict':'PASS both strict rational enclosures and all printed coefficients','proof_challenge':r'The Fricke equation with eigenvalue \(-1\), differentiated at \(i/16\), gives \(f^\prime=16if\), hence the displayed \(C=0\). Its independently nonzero interval forces root number \(-1\). The split Mellin transform then gives the printed \(E_1\) kernel. For omitted terms, \(|a_n|\le2n\); independent geometric-series bounds control both tails. Positivity of the first derivative proves analytic rank one.','limits':'Finite coefficient and analytic proof challenge; conductor/source and final joined PDF are separately scoped.'}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:out[k] for k in ['utc','verdict','Fricke_C_interval','Lprime_interval']}))
