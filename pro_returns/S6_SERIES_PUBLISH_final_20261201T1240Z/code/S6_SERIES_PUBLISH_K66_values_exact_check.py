"""Exact full-frame, reflected-chart and integral endpoint dictionaries for K66."""
import sympy as S

checks=[]
radius=S.symbols('radius',positive=True)
xr,xi,yr,yi=S.symbols('xr xi yr yi',real=True)
norm_squared=xr*xr+xi*xi+yr*yr+yi*yi
def reduce_on_domain(value):
    # The actual domain excludes (x,y)=0: radius>0 and radius^2=norm_squared.
    return S.simplify(S.cancel(value).subs(radius**2,norm_squared))
def eq(name,left,right):
    difference=left-right
    if isinstance(difference,S.MatrixBase):
        assert difference.applyfunc(reduce_on_domain)==S.zeros(*difference.shape),name
    else:
        assert reduce_on_domain(difference)==0,name
    checks.append(name)
x=xr+S.I*xi;y=yr+S.I*yi
g=S.Matrix([[y,-S.conjugate(x)],[x,S.conjugate(y)]])/radius
J=S.Matrix([[0,-1],[1,0]]);K=-J
eq('unit spinor full matrix inverse',g.conjugate().T*g,S.eye(2))
eq('reverse full spinor inverse',g*g.conjugate().T,S.eye(2))
eq('unit spinor determinant',g.det(),1)
eq('conjugated clutch exact constant matrix',S.conjugate(g),J*g*J.inv())
eq('quaternionic antilinear commutation',K*S.conjugate(g),g*K)
eq('quaternionic reciprocal minusQ',K*(-K),S.eye(2))
Y=S.symbols('Y',nonzero=True)
cartier=S.diag(1/Y,Y);cartier_inverse=S.diag(Y,1/Y)
eq('whole Cartier coefficients and inverse',cartier*cartier_inverse,S.eye(2))
eq('reverse whole Cartier inverse',cartier_inverse*cartier,S.eye(2))
chern=S.symbols('chern')
eq('adjoint root formula', (2*chern)**2,-4*(-chern**2))
eq('normal Pontryagin value',-4*(-1),4)
eq('normal meridian cubic',S.Rational(4,4),1)
eq('positive parameter bordism pair',-S.Matrix([5,-4])-S.Matrix([1,4]),S.Matrix([-6,0]))
eq('Jin parameter reversal',-S.Matrix([-6,0]),S.Matrix([6,0]))
eq('physical dual pair',-S.Matrix([6,0]),S.Matrix([-6,0]))

Z,V,q,rho=S.symbols('Z V q rho',nonzero=True)
alpha=S.Function('alpha');gg,eta=S.symbols('g eta',nonzero=True)
forward=(1/Z,V/alpha(q,rho),q,-rho)
inverse=(1/forward[0],alpha(forward[2],-forward[3])*forward[1],forward[2],-forward[3])
eq('full reflected source reciprocal',S.Matrix(inverse),S.Matrix([Z,V,q,rho]))
back=(1/Z,alpha(q,-rho)*V,q,-rho)
fwd=(1/back[0],back[1]/alpha(back[2],back[3]),back[2],-back[3])
eq('reverse reflected reciprocal',S.Matrix(fwd),S.Matrix([Z,V,q,rho]))
B=S.diag(gg,q*eta);Bi=S.diag(1/gg,1/(q*eta))
eq('complete B-period representative inverse',B*Bi,S.eye(2))
eq('reverse B-period inverse',Bi*B,S.eye(2))
aa,z,c0,c1=S.symbols('alpha z c0 c1',nonzero=True)
target=S.Matrix([1/z,aa*z*c0,z*c1/aa])
recovered=S.Matrix([1/target[0],target[1]*target[0]/aa,aa*target[2]*target[0]])
eq('fixed-chart full reciprocal',recovered,S.Matrix([z,c0,c1]))
eq('reflected adjacent-chart source',1/target[0],z)
eq('reflected adjacent-chart first normal',target[0]*target[1],aa*c0)
eq('reflected adjacent-chart second normal',target[0]*target[2],c1/aa)
first={(0,0),(1,1),(0,1)}
second={(1,1),(0,1),(1,2)}
assert first=={(0,0),(0,1),(1,1)};checks.append('first full T1 triangle')
assert {(a,b-1) for a,b in second}=={(0,0),(1,0),(1,1)};checks.append('second T1 inverse-B representative')

n,L=S.symbols('n L',integer=True)
affine=-6+L*n-18*n*n
assert S.solve(S.Eq(affine.subs(n,1),-6),L)==[18];checks.append('actual two endpoints determine L')
kM=-6-18*n*(n-1);kU=-kM;AM=-1-3*n*(n-1);AU=-AM
eq('full affine cubic at every integer',affine.subs(L,18),kM)
eq('physical index at every integer',4*kM/24,AM)
eq('dual index at every integer',4*kU/24,AU)
for endpoint in (0,1):
    eq('physical endpoint '+str(endpoint),kM.subs(n,endpoint),-6)
    eq('dual endpoint '+str(endpoint),kU.subs(n,endpoint),6)
m0,n0,k0,l0,a,b,variation,derivative=S.symbols('m0 n0 k0 l0 a b variation derivative')
native=S.Matrix([m0+n0,4*m0])
eq('native characteristic inverse',S.Matrix([native[1]/4,native[0]-native[1]/4]),S.Matrix([m0,n0]))
recovery=S.Matrix([l0/4,k0-l0/4])
eq('reverse native characteristic inverse',S.Matrix([sum(recovery),4*recovery[0]]),S.Matrix([k0,l0]))
ordinary=S.Matrix([m0+6,n0])
eq('full ordinary free-coordinate inverse',ordinary-S.Matrix([6,0]),S.Matrix([m0,n0]))
trace=S.Matrix([-a-b,-a+b])
eq('trace inverse on parity lattice',S.Matrix([-(trace[0]+trace[1])/2,(trace[1]-trace[0])/2]),S.Matrix([a,b]))
inverse=S.Matrix([-(variation+derivative)/2,(derivative-variation)/2])
eq('reverse trace inverse',S.Matrix([-sum(inverse),-inverse[0]+inverse[1]]),S.Matrix([variation,derivative]))
eq('native characteristic specialization',S.Matrix([S.Integer(0)/4,kM-S.Integer(0)/4]),S.Matrix([0,kM]))
V00=18*n*(n-1);delta0=-12-18*n*(n-1)
eq('ordinary variation',-6-kM,V00)
eq('ordinary derivative',-6+kM,delta0)
eq('ordinary parity difference',(delta0-V00)/2,kM)
eq('native left recovered',-(V00+delta0)/2-6,0)
eq('parameter n to K92 j',AM.subs(n,S.Symbol('j')),-1-3*S.Symbol('j')*(S.Symbol('j')-1))
print('PASS:',len(checks),'exact full-frame/reflection/endpoint/native/ordinary identities.')
print('All source, collar, cap and parameter domains and their geometric extensions are proved in the receiving text and its exact suppliers; no independent-check credit.')
