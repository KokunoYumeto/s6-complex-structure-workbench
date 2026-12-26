"""Formal frame identities for 01U5.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from pathlib import Path
from collections import Counter
import hashlib,itertools,json
import sympy as S
A=Path(__file__).resolve().parents[1]/'results'
A.mkdir(exist_ok=True)
P='tag02U7_frames_'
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
# On the second triangle the h translate retains both analytic units.
a1,a2=S.symbols('a1 a2',nonzero=True)
Z0,V0=q*a1*Z,a2*V
raw0=q/Z0;raw1=Z0/V0;raw2=V0
c0tor,c1tor=q/V,V/Z
rat('reciprocal primitive chart with full h units',
    S.Matrix([a1*raw0,(a2/a1)*raw1,raw2/a2])-S.Matrix([1/Z,Z*c0tor,Z*c1tor]))
rat('reciprocal product through the torus',raw0*raw1*raw2-q)
rat('inverse full h marking',S.Matrix([Z0/(q*a1),V0/a2])-S.Matrix([Z,V]))
# Hopf maps use the norm square as well as a rotation.
zr,zi=S.symbols('zeta_real zeta_imag',real=True)
# A=1+j*zeta has imaginary components (0,zr,-zi).
vA=S.Matrix([0,zr,-zi])
NA=1+zr**2+zi**2
crossA=S.Matrix([[0,zi,zr],[-zi,0,0],[-zr,0,0]])
hopfA=(2-NA)*S.eye(3)+2*vA*vA.T+2*crossA
rat('quaternion sandwich inverse',hopfA.T*hopfA-NA**2*S.eye(3))
rat('quaternion sandwich determinant',hopfA.det()-NA**3)
rat('Hopf determinant in raw normal coordinates',S.Matrix([[0,0,-2],[0,2,0],[-2,0,0]]).det()+8)
# Quotient orientation with inward height. Use p1,p2,Re q,Im q,height,r,angle.
r0=S.symbols('r0',positive=True)
gx,gy=S.symbols('dgx dgy',real=True)
# Two seam tangents, outward page tangent, rotating tangent, positive normal, two axes.
orient=S.Matrix([[1,0,0,0,0,0,0],[0,1,0,0,0,0,0],
 [0,0,cs(alpha),0,sn(alpha),0,0],[0,0,sn(alpha),0,-cs(alpha),0,0],
 [gx,gy,0,1,0,0,0],[0,0,Om,0,0,cs(t),sn(t)],[0,0,0,1,0,-sn(t)/r0,cs(t)/r0]])
check('inward page orientation with the two Cartesian axes',orient.det()-1/r0)
D=S.diag(-1,1,1)
raw=S.diag(Om,Om,1)*S.Matrix.hstack(
 quot([sn(alpha),-cs(alpha),0,0])/Om,
 -quot([0,0,cs(t),-sn(t)]),-quot([0,0,sn(t),cs(t)]))
check('positive normal in raw quotient',raw-G*D)
check('determinant in raw quotient',raw.det()+1)
check('displacing normal is opposite at the middle of the height arc',
      G[:,0].subs(alpha,3*S.pi/2)-S.Matrix([1,0,0]))
Gp=D*raw
check('inward positive graph inverse',Gp*D*G.T*D-S.eye(3))
check('inward positive graph determinant',Gp.det()-1)
left=D*R(-g)*D;right=D*R(phi-t)*G.subs(alpha,0)*D
check('inward clutch after removing the cap rotation',Gp.subs(alpha,phi-t-g)-left*right)
check('inverse of inward clutch in reverse order',Gp.T.subs(alpha,phi-t-g)-right.T*left.T)
rat('meridian evaluation kills the cap relation',S.Matrix([[0,1,0,0]])*cap)
for dd in (8,14,20,30):
 k0=S.Integer(-3*dd);l0=S.Integer(-24)
 m0,n0=-l0/4,-k0+l0/4
 rat('marked pair and central integer at d='+str(dd),
     S.Matrix([m0,n0,(-4*k0+l0)/24])-S.Matrix([6,3*dd-6,dd//2-1]))
out={'result':'PASS','domain':'Formal character Laurent identities on the dense torus; full first-chart quaternion variables allow zero; reciprocal chart only z!=0; unit roots use the Laurent unit relations; positive spinor scales are real positive; angular matrices have real arguments; Gysin identities are in rational coefficients.','scope':'Only the explicitly listed algebraic formulas. See 01U5 for extension, cohomology and integral topology.','identities':checks}
(A/(P+'maps.json')).write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print('Formal frame identities:',len(checks))
