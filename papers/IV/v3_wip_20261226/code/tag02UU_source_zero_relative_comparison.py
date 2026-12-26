"""Source-zero coordinates, the finite average and the logarithmic scalar cochain.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from pathlib import Path
import json
import sympy as s

root = Path(__file__).resolve().parents[1] / 'results'
root.mkdir(exist_ok=True)
checks=[]
def ck(name,x):
    assert s.simplify(x)==0,name
    checks.append({'name':name,'pass':True})

p,k,n,d=s.symbols('p k n d',integer=True)
t=s.Symbol('t')
for a,b in ((1,2),(2,1)):
    ck(f'({a},{b}) actual ordinary scalar cancellation',2*a*b-4)
for good in (True,False):
    m=4*p if good else 4*p-1
    target=0 if good else -s.Rational(2)/m
    ck(f'{good} root X coordinate exponent',2-8*p/m-target)
    target=0 if good else -s.Rational(3)/m
    ck(f'{good} root Y coordinate exponent',3-12*p/m-target)
    ck(f'{good} marked section Y becomes v z^(3p)',12*p/m+(0 if good else -s.Rational(3)/m)-3)
ck('reduced D^-4 X endpoint differs from -2 by -2m',-8*p+2+2*(4*p-1))
ck('reduced D^-4 Y endpoint differs from -3 by -3m',-12*p+3+3*(4*p-1))
ck('retained doubled half-period',4*(1+s.I)/2-2*(1+s.I))
# The division section has central logarithm (1+i)/2. The line
# translation lies over -n times this section, for either norm sign.
for sign in (-1,1):
    lift=-sign*(1+s.I)/2
    ck(f'central period of the source translation n={sign}',4*lift+2*sign*(1+s.I))
ck('quadratic scalar cochain forward one-step exponent',6*k*n*((t+1)*t-t*(t-1))-12*k*n*t)

# Logarithms in units of 2 pi i. The two infinity coordinates
# differ by 4t and the root scalar changes by the factor u^(3k).
ordinary=6*k*n*t*(t-1)
cap=ordinary-4*n*(3*k*t)*t
ck('ordinary and cap overlap',cap+3*k*n*t*(s.Symbol('z')+4*t)-ordinary-3*k*n*t*s.Symbol('z'))
ck('cap endpoint after four root crossings, modulo the integral constant',
   cap.subs(t,t+1)-cap+12*k*n*t+12*k*n)

# Use formal exponent vectors of (u,q_new) for the prescribed q_old^d.
qold=s.Matrix([-4,1]);qnew=s.Matrix([0,1]);u=s.Matrix([1,0])
for i,x in enumerate(d*qold-(-4*d*u+d*qnew)):
    ck(f'prescribed annular d retained coordinate {i}',x)

for m in (3,4,7,8,11,12):
    gs=s.symbols('g0:'+str(m))
    relation={gs[-1]:-sum(gs[:-1])}
    f=-sum(j*gs[j] for j in range(m))/m
    fD=-sum(j*gs[(j+1)%m] for j in range(m))/m
    ck(f'finite zero-norm unit conjugation m={m}',(fD-f+gs[0]).subs(relation))
    ck(f'finite additive norm m={m}',sum(gs).subs(relation))

# With log periods (1,0), (omega,beta), (0,1), move the source
# point to its small logarithm before comparing the scalar logarithms.
omega,beta,eps,l=s.symbols('omega beta eps l')
j=s.Symbol('j',integer=True)
L=s.Matrix([-n*((1+omega)/2+eps),l])
L4=s.Matrix([-4*n*eps,4*l+2*n*beta-j])
period=-2*n*(s.Matrix([1,0])+s.Matrix([omega,beta]))+s.Matrix([0,j])
for i,x in enumerate(4*L-L4-period):
    ck(f'fourth logarithm period component {i}',x)
cp,cm,ell,cv=s.symbols('b_plus b_minus ell cauchy_v')
ck('scalar factorization logarithm has exact ratio',((cp-cv)-(cm-cv)-ell).subs(cp,cm+ell))
ck('family arrows after the scalar cochain agree in logarithmic scalars',(-cp+(cm+ell)).subs(cp,cm+ell))

result={'status':'PASS','checks':len(checks),'identities':checks,
        'scope':'Root, finite-average, period and scalar identities in 02UU. These identities assign no source-zero return.'}
(root/'source_zero_relative_comparison.json').write_text(json.dumps(result,indent=2)+'\n', encoding='utf-8')
print(f'PASS: {len(checks)} exact relative source-zero coordinate/cochain identities.')
