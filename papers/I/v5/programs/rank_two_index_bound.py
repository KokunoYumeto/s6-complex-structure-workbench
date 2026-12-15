#!/usr/bin/env python3
"""Exact exploratory bound for saturation of the two rank-two pairs.

H=2*h_O. Duplication gives h(x(2R)) <= 4h(x(R))+log(C),
so H(R) <= 4^-n*(h(x(2^n R))+log(C)/3). Combining the
uniform theta lower bound for 12R with Minkowski's disk bound
gives index^2 <= 331776 H(P)H(Q)/(pi^2 mu^2). The resulting bound is
not itself a saturation proof; finite reduction characters are needed.
"""
from fractions import Fraction as F
from pathlib import Path
import math,json,datetime
import rational_theta_bounds as T

MODELS={1:(0,-5880,153664,8,[(-7,441),(105,833)]),8:(1,-1920270,1024288020,27,[(0,32004),(22218,3305456)])}
def taylor(x,n):
 term=total=F(1)
 for k in range(1,n+1):term=term*x/k;total+=term
 return total
def coarse_mu_certificate(i,delta):
 tlo,thi,L,P,C,M=(F(707,500),F(283,200),F(477,100),F(371,1000),F(3,250),F(109,100)) if i==1 else (F(1299,500),F(13,5),F(161,25),F(681,1000),F(1,1000),F(1011,1000))
 s=F(157,50)*tlo;z=1/taylor(s,20);v=6*L
 exp_upper=taylor(v,160)+v**161/F(math.factorial(161))/(1-v/F(162))
 assert exp_upper<delta
 assert F(22,7)*thi/12<P
 assert z*(1+z*z)/(1-z*z)<C
 assert max(1/taylor(s/16,20)+1/taylor(s/4,20),1+1/taylor(9*s/16,20))<M
 assert L-2*(P+C+M-1)>(F(19,5) if i==1 else F(5))
 return {'sqrt_T_bounds':[str(tlo),str(thi)],'log_Delta_over6_lower':str(L),'piT_over12_upper':str(P),'C_T_upper':str(C),'max_gaussian_upper':str(M),'derived_mu_lower':str(L-2*(P+C+M-1)),'all_finite_rational_tests_pass':True}
def double(P,a3,a,b):
 x,y=P;l=(3*x*x+a)/(2*y+a3);xx=l*l-2*x
 return xx,-y-a3+l*(x-xx)
def main():
 rows=[]
 for i,(a3,a,b,D,points) in MODELS.items():
  delta=abs(-64*a**3-27*(a3*a3+4*b)**2);t=T.sqrt(D)/2;q=T.exp(-2*T.PI*t)
  c=T.exp(-T.PI*t)*(1+q)/(1-q)
  g1=T.exp(-T.PI*t/16)+T.exp(-T.PI*t/4);g2=1+T.exp(-9*T.PI*t/16)
  B=T.PI*t/12+c+T.log(max(g1.b,g2.b));mu=T.log(delta)/6-2*B;assert mu.a>0
  C=max(1+2*abs(a)+abs(8*b+2*a3*a3)+a*a,4+4*abs(a)+abs(4*b+a3*a3))
  hs=[];point_data=[]
  for xx,yy in points:
   assert yy*yy+a3*yy==xx**3+a*xx+b
   P=F(xx),F(yy)
   for n in range(4):P=double(P,a3,a,b)
   N=max(abs(P[0].numerator),P[0].denominator)
   # log2<7/10, proved by the first five positive exp terms.
   hu=(F(N.bit_length()*7,10)+F(C.bit_length()*7,30))/256
   hs.append(hu)
   point_data.append({'point':[xx,yy],'after_four_doublings_maximum_height_integer':str(N),'bit_length':N.bit_length(),'height_upper':str(hu)})
  L=F(19,5) if i==1 else F(5)
  assert mu.a>L
  bound2=331776*hs[0]*hs[1]/(F(157,50)**2*L**2)
  bound=math.isqrt(bound2.numerator//bound2.denominator)+1
  rows.append({'row':i,'mu_lower':str(mu.a),'printed_mu_lower':str(L),'coarse_mu_certificate':coarse_mu_certificate(i,delta),'duplication_C':C,'C_bit_length':C.bit_length(),'point_data':point_data,'height_upper':list(map(str,hs)),'index_squared_upper':str(bound2),'index_strict_upper':bound,'prime_candidates':[p for p in range(2,bound) if all(p%d for d in range(2,math.isqrt(p)+1))]})
 out={'identity':'GPT-6 Astra (OpenAI), ChatGPT Pro mode','utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'exact upper bound discovery; finite saturation witnesses and printed proof still required','rows':rows}
 Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
 print(json.dumps(out,indent=2))
if __name__=='__main__':main()
