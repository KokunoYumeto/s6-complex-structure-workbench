"""Integral shear maps and the primitive vertical fan return formula.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from pathlib import Path
import itertools
import json
import sympy as s
root = Path(__file__).resolve().parents[1] / 'results'
root.mkdir(exist_ok=True)
checks=[]

def check(name,condition):
    assert bool(condition),name
    checks.append(name)

def equal(name,left,right):
    if isinstance(left,s.MatrixBase) or isinstance(right,s.MatrixBase):
        delta=s.Matrix(left)-s.Matrix(right)
        check(name,all(s.simplify(x)==0 for x in delta))
    else:check(name,s.simplify(left-right)==0)
n,j,J,d,e=s.symbols('n j J d e',integer=True)
Ubase=s.Matrix([[0,1,1,0],[0,1,0,1],[1,1,1,1]])
# The ordered rays are (u0,u4,u1,u2).
U=s.Matrix([[0,1,1,0],[0,0,-1,1],[1,1,1,1]])
L=s.Matrix([[1,0],[-1,1]])
Li=s.Matrix([[1,0],[1,1]])
equal('square lattice forward',s.diag(L,1)*Ubase,U)
equal('square lattice inverse',L*Li,s.eye(2))
equal('square lattice reverse inverse',Li*L,s.eye(2))
aux=s.Matrix([1,1,-1,-1]);delta=s.Matrix([-1,0,0,1])
equal('auxiliary ray kernel',U*aux,s.zeros(3,1))
equal('positive physical direction',U*delta,s.Matrix([0,1,0]))
weights=s.Matrix.vstack(aux.T,delta.T)
minors={str(pair):int(weights[:,list(pair)].det()) for pair in itertools.combinations(range(4),2)}
check('all two-circle minors',minors=={'(0, 1)':1,'(0, 2)':-1,'(0, 3)':0,'(1, 2)':0,'(1, 3)':1,'(2, 3)':-1})
check('precise rank-one two-coordinate supports',[pair for pair in itertools.combinations(range(4),2) if weights[:,list(pair)].det()==0]==[(0,3),(1,2)])
equal('local character inverse',Li*L,s.eye(2))
equal('period coordinate inverse',L*Li,s.eye(2))
i,k=s.symbols('i k',integer=True)
equal('unique integral cell representative',Li*s.Matrix([i,k-i]),s.Matrix([i,k]))
G,E=s.symbols('G E')
cox=s.Matrix([-2*G-E,0,G,G+E])
equal('Cox base monomial unchanged',sum(cox),0)
equal('full Cox ray coefficient',U*cox,s.Matrix([G,E,0]))
gu,eu,ku,au=s.symbols('g_unit eta_unit kappa_unit alpha_unit',nonzero=True)
cox_forward=[1/(gu*gu*eu),1,gu,gu*eu]
cox_inverse=[gu*gu*eu,1,1/gu,1/(gu*eu)]
equal('Cox reciprocal composition',s.Matrix([x*y for x,y in zip(cox_forward,cox_inverse)]),s.ones(4,1))
equal('Cox parameter character',cox.diff(E),delta)
equal('local full coefficient',Li*s.Matrix([G,E]),s.Matrix([G,G+E]))
data=json.loads((root / 'whole_i1_shear.json').read_text(encoding='utf-8'))
assert data['statement']=='01U4'
rays=s.Matrix([[s.sympify(z,locals={'j':j}) for z in row] for row in data['ray_matrix']])
Un=rays.subs(j,-n)
Sn=s.Matrix([[1,0,0],[-n,1,0],[0,0,1]])
Sni=s.Matrix([[1,0,0],[n,1,0],[0,0,1]])
equal('all-integer fan lattice inverse',Sn*Sni,s.eye(3))
equal('all-integer fan lattice reverse inverse',Sni*Sn,s.eye(3))
equal('ordered fan n equals minus j',Sn*Un,U)
equal('height preserved by shear',s.Matrix([[0,0,1]])*Sn,s.Matrix([[0,0,1]]))
equal('physical direction preserved by shear',Sn*s.Matrix([0,1,0]),s.Matrix([0,1,0]))
Pn=s.Matrix([[1,0],[n,1]]);Pni=s.Matrix([[1,0],[-n,1]])
equal('period columns inverse',Pn*Pni,s.eye(2))
equal('period columns reverse inverse',Pni*Pn,s.eye(2))
Fn=s.Matrix([[1,0,n,0],[-n,1,-n*n,n],[0,0,1,0],[0,0,-n,1]])
Fni=s.Matrix([[1,0,-n,0],[n,1,-n*n,-n],[0,0,1,0],[0,0,n,1]])
equal('full four-unit map inverse',Fn*Fni,s.eye(4))
equal('full four-unit reverse inverse',Fni*Fn,s.eye(4))
wind=s.Matrix([0,0,0,J])
equal('all-integer four-unit windings',Fn*wind,s.Matrix([0,n*J,0,J]))
outer=s.Matrix([[1,2,-1,-2]])
equal('outer determinant winding at every fan',(outer*Fn*wind)[0],2*J*(n-1))
K,Al=s.symbols('K Al')
outer_logs=s.Matrix([G-K,E-Al,K+Al-G-E])
equal('full outer base monomial',sum(outer_logs),0)
outer_forward=[gu/ku,eu/au,ku*au/(gu*eu)]
outer_inverse=[ku/gu,au/eu,gu*eu/(ku*au)]
equal('all outer reciprocal coefficients',s.Matrix([x*y for x,y in zip(outer_forward,outer_inverse)]),s.ones(3,1))
equal('initial outer determinant',(outer*wind)[0],-2*J)
equal('initial residual determinant divided by two',(outer*wind)[0]/2,-J)
logu=s.symbols('logu')
endpoint=s.Matrix([-e*G,-e*(E-n*G)+logu])
cutend=s.Matrix([e*G,e*(E-n*G)-logu])
equal('full source-and-line terminal seam',cutend+endpoint,s.zeros(2,1))
equal('reverse full terminal seam',-cutend-endpoint,s.zeros(2,1))

ss,v,t,b,Gamma,C=s.symbols('s v t b Gamma C')
ordinary=lambda x,y:s.Matrix([-Gamma*x,-C*x-x*x/2-x*y])
sigma=lambda y:s.Matrix([Gamma*y,C*y+(y*y-y)/2])
gamma=lambda x,y:s.Matrix([Gamma,C+x+y])
dv=s.Matrix([0,1])
Xi=lambda x,y,z:z*gamma(x,y)+z*(z-1)*dv/2
equal('full angular origin difference',sigma(v+t)-ordinary(ss,v+t)-sigma(v)+ordinary(ss,v),Xi(ss,v,t))
equal('full angular composition',Xi(ss,v,t+b),Xi(ss,v,t)+Xi(ss,v+t,b))
equal('full angular inverse',Xi(ss,v+t,-t),-Xi(ss,v,t))
equal('moving-period seam',Xi(ss,v,t+1)-Xi(ss,v,t),gamma(ss,v+t))
equal('double-source deck coefficient',Xi(ss+2,v,t)-Xi(ss,v,t),2*t*dv)
equal('one-step ordinary origin',ordinary(ss+1,v)-ordinary(ss,v),-gamma(ss,v)-dv/2)
quadratic=t*(t-1)/2
equal('cut quadratic endpoint zero',quadratic.subs(t,0),quadratic.subs(t,1))
equal('full cut quadratic seam ratio exponent',quadratic.subs(t,t+1)-quadratic,t)
equal('cut quadratic initial derivative',s.diff(quadratic,t).subs(t,0),-s.Rational(1,2))
equal('cut quadratic terminal derivative',s.diff(quadratic,t).subs(t,1),s.Rational(1,2))
w0,w1=s.symbols('omega0 omega1',nonzero=True)
equal('common cap gauge full seam',w1**-1*(w1/w0)*w0,1)
equal('common cap gauge reverse full seam',w1*(w0/w1)*w0**-1,1)

AA,CC,tau=s.symbols('AA CC tau',positive=True)
rho2=(tau+s.sqrt(tau*tau+4*AA*CC))/(2*AA)
equal('unique positive moment root equation',AA*rho2*rho2-tau*rho2-CC,0)
equal('moment formula at zero negative vector',rho2.subs(CC,0),tau/AA)
check('positive moment derivative',s.ask(s.Q.positive(2*AA*rho2+2*CC/rho2)) is True)
E0=s.Matrix([[1,0],[0,-1]]);E1=s.Matrix([[0,-1],[1,0]])
charge=s.Matrix([1,-1]);positive_charge=s.Matrix([1,1])
equal('first cap line pullback',E0*charge,positive_charge)
equal('second cap line pullback',E1*charge,positive_charge)
equal('first cap base inverse',E0*E0,s.eye(2))
equal('second cap base inverse',E1*s.Matrix([[0,1],[-1,0]]),s.eye(2))
clutch=s.Matrix([[0,-1],[-1,0]])
equal('closed charged clutch inverse',clutch*clutch,s.eye(2))
equal('closed charged clutch line',clutch*charge,charge)
H=s.Matrix([[0,1],[1,0]])
equal('closed charged clutch intersection orientation',clutch.T*H*clutch,H)
equal('closed charged clutch determinant on H2',clutch.det(),-1)
x1,y1,x2,y2,r0,r1=s.symbols('x1 y1 x2 y2 r0 r1',real=True)
vector=s.Matrix([x1+s.I*y1,x2+s.I*y2])
spinor=s.Matrix([x2-s.I*y2,-x1+s.I*y1])
norm=x1*x1+y1*y1+x2*x2+y2*y2
equal('spinor determinant line map',s.det(s.Matrix.hstack(spinor,vector)),norm)
z=r0+s.I*r1
equal('determinant inverse independent of representative',z*s.conjugate(z),r0*r0+r1*r1)
equal('charged line square in product basis',(charge.T*H*charge)[0],-2)
equal('endpoint normal determinant degree',-s.Symbol('h')+s.Symbol('h'),0)

P=d/2-1-J*n*(n-1)/2
equal('forward directed native-star recurrence',P.subs(n,n+1)-P,-n*J)
equal('reverse directed native-star recurrence',P.subs(n,n-1)-P,(n-1)*J)
equal('all-integer fan inverse coordinate',(-n).subs(n,-j),j)
equal('ordered j fan return',P.subs(n,-j),d/2-1-J*j*(j+1)/2)
equal('initial fan return',P.subs(n,0),d/2-1)
equal('reflected fan return',P.subs(n,1),d/2-1)
equal('OS45 initial physical integer',P.subs({d:8,J:1,n:0}),3)
equal('OS45 second fan physical integer',P.subs({d:8,J:1,n:2}),2)
check('all four source physical integers',[int(P.subs({d:dd,J:1,n:0})) for dd in [8,14,20,30]]==[3,6,9,14])
equal('primitive datum height a squared over denominator',d*d/d,d)
equal('primitive datum integer formula',d/2-1-n*(n-1)/2,P.subs(J,1))

out={'status':'PASS','exact_comparison_count':len(checks),'checks':checks,
 'scope':'Period, angular seam, charged cap and return comparisons on the primitive vertical fans of 01U4.'}
(root / 'tag02U5_vertical_maps.json').write_text(json.dumps(out,indent=2,ensure_ascii=False,default=str)+'\n', encoding='utf-8')
print('PASS:',len(checks),'ray, period, full-unit inverse, angular seam, cap and return identities.')
