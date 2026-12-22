"""Normal intersections, collar forms, native prisms, quaternion degrees and physical index.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
import sympy as S,json
from fractions import Fraction as F
from pathlib import Path
out={}; check_count=0
def ck(value,msg):
 global check_count
 check_count+=1
 if not value:raise AssertionError(msg)
# The multiplicity of a vertical component is its second ray coordinate.
root=Path(__file__).resolve().parents[2] / 'results' / 'tag02TI'
root.mkdir(parents=True,exist_ok=True)
def data(name):
 return json.loads((root/(name+'.json')).read_text())
moving=data('moving_cap')
dm,dp=moving['divisor_coefficients']
M=S.Matrix(moving['intersection_matrix'])
rays=moving['source_rays'][:]
multiplicities=S.Matrix([v[1] for v in rays[1:-1]])
n=len(dm)
ck(n==30 and len(dp)==n and len(rays)==n+2,'moving chain')
ck(min(multiplicities)>0 and M*multiplicities==S.zeros(n,1),'full fibre radical')
ck(M.rank()==n-1,'unique radical')
# Write each coefficient as multiplicity times a function on the chain.
# The matrix times the multiplicity column vanishes. The pairing thus
# reduces to a sum of products of adjacent differences with edge weights.
def pair(a,b):
 z=[S.Rational(v,m) for v,m in zip(a,multiplicities)]
 w=[S.Rational(v,m) for v,m in zip(b,multiplicities)]
 return -sum(multiplicities[i]*multiplicities[i+1]*(z[i+1]-z[i])*(w[i+1]-w[i]) for i in range(n-1))
vals=[pair(dm,dm),pair(dm,dp),pair(dp,dp)]
ck(vals==moving['normal_divisor_intersections']==[-309,293,-305],'divisor products')
for a,b in [(dm,dm),(dm,dp),(dp,dp)]:
 ck(pair(a,b)==(S.Matrix(a).T*M*S.Matrix(b))[0],'matrix and differences')
orders={tuple(r):[a,b] for r,a,b in zip(rays[1:-1],dm,dp)}
orders[tuple(rays[0])]=orders[tuple(rays[-1])]=[0,0]
exc=[]
for z in moving['chronological_contractions']:
 v=z['removed'];idx=rays.index(v);l,r=rays[idx-1],rays[idx+1]
 ck([l,r]==[z['left'],z['right']] and [x+y for x,y in zip(l,r)]==v,'ordinary ray contraction')
 vec=lambda t:S.Matrix(orders[tuple(t)])
 change=vec(v)-vec(l)-vec(r)
 ck(list(change)==z['coefficient_divisor_exceptional'],'exceptional divisor coordinates')
 exc.append(list(change));rays.pop(idx)
ck(len(exc)==29 and rays==[[1,0],[0,1],[-1,0]],'contraction to the ruled surface')
# In the ordered blowup basis the first two vectors span a hyperbolic plane.
J=S.diag(S.Matrix([[0,1],[1,0]]),*([-1]*len(exc)))
h=S.eye(J.rows)[:,0]
Dminus,Dplus=[S.Matrix([0,orders[(0,1)][i]]+[u[i] for u in exc]) for i in (0,1)]
x=h+Dminus;y=-h-Dplus
ps=lambda v,w:(v.T*J*w)[0]
ck([ps(Dminus,Dminus),ps(Dminus,Dplus),ps(Dplus,Dplus)]==vals,'blowup basis')
xx,xy,yy=[ps(x,x),ps(x,y),ps(y,y)]
ck([xx,xy,yy]==moving['own_cap_positive_line_intersections']==[-317,-294,-295],'normal Chern roots')
c1=ps(x+y,x+y);c2=xy;pontryagin=-3*len(exc)
ck([c1,c2,pontryagin]==[-1200,-294,-87],'Chern and Pontryagin pairings')
move=[c1-c2,pontryagin+c1-4*c2]
ck(move==moving['physical_moving_pair']==[-906,-111],'moving contribution')
refx=h-12*S.eye(J.rows)[:,1];refy=-h-12*S.eye(J.rows)[:,1]
ck([ps(refx,refx),ps(refx,refy),ps(refy,refy)]==[-24,0,24],'own reference')
out['moving']={'two_divisor_forms':list(map(int,vals)),'positive_roots':list(map(int,[xx,xy,yy])),
 'c1square':int(c1),'c2':int(c2),'p1':pontryagin,'physical_pair':list(map(int,move))}
# Independent exterior algebra, keyed by sorted coordinate indices alpha,u,v,gamma,theta.
def add(*vs):
 z={}
 for v in vs:
  for k,c in v.items():z[k]=S.expand(z.get(k,0)+c)
 return {k:c for k,c in z.items() if c!=0}
def scale(v,c):return {k:S.expand(c*x) for k,x in v.items() if c*x!=0}
def wedge(v,w):
 z={}
 for a,c in v.items():
  for b,d in w.items():
   if set(a)&set(b):continue
   raw=a+b;sg=(-1)**sum(raw[i]>raw[j] for i in range(len(raw)) for j in range(i+1,len(raw)))
   k=tuple(sorted(raw));z[k]=S.expand(z.get(k,0)+sg*c*d)
 return {k:c for k,c in z.items() if c!=0}
e=[{(i,):S.Integer(1)} for i in range(5)]
j,a,alpha=S.symbols('j a alpha',real=True)
beta=scale(add(e[1],scale(e[2],alpha)),-j)
Fx=wedge(add(e[0],scale(e[4],12)),add(e[3],scale(e[2],j)))
db=scale(wedge(e[0],e[2]),-j)
Fx_a=add(Fx,scale(db,a));form=scale(wedge(beta,wedge(Fx_a,Fx_a)),3)
coeff=S.integrate(form[(0,1,2,3,4)],(a,0,1));ck(coeff==36*j*j,'whole RFB collar sign')
out['RFB_wedge']={'positive_integral':str(coeff),'outward_cutoff_contribution':'-36*j^2','linear_coefficient_from_actual_0to1_comparison':36,'j_minus_one_relative_pair':[-72,0],'independent_native_theta_change':-12}
# Period-coordinate reset, including units.
k,al,g,eta,q,Z,V=S.symbols('k al g eta q Z V',nonzero=True)
for jj in [-1,0,1]:
 kj=k*g**jj;aj=al*eta**jj*k**(-jj)*g**(-jj*jj);ej=eta*g**(-jj)
 new0=(k*q*g**jj*Z,(al*(eta*q)**jj*V)/(k*q*g**jj*Z)**jj)
 ck(S.simplify(new0[1]-aj*(Z**(-jj)*V))==0,'h_j full coefficient')
 ck(S.simplify((eta*q*V)/(g*Z)**jj-ej*q*(Z**(-jj)*V))==0,'B_j full coefficient')
 # reverse C1 reset
 ck(S.simplify(aj/ej*kj/g - al*eta**(jj-1)*k**(-(jj-1))*g**(-(jj-1)**2))==0,'whole C1 alpha reset')
# Native/ordinary prism equations independently derived from the displayed action.
w=[0,1,-1];d=[-2,-1,-1];t=12;l=[24*(1-j),0,24]
I=[S.expand(t*w[i]+d[i]*(l[i]-t)) for i in range(3)]
W=[S.expand(t*w[i]-d[i]*(l[i]-t)) for i in range(3)]
delta=[W[1]-W[0],W[0]-W[2]];vii=[24,24]
n=[S.expand((delta[i]-vii[i])/2) for i in range(2)];m=[S.expand(-vii[i]-n[i]) for i in range(2)]
mn=[(S.expand((m[i]+24)/2),S.expand(n[i]/2)) for i in range(2)]
ck(mn==[(12-12*j,12*j-12),(12*j,-12*j)],'literal-double native pairs')
out['RFS_prisms']={'I':list(map(str,I)),'W':list(map(str,W)),'single_native_pairs':[[str(z) for z in p] for p in mn]}
# The actual phase-square exponent and coupled winding.
rho,tau=S.symbols('rho tau',real=True)
Qrho=3*S.pi*S.I*rho*(rho-1)
ck(S.expand(Qrho.subs(rho,rho+1)-Qrho-6*S.pi*S.I*rho)==0,'full scalar functional equation')
ck(S.expand(3*S.pi*S.I*(16*tau*tau+4*tau)-48*S.pi*S.I*tau*(tau-1)-60*S.pi*S.I*tau)==0,'retained winding30')
out['ASI2_parameter']={'full_functional_equation_residual':0,'physical_circle_winding':30,'paired_half_phase_at_integer':'both (-1)^rho'}
# Small 2x2 quaternion coefficient identity, complex conjugates kept as independent pairs.
z,zb,ww=S.symbols('z zb ww',nonzero=True)
T=lambda z,zb:S.Matrix([[1,-zb],[z,1]])
ck(T(ww**-6*z,ww**6*zb)*S.diag(ww**18,ww**12)==S.diag(ww**18,ww**12)*T(z,zb),'held Cox phase identity')
ck(S.Matrix([[1/z,-1],[1,1/zb]])*S.diag(z,zb)==T(z,zb),'actual two sphere charts')
# Equivariant physical Euler denominator from formal Laurent expansion.
u,aa,bb,p=S.symbols('u aa bb p');v=S.symbols('v')
kexpr=(-u)**3/((-u+aa)*(u+bb))
lexpr=(-u)*(p+(-u+aa)**2+(u+bb)**2)/((-u+aa)*(u+bb))
kcoef=S.expand(S.series(kexpr.subs(u,1/v),v,0,2).removeO()).coeff(v,1)
lcoef=S.expand(S.series(lexpr.subs(u,1/v),v,0,2).removeO()).coeff(v,1)
ck(S.expand(kcoef-(aa*aa-aa*bb+bb*bb))==0,'physical cube residue')
ck(S.expand(lcoef-(p+(aa+bb)**2))==0,'physical Pontryagin residue')
# Lower normal pairings on the native common edge.
Im=S.Matrix([[-2,1],[1,-2]]);v1=Im.inv()*S.Matrix([0,1]);v2=Im.inv()*S.Matrix([1,0])
base=[(v1.T*Im*v1)[0],(v1.T*Im*v2)[0],(v2.T*Im*v2)[0]]
edge=data('edge_chain')['results'][0]
ck(edge['upper_chain']==[[0,1],[1,1]] and edge['source_charts']==3,'native edge')
ck(edge['histogram']=={} and not edge['chronological_contractions'],'minimal chain has no exceptional terms')
col=list(map(S.Rational,edge['collision_pairings']))
ck(col==base,'collision pairing')
boundary=data('boundary')
reference=list(map(S.Rational,boundary['lower_reference_pairings']))
ck(reference==[-S.Rational(2,3),S.Rational(2,3),-S.Rational(2,3)],'reference pairing')
double=[col[i]-reference[i] for i in range(3)]
ck(double==[0,-1,0],'closed normal pairings')
lo=[double[0]-double[1]+double[2],edge['tangent_change']+double[0]+2*double[1]+double[2]]
ck(lo==edge['completed_pair']==[1,-2],'lower physical pair')
out['lower']={'relative_minimal':list(map(str,base)),'closed_double':list(map(int,double)),'physical_pair':list(map(int,lo))}
compact=data('compact')['compact_pair']
ck(compact==[895,139],'compact contribution')
ledger=S.Matrix(compact)+12*S.Matrix(lo)+S.Matrix(move)
ck(list(ledger)==boundary['inner_pair']==[1,4],'inner sum')
O=ledger-S.Matrix([72,0]);physical=-O
ck(list(physical)==boundary['Jin_pair']==[71,-4],'directed physical pair')
k,ell=physical
index=(4*k-ell)/24; native=[ell/4,k-ell/4]
ck(index==12 and native==[-1,72],'index and native coordinates')
out['directed_transfer']={'inner':list(map(int,ledger)),'positive_same_fan':list(map(int,O)),
 'physical':list(map(int,physical)),'index':int(index),'native':list(map(int,native))}
# Quaternion axis degree, calculated from the exact H_1 formula by area integration.
xx,th=S.symbols('xx th',real=True)
def qm(a,b):
 a0,a1,a2,a3=a;b0,b1,b2,b3=b
 return S.Matrix([a0*b0-a1*b1-a2*b2-a3*b3,a0*b1+a1*b0+a2*b3-a3*b2,a0*b2-a1*b3+a2*b0+a3*b1,a0*b3+a1*b2-a2*b1+a3*b0])
def qc(a):return S.Matrix([a[0],-a[1],-a[2],-a[3]])
AA=S.Matrix([S.sin(xx)*S.cos(th),S.sin(xx)*S.sin(th),S.cos(xx),0]);BB=S.Matrix([S.sin(xx),0,S.cos(xx),0]);H=qm(AA,qc(BB));ii=S.Matrix([0,1,0,0])
N=qm(qm(H,ii),qc(H))[1:4,0]
area=S.trigsimp(N.dot(N.diff(xx).cross(N.diff(th))))
area_theta=S.integrate(S.expand_trig(area),(th,0,2*S.pi));degree=S.simplify(S.integrate(area_theta,(xx,0,S.pi/2))/(4*S.pi))
ck(degree==-1,'axis degree H i H^-1')
Nr=qm(qm(qc(H),ii),H)[1:4,0];areaR=S.trigsimp(Nr.dot(Nr.diff(xx).cross(Nr.diff(th))))
degreeR=S.simplify(S.integrate(S.integrate(S.expand_trig(areaR),(th,0,2*S.pi)),(xx,0,S.pi/2))/(4*S.pi))
ck(degreeR==1,'axis degree H^-1 i H')
out['quaternion_axis_degree']={'forward':str(degree),'inverse':str(degreeR),'method':'Exact area pullback and integration on [0,pi/2] x S1; general integer d follows by the oriented degree-d parameter cover.'}
out['checks']=check_count
(root/'characteristic_maps.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps(out,indent=2))
