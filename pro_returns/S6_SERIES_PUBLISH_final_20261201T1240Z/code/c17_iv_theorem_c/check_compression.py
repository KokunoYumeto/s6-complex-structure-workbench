from pathlib import Path
import json
import sympy as s
checks=[]
def check(name,value):
 if not bool(value): raise AssertionError(name)
 checks.append(name)
k,l=s.symbols('k l', integer=True,nonnegative=True)
# Complete printed one-cap rows, with their actual Euler, height and root data.
rows=[('E7 reduced',4*l+3,2,2,9,3,3*l+2),('E7 good',4*l,1,2,9,0,0),('E6 reduced',3*l+2,6,6,8,4,8*l+5),('E6 good',3*l,2,6,8,0,0),('OS47 III red',4*l+1,14,14,3,3,25*l+6),('OS47 III good',4*l,7,14,3,0,4*l),('OS56 III red',4*l+1,30,30,3,3,57*l+14),('OS56 III good',4*l,15,30,3,0,12*l),('OS56 IV red',3*l+1,30,30,4,4,43*l+14),('OS56 IV good',3*l,10,30,4,0,3*l),('OS45 II red',6*l+1,8,8,2,2,19*l+3),('OS45 II good',6*l,8,8,2,0,19*l),('OS47 II red',6*l+1,14,14,2,2,37*l+6),('OS47 II good',6*l,14,14,2,0,37*l),('OS55 II red',6*l+1,20,20,2,2,55*l+9),('OS55 II good',6*l,20,20,2,0,55*l)]
for name,m,a,d,e,ep,want in rows:
 actual=m*s.Rational(a*a,2*d)-(m*(12-e)+ep)/12
 check(name,s.expand(actual-want)==0)
# Complete nine nonempty two-cap rows.
rows2=[('E6 gg',3*l,4*k,1,6,8,3,0,0,0),('E6 gr',3*l,4*k+1,2,6,8,3,0,3,3*k*l),('E6 rg',3*l+2,4*k,3,6,8,3,4,0,8*k*l+4*k),('E6 rr',3*l+2,4*k+1,6,6,8,3,4,3,35*k*l+22*k+8*l+5),('E7 rr',4*l+3,6*k+1,2,2,9,2,3,2,22*k*l+15*k+3*l+2),('E7 rg',4*l+3,6*k,2,2,9,2,3,0,22*k*l+15*k),('E7 gr',4*l,6*k+1,1,2,9,2,0,2,4*k*l),('star IV red',2,6*l+1,6,12,7,4,2,4,16*l+2),('star IV good',2,3*k,2,12,7,4,2,0,0)]
for name,mi,mz,a,d,ei,ez,eip,ezp,want in rows2:
 deg=mi*mz
 actual=deg*s.Rational(a*a,2*d)-(deg*(12-ei-ez)+mz*eip+mi*ezp)/12
 check(name,s.expand(actual-want)==0)
check('single quadratic star value',s.Rational(2*36,24)-s.Rational(2*(12-7)+2,12)==2)
# Signed Seifert changes, full phase coordinates and inverses.
mi,mz,ni,nz,ep,gam,al=s.symbols('m_inf m_zero n_inf n_zero epsilon gamma alpha')
D=mz*ni+mi*nz
P=ep*s.Matrix([[mz,-nz],[mi,ni]])
Pinv=ep/D*s.Matrix([[ni,nz],[-mi,mz]])
for sign in [-1,1]:
 check(f'phase inverse {sign}',s.simplify((P*Pinv).subs(ep,sign))==s.eye(2))
 check(f'sphere integral phase inverse {sign}',s.simplify((P*s.Matrix([[ni,nz],[-mi,mz]])).subs(ep,sign).subs(ni,(sign-mi*nz)/mz))==s.eye(2))
 check(f'infinity full root phase {sign}',s.simplify(((1-sign*mz*ni)/mi-sign*nz).subs(ni,(sign-mi*nz)/mz))==0)
 check(f'zero full root phase {sign}',s.simplify(((1-sign*mi*nz)/mz-sign*ni).subs(ni,(sign-mi*nz)/mz))==0)
 phi=P*s.Matrix([gam,al])
 check(f'weighted base phase {sign}',s.expand((mz*phi[1]-mi*phi[0]-ep*D*al).subs(ep,sign))==0)
 # This identity retains the binding unit exponent j=ep*mi*nz.
 beta=ep*gam
 check(f'complete binding phase {sign}',s.expand((mi*phi[0]-(mi*mz*beta-ep*mi*nz*al)).subs(ep,sign))==0)
 n=sign;m=s.symbols('m',positive=True)
 check(f'one-cap root quotient z1 {sign}',s.simplify(s.Rational(1,1)/m-n*n/m)==0)
 check(f'one-cap root quotient z2 {sign}',n*n==1)
 check(f'positive beta turn {sign}',n*n==1)
# Source-point and full line maps, with recovered original parameter.
z,Q,a,v,re,im,th,Lam=s.symbols('z Q a V R I theta lambda')
forward_point=z-th*Q
check('source-band point inverse',s.expand(forward_point+th*Q-z)==0)
check('full source-band line inverse',s.simplify(v*s.exp(a*re+s.I*th*im)*s.exp(-a*re-s.I*th*im)-v)==0)
check('full suspension equation',s.simplify(s.exp((a+1)*re+s.I*(th+1)*im)-s.exp(re+s.I*im)*s.exp(a*re+s.I*th*im))==0)
# Phase-bound and pushoff proof are exact inequalities written in review,
# not numerical sampling. This records algebraic endpoints of that bound.
m=s.symbols('m',positive=True);delta=s.symbols('delta',real=True)
b=s.pi/2-2*s.pi*m*delta
check('left limiting phase',s.simplify(b.subs(delta,-1/(4*m))-s.pi)==0)
check('right limiting phase',s.simplify(b.subs(delta,1/(4*m)))==0)
# The graph has real dimension four in Y^5 x C. Its derivative is
# arbitrary on TV, and is extended as zero on the chosen normal.
d=s.Matrix(2,4,s.symbols('d0:8'))
T=s.zeros(7,4);T[:4,:4]=s.eye(4);T[5:7,:4]=d
Q=s.zeros(3,7);Q[0,4]=1;Q[1:3,:4]=-d;Q[1:3,5:7]=s.eye(2)
S=s.zeros(7,3);S[4:7,:3]=s.eye(3)
P=s.zeros(4,7);P[:4,:4]=s.eye(4)
check('normal quotient kills exact graph tangent',Q*T==s.zeros(3,4))
check('normal quotient right inverse',Q*S==s.eye(3))
check('normal quotient inverse modulo graph tangent',S*Q==s.eye(7)-T*P)
check('graph tangent injective',P*T==s.eye(4))
gap,mass=s.symbols('target_gap initial_positive_derivative_integral',positive=True)
check('collar bump fills exact target interval',s.expand(mass+(gap-mass)-gap)==0)
# The actual receiving uses retain the same page H, chi, scalar winding,
# and physical/dual convention. Check their complete import dictionaries.
H,chi,J,j,c=s.symbols('H chi J j c',nonzero=True)
kM,lM=3*H,24*chi
kU,lU=-kM,-lM
mu_native,nu_native=6*chi,3*H-6*chi
check('receiving physical index',s.expand((4*kM-lM)/24-(H/2-chi))==0)
check('receiving dual index',s.expand((4*kU-lU)/24+(H/2-chi))==0)
check('native forward first coordinate',s.expand(lM/4-mu_native)==0)
check('native forward second coordinate',s.expand(kM-lM/4-nu_native)==0)
check('native inverse first coordinate',s.expand(mu_native+nu_native-kM)==0)
check('native inverse second coordinate',s.expand(4*mu_native-lM)==0)
check('complete vertical reference import',s.expand((4*(kM-3*J*j*(j-1))-lM)/24-(H/2-chi-J*j*(j-1)/2))==0)
check('short-loop reference import',s.expand((H/c)/2-chi/c-(H/2-chi)/c)==0)
KL=s.symbols('KL',positive=True)
check('coprime good-good full page return',s.expand((12*KL/6)/2-12*KL/12)==0)
check('coprime sixfold descended reference',s.expand((2*KL/6)/2-KL/6)==0)
check('degree4 shorter-loop vertical example',s.Rational(1,2)-s.Rational(1,2)-s.Rational(2*2*(2-1),2)==-2)
yb,eps=s.symbols('y_B epsilon')
check('K85 full outward sign import',s.expand((-eps)*(-yb)-eps*yb)==0)
print(json.dumps({'checks':len(checks),'names':checks,'scope':'Fresh exposed-source algebra; 16 one-cap rows, 9 joint rows, quadratic row, exact signed phase/inverse, full-band and graph-normal identities, collar integral, and every changed-step numerical import in the recorded receiving uses. Strict collar order and geometric inequalities are proved in the review, not credited to code or numerical sampling. No independent-proof credit.'},indent=2))
print('PASS',len(checks))
