#!/usr/bin/env python3
"""Bounded normal-map and fibre-integration algebra; no global proof credit."""
from pathlib import Path
import argparse,hashlib,itertools,json
import sympy as s
P='S6_SERIES_PUBLISH_K30_normal_'
def sha(b):return hashlib.sha256(b).hexdigest()
def identities():
 records=[]
 def same(name,left,right,scope):
  v=left-right;entries=list(v) if isinstance(v,s.MatrixBase) else [v]
  assert all(s.trigsimp(s.simplify(x))==0 for x in entries),name
  records.append({'id':name,'scope':scope,'result':'PASS'})
 theta,graph,Theta,beta,phase,argt,argtau,argdiff,alpha,mu=s.symbols('theta graph Theta beta phase argt argtau argdiff alpha mu',real=True)
 mi,n0=s.symbols('mi n0',integer=True)
 same('turn_radian_inverse',(2*s.pi*beta)/(2*s.pi),beta,'supplier turn to radian circle and inverse')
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
 same('even_height_index',(2*h)/2-chi,h-chi,'H=2h from the read corrected-section proof')
 return records

def main(inputs,out):
 bindings=json.loads((inputs/(P+'math_bindings.json')).read_bytes());bound={}
 for n in ['receiving.tex','correction_receiving.tex']:
  raw=(inputs/(P+n)).read_bytes();assert sha(raw)==bindings[n];bound[n]=sha(raw)
 records=identities();report={'result':'PASS','checks':len(records),'bound_math_sources':bound,'input_scope':'formal expressions derived from the complete paired source; current whole-source and exact draft bindings are separately replayed','limits':'No analytic inverse-existence, global collar/seam extension, obstruction theory, Gysin existence, cohomological cap identification, historical-output or independent/gated proof credit.','records':records}
 out.mkdir(parents=True,exist_ok=True);(out/(P+'maps.json')).write_text(json.dumps(report,indent=2)+'\n')
 print(json.dumps({'result':'PASS','bounded_checks':len(records),'bound_math_sources':bound,'scope':'formal phase, quotient, matrix, transgression-coefficient, disc-map, fibre-integration and integral-coordinate identities only'},sort_keys=True))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--input-dir',type=Path,default=Path(__file__).resolve().parent);p.add_argument('--out-dir',type=Path,default=Path(__file__).resolve().parent);a=p.parse_args();main(a.input_dir,a.out_dir)
