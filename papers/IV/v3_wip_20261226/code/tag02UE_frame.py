"""Source frames and page maps in 01UA.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from pathlib import Path
import hashlib,json
import sympy as S
A=Path(__file__).resolve().parents[1]/'results'
A.mkdir(exist_ok=True)
P='tag02UE_frame_'
checks=[]
def eq(name,a,b):
 diff=a-b
 good=all(S.simplify(x)==0 for x in diff)if isinstance(diff,S.MatrixBase)else S.simplify(diff)==0
 assert good,(name,diff)
 checks.append(dict(name=name,left=str(a),right=str(b)))
K,L=S.symbols('K L',integer=True,positive=True);e=S.symbols('epsilon',integer=True)
G,C,U,v,theta,upsilon,ck,cm,ss=S.symbols('Gamma C U v theta upsilon c_kappa c_minus s',complex=True)
M=12*K*L
def sigma(w):return S.Matrix([e*G*w,w*(e*C+U)-e*M*(w*w-w)/2])
def desc(w):return sigma(w)+S.Matrix([0,e*K*L*w])
def tau(w):return S.Matrix([e*G/6,(e*C+U-e*M*w)/6])
delta=S.Matrix([0,1]);gamma=S.Matrix([G,C-ss-M*v])
eq('origin-one-sixth',sigma(v+S.Rational(1,6))-sigma(v),tau(v)+5*e*K*L*delta/6)
eq('closed-origin-one-sixth',desc(v+S.Rational(1,6))-desc(v),tau(v)+e*K*L*delta)
def logcut(a,w):return desc(w)-desc(w+a)
eq('full-log-seam',logcut(theta,v+upsilon)+logcut(upsilon,v),logcut(theta+upsilon,v))
eq('inverse-log-seam',-logcut(upsilon,v)-logcut(theta,v+upsilon),-logcut(theta+upsilon,v))
j,t=S.symbols('j t',real=True)
eq('sheet-forward',logcut(t/6,v+j/6)+logcut(j/6,v)-logcut((j+t)/6,v),S.zeros(2,1))
eq('sheet-inverse',-logcut(t/6,v+j/6)-logcut(j/6,v)+logcut((j+t)/6,v),S.zeros(2,1))
eq('six-endpoints',sum((tau(v+S.Rational(j,6))for j in range(6)),S.zeros(2,1)),6*tau(v)-5*e*K*L*delta)
o=S.Matrix([-e*G*ss/M,e*ss**2/(2*M)-e*C*ss/M+v*(e*ss+U)])
F=sigma(v)-o
eq('ordinary-origin-increment',F.subs(v,v+theta)-F,e*theta*gamma+e*M*theta*(1-theta)*delta/2)
eq('full-cut-coefficients',logcut(theta,v),S.Matrix([-e*G*theta,-theta*(e*C+U+e*K*L)+e*M*(v*theta+(theta**2-theta)/2)]))
eq('period-log-dictionary',C+cm+ck-(ss+cm)-M*(v+ck/M),C-ss-M*v)
target=S.Matrix([e*G*(v+ck/M),(v+ck/M)*(e*C+e*cm+e*ck+U)-e*M*((v+ck/M)**2-(v+ck/M))/2])
difference=S.Matrix([e*G*ck/M,e*cm*v+ck*(e*C+U+e*cm)/M+e*M*((ck/M)**2+ck/M)/2])
eq('full-origin-constant-difference',target-sigma(v),difference)
eq('constant-gauge-forward',e*cm*(v+1)-e*cm*v,e*cm)
eq('constant-gauge-short',e*cm*(v+S.Rational(1,6))-e*cm*v,e*cm/6)
eq('six-constant-gauge-steps',sum(e*cm*((v+S.Rational(j+1,6))-(v+S.Rational(j,6)))for j in range(6)),e*cm)
# Reference diagonal [e_1,e_2]. The incoming character order is (varpi,Z,V).
E=S.Matrix([[0,1,0],[1,-1,-1],[0,0,1]])
Ei=S.Matrix([[1,1,1],[1,0,0],[0,0,1]])
eq('character-forward-inverse',E*Ei,S.eye(3));eq('character-inverse-forward',Ei*E,S.eye(3));eq('height-character-sum',S.ones(1,3)*E,S.Matrix([[1,0,0]]))
aa,dd=S.symbols('A D',complex=True,zero=False);zz,c0,c1=S.symbols('zeta c0 c1',complex=True)
# The first-chart maps allow zeta=0 and zero line vectors. The second-chart overlap below has zeta!=0.
f=S.Matrix([aa*zz,c0/(aa*dd),dd*c1])
inv=S.Matrix([f[0]/aa,f[1]*aa*dd,f[2]/dd])
eq('cox-forward-inverse',inv,S.Matrix([zz,c0,c1]));eq('cox-height',S.prod(f),zz*c0*c1)
eq('second-chart-overlap',S.Matrix([1/f[0],f[0]*f[1],f[0]*f[2]]),S.Matrix([1/(aa*zz),zz*c0/dd,aa*dd*zz*c1]))
h1,h2,h3=S.symbols('h1 h2 h3',positive=True);eq('positive-coefficient-inverse',S.diag(h1,h2,h3)*S.diag(1/h1,1/h2,1/h3),S.eye(3))
eth,dig=S.symbols('eth digamma',complex=True,zero=False)
eq('unitary-height',eth**-2*(eth*dig)*(eth/dig),1)
eq('unitary-D-recovery',1/(eth**-2*(eth*dig)),eth/dig)
base=S.symbols('t',complex=True);T=(base-1)/base
eq('base-forward-inverse',1/(1-T),base)
targetbase=S.symbols('T',complex=True);eq('base-inverse-forward',((1/(1-targetbase))-1)/(1/(1-targetbase)),targetbase)
eq('infinity-root-unit-product',(base-1)**-1*((base/(base-1))-1)**-1,1)
eq('zero-root-unit-product',base**-1*(1-T)**-1,1)
eq('nodal-height-sign',T-1,-1/base)
rootunit=S.symbols('h',complex=True,zero=False);order=S.symbols('root_order',integer=True)
eq('root-source-X-inverse',rootunit**(-2*order)*rootunit**(2*order),1)
eq('root-source-Y-inverse',rootunit**(-3*order)*rootunit**(3*order),1)
mi,ni=S.symbols('m_i n_i',integer=True,nonzero=True)
eq('root-scalar-log',M*ni*v/mi+ck*ni/mi,M*ni*(v+ck/M)/mi)
eq('root-scalar-norm-log',mi*(M*ni*v/mi+ck*ni/mi),ni*(M*v+ck))
m0,mm,n0=S.symbols('m0 m_infinity n0',integer=True,nonzero=True)
for sign in [-1,1]:
 n1=(sign-m0*n0)/mm;B=sign*S.Matrix([[m0,-n1],[mm,n0]]);Bi=S.Matrix([[n0,n1],[-mm,m0]])
 eq('signed-phase-forward-'+str(sign),B*Bi,S.eye(2));eq('signed-phase-reverse-'+str(sign),Bi*B,S.eye(2));eq('signed-determinant-'+str(sign),B.det(),sign)
 eq('infinity-cut-'+str(sign),(1-sign*m0*n0)/mm,sign*n1)
 eq('zero-cut-'+str(sign),(1-sign*mm*n1)/m0,sign*n0)
alpha,beta=S.symbols('alpha beta',real=True);positive=S.symbols('positive',positive=True)
N=S.Matrix([[1,0,0],[0,1,0],[alpha,beta,positive]]);Ni=S.Matrix([[1,0,0],[0,1,0],[-alpha/positive,-beta/positive,1/positive]])
eq('normal-forward-inverse',N*Ni,S.eye(3));eq('normal-inverse-forward',Ni*N,S.eye(3))
for sign in [-1,1]:
 B=S.diag(1,1,sign);eq('signed-normal-inverse-'+str(sign),(B*N)*(Ni*B),S.eye(3));eq('proper-signed-conjugation-'+str(sign),B*N*B,(sign*B)*N*(sign*B))
eq('page-Euler',M*(12-8-3)/12,K*L);eq('page-height',M/6,2*K*L)
eq('covered-k',-3*(M/6),-6*K*L);eq('covered-ell',-24*K*L,-24*K*L)
eq('single-k',(-6*K*L)/6,-K*L);eq('single-ell',(-24*K*L)/6,-4*K*L)
eq('dual-index',(4*(-K*L)-(-4*K*L))/24,0)
eq('native-left',(4*K*L)/4,K*L);eq('native-right',K*L-(4*K*L)/4,0)
n=S.symbols('n',integer=True);eq('vertical-value',(K*L/3)/2-K*L/6-(2*K*L)*n*(n-1)/2,-K*L*n*(n-1))
v0=S.symbols('v0',complex=True);angle=S.symbols('angle',real=True);cm_real=S.symbols('c_minus_real',real=True)
eq('fixed-origin-based-log',e*K*L*(v0+angle),e*K*L*v0+e*K*L*angle)
eq('fixed-constant-based-log',e*cm_real*(v0+angle),e*cm_real*v0+e*cm_real*angle)
fixed=S.symbols('fixed_complex_scalar',complex=True,zero=False)
fixedmap=S.diag(1,1/fixed,fixed);fixedinverse=S.diag(1,fixed,1/fixed)
eq('fixed-full-chart-forward',fixedinverse*fixedmap,S.eye(3));eq('fixed-full-chart-reverse',fixedmap*fixedinverse,S.eye(3))
eq('fixed-full-height',zz*(c0/fixed)*(fixed*c1),zz*c0*c1)
eq('fixed-second-overlap',S.Matrix([1/zz,zz*c0/fixed,zz*fixed*c1]),S.Matrix([1/zz,(zz*c0)/fixed,fixed*(zz*c1)]))
# In q_H=(1+j*zeta)(c0+j*conjugate(c1)), full nonunit coefficient action is retained.
spinor=S.Matrix([c0/fixed,S.conjugate(fixed)*S.conjugate(c1)])
eq('fixed-full-spinor-reciprocal',S.diag(fixed,1/S.conjugate(fixed))*spinor,S.Matrix([c0,S.conjugate(c1)]))
eq('ordinary-full-coefficient-log',(desc(v)-o).subs(v,v+theta)-(desc(v)-o),e*theta*gamma+e*(M*theta*(1-theta)/2+K*L*theta)*delta)
ordinary_formula=S.Matrix([-e*G*ss/M,e*(-C*ss/M+ss**2/(2*M)+ss*v)+v*U])
cusp_formula=S.Matrix([e*G*v,e*(C*v-M*(v*v-v)/2)+v*U])
eq('full-01U7-ordinary-dictionary',ordinary_formula,o);eq('full-01U7-cusp-dictionary',cusp_formula,sigma(v))
eq('fixed-gauge-full-collar',e*cm_real*(v0+angle+upsilon)-e*cm_real*(v0+angle)+e*cm_real*(v0+angle)-e*cm_real*v0,e*cm_real*(angle+upsilon))
output=dict(scope='Formal frame identities. The analytic continuation, smoothing and characteristic comparison are proved in 01UA.',count=len(checks),checks=checks)
(A/(P+'maps.json')).write_text(json.dumps(output,indent=2,ensure_ascii=False)+'\n')
print('Formal map identities:',len(checks))
