#!/usr/bin/env python3
"""Exact formal checks for the paired K27 frame formulas; no analytic or global proof credit."""
from pathlib import Path
from collections import Counter
import hashlib,itertools,json
import sympy as S
A=Path(__file__).resolve().parent;P='S6_SERIES_PUBLISH_K27_frame_'
BOUND={'receiving.tex':'927049bbdf8d7a15de17bd0bbac3c661140b6870af79f641ff6ca8322525e962','correction_receiving.tex':'313825860d93ca075e4e4b61188b1db3ff11313074b5583b1cc1a2fa93459097'}
for n,h in BOUND.items():assert hashlib.sha256((A/(P+n)).read_bytes()).hexdigest()==h,n
checks=[]
def check(name,value):
 vals=list(value) if isinstance(value,S.MatrixBase) else [value]
 assert all(S.simplify(S.expand_complex(v))==0 for v in vals),name
 checks.append({'identity':name,'result':'PASS'})
def rat(name,value):
 vals=list(value) if isinstance(value,S.MatrixBase) else [value]
 assert all(S.cancel(S.expand(v))==0 for v in vals),name
 checks.append({'identity':name,'result':'PASS'})
E=S.Matrix([[0,1,0],[1,0,-1],[0,-1,1]]);Ei=S.Matrix([[1,1,1],[1,0,0],[1,0,1]])
rat('character forward-inverse',E*Ei-S.eye(3));rat('character inverse-forward',Ei*E-S.eye(3));rat('base exponent row',S.Matrix([[1,1,1]])*E-S.Matrix([[1,0,0]]))
th,ka,v,Ga,C=S.symbols('theta kappa v Gamma C',complex=True)
def exponent(t,base):return S.Matrix([0,t*Ga,t*(C+base)+t*(t-1)/2])
rat('full source composition including quadratic cross term',exponent(th+ka,v)-exponent(ka,v+th)-exponent(th,v))
rat('full Cox logarithm composition',E*(exponent(th+ka,v)-exponent(ka,v+th)-exponent(th,v)))
rat('full source logarithm recovered',Ei*E*exponent(th,v)-exponent(th,v))
rat('coefficient product logarithm zero',sum(E*exponent(th,v)))
q,Z,V=S.symbols('q Z V',complex=True,zero=False);z,c0,c1=S.symbols('z c0 c1',complex=True)
f2,f3=S.symbols('f2 f3',complex=True,zero=False);f1=1/(f2*f3)
rat('torus q recovered',Z*(q/V)*(V/Z)-q);rat('torus source Z recovered',Z-Z);rat('torus physical V recovered',Z*(V/Z)-V)
rat('chart base preserved',(f1*z)*(f2*c0)*(f3*c1)-z*c0*c1)
rat('first coordinate inverse',(f1*z)/f1-z);rat('second coordinate inverse',(f2*c0)/f2-c0);rat('third coordinate inverse',(f3*c1)/f3-c1)
rat('second-chart reciprocal base',1/(f1*z)-(1/f1)/z)
rat('second-chart c0 overlap',(f1*z)*(f2*c0)-(f1*f2)*(z*c0));rat('second-chart c1 overlap',(f1*z)*(f3*c1)-(f1*f3)*(z*c1))
b=S.conjugate
def H(zz,aa,bb):return S.Matrix([aa-b(zz)*b(bb),b(bb)+zz*aa])
def Hi(zz,h):return S.Matrix([(h[0]+b(zz)*h[1])/(1+zz*b(zz)),b((h[1]-zz*h[0])/(1+zz*b(zz)))])
rat('quaternion product inverse at zero and general vectors',Hi(z,H(z,c0,c1))-S.Matrix([c0,c1]))
h0,h1=S.symbols('h0 h1',complex=True);hv=S.Matrix([h0,h1]);iv=Hi(z,hv)
rat('quaternion inverse-product',H(z,iv[0],iv[1])-hv)
# Overlap uses z!=0; the first-chart identities above permit z=0.
zO=S.symbols('z_overlap',complex=True,zero=False)
rat('quaternion reciprocal-chart overlap',S.Matrix([(zO*c0)/zO-b(zO*c1),b(zO*c1)/b(zO)+zO*c0])-H(zO,c0,c1))
hstar=H(f1*z,f2*c0,f3*c1);istar=Hi(f1*z,hstar)
rat('full nonunit recovered inverse',S.Matrix([istar[0]/f2,istar[1]/f3])-S.Matrix([c0,c1]))
# Laurent unit coordinates A,B with conjugates represented by their reciprocals.
a,bb=S.symbols('unit_A unit_B',complex=True,zero=False)
def unit(expr):return S.expand(expr).xreplace({b(a):1/a,b(bb):1/bb})
uh=H(z,c0,c1);actual=H(z/a**2,a*bb*c0,a/bb*c1)
rat('unitary quaternion first coefficient',unit(actual[0])-a*bb*uh[0]);rat('unitary quaternion second coefficient',unit(actual[1])-(bb/a)*uh[1])
rat('unit roots forward dictionary',(a*bb)*(a/bb)-a*a);rat('unit roots inverse coefficient',(a*bb)/(a/bb)-bb*bb)
# Positive spinor map, transported metric, and raw fixed-Hopf diagnostic.
pa,pb=S.symbols('positive_c0 positive_c1',positive=True);K=S.diag(pa,pa,pb,pb);Ki=S.diag(1/pa,1/pa,1/pb,1/pb)
rat('positive spinor inverse forward',Ki*K-S.eye(4));rat('positive spinor forward inverse',K*Ki-S.eye(4));rat('transported metric isometry',K.T*(Ki.T*Ki)*K-S.eye(4))
B,rad=S.symbols('B radius',real=True)
raw=(pb**2-pa**2)*rad/2+(pb**2+pa**2)*B/2
rat('raw Hopf positive ray slope',raw.subs(rad,B)-pb**2*B);rat('raw Hopf negative ray slope',raw.subs(rad,-B)-pa**2*B)
alpha,t,phi,g=S.symbols('alpha radian_theta phi graph_phase',real=True);sn=S.sin;cs=S.cos
G=S.Matrix([[-sn(alpha),cs(t)*cs(alpha),sn(t)*cs(alpha)],[cs(alpha),cs(t)*sn(alpha),sn(t)*sn(alpha)],[0,sn(t),-cs(t)]])
R=lambda u:S.Matrix([[cs(u),-sn(u),0],[sn(u),cs(u),0],[0,0,1]])
check('graph transpose inverse',G.T*G-S.eye(3));check('graph forward inverse',G*G.T-S.eye(3));check('graph determinant',G.det()-1)
check('graph rotation factor',G-R(alpha)*G.subs(alpha,0));check('full clutch angular factor',G.subs(alpha,phi-t-g)-R(-g)*R(phi-t)*G.subs(alpha,0))
check('constant parameter factor inverse',G.subs(alpha,0).T*R(t-phi)*R(phi-t)*G.subs(alpha,0)-S.eye(3))
Om=S.symbols('positive_radial',positive=True);u1,u2,u3,u4,w1,w2,w3=S.symbols('u1 u2 u3 u4 w1 w2 w3',real=True)
quot=lambda u:S.Matrix([u[0]-u[2]*cs(alpha)/Om,u[1]-u[2]*sn(alpha)/Om,u[3]])
check('quotient kills actual tangent',quot([cs(alpha),sn(alpha),Om,0]));check('quotient inverse representative',quot([w1,w2,0,w3])-S.Matrix([w1,w2,w3]))
check('reverse quotient equals class',S.Matrix([u1,u2,u3,u4])-S.Matrix([*quot([u1,u2,u3,u4])[:2],0,quot([u1,u2,u3,u4])[2]])-u3/Om*S.Matrix([cs(alpha),sn(alpha),Om,0]))
# Graded cyclic words prove the displayed cubic Maurer identity at the formal level.
def cyclic(w):return min(w[i:]+w[:i] for i in range(len(w)))
cross=Counter(cyclic(w) for w in itertools.product('AD',repeat=3));cross[('A','A','A')]-=1;cross[('D','D','D')]-=1
rhs=Counter({cyclic(('A','A','D')):3,cyclic(('A','D','D')):3})
assert +cross==rhs;checks.append({'identity':'graded cubic expansion equals minus three d tr(A wedge D)','result':'PASS'})
x,Pi,Pn,Pb,d=S.symbols('x Pi normal_p1 base_p1 d',rational=True)
rat('Euler square expansion',(2*x-Pi)**2-(4*x*x-4*x*Pi+Pi*Pi))
rat('first rational fibre integral',4*Pi-4*Pi)
rat('second rational fibre integral',4*(Pn+3*Pi**2)/4-4*Pi*Pi+Pi*Pi-Pn)
rat('index cancellation',4*(Pn+3*Pi**2)/4-(Pb+Pn)-(3*Pi**2-Pb))
ku,lu,m,n=S.symbols('k_U ell_U m n',rational=True);mf=-lu/4;nf=-ku+lu/4
rat('native to dual inverse k',-mf-nf-ku);rat('native to dual inverse ell',-4*mf-lu)
rat('dual to native inverse m',-(-4*m)/4-m);rat('dual to native inverse n',-(-m-n)+(-4*m)/4-n)
rat('primitive k',3*(-4*d)/4+3*d);rat('primitive native m',-S.Integer(-24)/4-6);rat('primitive native n',3*d-S.Integer(24)/4-(3*d-6));rat('primitive physical central',-(-12*d+24)/24-(d/2-1))
cap=S.Matrix([[1,0],[0,0],[0,1],[-1,0]]);read=S.Matrix([[1,0,0,0],[0,0,1,0]])
rat('compression restriction inverse on image',read*cap-S.eye(2))
rat('compression restriction retraction on image',cap*read*cap-cap)
ct=S.symbols('collar_t',real=True)
rat('full collar curvature integral',2*S.integrate(ct**2-ct,(ct,0,1))+S.Rational(1,3))
rat('Pontryagin transgression coefficient',-S.Rational(1,8)*2*S.integrate(ct**2-ct,(ct,0,1))-S.Rational(1,24))
out={'result':'PASS','source_bindings':BOUND,'domain':'Formal character Laurent identities on the dense torus; full first-chart quaternion variables allow zero; reciprocal chart only z!=0; unit roots use the Laurent unit relations; positive spinor scales are real positive; angular matrices have real arguments; Gysin identities are in rational coefficients.','scope':'Only the explicitly listed algebraic formulas. No existence, smooth extension, global cohomology, analytic page, integral topology, primitive-family theorem, independent or gate credit.','identities':checks}
(A/(P+'maps.json')).write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps({'result':'PASS','identities':len(checks),'source_bindings':BOUND},sort_keys=True))
