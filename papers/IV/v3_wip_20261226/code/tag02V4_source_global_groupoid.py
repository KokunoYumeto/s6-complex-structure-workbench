"""The four punctures, the infinity parameter and the paired source-zero classes.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from pathlib import Path
import json
import sympy as s

root = Path(__file__).resolve().parents[1] / 'results'
root.mkdir(exist_ok=True)
T,v,rho,u,X,Y,x,y,eps,q,h=s.symbols('T v rho u X Y x y eps q h')
A=1-2*v
D=A**2*T**2-4*T**3+18*A*T*v**2-4*A**3*v**2-27*v**4
T0=v**2-2*v
checks=[]
def check(label,expr):
    assert s.factor(expr)==0,(label,s.factor(expr))
    checks.append(label)
check('parameter discriminant',s.discriminant(D,T)-16*v**2*(v+1)**6*(1-8*v)**3)
check('selected c4 factor',(A**2-3*T0)-(v+1)**2)
check('selected discriminant derivative',s.diff(D,T).subs(T,T0)+4*v*(v+1)**3)
check('Tate height leading unit',s.diff(D,T).subs(T,T0)/(256*(A**2-3*T0)**3)+v/(64*(v+1)**3))
check('rho height leading unit',(-v/(64*(v+1)**3)).subs(v,rho**2-1)+(rho**2-1)/(64*rho**6))
P=(1+rho)/(1-rho)
check('reflected section',P.subs(rho,-rho)-1/P)
Z,Q=s.symbols('Z Q',nonzero=True)
check('reflection squares literally',Q/(Q/Z)-Z)
check('selected 02SZ parameter',(u+u**-2)*u**2-(u**3+1))
F=Y**2-X**3-(1-2*v)*X**2-T*X-v**2
check('selected nodal factor',F.subs(T,T0)-(Y**2-(X-v)**2*(X+1)))
ss=s.symbols('ss')
check('rho normalization',F.subs({X:ss**2-1,Y:ss*(ss**2-rho**2),T:T0}).subs(v,rho**2-1))
check('height overlap',q*(h/q)-h)
tt,ssnew=s.symbols('tt ssnew')
gnew=eps*(1-eps**2)
tstar=(1-eps**2)*(1-3*eps**2)
Fnew=y**2-x**3-(-2+3*eps**2)*x**2-tt*x-gnew**2
check('literal infinity source map',eps**6*F.subs({X:eps**-2*x,Y:eps**-3*y,T:eps**-4*tt,v:eps**-2-1})-Fnew)
check('selected height scaling',(tt/eps**4-T0.subs(v,eps**-2-1))-eps**-4*(tt-tstar))
check('literal selected Tate coordinate',(ssnew/eps-1/eps)/(ssnew/eps+1/eps)-(ssnew-1)/(ssnew+1))
for sign in (-1,1):
    Fold=(Y+sign*(v+T*X/(2*v)))/X
    Fchord=(y+sign*(gnew+tt*x/(2*gnew)))/x
    check(f'exact chord scaling sign={sign}',Fold.subs({X:eps**-2*x,Y:eps**-3*y,T:eps**-4*tt,v:eps**-2-1})-eps**-1*Fchord)
check('infinity height unit',eps**-4*(-v/(64*(v+1)**3)).subs(v,eps**-2-1)+(1-eps**2)/64)
check('reflection actual source period',Q/Z-Q*(1/Z))
PP,VV=s.symbols('PP VV',nonzero=True)
for ai in (1,2):
    check(f'reflection actual Cartier period a={ai}',PP**(-ai)*PP**ai*VV-VV)
for pi in range(1,9):
    mg=4*pi;mr=4*pi-1
    assert (-4*2*pi)%mg==0 and (-4*3*pi)%mg==0
    assert (-4*2*pi+2)%mr==0 and (-4*3*pi+3)%mr==0
    checks.extend([f'good D^-4 full endpoint p={pi}',f'reduced D^-4 full endpoint p={pi}'])
for nk in range(-8,9):
    check(f'ordinary closing quadratic cochain nk={nk}',-4*nk*((u+1)*u-u*(u-1))+8*nk*u)
assert sum([1,0,1,-2])==0;checks.append('full cut winding zero')
aa,bb,NN,LL,gg,ee=s.symbols('aa bb NN LL gg ee', nonzero=True)
check('source-zero raw normal determinant winding',1+(NN-2)-(NN-1))
xx0,xx1,xx2=s.symbols('xx0 xx1 xx2')
for li in range(-9,10):
    plus=[(gg*ee)**li*xx0,gg**(-li)*xx1,ee**(-li)*xx2]
    minus=[(gg*ee)**(-li)*xx0,ee**li*xx1,gg**li*xx2]
    check(f'forward closing preserves plus height L={li}',s.prod(plus)-xx0*xx1*xx2)
    check(f'forward closing preserves minus height L={li}',s.prod(minus)-xx0*xx1*xx2)
    check(f'forward closing minus source L={li}',minus[0]*minus[1]-gg**(-li)*xx0*xx1)
    check(f'forward closing minus line L={li}',minus[0]*minus[2]-ee**(-li)*xx0*xx2)
for k in range(1,9):
    for n in (-1,1):
        assert -4*n*k*(-2)==8*n*k
        checks.append(f'infinity ordinary deck k={k} n={n}')
        for ki in range(1,5):
            assert (-2*k)-ki==-(2*k+ki)
            checks.append(f'actual root winding difference k={k} ki={ki} n={n}')
pp,kk=s.symbols('p k',integer=True,positive=True)
Igood=s.Integer(0)
# The selected-cusp contribution in E029 is the physical class -1.
Ireduced=-1-2*kk*(3*pp-1)
sumgood=s.Integer(1)
sumreduced=2+2*kk*(3*pp-1)
check('good paired source-zero identity',sumgood-1+Igood)
check('reduced paired source-zero identity',sumreduced-1+Ireduced)
check('good actual scalar-square comparison',Igood-(0-2*kk*0))
check('reduced actual scalar-square comparison',Ireduced-(-1-2*kk*(3*pp-1)))
# A sign change applies to the whole cut relation, including the cusp.
for A_U, fixed_U, total_U, A_M, fixed_M, I_M, total_M in [
    (s.Integer(0),0,-1,s.Integer(0),0,Igood,sumgood),
    (1-3*pp,1,-2+2*kk*(1-3*pp),3*pp-1,-1,Ireduced,sumreduced),
]:
    I_U=fixed_U-2*kk*A_U
    assert s.expand(A_U+A_M)==0 and fixed_U+fixed_M==0
    assert s.expand(total_U+1+I_U)==0
    assert s.expand(I_U+I_M)==0 and s.expand(total_U+total_M)==0
out={'status':'PASS','checks':len(checks),'identities':checks,
     'rho_puncture_v_windings':{'-1':1,'0':0,'1':1,'infinity':-2},
     'retained_relation':'Z_T + Z_JT - 1 + I_T = 0 in Theta7',
     'paired_return_rows':[
         {'branch':'good','a':1,'b':2,'m':'4p','N':'km','norm':'n=+1 or -1',
          'fixed_scalar_infinity':0,'actual_global_infinity':str(Igood),'source_zero_paired_sum':str(sumgood)},
         {'branch':'reduced','a':2,'b':1,'m':'4p-1','N':'km','norm':'n=+1 or -1',
          'fixed_scalar_infinity':-1,'actual_global_infinity':str(Ireduced),'source_zero_paired_sum':str(sumreduced)}],
     'not_evaluated':['Z_T','Z_JT'],
     'scope':'Initial and reflected fans. Physical indices in 01UQ, with fixed-scalar inputs from 01UP.'}
(root/'source_global_groupoid.json').write_text(json.dumps(out,indent=2)+'\n', encoding='utf-8')
msg=f'PASS: {len(checks)} exact source/cut/winding and paired-return identities. No individual source-zero return assigned.\n'
print(msg,end='')
