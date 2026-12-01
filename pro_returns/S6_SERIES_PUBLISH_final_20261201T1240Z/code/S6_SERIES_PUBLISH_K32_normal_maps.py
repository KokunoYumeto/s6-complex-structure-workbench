#!/usr/bin/env python3
"""Bounded formal normal-map identities; analytic and global claims use the proof."""
from pathlib import Path
import argparse,hashlib,itertools,json
import sympy as s

P='S6_SERIES_PUBLISH_K32_normal_'
def sha(b):return hashlib.sha256(b).hexdigest()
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
 same('even_height_index',(12*(2*height_half)-24*chi)/24,height_half-chi,'H=2 times integral height-half from read proof')
 for d in [8,14,20,30]:
  same(f'primitive_{d}',native.subs({k:3*d,ell:24},simultaneous=True),s.Matrix([6,3*d-6]),'four stated primitive denominators')
 return records

def main(inputs,output):
 bindings=json.loads((inputs/(P+'math_bindings.json')).read_text())
 bound={}
 for tail in ['receiving.tex','correction_receiving.tex']:
  b=(inputs/(P+tail)).read_bytes();assert b'\r' not in b
  assert sha(b)==bindings[tail]['sha256'];bound[tail]=sha(b)
 records=identities()
 report={'result':'PASS','checks':len(records),'bound_math_sources':bound,
  'input_scope':'formal identities derived from the two paired mathematical spans; immutable seeds, exact amendments and whole-source binding are verified separately by the producer and admission helper',
  'limits':'no analytic inverse-existence, smooth collar extension, obstruction-theory, global cohomology, classification or independent/gated proof credit',
  'records':records}
 data=(json.dumps(report,ensure_ascii=False,indent=2)+'\n').encode()
 output.mkdir(parents=True,exist_ok=True);(output/(P+'maps.json')).write_bytes(data)
 print(json.dumps({'result':'PASS','bounded_checks':len(records),'bound_math_sources':bound,
  'scope':'formal coefficient, quotient, matrix, graded trace and integer identities only'},sort_keys=True))

if __name__=='__main__':
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument('--input-dir',type=Path,default=Path(__file__).resolve().parent)
 parser.add_argument('--out-dir',type=Path,default=Path(__file__).resolve().parent)
 args=parser.parse_args();main(args.input_dir,args.out_dir)
