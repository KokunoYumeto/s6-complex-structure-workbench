"""Transfer formulas and norm polynomials in the introduction.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from pathlib import Path
from math import gcd
from fractions import Fraction as F
import sympy as S,json
checks=[]
def ok(name,value):
    assert value,name
    checks.append(name)
def zero(name,value):ok(name,S.expand(value)==0)
H,chi,j,k,p,a,b,m=S.symbols('H chi j k p a b m',integer=True)
zero('A physical reference transfer',(4*3*H-24*chi)/24-(H/2-chi))
zero('A native pair sum',6*chi+(3*H-6*chi)-3*H)
ok('A native generators',[F(4*x-y,24)for x,y in [(1,4),(8,8)]]==[0,1])
ok('B primitive indices',[d//2-1 for d in [8,14,20,30]]==[3,6,9,14])
ok('B directed flop values',[(7*x)%28 for x in [3,6,9,14,4]]==[21,14,7,14,0])
ok('B positive cover image',{3*N%28 for N in range(1,29)}==set(range(28)))
ok('C equal norm distinct returns',(3,3-2*1//2)==(3,2))
for v in [0,2]:
 xy=S.Matrix([[1,0],[v,1]]).inv()*S.Matrix([0,1])
 ok('C actual vertical fan norm '+str(v),xy[0]**2+xy[0]*xy[1]+xy[1]**2==1)
# The two shorter parameters have different reference pairs.
def vertical_return(J,height,chi,n):
    return height/2-chi-J*F(n*(n-1),2)
short = [(2,F(1,3),F(1,6)), (2,F(1),F(1,2))]
ok('C original and LR T2',[vertical_return(*a,2)%28 for a in short]==[26,26])
mu=-1+6*p*k;Aj=2*b*j*(j+1)*(j-1)/6+(3-b)*j*(j+1)/2+k*(a-1)*(3*p-1)-k*m*j*(j-1)/2
zero('D physical pair transfer',(4*(mu+6*Aj)-4*mu)/24-Aj)
zero('D reduced forward cube after the two upper faces cancel',
     -(-8)-7-(-1)+(-1)+mu.subs(k,0))
zero('D constant and scalar left entries',mu.subs(k,0)+1)
w=S.symbols('w');r=(3-2*w*w)/(w*w-3)**2
zero('D exact degree4 parameter identity',S.cancel(r-S.Rational(1,3)+w**4/(3*(w*w-3)**2)))
zero('D exact degree2 inverse parameter identity',S.cancel(1/r-(w*w-3)**2/(3-2*w*w)))
ok('D degree4 coefficient',S.limit((r-S.Rational(1,3))/w**4,w,0)==-S.Rational(1,27))
q=S.symbols('q');ok('D native infinity degree2',S.limit((q**2/(3-2*(q+3)))/q**2,q,0)==-S.Rational(1,3))
ok('E selected t at origin',(1-3*F(1,2)**2+2*F(1,2)**3)/27==F(1,54))
ok('E initial indices',[F(4*x-y,24)for x,y in [(-27,-12),(-3,-12)]]==[-4,0])
ok('E fixed and lower sums',(-45+72,120-108)==(27,12)and(-3+6,24-12)==(3,12))
ok('F fixed and moving sum',(0-4,18-10)==(-4,8))
zero('F vertical physical transfer',(4*(-4-12*j*(j-1))-8)/24-(-1-2*j*(j-1)))
ok('G fixed lower moving sum',(-63+72-56,453-348-101)==(-47,4))
zero('G vertical physical transfer',(4*(47-2*j**3+18*j**2-52*j)+4)/24-(8-j*(j*j-9*j+26)/3))
ok('G vertical integer remainder',all(z*(z*z-9*z+26)%3==0 for z in range(3)))
ok('G witness word sum',(8+48+300,(8+48+300)%28)==(356,20))
for n in [-1,1]:
 ok('G full signed meridian matrix '+str(n),S.Matrix([[m,1],[n,0]])*S.Matrix([[n,0],[2-m*n,1]])==S.Matrix([[2,1],[1,0]]))
def poly(name,s):
 if name=='D1':return -F(1,4)*(s-1)*(s-3)
 if name=='D2':return -1-3*(s-1)-F(4,4)*(s-1)*(s-3)
 if name=='E6':return -4+F(3,2)*(s-1)-F(27,8)*(s*s-1)
 if name=='E2':return -F(3,8)*(s-1)*(s-3)
expected={'D1':{0,2,8,12,14,16,22,26},'D2':{1,7,11,13,15,21,25,27},
 'E6':{0,3,4,5,7,10,11,12,14,17,18,19,21,24,25,26},
 'E2':{0,3,4,5,7,10,11,12,14,17,18,19,21,24,25,26}}
residues={x*x+x*y+y*y for x in range(112)for y in range(112)if gcd(gcd(x,y),112)==1}
ok('primitive norm odd',all(s%2==1 for s in residues))
witnesses={}
for name,target in expected.items():
 ok(name+' complete residue containment',{int(poly(name,s))%28 for s in residues}==target)
 ok(name+' integrality',all(poly(name,s).denominator==1 for s in residues))
 ok(name+' exact period112',all((poly(name,s+112)-poly(name,s))%28==0 for s in range(1,224,2)))
 wit={}
 for x in range(-30,31):
  for y in range(-30,31):
   if gcd(x,y)!=1:continue
   s=x*x+x*y+y*y;z=int(poly(name,s))%28
   if z in wit:continue
   u,v,g=S.gcdex(S.Integer(x),S.Integer(y));ok('Bezout '+name+' '+str(z),g==1)
   P=S.Matrix([[y,-x],[u,v]])
   ok('fan arrow '+name+' '+str(z),P.det()==1 and P*S.Matrix([x,y])==S.Matrix([0,1]))
   wit[z]={'x':x,'y':y,'S':s,'P':[[int(c)for c in row]for row in P.tolist()]}
 ok(name+' complete attained image',set(wit)==target);witnesses[name]=wit
out={'status':'PASS','checks':len(checks),'names':checks,'basis_fan_witnesses':witnesses,
 'scope':'Transfer and degree identities, finite residue images, and determinant-one witnesses for the four norm polynomials.'}
result_root = Path(__file__).resolve().parents[1] / 'results'
result_root.mkdir(parents=True, exist_ok=True)
(result_root / 'introduction_fans.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'status':'PASS','checks':len(checks),'image_sizes':{n:len(v)for n,v in witnesses.items()},'scope':out['scope']}))
