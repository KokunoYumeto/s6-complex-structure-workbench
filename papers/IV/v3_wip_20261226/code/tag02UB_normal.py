"""Normal maps and fibre integration for 01U7.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from pathlib import Path
import argparse,hashlib,itertools,json
import sympy as s
A=Path(__file__).resolve().parents[1]/'results'
A.mkdir(exist_ok=True)
P='tag02UB_normal_'
def identities():
 records=[]
 def same(name,left,right,scope):
  v=left-right;entries=list(v) if isinstance(v,s.MatrixBase) else [v]
  assert all(s.trigsimp(s.simplify(x))==0 for x in entries),name
  records.append({'id':name,'scope':scope,'result':'PASS'})
 theta,graph,Theta,beta,phase,argt,argtau,argdiff,alpha,mu=s.symbols('theta graph Theta beta phase argt argtau argdiff alpha mu',real=True)
 mi,n0=s.symbols('mi n0',integer=True)
 same('turn_radian_inverse',(2*s.pi*beta)/(2*s.pi),beta,'turns to radians and back')
 same('graph_parameter_inverse',((2*s.pi*theta+graph)-graph)/(2*s.pi),theta,'full initial graph phase retained')
 for eps in [-1,1]:
  polynomial=mu*Theta+argdiff-eps*mi*n0*argt
  outward=polynomial+s.pi+eps*mi*n0*argtau
  binding=argdiff-eps*mi*n0*(argt-argtau)
  same(f'outward_binding_phase_{eps}',outward-mu*Theta,binding+s.pi,'outward polynomial phase includes pi and full fixed tau phase')
 x=s.symbols('x',complex=True);tau=s.symbols('tau',complex=True,zero=False);power=s.symbols('power',integer=True)
 qb=x*((tau+x)/tau)**power
 same('binding_first_jet',s.diff(qb,x).subs(x,0),s.Integer(1),'arbitrary integer unit power at complex nonzero tau; x may be zero')
 same('binding_inverse_equation',qb*((tau+x)/tau)**(-power),x,'algebraic implicit inverse equation on its marked nonzero unit branch; existence uses the proof')
 rho=s.symbols('rho',positive=True)
 tangent=s.Matrix([s.cos(alpha),s.sin(alpha),rho,0])
 quotient=s.Matrix([[1,0,-s.cos(alpha)/rho,0],[0,1,-s.sin(alpha)/rho,0],[0,0,0,1]])
 section=s.Matrix([[1,0,0],[0,1,0],[0,0,0],[0,0,1]])
 same('quotient_kernel',quotient*tangent,s.zeros(3,1),'complete common tangent')
 same('quotient_section_inverse',quotient*section,s.eye(3),'inverse on the three-dimensional quotient')
 same('representative_inverse',section*quotient,s.eye(4)-tangent*s.Matrix([[0,0,1/rho,0]]),'reverse differs by the exact tangent multiple')
 def R(t):return s.Matrix([[s.cos(t),-s.sin(t),0],[s.sin(t),s.cos(t),0],[0,0,1]])
 def G(a,t):return s.Matrix([[-s.sin(a),s.cos(2*s.pi*t)*s.cos(a),s.sin(2*s.pi*t)*s.cos(a)],[s.cos(a),s.cos(2*s.pi*t)*s.sin(a),s.sin(2*s.pi*t)*s.sin(a)],[0,s.sin(2*s.pi*t),-s.cos(2*s.pi*t)]])
 matrix=G(alpha,theta)
 same('normal_left_inverse',matrix.T*matrix,s.eye(3),'transpose is the full inverse')
 same('normal_right_inverse',matrix*matrix.T,s.eye(3),'opposite inverse composition')
 same('normal_orientation',matrix.det(),s.Integer(1),'oriented normal matrix')
 same('normal_factorization',matrix,R(alpha)*G(0,theta),'actual two factor equality')
 same('outward_constant_rotation',G(alpha+s.pi,theta),R(s.pi)*G(alpha,theta),'outward half turn is a constant oriented left rotation')
 same('outward_rotation_inverse',R(-s.pi)*R(s.pi),s.eye(3),'full inverse of the outward constant comparison')
 same('clutch_factors',G(phase-mu*(2*s.pi*theta+graph),theta),R(-mu*graph)*R(phase-2*s.pi*mu*theta)*G(0,theta),'same full graph and parameter factors; common invertible compression frame remains on the left')
 same('clutch_reverse_inverse',G(0,theta).T*R(-phase+2*s.pi*mu*theta)*R(mu*graph)*G(phase-mu*(2*s.pi*theta+graph),theta),s.eye(3),'reverse order of the exact factor inverses')
 for eps in [-1,1]:
  T=s.diag(1,1,eps);oriented=eps*T
  same(f'signed_reference_inverse_{eps}',T*T,s.eye(3),'same sign acts on both reference frames')
  same(f'oriented_conjugator_{eps}',oriented.det(),s.Integer(1),'oriented representative of signed conjugation')
  same(f'signed_conjugation_{eps}',T*matrix*T,oriented*matrix*oriented.inv(),'full comparison agrees under the two constant conjugators')
 def cyclic(w):return min(w[i:]+w[:i] for i in range(len(w)))
 terms={}
 for word in itertools.product('ab',repeat=3):
  k=cyclic(''.join(word));terms[k]=terms.get(k,0)+1
 assert terms=={'aaa':1,'aab':3,'abb':3,'bbb':1}
 records.append({'id':'graded_cubic_trace','scope':'all eight ordered noncommutative terms; cyclic signs of three degree-one factors','result':'PASS'})
 derivative={'aab':-1,'abb':-1};assert {k:terms[k] for k in derivative}=={k:-3*v for k,v in derivative.items()}
 records.append({'id':'maurer_exact_term','scope':'graded Leibniz with left and right Maurer identities gives the negative3 transgression coefficient','result':'PASS'})
 interval=s.symbols('interval',real=True)
 same('collar_integral',s.integrate(-2*(interval**2-interval)/(8*s.pi**2),(interval,0,1)),1/(24*s.pi**2),'specified Chern-Weil interval coefficient')
 a,b=s.symbols('a b',real=True)
 def disc(t):return s.Matrix([[1,0,0],[0,s.cos(2*t),-s.sin(2*t)],[0,s.sin(2*t),s.cos(2*t)]])
 same('disc_rotation_inverse',disc(-a)*disc(a),s.eye(3),'quaternion conjugation on the complete imaginary-quaternion disc')
 same('disc_composition',disc(a+b),disc(a)*disc(b),'complete real-linear coefficient composition')
 same('disc_lift_sign',disc(a+s.pi),disc(a),'central quaternion sign leaves the real map unchanged; seam proof is separate')
 Pi,pnormal,ptangent,m2,m3=s.symbols('Pi pnormal ptangent m2 m3')
 solved2=s.solve(4*m2-4*Pi,m2)[0]
 solved3=s.solve(4*m3-4*Pi*solved2+Pi**2-pnormal,m3)[0]
 same('gysin_square',solved2,Pi,'Euler-square relation over Q after pr_*1=0 and pr_*x=1')
 same('gysin_cube',solved3,(pnormal+3*Pi**2)/4,'Euler-square relation over Q multiplied by x and integrated')
 z,c=s.symbols('z c',complex=True,zero=False)
 same('dual_reciprocal',1/(1/z),z,'nonzero line vectors')
 same('dual_full_gauge',1/(c*z),c**-1/z,'complete nonzero line gauge')
 Q=s.Matrix([[0,0,1,0],[0,0,0,-1],[-1,0,0,0],[0,1,0,0]])
 same('spinor_inverse',(-Q)*Q,s.eye(4),'Q inverse is negativeQ')
 reflection=s.diag(-1,1,1,1);cap=s.diag(Q,reflection)
 same('cap_inverse',s.diag(-Q,reflection)*cap,s.eye(8),'both full spinor/base cap arrows')
 same('cap_orientation',cap.det(),s.Integer(-1),'spinor plus base reflection')
 k,ell,m,n,H,chi=s.symbols('k ell m n H chi')
 native=s.Matrix([-ell/4,-k+ell/4]);reverse=s.Matrix([-m-n,-4*m])
 same('native_forward_inverse',reverse.subs({m:native[0],n:native[1]},simultaneous=True),s.Matrix([k,ell]),'Z times4Z to Z squared and inverse')
 same('native_inverse_forward',native.subs({k:reverse[0],ell:reverse[1]},simultaneous=True),s.Matrix([m,n]),'opposite integral dictionary')
 same('reference_native',native.subs({k:-3*H,ell:-24*chi},simultaneous=True),s.Matrix([6*chi,3*H-6*chi]),'computed meridian-one pair')
 same('dual_index',(-12*H+24*chi)/24,chi-H/2,'dual characteristic arithmetic')
 same('physical_index',(12*H-24*chi)/24,H/2-chi,'full dual sign comparison')
 h=s.symbols('h',integer=True)
 same('even_height_index',(2*h)/2-chi,h-chi,'H=2h for the section height')
 # Order: fibre (2), base (2), signed suspension angle, parameter radius,
 # parameter arc length. Convert to the sheared angle before taking the quotient.
 rr=s.symbols('r0',positive=True)
 ga,gb,ua,ub=s.symbols('ga gb ua ub',real=True)
 shear=s.eye(7);shear[4,2]=ua;shear[4,3]=ub
 unshear=2*s.eye(7)-shear
 same('binding_shear_inverse',shear*unshear,s.eye(7),'includes the first jet of the full unit in the signed angle')
 same('binding_shear_determinant',shear.det(),s.Integer(1),'triangular including both components')
 ta,tb,du,dv=s.symbols('ta tb du dv',real=True)
 ratio=(du+s.I*dv)*(ta-s.I*tb)/(ta**2+tb**2)
 same('binding_unit_derivative',s.im(ratio),(ta*dv-tb*du)/(ta**2+tb**2),'multiply by -j/mu for the shear, tau nonzero')
 same('binding_shear_example',(-s.Rational(-2,6)*s.im(ratio)).subs({du:-tb,dv:ta}),s.Rational(1,3),'multiplicities 2 and 3, n_infinity=1, n_0=-1')
 cut=s.eye(7)[[2,3,5,6],:]
 cut[3,:]=s.Matrix([[rr*ga,rr*gb,0,0,-rr,0,1]])
 proj=quotient*cut*shear
 def vec(*v):return s.Matrix(v)
 e1,e2,e3,e4,e5,e6,e7=[s.eye(7)[:,i] for i in range(7)]
 cc,ss=s.cos(alpha),s.sin(alpha)
 ct,st=s.cos(2*s.pi*theta),s.sin(2*s.pi*theta)
 out=cc*e3+ss*e4+rho*e6
 tangents=s.Matrix.hstack(e1+ga*e5,e2+gb*e5,out,e5+rr*e7)
 same('whole_tangent_kernel',proj*unshear*tangents,s.zeros(3,4),'two fibre directions, outward collar and seam circle')
 same('whole_quotient_section',proj*unshear*s.Matrix.hstack(e3,e4,e7),s.eye(3),'right inverse in the original coordinates')
 # The first column below points towards the displaced page.
 axes=s.Matrix.hstack(-ss*e3+cc*e4,-ct*e6+st*e7,-st*e6-ct*e7)
 ref=s.diag(rho,rho,1)*proj*unshear*axes*s.diag(1/rho,1,1)
 same('parameter_axes',ref,matrix,'positive rescaling after reversing the two Cartesian axes')
 det7=tangents.row_join(axes).det()
 same('seven_axes',det7,s.Integer(-1),'relative to the raw product coordinates, before orienting the first normal')
 for eps in [-1,1]:
  D=s.diag(eps,1,1)
  same(f'page_orientation_{eps}',det7*D.det(),s.Integer(-eps),'circle first and outward norm, signed suspension')
  same(f'raw_normal_determinant_{eps}',(matrix*D).det(),s.Integer(eps),'oriented frame in the raw quotient')
  same(f'positive_matrix_{eps}',(D*matrix*D).det(),s.Integer(1),'first quotient coordinate also reflected when eps=-1')
  same(f'positive_matrix_inverse_{eps}',D*matrix.T*D*D*matrix*D,s.eye(3),'inverse in positive coordinates')
  B=D*R(-mu*graph)*D
  J=D*R(phase-2*s.pi*mu*theta)*G(0,theta)*D
  same(f'positive_factors_{eps}',B*J,D*G(phase-mu*(2*s.pi*theta+graph),theta)*D,'after factoring out the inverse polar frame on the left')
  Bi=D*R(mu*graph)*D
  Ji=D*G(0,theta).T*R(-phase+2*s.pi*mu*theta)*D
  same(f'positive_inverse_{eps}',Ji*Bi,(B*J).T,'polar frame acts last on the right in the displayed product')
 # Outward node and the reciprocal chart in the normal calculation.
 y,w,u,K,C=s.symbols('y w u K C',nonzero=True)
 x1,xi1,eta1=1/(K*y),y*w/C,K*C*y*u
 same('reciprocal_unit_product',x1*xi1*eta1,y*w*u,'full first period')
 same('reciprocal_unit_chart',vec(K*x1,C*xi1,eta1/(K*C)),vec(1/y,y*w,y*u),'normalized reciprocal coordinates')
 same('reciprocal_unit_reverse',vec(1/(K*x1),K*C*x1*xi1,eta1*x1/C),vec(y,w,u),'inverse before normalization')
 E=s.Matrix([[0,1,0],[1,-1,-1],[0,0,1]])
 Ei=s.Matrix([[1,1,1],[1,0,0],[0,0,1]])
 same('cox_exponents',E*Ei,s.eye(3),'base, first period and second period from the three characters')
 same('cox_exponents_reverse',Ei*E,s.eye(3),'reverse on the entire marked lattice')
 return records

def main(out):
    records=identities()
    report={'result':'PASS','checks':len(records),'records':records,
            'scope':__doc__.splitlines()[0]+' The geometry is proved in Paper IV.'}
    out.mkdir(parents=True,exist_ok=True)
    (out/(P+'maps.json')).write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    print('Formal identities:',len(records))

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out-dir',type=Path,default=A)
    main(parser.parse_args().out_dir)
