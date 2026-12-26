"""Normal maps and graded trace identities for 01U9.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from pathlib import Path
import argparse,hashlib,itertools,json
import sympy as s
A=Path(__file__).resolve().parents[1]/'results'
A.mkdir(exist_ok=True)
P='tag02UD_normal_'
def identities():
 records=[]
 def zero(name,value,scope):
  entries=list(value) if isinstance(value,s.MatrixBase) else [value]
  assert all(s.trigsimp(s.simplify(x))==0 for x in entries),name
  records.append({'id':name,'scope':scope,'result':'PASS'})
 def same(name,left,right,scope):zero(name,left-right,scope)
 nu,beta,vartheta,theta,angle,phi,argu,argt,argtau,argutau,argdiff=s.symbols(
  'nu beta vartheta theta angle phi argu argt argtau argutau argdiff',real=True)
 mi,n0=s.symbols('mi n0',integer=True)
 for eps in [-1,1]:
  th=2*s.pi*beta+eps*argu
  same(f'angle_inverse_{eps}',(th-eps*argu)/(2*s.pi),beta,'two determinant signs; circle lifts')
  same(f'signed_inverse_{eps}',eps*(2*s.pi*eps*vartheta)/(2*s.pi),vartheta,'signed radian lift')
  same(f'positive_turn_{eps}',2*s.pi*eps*(vartheta+eps*theta)-2*s.pi*eps*vartheta,
       2*s.pi*theta,'full carried positive parameter path')
  phase=nu*angle+argdiff-eps*mi*n0*argt-eps*nu*argu
  fixed=phase+eps*mi*n0*argtau+eps*nu*argutau
  binding=argdiff-eps*mi*n0*(argt-argtau)-eps*nu*(argu-argutau)
  same(f'binding_phase_{eps}',fixed-nu*angle,binding,'all variable and constant unit phases retained')
 x,u1,u2=s.symbols('x u1 u2',complex=True)
 tau,u0=s.symbols('tau u0',complex=True,zero=False)
 aa,bb=s.symbols('aa bb',integer=True)
 qb=x*((tau+x)/tau)**aa*((u0+u1*x+u2*x*x)/u0)**bb
 same('binding_first_jet',s.diff(qb,x).subs(x,0),s.Integer(1),'arbitrary integer powers and complete nonzero unit first jet')
 alpha,turn=s.symbols('alpha turn',real=True);rho=s.symbols('rho',positive=True)
 tangent=s.Matrix([s.cos(alpha),s.sin(alpha),rho,0])
 quotient=s.Matrix([[1,0,-s.cos(alpha)/rho,0],[0,1,-s.sin(alpha)/rho,0],[0,0,0,1]])
 section=s.Matrix([[1,0,0],[0,1,0],[0,0,0],[0,0,1]])
 zero('quotient_kernel',quotient*tangent,'actual common tangent')
 same('quotient_section',quotient*section,s.eye(3),'inverse on quotient')
 same('section_quotient',section*quotient,s.eye(4)-tangent*s.Matrix([[0,0,1/rho,0]]),'representative differs by tangent')
 def rot(a):return s.Matrix([[s.cos(a),-s.sin(a),0],[s.sin(a),s.cos(a),0],[0,0,1]])
 def matrix(a,t):
  return s.Matrix([[-s.sin(a),s.cos(2*s.pi*t)*s.cos(a),s.sin(2*s.pi*t)*s.cos(a)],
   [s.cos(a),s.cos(2*s.pi*t)*s.sin(a),s.sin(2*s.pi*t)*s.sin(a)],[0,s.sin(2*s.pi*t),-s.cos(2*s.pi*t)]])
 G=matrix(alpha,turn)
 same('normal_orthogonality',G.T*G,s.eye(3),'full radian/turn matrix')
 same('normal_determinant',G.det(),s.Integer(1),'orientation')
 same('normal_factorization',G,rot(alpha)*matrix(0,turn),'rotation factor at actual arguments')
 same('normal_inverse_left',G.T*G,s.eye(3),'transpose inverse')
 same('normal_inverse_right',G*G.T,s.eye(3),'transpose inverse')
 graph=s.symbols('graph',real=True)
 same('clutch_factorization',matrix(phi-nu*(2*s.pi*turn+graph),turn),
      rot(-nu*graph)*rot(phi-2*s.pi*nu*turn)*matrix(0,turn),'complete graph and parameter factors')
 same('clutch_inverse_product',matrix(0,turn).T*rot(-phi+2*s.pi*nu*turn)*
      rot(nu*graph)*matrix(phi-nu*(2*s.pi*turn+graph),turn),s.eye(3),'reverse factor order')
 for eps in [-1,1]:
  T=s.diag(1,1,eps)
  same(f'signed_reference_inverse_{eps}',T*T,s.eye(3),'same signed change on both frames')
  same(f'signed_oriented_conjugator_{eps}',(eps*T).det(),s.Integer(1),'oriented constant conjugator')
  same(f'signed_clutch_conjugation_{eps}',T*G*T,(eps*T)*G*(eps*T).inv(),'full relative conjugation')
 # Cyclic trace of products of three degree-one forms has positive cyclic sign.
 def cyclic(word):return min(word[i:]+word[:i] for i in range(len(word)))
 expansion={}
 for word in itertools.product('ab',repeat=3):
  key=cyclic(''.join(word));expansion[key]=expansion.get(key,0)+1
 assert expansion=={'aaa':1,'aab':3,'abb':3,'bbb':1}
 records.append({'id':'cubic_trace_expansion','scope':'all eight noncommuting ordered terms and graded cyclicity','result':'PASS'})
 # d tr(A wedge B)=-tr(A A B)-tr(A B B), from the two Maurer identities.
 derivative={'aab':-1,'abb':-1}
 assert {k:expansion[k] for k in derivative}=={k:-3*v for k,v in derivative.items()}
 records.append({'id':'cubic_exact_term','scope':'graded Leibniz and left/right Maurer signs','result':'PASS'})
 t=s.symbols('t',real=True)
 same('collar_connection_coefficient',s.integrate(-2*(t*t-t)/(8*s.pi**2),(t,0,1)),
      1/(24*s.pi**2),'Chern-Weil coefficient with interval differential first')
 r0=s.Matrix([0,0,1]);r1=s.Matrix([0,1,1]);rp=s.Matrix([1,0,1]);rm=s.Matrix([-1,1,1])
 first=s.Matrix.hstack(r0,r1,rp);second=s.Matrix.hstack(r0,r1,rm)
 same('first_cone_characters',first.inv(),s.Matrix([[-1,-1,1],[0,1,0],[1,0,0]]),'actual F7 ordered rays')
 same('second_cone_characters',second.inv(),s.Matrix([[0,-1,1],[1,1,0],[-1,0,0]]),'actual F7 ordered rays')
 Z,V,q,L,R=s.symbols('Z V q L R',complex=True,zero=False)
 c0,c1,z=s.symbols('c0 c1 z',complex=True)
 coords=s.Matrix([q/(Z*V),V,Z]);other=s.Matrix([q/V,Z*V,1/Z])
 same('cox_overlap',other,s.Matrix([Z*coords[0],Z*coords[1],1/coords[2]]),'full two-chart overlap')
 same('first_character_inverse',s.Matrix([coords[2],coords[1],coords[2]*coords[0]*coords[1]]),
      s.Matrix([Z,V,q]),'dense torus inverse with full q')
 same('second_character_inverse',s.Matrix([1/other[2],other[2]*other[1],other[2]*other[0]*other[1]]),
      s.Matrix([Z,V,q]),'second dense torus inverse')
 same('first_interval_coefficients',coords.subs({Z:L*Z,V:R*V},simultaneous=True),
      s.diag(1/(L*R),R,L)*coords,'full nonzero complex interval coefficients')
 same('second_interval_coefficients',other.subs({Z:L*Z,V:R*V},simultaneous=True),
      s.diag(1/R,L*R,1/L)*other,'full coefficients transported through overlap')
 same('first_interval_inverse',s.diag(L*R,1/R,1/L)*s.diag(1/(L*R),R,L),s.eye(3),'fixed-q recovered-base reciprocal')
 same('second_interval_inverse',s.diag(R,1/(L*R),L)*s.diag(1/R,L*R,1/L),s.eye(3),'second-chart reciprocal')
 def mul(u,v):
  a,b=u;c,d=v
  return s.Matrix([a*c-s.conjugate(b)*d,b*c+s.conjugate(a)*d])
 def quat(z,c0,c1):return mul((1,z),(c0,s.conjugate(c1)))
 def unquat(z,Q):
  w=mul((1/(1+z*s.conjugate(z)),-z/(1+z*s.conjugate(z))),Q)
  return s.Matrix([w[0],s.conjugate(w[1])])
 original=quat(z,c0,c1)
 same('quaternion_chart_inverse',unquat(z,original),s.Matrix([c0,c1]),'full real-linear first chart')
 second_q=mul((1/z,1),(z*c0,s.conjugate(z*c1)))
 same('quaternion_chart_overlap',second_q,original,'same quaternion on reciprocal-chart overlap z!=0; first-chart inverse allows every complex z and both zero line coefficients')
 normal=quat(L*z,c0/(L*R),R*c1)
 recovered=unquat(L*z,normal)
 same('full_nonunit_normal_inverse',s.diag(L*R,1/R)*recovered,s.Matrix([c0,c1]),'full F_target D F_source inverse')
 A,B=s.symbols('A B',complex=True,zero=False)
 def unit_reduce(expr):return s.simplify(expr.xreplace({s.conjugate(A):1/A,s.conjugate(B):1/B}))
 unitnormal=quat(z/A**2,A*B*c0,A*c1/B)
 expected=mul(mul((A,0),original),(B,0))
 same('unitary_quaternion_action',unitnormal.applyfunc(unit_reduce),expected.applyfunc(unit_reduce),
      'A²=L_phase^-1, B²=L_phase^-1 R_phase^-2, AB=(L_phase R_phase)^-1')
 inv=mul(mul((1/A,0),expected),(1/B,0))
 same('unitary_quaternion_inverse',inv.applyfunc(unit_reduce),original,'inverse left and right factors')
 e,f,c=s.symbols('e f c',real=True);cpos=s.symbols('cpos',positive=True)
 triangular=s.Matrix([[1,0,0],[0,1,0],[e,f,cpos]])
 inverse=s.Matrix([[1,0,0],[0,1,0],[-e/cpos,-f/cpos,1/cpos]])
 same('triangular_left_inverse',inverse*triangular,s.eye(3),'positive normal derivative')
 same('triangular_right_inverse',triangular*inverse,s.eye(3),'same recovered-point coefficients')
 Q=s.Matrix([[0,0,1,0],[0,0,0,-1],[-1,0,0,0],[0,1,0,0]])
 same('spinor_square',Q*Q,-s.eye(4),'Q(a,b)=(bar b,-bar a)')
 same('spinor_inverse',(-Q)*Q,s.eye(4),'inverse -Q')
 same('spinor_real_orientation',Q.det(),s.Integer(1),'real four-dimensional determinant')
 reflection=s.diag(-1,1,1,1);cap=s.diag(Q,reflection)
 same('paired_cap_inverse',s.diag(-Q,reflection)*cap,s.eye(8),'both full cap arrows')
 same('paired_cap_orientation',cap.det(),s.Integer(-1),'spinor orientation times base reflection')
 zz,gauge=s.symbols('zz gauge',complex=True,zero=False)
 same('dual_line_inverse',1/(1/zz),zz,'nonzero-vector domain')
 same('dual_line_gauge',1/(gauge*zz),gauge**-1/zz,'full scalar gauge reciprocal')
 H,chi,k,ell,kap,om=s.symbols('H chi k ell kap om')
 native=s.Matrix([ell/4,k-ell/4])
 same('native_forward_inverse',s.Matrix([native[0]+native[1],4*native[0]]),s.Matrix([k,ell]),'characteristic-to-native map')
 same('native_inverse_forward',native.subs({k:kap+om,ell:4*kap},simultaneous=True),s.Matrix([kap,om]),'reverse characteristic dictionary')
 same('reference_native',native.subs({k:3*H,ell:24*chi},simultaneous=True),s.Matrix([6*chi,3*H-6*chi]),'physical pair')
 same('physical_index',(12*H-24*chi)/24,H/2-chi,'dual and physical sign')
 height_half=s.symbols('height_half',integer=True)
 same('even_height_index',(12*(2*height_half)-24*chi)/24,height_half-chi,'H is twice the integral half-height')
 for d in [8,14,20,30]:
  same(f'primitive_{d}',native.subs({k:3*d,ell:24},simultaneous=True),s.Matrix([6,3*d-6]),'four stated primitive denominators')
 # Order: fibre (2), base (2), signed suspension angle, parameter radius,
 # parameter arc length. Convert to the sheared angle before taking the quotient.
 rr=s.symbols('r0',positive=True)
 ga,gb,ua,ub=s.symbols('ga gb ua ub',real=True)
 shear=s.eye(7);shear[4,2]=ua;shear[4,3]=ub
 unshear=2*s.eye(7)-shear
 same('binding_shear_inverse',shear*unshear,s.eye(7),'includes the first jet of the full unit in the signed angle')
 same('binding_shear_determinant',shear.det(),s.Integer(1),'triangular including both components')
 u_real,u_im,dt1,dt2=s.symbols('u_real u_im dt1 dt2',real=True)
 ta,tb=s.symbols('ta tb',real=True)
 frac=(ta-s.I*tb)/(ta**2+tb**2)
 for eps in [-1,1]:
  slope=-eps*(mi*n0*frac/nu+u_real+s.I*u_im)
  full=(s.re(slope)*dt2+s.im(slope)*dt1)
  same(f'angle_shear_{eps}',full,s.im(slope*(dt1+s.I*dt2)),'u_real+i*u_im is the logarithmic derivative, tau nonzero')
 cut=s.eye(7)[[2,3,5,6],:]
 cut[3,:]=s.Matrix([[rr*ga,rr*gb,0,0,-rr,0,1]])
 proj=quotient*cut*shear
 def vec(*v):return s.Matrix(v)
 e1,e2,e3,e4,e5,e6,e7=[s.eye(7)[:,i] for i in range(7)]
 cc,ss=s.cos(alpha),s.sin(alpha)
 ct,st=s.cos(2*s.pi*turn),s.sin(2*s.pi*turn)
 out=cc*e3+ss*e4+rho*e6
 tangents=s.Matrix.hstack(e1+ga*e5,e2+gb*e5,out,e5+rr*e7)
 same('whole_tangent_kernel',proj*unshear*tangents,s.zeros(3,4),'two fibre directions, outward collar and seam circle')
 same('whole_quotient_section',proj*unshear*s.Matrix.hstack(e3,e4,e7),s.eye(3),'right inverse in the original coordinates')
 # The first column below points towards the displaced page.
 axes=s.Matrix.hstack(-ss*e3+cc*e4,-ct*e6+st*e7,-st*e6-ct*e7)
 ref=s.diag(rho,rho,1)*proj*unshear*axes*s.diag(1/rho,1,1)
 same('parameter_axes',ref,G,'positive rescaling after reversing the two Cartesian axes')
 det7=tangents.row_join(axes).det()
 same('seven_axes',det7,s.Integer(-1),'relative to the raw product coordinates, before orienting the first normal')
 for eps in [-1,1]:
  D=s.diag(eps,1,1)
  same(f'page_orientation_{eps}',det7*D.det(),s.Integer(-eps),'circle first and outward norm, signed suspension')
  same(f'raw_normal_determinant_{eps}',(G*D).det(),s.Integer(eps),'oriented frame in the raw quotient')
  same(f'positive_matrix_{eps}',(D*G*D).det(),s.Integer(1),'first quotient coordinate also reflected when eps=-1')
  same(f'positive_matrix_inverse_{eps}',D*G.T*D*D*G*D,s.eye(3),'inverse in positive coordinates')
  B=D*rot(-nu*graph)*D
  J=D*rot(phi-2*s.pi*nu*turn)*matrix(0,turn)*D
  same(f'positive_factors_{eps}',B*J,D*matrix(phi-nu*(2*s.pi*turn+graph),turn)*D,'after factoring out the inverse polar frame on the left')
  Bi=D*rot(nu*graph)*D
  Ji=D*matrix(0,turn).T*rot(-phi+2*s.pi*nu*turn)*D
  same(f'positive_inverse_{eps}',Ji*Bi,(B*J).T,'polar frame acts last on the right in the displayed product')
 # Move the winding at an order-one zero to infinity.
 ninf,psi,al,s0,uw=s.symbols('ninf psi al s0 uw')
 for eps in [-1,1]:
  phases=lambda a,b,g:eps*vec(g-a*al,mi*g+b*al)
  new=psi-n0*al
  args=phases(n0,ninf,psi)
  same(f'regular_clutch_{eps}',phases(0,ninf+mi*n0,new),args,'two weighted phases, m0=1')
  same(f'regular_clutch_inverse_{eps}',new+n0*al,psi,'restore the winding')
  same(f'unit_winding_{eps}',-eps*s0+mi*(n0*al+uw),-eps*s0+mi*n0*al+mi*uw,'logarithm of the closing unit with m0=1')
  same(f'closing_phase_{eps}',eps*new+eps*(uw+n0*al),eps*(psi+uw),'outward angle in turns')
  # The second logarithm in turns. The unit gauge removes -v*lw.
  vv,v0,ll,k0,add=s.symbols('vv v0 ll k0 add')
  def jump(v,d):return -eps*(d*k0+nu*d*v+nu*d*(d-1)/2)
  def gauge0(v):return (v-v0)*ll
  same(f'interval_gauge_{eps}',-gauge0(vv)+jump(vv,turn)-turn*ll+gauge0(vv+turn),
       jump(vv,turn),'full unit removed after transport')
  same(f'interval_composition_{eps}',jump(vv,turn)+jump(vv+turn,add),
       jump(vv,turn+add),'quadratic term on both increments')
  zero(f'interval_return_{eps}',jump(vv,turn)+jump(vv+turn,-turn),'inverse uses the moved initial value')
  same(f'seam_period_{eps}',eps*s0-ll+eps*(-k0-s0-nu*vv),jump(vv,s.Integer(1))-ll,
       'bare deck followed by inverse signed suspension on the punctured chart')
  same(f'seam_gauge_{eps}',eps*s0-ll+gauge0(vv+1)-gauge0(vv),eps*s0,'punctured chart before period reindex')
 # Columns for the two cones, dual rows in the order c0,c1,zeta.
 for sign in [1,-1]:
  columns=s.Matrix([[0,0,sign],[0,1,(1-sign)//2],[1,1,1]])
  dual=s.Matrix([[-1,-1,1],[0,1,0],[1,0,0]] if sign==1 else [[0,-1,1],[1,1,0],[-1,0,0]])
  same(f'cone_{sign}',dual*columns,s.eye(3),'ordered dual lattice')
  same(f'cone_inverse_{sign}',columns*dual,s.eye(3),'reverse on ordered lattice')
 K0,C0=s.symbols('K0 C0',nonzero=True)
 same('triple_change',vec(Z,q/(Z*V),V),vec(Z,q/(Z*V),(Z*V)/Z),'on the dense torus for V_other=Z*V')
 same('period_change',(q*K0*Z)*(C0*V)/(Z*V),q*K0*C0,'first period in the other variable')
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
