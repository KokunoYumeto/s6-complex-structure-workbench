#!/usr/bin/env python3
"""Exact displayed-input II boundary maps and the sixth-root contraction diagram.

The complete II boundary calculation body is the supplied pinned
ii_cap_boundary.py body with its source input passed directly. Its exact NS
input and integer-chain functions are those exposed by the F42 entrypoint.
No unavailable historical JSON identity or independent full-proof credit
is inferred. This program has no source-edit or admission operation.
"""
from pathlib import Path
import argparse
import json
import sympy as S
from S6_SERIES_PUBLISH_F42_boundary_maps import source_inputs,cone,hom,ints

ROOT=Path(__file__).resolve().parents[1]


def boundary_maps(inputs):
 data={x['row']:x for x in inputs['cases']}
 out=[]
 for row in [45,47,55]:
  a=data[row]; B=S.Matrix(a['gram']); T=S.Matrix(a['actual_suspension_translation'])
  F=S.eye(10)[:,1];L=F
  pdims={0:1,1:1,2:10,3:1,4:1}
  pd={1:S.zeros(1),2:L.T*B,3:S.zeros(10,1),4:S.ones(1),5:S.zeros(1,0)}
  pf={0:S.eye(1),1:S.eye(1),2:T,3:S.eye(1),4:S.eye(1)}
  wd,wdims=cone(pd,pf,pdims); WH={j:hom(wd[j],wd[j+1]) for j in range(1,5)}
  ndims={0:1,1:1,2:1,3:1}
  nd={1:S.zeros(1),2:S.zeros(1),3:S.zeros(1),4:S.zeros(1,0)}
  nf={j:S.eye(1) for j in range(4)}
  ed,edims=cone(nd,nf,ndims); EH={j:hom(ed[j],ed[j+1]) for j in range(1,5)}
  inc={0:S.eye(1),1:S.eye(1),2:L,3:S.eye(1),4:S.zeros(1,0)}
  iw={j:S.diag(inc.get(j,S.zeros(pdims.get(j,0),ndims.get(j,0))),inc.get(j-1,S.zeros(pdims.get(j-1,0),ndims.get(j-1,0)))) for j in range(1,5)}
  for j in range(2,5):assert wd[j]*iw[j]==iw[j-1]*ed[j]
  maps={j:WH[j][2]*iw[j]*EH[j][1] for j in range(1,5)}
  fibre=EH[2][2]*S.Matrix([1,0])
  assert WH[1][0]==WH[2][0]==WH[3][0]==[0] and WH[4][0]==[]
  assert maps[2]*fibre==S.zeros(1,1)
  assert abs(int(maps[2][0,1]))==1 and abs(int(fibre[0]))==1
  rec=dict(row=row,source_gram=ints(B),translation=ints(T),
           exterior_cone={str(j):ints(x) for j,x in wd.items()},
           boundary_cone={str(j):ints(x) for j,x in ed.items()},
           exterior_homology={str(j):WH[j][0] for j in WH},
           boundary_homology={str(j):EH[j][0] for j in EH},
           boundary_maps={str(j):ints(maps[j]) for j in maps},
           boundary_F=ints(fibre),
           boundary_L=ints(EH[3][2]*S.Matrix([1,0])),
           boundary_Fgamma=ints(EH[3][2]*S.Matrix([0,1])))
  out.append(rec)
  print('OS',row,'H(W)',rec['exterior_homology'],'H(E)',rec['boundary_homology'])
  print('all boundary maps',rec['boundary_maps'],'F',rec['boundary_F'])
 return out


def sixth_root_maps():
 E=S.Matrix([[0,-1],[1,1]])
 assert E**6==S.eye(2) and E**3==-S.eye(2)
 lattice=[]
 for u in [1,5]:
  A=E**u-S.eye(2);Ai=A.inv()
  assert A.det()==1 and all(x.q==1 for x in Ai) and A*Ai==Ai*A==S.eye(2)
  lattice.append({'u_mod_6':u,'D_power_minus_identity':ints(A),'integral_inverse':ints(Ai)})
 def blowdown(Q,index):
  keep=[j for j in range(Q.rows) if j!=index]
  assert Q[index,index]==-1
  P=S.Matrix.hstack(*[S.eye(Q.rows)[:,j]+Q[index,j]*S.eye(Q.rows)[:,index] for j in keep])
  R=S.eye(Q.rows)[keep,:]
  assert Q[index,:]*P==S.zeros(1,len(keep)) and R*P==S.eye(len(keep))
  reduced=P.T*Q*P
  assert reduced==Q.extract(keep,keep)+Q.extract(keep,[index])*Q.extract([index],keep)
  return reduced,{'intersection':ints(Q),'contracted_index':index,'pullback':ints(P),'inverse_on_orthogonal_image':ints(R),'remaining_intersection':ints(reduced)}
 Q=S.Matrix([[-1,1,1,1],[1,-6,0,0],[1,0,-3,0],[1,0,0,-2]])
 one,a=blowdown(Q,0);two,b=blowdown(one,2);three,c=blowdown(two,1)
 assert one==S.Matrix([[-5,1,1],[1,-2,1],[1,1,-1]])
 assert two==S.Matrix([[-4,2],[2,-1]]) and three==S.zeros(1)
 z,u,cq=S.symbols('z u c_q')
 assert S.cancel((z*u)/(z*u-z*cq)-u/(u-cq))==0
 assert S.cancel((z*u-z*cq)/(z*u)-(u-cq)/u)==0
 reflection=[]
 for s in range(3):
  f=[(s-j)%3 for j in range(3)]
  assert [f[f[j]] for j in range(3)]==list(range(3))
  fixed=(2*s)%3;other=[j for j in range(3) if j!=fixed]
  assert f[fixed]==fixed and f[other[0]]==other[1] and f[other[1]]==other[0]
  reflection.append({'translation_label':s,'forward':f,'inverse':f,'fixed_label':fixed,'other_orbit':other})
 return {'central_D6':ints(E),'lattice_isomorphisms':lattice,'successive_C_D2_D3_contractions':[a,b,c],'section_Cartier_generator':'w/(w-v*c(q))=u/(u-c(q)) under w=v*u; reciprocal (u-c(q))/u. Equality is between corresponding Cartier fractional modules, including zero/contact loci. Higher root v=z^l pulls both identical factors to z^l.','intermediate_IV_affine_reflections':reflection,'local_quotient_maps':'At stabilizer order e=6,3,2: w=v*u, (u,v)->(u,v^e); inverse on the prescribed root sheet, with remaining orbit permutations retained. Higher root v=z^l, q=v^6; inverse on the punctured chosen sheet z=v^(1/l).'}


def calculate():
 inputs=source_inputs();cases=boundary_maps(inputs)
 assert [x['row'] for x in cases]==[45,47,55]
 for x in cases:
  assert x['exterior_homology']=={'1':[0],'2':[0],'3':[0],'4':[]}
  assert x['boundary_homology']=={'1':[0,0],'2':[0,0],'3':[0,0],'4':[0]}
  assert x['boundary_maps']['2']==[[0,1]] and x['boundary_F']==[[1],[0]]
  assert x['boundary_maps']['3']==[[0,1]] and x['boundary_L']==[[1],[0]] and x['boundary_Fgamma']==[[0],[1]]
 fields=['row','basis','gram','denominator','actual_suspension_translation','line_divisor_class']
 return {'scope':'Current exact displayed-input three-profile II boundary calculation and bounded sixth-root local maps; historical output identity and new independent whole-proof credit are not assigned.','source_inputs':[{k:x[k] for k in fields} for x in inputs['cases'] if x['row'] in [45,47,55]],'boundary_cases':cases,'sixth_root_maps':sixth_root_maps(),'shared_middle_maps':'The actual D2=[[0,1],[-1,-kappa]] and D1=D3=[[0,1],[n,-m]] equal the F42 free-module maps under the identity on the printed ordered bases and on m,n,kappa. The same polynomial inverse and integral diag(1,n) reduction are reused from iv:f42:part:cap-maps. The II root and cap maps supplying these free modules are printed separately in F43.'}


def main():
 parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--out',type=Path,default=ROOT/'code/outputs/S6_SERIES_PUBLISH_F43_boundary_maps.json');args=parser.parse_args();data=calculate();args.out.parent.mkdir(parents=True,exist_ok=True);args.out.write_text(json.dumps(data,indent=2)+'\n')
 print('PASS: all three II source/boundary maps and primitive fibre/source/Wang traces match the printed bases.')
 print('PASS: three exact sixth-root contractions, integral inverses of D^u-I for u=1,5, all three affine component reflections and both Cartier coefficient identities.')
 print('REUSE: the same full all-kappa middle inverse and degree-one/three integral reduction are supplied by F42, without a duplicate check credit.')
 print('SCOPE: current exact printed-input computation; no historical JSON identity or independent whole-proof credit.')


if __name__=='__main__':main()
