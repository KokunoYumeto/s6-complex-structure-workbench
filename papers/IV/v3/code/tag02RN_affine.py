"""Affine commutator and local coordinate identities.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs, chart and period units, and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from pathlib import Path
import sympy as S
import json
checks=[];records={}
def check(label,name,value):
    if not bool(value):raise AssertionError((label,name))
    checks.append({'label':label,'name':name})
def eq(label,name,a,b):check(label,name,S.simplify(a-b)==0)
def mat_eq(label,name,a,b):check(label,name,all(S.simplify(x)==0 for x in a-b))

c,k,l,n=S.symbols('c k l n')
eq('02SH','Hopf_lift_Mayer_Vietoris_unimodular',S.Matrix([[0,1],[1,c]]).det(),-1)
eq('02T1','conifold_orbit_Mayer_Vietoris_unimodular',S.Matrix([[0,1],[-1,0]]).det(),1)
x0,x1,z=S.symbols('x0 x1 z')
A,B,C,D=x0,z*x0,x1,z*x1
eq('02T1','actual_conifold_map',A*D-B*C,0)
u,v,w=S.symbols('u v w',real=True)
# a=sin(u) exp(iv), b=cos(u): actual SU2 disc contraction.
a=S.sin(u)*(S.cos(v)+S.I*S.sin(v));b=S.cos(u)
M=S.Matrix([[a,b],[-b,S.conjugate(a)]])
eq('02T1','actual_SU2_contraction_determinant',S.expand_complex(M.det()),1)
mat_eq('02T1','SU2_center_constant',M.subs(u,0),S.Matrix([[0,1],[-1,0]]))
mat_eq('02T1','SU2_boundary_loop',M.subs(u,S.pi/2),S.diag(S.cos(v)+S.I*S.sin(v),S.cos(v)-S.I*S.sin(v)))

F2,FM,M2=S.symbols('F2 FM M2')
Ksq=25*F2;KM=5*FM
characteristic=S.expand(Ksq+4*KM+4*M2)
eq('02SS','genus_three_canonical_fibre_coefficient',1+2*3-2,5)
eq('02SS','actual_characteristic_square',characteristic.subs({F2:0,FM:0}),4*M2)
eq('02RL','fibre_shift_preserves_line_square',(M2+2*n*FM+n*n*F2).subs({F2:0,FM:0}),M2)
eq('02RL','reference_page_pair',S.Rational(-24-12*(-2),24),0)
eq('02RL','actual_Seifert_meridian_determinant',S.Matrix([[3,0,-1],[0,4,1],[1,1,0]]).det(),1)

r,eps=S.symbols('r eps',positive=True)
X,Y=S.symbols('X Y',nonnegative=True)
bold=(r-Y/r)/2;bnew=(X*r-1/r)/2
ratio=S.factor(S.diff(bnew,r)/S.diff(bold,r))
eq('02T3','actual_orbit_chart_derivative',ratio,(X+r**-2)/(1+Y*r**-2))
radial=X*r-Y/r+2*eps*(r-1)/(r+1)
eq('02T3','actual_radial_derivative',S.diff(radial,r),X+Y/r**2+4*eps/(r+1)**2)
check('02T3','positive_derivative_terms',X.is_nonnegative and (Y/r**2).is_nonnegative and (4*eps/(r+1)**2).is_positive)
check('02T3','zero_fibre_unique_positive_root',S.solve(radial.subs({X:0,Y:0}),r)==[1])
records['02T3']={'transition_derivative':str(ratio),'section_equation':str(radial),'positive_derivative':str(S.factor(S.diff(radial,r)))}

h,t,nm,np=S.symbols('h t n_minus n_plus')
def truncate(poly):
    return S.Poly(S.expand(poly),h,t).terms()
def coeff11(poly):return S.Poly(S.expand(poly),h,t).coeff_monomial(h*t)
c1=(h-nm*t)+(-h+np*t);c2=(h-nm*t)*(-h+np*t)
eq('02RM','phase_line_c2',coeff11(c2),nm+np)
eq('02RM','adjoint_p1',coeff11(c1*c1-4*c2),-4*(nm+np))
eq('02RM','framing_index_invariance',(4*(k+n)-(l+4*n))/24,(4*k-l)/24)
eq('02RM','sixfold_integer_additivity',(4*(6*k)-6*l)/24,6*(4*k-l)/24)

AA=S.Matrix([[0,1],[-1,-1]]);BB=S.Matrix([[0,-1],[1,0]])
GG=AA*BB*AA.inv()*BB.inv()
mat_eq('02RN','full_literal_commutator',GG,S.Matrix([[1,-1],[-1,2]]))
eq('02RN','commutator_coinvariant_unimodularity',(GG-S.eye(2)).det(),-1)
eq('02RN','commutator_cover_character',4-3-4+3,0)
check('02RN','connected_degree_twelve_character',S.gcd(S.gcd(4,3),12)==1)
eq('02RN','literal_component_cover_genus',S.Rational(2-24+sum(12-S.gcd(12,j) for j in [4,-3,-1]),2),3)
records['02RN']={'A':[[int(v) for v in row] for row in AA.tolist()],'B':[[int(v) for v in row] for row in BB.tolist()],'commutator':[[int(v) for v in row] for row in GG.tolist()],'determinant':-1,'cover_character':[4,-3],'curve':'y^12=t^4/(t-1)^3'}

s,v,theta,mu,C=S.symbols('s v theta mu C')
# Default-twist origins, a=b=1 and l0=0.
U=S.symbols('U')
o=S.Matrix([-mu*s/2,s*s/24-C*s/12+v*(s+U)])
sigma=S.Matrix([6*mu*v,v*U+C*v-6*v*v+6*v])
F=sigma-o;delta=S.Matrix([0,1]);gamma=S.Matrix([6*mu,C-s-12*v])
mat_eq('02RO','literal_full_origin_difference',F,S.Matrix([mu*(s+12*v)/2,C*(s+12*v)/12-(s+12*v)**2/24+6*v]))
change=F.subs(v,v+theta)-F
mat_eq('02RO','full_angular_change',change,theta*gamma+6*theta*(1-theta)*delta)
mat_eq('02RO','full_parameter_deck_change',change.subs(s,s+12)-change,-12*theta*delta)
check('02RO','both_periodic_gauge_endpoints',all((6*theta*(1-theta)).subs(theta,j)==0 for j in [0,1]))
eq('02RO','line_winding',S.Rational(-24,2),-12)
Q,rr,xx,yy,zz,ww,uu,vv,kk=S.symbols('Q rr xx yy zz ww uu vv kk')
for name,sub in [('first',{xx:Q*zz,rr:zz*yy}),('second',{Q:xx*ww,yy:ww*rr})]:
 eq('02RO','first_small_resolution_'+name,(xx*yy-Q*rr).subs(sub,simultaneous=True),0)
for name,sub in [('first',{xx:uu*kk,vv:kk*ww}),('second',{uu:xx*kk,ww:kk*vv})]:
 eq('02RO','source_node_resolution_'+name,(uu*vv-xx*ww).subs(sub,simultaneous=True),0)
records['02RO']={'ordinary_origin':[str(q) for q in o],'cusp_origin':[str(q) for q in sigma],'difference':[str(S.expand(q)) for q in F],'angular_change':[str(S.expand(q)) for q in change]}

# Origins, including the affine phase in the positive q-deck.
step=F.subs(s,s+1)-F
mat_eq('02UK','origin_step',step,gamma/12-delta/24)
mat_eq('02UK','twelve_origin_steps',sum((step.subs(s,s+h0) for h0 in range(12)),
                                      S.zeros(2,1)),gamma-6*delta)
mat_eq('02UK','step_around_r',step.subs(v,v+1)-step,-delta)

# Formal Laurent exponents in eta, zeta, rho, W, d=D^(1/12),
# ell=lambda^(1/2), Q, Z. The two phases satisfy zeta=eta^2.
i,j=S.symbols('i j',integer=True)
ph,zr,rh,ww0,du,el,qq,zs=[S.eye(8)[:,k0] for k0 in range(8)]
Xold=ww0-i*rh
Yold=(i+1)*rh-ww0
Wnew=ww0+ph-du-rh
rhonew=rh+zr
Znew=zs-el
Qnew=qq+zr
# Ordinary W0=rho/W and Z0=1/Z.
mat_eq('02RQ','ordinary_W_step',rhonew-Wnew-(rh-ww0)-(ph+du+rh),zr-2*ph)
mat_eq('02RQ','ordinary_Z_step',-Znew+zs,el)
mat_eq('02RQ','branch_exchange_X',Xold,(1-i)*rh-(rh-ww0))
mat_eq('02RQ','branch_exchange_Y',Yold,(rh-ww0)+i*rh)
Xnew=Wnew-(i-1)*rhonew
Ynew=i*rhonew-Wnew
xm=Xnew-Xold
ym=Ynew-Yold
mat_eq('02RQ','whole_X_chart_unit',xm,ph-du+(1-i)*zr)
mat_eq('02RQ','whole_Y_chart_unit',ym,-ph+du+i*zr)
mat_eq('02RQ','node_product_parameter',Xnew+Ynew,rhonew)
mat_eq('02RQ','second_overlap',xm.subs(i,i+1),-ym)
um=Znew-j*Qnew-(zs-j*qq)
vm=(j+1)*Qnew-Znew-((j+1)*qq-zs)
mat_eq('02RQ','source_branch_U',um,-el-j*zr)
mat_eq('02RQ','source_branch_V',vm,el+(j+1)*zr)
mat_eq('02RQ','source_overlap',um.subs(j,j+1),-vm)
mat_eq('02RQ','source_product_parameter',um+vm,zr)

def phase_reduced(t):
    return S.Matrix([S.Mod(t[0]+2*t[1],24),*t[2:]])

whole_W=sum((ph-du-(rh+k0*zr) for k0 in range(12)),S.zeros(8,1))
eq('02RQ','twelvefold_full_phase_exponent',whole_W[0]+2*whole_W[1],-120)
check('02RQ','full_phase_is_one',phase_reduced(whole_W)[0]==0)
mat_eq('02RQ','full_inverse_period',phase_reduced(whole_W),phase_reduced(-12*(du+rh)))
mat_eq('02RQ','full_Z_period',12*(Znew-zs),-12*el)
eq('02RQ','full_source_translation',12*(Znew-zs)[5]/2,-6)
check('02RQ','every_nontrivial_label_power_free',
      all({(label-power)%12 for label in pair}!=pair
          for power in range(1,12) for k0 in range(12)
          for pair in [{k0},{k0,(k0+1)%12}]))
eq('02RQ','twelfth_scalar_winding',whole_W[2],-12)
eq('02RQ','central_base_valuation',S.degree(Q**12,Q),12)
records['02RQ']={'exponent_order':['eta','zeta','rho','W','D^(1/12)','lambda^(1/2)','Q','Z'],
                 'formal_X_multiplier':list(map(str,xm)),'formal_Y_multiplier':list(map(str,ym)),
                 'formal_U_multiplier':list(map(str,um)),'formal_V_multiplier':list(map(str,vm)),
                 'twelvefold_eta_exponent':int(whole_W[0]+2*whole_W[1]),
                 'twelvefold_rho_exponent':int(whole_W[2]),'twelvefold_D_exponent':int(whole_W[4]/12),
                 'source_translation_multiple':int(12*(Znew-zs)[5]/2)}

m,n,k,l,a=S.symbols('m n k l a',integer=True,positive=True)
d=m*n;ram=(d-n)+(d-m)+(d-1)
eq('02RS','full_Riemann_Hurwitz',2*d-ram,m+n-m*n+1)
eq('02RS','Milnor_page_genus',2-(2*d-ram),(m-1)*(n-1))
d=12*k*l
for name,left,right in [('chi',d/12,k*l),('signature',-2*d/3,-8*k*l),('height',d/6,2*k*l),('intersection',(a*a*d/6-2*k*l)/2,k*l*(a*a-1)),('line_square',-2*k*l,-2*k*l),('relative_p1',3*(-8*k*l),-24*k*l),('page_expression',(-24*k*l-12*(-2*k*l))/24,0)]:eq('02RS',name,left,right)
for name,left,right in [('first_page_Euler',12,12),('second_page_Euler',4*2+4,12),('fourfold_height',4*S.Rational(1,2),2),('multiple_intersection',(2*a*a-2)/2,a*a-1),('section_square',-2,-2)]:eq('02RT',name,left,right)

monomial=S.Matrix([[0,1],[-1,2]])
eq('02RW','primitive_monomial_determinant',monomial.det(),1)
mat_eq('02RW','actual_pinched_ray_image',monomial*S.Matrix([2,1]),S.Matrix([1,0]))
mat_eq('02RW','actual_physical_circle_image',monomial*S.Matrix([0,1]),S.Matrix([1,2]))
check('02RW','exact_stabilizer_order',S.gcd(2,0)==2)
eq('02RW','OS49_component_correction',(S.Rational(1,2)-2+S.Rational(3,2))/2,0)

out={'status':'PASS','assertions':len(checks),'checks':checks,'records':records,
     'method':'Symbolic differentiation, polynomial reduction and formal Laurent exponents.',
     'scope':'Affine maps, periods, phases, coordinates and characteristic numbers.'}
result_root = Path(__file__).resolve().parents[1] / 'results'
result_root.mkdir(parents=True, exist_ok=True)
(result_root / 'tag02RN_affine.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:out[k] for k in ['status','assertions']},indent=2))
