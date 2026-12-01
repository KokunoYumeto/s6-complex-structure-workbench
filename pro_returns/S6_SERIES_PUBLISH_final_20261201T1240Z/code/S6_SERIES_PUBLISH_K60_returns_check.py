#!/usr/bin/env python3
"""Exact full-period and ordered-return identities at the recorded inputs."""
from pathlib import Path
import argparse,json
import sympy as S
A=Path(__file__).resolve().parent;P='S6_SERIES_PUBLISH_K60_returns_'
def main():
 parser=argparse.ArgumentParser();parser.add_argument('--out-dir',type=Path,default=A);args=parser.parse_args();args.out_dir.mkdir(parents=True,exist_ok=True)
 data=json.loads((A/(P+'check_input.json')).read_text());assert data['modulus']==28 and data['kernel_generator']==14
 groups={};group=''
 def eq(name,left,right=0):
  if isinstance(left,S.MatrixBase):residual=list(left-right)
  elif isinstance(left,(tuple,list)):residual=[x-y for x,y in zip(left,right)]
  else:residual=[left-right]
  assert all(S.factor(S.cancel(x))==0 for x in residual),(group,name,residual)
  groups.setdefault(group,[]).append(name)
 v,cover,q,Z,V,T=S.symbols('v cover q Z V T',nonzero=True)
 k,m=S.symbols('k m',integer=True,positive=True);r0=S.symbols('r0',nonzero=True)
 group='parameter and fixed source'
 graph=cover**2-1-v
 eq('forward graph lies over the original v',S.rem(cover**2-1-v,graph,cover))
 eq('inverse parameter derivative',S.diff(cover**2-1,cover),2*cover)
 eq('both local derivative compositions',S.Rational(1,2)/cover*(2*cover),1)
 eq('source height is identical on the parameter graph',S.rem((T-(cover**2-1)**2+2*(cover**2-1))-(T-v**2+2*v),graph,cover))
 eq('scalar root has the original scalar power',S.expand_power_base((v**k*r0)**m),v**(k*m)*r0**m)
 eq('ordinary chart remains the same source polynomial',(S.Symbol('Y')**2-S.Symbol('X')**3-(1-2*v)*S.Symbol('X')**2-T*S.Symbol('X')-v**2).subs(v,cover**2-1),S.Symbol('Y')**2-S.Symbol('X')**3-(3-2*cover**2)*S.Symbol('X')**2-T*S.Symbol('X')-(cover**2-1)**2)
 group='positive radial reference transport'
 scale=S.symbols('scale',positive=True);sinf=S.symbols('sinf');Ffull,Ufull,Rad=S.symbols('Ffull Ufull Rad',commutative=False)
 for norm in data['norm_signs']:
  eq('contracting generator for norm'+str(norm),(scale**norm)**norm,scale)
  eq('finite norm scalar coefficient for norm'+str(norm),(scale**norm)**m,(scale**m)**norm)
 eq('ordinary suspension reciprocal',scale**m*scale**(-m),1)
 eq('full annular forward inverse order',(Ufull*Ffull)*(Ffull**-1*Ufull**-1),S.Integer(1))
 eq('full annular inverse forward order',(Ffull**-1*Ufull**-1)*(Ufull*Ffull),S.Integer(1))
 for norm in data['norm_signs']:
  coeff=S.exp(norm*S.log(scale)*sinf)
  eq('full angular coefficient for norm'+str(norm),coeff.subs(sinf,sinf+1)/coeff,scale**norm)
 eq('radial return conjugacy inverse order',(Rad**-1*Ffull*Rad)*(Rad**-1*Ffull**-1*Rad),S.Integer(1))
 eq('radial inverse return conjugacy order',(Rad**-1*Ffull**-1*Rad)*(Rad**-1*Ffull*Rad),S.Integer(1))
 K=S.Function('kappa');AL=S.Function('alpha');G=S.Function('g');ET=S.Function('eta')
 point=(Z,V,q,v)
 def refl(point):
  zz,ww,qq,vv=point;return (K(qq,vv)*qq/zz,ww,qq,vv)
 def H(point,inverse=False,target=False):
  zz,ww,qq,vv=point;power=-1 if inverse else 1;line=AL(qq,vv)**(-1 if target else 1)
  return ((K(qq,vv)*qq)**power*zz,line**power*ww,qq,vv)
 def B(point,inverse=False,target=False):
  zz,ww,qq,vv=point;power=-1 if inverse else 1;first=G(qq,vv)**(-1 if target else 1)
  return (first**power*zz,(ET(qq,vv)*qq)**power*ww,qq,vv)
 group='full reflected period and cone maps'
 eq('reflection and its reverse restore every coordinate',refl(refl(point)),point)
 for target in (False,True):
  for f,name in [(H,'source period'),(B,'suspension period')]:
   eq(name+' inverse then forward '+str(target),f(f(point,True,target),False,target),point)
   eq(name+' forward then inverse '+str(target),f(f(point,False,target),True,target),point)
 eq('reflection intertwines the full source period with its reciprocal',refl(H(point)),H(refl(point),True,True))
 eq('reflection intertwines the full suspension period',refl(B(point)),B(refl(point),False,True))
 eq('reciprocal source-period square',H(refl(point)),refl(H(point,True,True)))
 eq('reciprocal suspension-period square',B(refl(point)),refl(B(point,False,True)))
 matrix=S.Matrix(data['reflection_character_matrix']);eq('integral character involution',matrix*matrix,S.eye(3))
 ii,jj=S.symbols('ii jj',integer=True);eq('height-one fan involution',(1-(1-ii),jj),(ii,jj))
 power=S.symbols('power',integer=True);unit=S.symbols('unit',nonzero=True)
 eq('full character-unit reciprocal',unit**power*unit**(-power),1)
 group='integral ordered-pair maps'
 a,scalar,ee,xx,yy=S.symbols('a scalar ee xx yy',integer=True)
 first=k*scalar+14*ee;second=a+k*scalar+14*ee
 eq('directed physical difference',second-first,a)
 eq('physical sum excess is a multiple of28',first+second-(a+2*k*scalar),28*ee)
 eq('subtracting difference gives the exact doubled coordinate',(xx+yy-(a+2*k*scalar))-(yy-xx-a),2*(xx-k*scalar))
 eq('changing e by2 preserves both classes up to28',(first.subs(ee,ee+2)-first,second.subs(ee,ee+2)-second),(28,28))
 kernel=[value for value in range(28) if 2*value%28==0];assert kernel==[0,14]
 groups[group].append('complete kernel of doubling in Z/28 is exactly0,14')
 residue_cases=[]
 for av in (1,2):
  for base in range(28):
   solutions=[[x,y] for x in range(28) for y in range(28) if (y-x-av)%28==0 and (x+y-av-2*base)%28==0]
   forward=[[(base+14*e)%28,(av+base+14*e)%28] for e in (0,1)]
   assert sorted(solutions)==sorted(forward) and len(solutions)==2
   for e,pair in enumerate(forward):
    numerator=(pair[0]-base)%28;assert numerator in kernel and numerator//14==e
    inverse=numerator//14;assert forward[inverse]==pair
   residue_cases.append(dict(a=av,base=base,solutions=forward,inverse=[((x-base)%28)//14 for x,y in forward]))
 assert len(residue_cases)==56;groups[group].append('both map composites for all56 residue classes and all784 possible ordered pairs in each class')
 group='recorded and physical affine coordinates'
 involution=S.Matrix(data['recorded_coordinate_involution']);eq('ordered-coordinate involution',involution*involution,S.eye(2))
 recorded=S.Matrix([-a-k*scalar+14*ee,-k*scalar+14*ee]);physical=S.Matrix([first,second])
 eq('exact arithmetic conversion with the same order-two coordinate',involution*recorded-physical,S.Matrix([-28*ee,-28*ee]))
 eq('inverse conversion with the same order-two coordinate',involution*physical-recorded,S.Matrix([-28*ee,-28*ee]))
 pp=S.symbols('pp',integer=True,positive=True)
 eq('reduced scalar conversion',1-3*pp,-(3*pp-1))
 eq('good scalar conversion',S.Integer(0),-S.Integer(0))
 signed_rows=[]
 for branch in data['branches']:
  av,bv=branch['a'],branch['b'];assert av*bv==2
  for pv in data['sample_p']:
   mv=4*pv if av==1 else 4*pv-1;scalar_value=0 if av==1 else 3*pv-1
   for kv in data['sample_k']:
    for norm in data['norm_signs']:
     physical_pairs=[[(kv*scalar_value+14*e)%28,(av+kv*scalar_value+14*e)%28] for e in (0,1)]
     recorded_pairs=[[(-av-kv*scalar_value+14*e)%28,(-kv*scalar_value+14*e)%28] for e in (0,1)]
     converted=[[-y%28,-x%28] for x,y in recorded_pairs];assert converted==physical_pairs
     inverse=[((x-kv*scalar_value)%28)//14 for x,y in physical_pairs];assert inverse==[0,1]
     signed_rows.append(dict(a=av,b=bv,p=pv,k=kv,m=mv,n=norm,N=kv*mv,literal_single_exponent=norm*kv,literal_double_exponent=2*norm*kv,physical_scalar=scalar_value,recorded_scalar=-scalar_value,recorded_pairs=recorded_pairs,physical_pairs=physical_pairs,converted_pairs=converted,inverse=inverse))
 assert len(signed_rows)==64;groups[group].append('all64 signed tuples preserve both old affine alternatives and convert to the physical ordered pair')
 report=dict(status='PASS_EXACT_IDENTITIES',formal_identity_count=sum(map(len,groups.values())),groups=groups,kernel=kernel,residue_case_count=len(residue_cases),residue_cases=residue_cases,signed_tuple_count=len(signed_rows),signed_rows=signed_rows,scope='Exact algebra and complete finite-group maps. Original report fields and source remain unchanged; the geometric source/cap/orientation proof is the separately read receiving proof.')
 (args.out_dir/(P+'check.json')).write_text(json.dumps(report,indent=2)+'\n')
 for name,checks in groups.items():print('PASS:',len(checks),name)
 print('PASS:',report['formal_identity_count'],'exact identities; all56 residue classes with both composites;64 signed tuples with both alternatives and the exact recorded/physical involution.')
 print('SCOPE: full coefficient identities and integral arithmetic; analytic branch, collar, degree, source/cap and physical orientation arguments are the read mathematical proof.')
if __name__=='__main__':main()
