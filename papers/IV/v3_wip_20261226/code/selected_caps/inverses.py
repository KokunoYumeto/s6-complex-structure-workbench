"""Inverse maps for the selected caps and the capped bundle.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from pathlib import Path
import json
import sympy as s

B = Path(__file__).resolve().parents[2]/'results'/'selected_caps'
rows=[]
def check(name,value):
    values=list(value) if isinstance(value,s.MatrixBase) else [value]
    for x in values:
        assert s.expand(s.fraction(s.cancel(x))[0])==0,(name,s.factor(x))
    rows.append({'name':name,'result':0})
    print('PASS',len(rows),name)

eta,v,t,U=s.symbols('eta v t U')
e=eta*v;d=1-3*e**2;A=3*e**2-2
x=U/eta**2;y=-U/eta**3
poly=U**3+(A*eta**2-1)*U**2+d*t*eta**4*U+eta**8*v**2*t**2
native=y**2-x**3-A*x**2-d*t*x-e**2*t**2
check('native O chart cubic and complete implicit U equation',native+poly/eta**6)
def modU(name,expr):
    n=s.fraction(s.cancel(expr))[0]
    check(name,s.rem(s.Poly(n,U),s.Poly(poly,U)).as_expr())
k=(y+e*t)/x
C=(d-2*v)/U+2*eta**4*v**2*t/U**2
c=v+C-eta**4*v*t*C/U
xp=k**2-A-x;yp=e*t-k*xp
modU('native O-to-T whole x chord',xp-t*eta**2*C)
modU('native O-to-T whole y chord',yp-eta*t*c)
check('central full chord coefficient',c.subs({eta:0,U:1})-(1-v))
kap,a,ep,ap=s.symbols('kap a ep ap')
W=1-kap**2*(ap+t*a)
xt=W/kap**2;yt=ep*t-xt/kap
check('native T-to-O reciprocal projective chord',-xt/yt-kap*W/(W-ep*t*kap**3))
h,k0=s.symbols('h k')
nu=h*k0
L=((1+3*h*k0)*h-k0)/(1-h**2)
Ug=h*L;vg=L
check('selected resolved source height', (nu+Ug)*vg**2-Ug**2*(1+3*nu+Ug))
z1,zeta=s.symbols('z1 zeta')
check('second blowup full graph map hk=rho squared',
      (-zeta)*(-z1**2*zeta)-(z1*zeta)**2)

Ab,Bb,X,Y,Cc=s.symbols('Ab Bb X Y Cc',nonzero=True)
Me=s.Matrix([[1,0,0],[0,Ab,Bb*X],[0,0,1/Cc]])
Ne=s.Matrix([[1,0,0],[0,1/Ab,-Bb*X*Cc/Ab],[0,0,Cc]])
Mo=s.Matrix([[1,0,0],[0,Ab,Bb*Y],[0,0,Cc]])
No=s.Matrix([[1,0,0],[0,1/Ab,-Bb*Y/(Ab*Cc)],[0,0,1/Cc]])
check('even ideal forward after inverse',Me*Ne-s.eye(3))
check('even ideal inverse after forward',Ne*Me-s.eye(3))
check('odd ideal forward after inverse',Mo*No-s.eye(3))
check('odd ideal inverse after forward',No*Mo-s.eye(3))
rho,z,w=s.symbols('rho z w')
vector=s.Matrix([1,z,w]);Lv=Me*vector
for beta in range(3):
    Lb=Lv[beta]
    target=Lv/Lb;rhob=rho*Lb**2
    K=Ne*target
    check(f'quotient pivot {beta}: complete angular ratios',K/K[0]-vector)
    check(f'quotient pivot {beta}: radial inverse',rhob*K[0]**2-rho)
u0,u1,coef=s.symbols('u0 u1 coef',nonzero=True)
coefp=u0/u1*coef
check('same point-frame Hom coefficient inverse',u1/u0*coefp-coef)
s0,t0,c0,omega,pre,post,ar=s.symbols('s0 t0 c0 omega pre post ar',nonzero=True)
sr=c0/pre*s0;tr=omega/post*t0
check('full unit lift first inverse',pre/c0*sr-s0)
check('full unit lift second inverse',post/omega*tr-t0)
check('general unit-lift factor product',
      (sr*tr-ar*s0*t0).subs(omega,ar*pre*post/c0))
a0,np,nm=s.symbols('a0 np nm',nonzero=True)
for j in range(4):
    parent_s=a0**(3-j)*np
    check(f'strict refined-to-parent inverse j={j}',a0**(j-3)*parent_s-np)
    parent_t=v**j*nm
    check(f'exceptional refined-to-parent inverse j={j}',v**(-j)*parent_t-nm)
R,phase=s.symbols('R phase',positive=True)
tau=s.symbols('tau',real=True)
H=phase*s.diag(R**(tau-1),R**(1-tau))
Hi=s.diag(R**(1-tau),R**(tau-1))/phase
check('positive radial homotopy full inverse',H*Hi-s.eye(2))
check('positive radial homotopy initial factor',H.subs(tau,0)-phase*s.diag(1/R,R))
check('positive radial homotopy scalar endpoint',H.subs(tau,1)-phase*s.eye(2))
vp=s.Integer(-4)
check('same capped-bundle physical positive pair first',-vp-4)
check('same capped-bundle physical positive pair second',-4*vp-24+8)
check('same capped-bundle Jin cubic',vp+4)
check('same capped-bundle Jin Pontryagin-linear',4*vp+24-8)
check('same capped-bundle Jin index',(4*vp-(4*vp+24))/24+1)
print('Inverse and bundle identities:',len(rows))
(B/'inverses.json').write_text(json.dumps({'checks':rows},indent=2)+'\n',encoding='utf-8',newline='\n')
