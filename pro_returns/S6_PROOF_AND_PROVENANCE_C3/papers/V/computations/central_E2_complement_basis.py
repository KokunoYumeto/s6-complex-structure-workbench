"""Independent exact calculation of V02QK's displayed moment-cell complex.

Use coordinate complements, not the writer's Smith quotient bases; determine
homology torsion directly from the incoming map in the ambient free group.
No saved producer matrices or implementation helpers are imported.
GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root; S6 C2.
"""
from pathlib import Path
from itertools import permutations,combinations
import json,datetime,hashlib,argparse
import sympy as S
from sympy.matrices.normalforms import smith_normal_form

def canonical(face):
 face=sorted(face);origin=face[0]
 return tuple(tuple(v[i]-origin[i] for i in range(3)) for v in face)
cells=[set() for _ in range(4)]
for order in permutations(range(3)):
 vertices=[(0,0,0)];last=[0,0,0]
 for axis in order:
  last=last.copy();last[axis]+=1;vertices.append(tuple(last))
 for p in range(4):
  for face in combinations(vertices,p+1):cells[p].add(canonical(face))
cells=[sorted(x) for x in cells];assert list(map(len,cells))==[1,7,12,6]
Q={};R={};complements={};checks=1
for p in range(4):
 for cell in cells[p]:
  L=S.Matrix.hstack(*(S.Matrix(v) for v in cell[1:])) if p else S.zeros(3,0)
  for axes in combinations(range(3),3-p):
   E=S.eye(3)[:,list(axes)];U=L.row_join(E)
   if abs(U.det())==1:break
  else:raise AssertionError(('no unit coordinate complement',cell))
  Q[cell]=U.inv()[p:,:];R[cell]=E;complements[cell]=axes
  assert Q[cell]*L==S.zeros(3-p,p) and Q[cell]*R[cell]==S.eye(3-p);checks+=1
incidences=[]
for p in range(3):
 for cell in cells[p+1]:
  for deleted in range(p+2):
   face=canonical(cell[:deleted]+cell[deleted+1:]);M=Q[cell]*R[face]
   assert M*Q[face]==Q[cell];checks+=1
   incidences.append((p,face,cell,(-1)**deleted,M))
assert len(incidences)==74;checks+=1
tables=[[0]*4 for _ in range(4)];details=[];matrices=[]
for q in range(4):
 bases=[[(cell,I) for cell in cells[p] for I in combinations(range(3-p),q)] for p in range(4)]
 indexes=[{v:i for i,v in enumerate(base)} for base in bases]
 maps=[S.zeros(len(bases[p+1]),len(bases[p])) for p in range(3)]
 for p,face,cell,sgn,M in incidences:
  for I in combinations(range(M.rows),q):
   for J in combinations(range(M.cols),q):
    maps[p][indexes[p+1][(cell,I)],indexes[p][(face,J)]]+=sgn*M.extract(I,J).det()
 for p in range(2):assert maps[p+1]*maps[p]==S.zeros(maps[p+1].rows,maps[p].cols);checks+=1
 for p in range(4):
  incoming=maps[p-1] if p else S.zeros(len(bases[p]),0)
  outgoing=maps[p] if p<3 else S.zeros(0,len(bases[p]))
  din=smith_normal_form(incoming,domain=S.ZZ)
  factors=[abs(int(din[i,i])) for i in range(min(din.shape)) if din[i,i]]
  assert all(f==1 for f in factors);checks+=1
  rank=len(bases[p])-outgoing.rank()-len(factors)
  assert rank>=0;checks+=1
  tables[q][3-p]=rank
  details.append({'q':q,'simplex_dimension':p,'ambient_rank':len(bases[p]),'outgoing_rank':outgoing.rank(),'incoming_smith_factors':factors,'homology_rank':rank,'torsion':[]})
 matrices.append({'q':q,'bases':bases,'differentials':[m.tolist() for m in maps]})
expected=[[1,3,3,1],[0,6,8,3],[0,0,7,3],[0,0,0,1]]
assert tables==expected;checks+=1
betti=[sum(tables[q][d] for q in range(4) for d in range(4) if q+d==k) for k in range(7)]
assert betti==[1,3,9,9,10,3,1];checks+=1
result={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'reader':'/root','credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode','status':'PASS','checks':checks,'method':'Coordinate-complement quotients; complete signed exterior quotient maps; ambient incoming Smith factors rather than a kernel-basis algorithm. Since im incoming lies in the primitive kernel of outgoing, the quotient of ambient/im incoming by homology is im outgoing, a free group. Therefore ambient Smith torsion is exactly homology torsion.','original_writer_code_read_before_this_independent_implementation':True,'writer_modules_or_saved_matrices_imported':False,'cells':cells,'quotients':[{'cell':c,'complement_axes':complements[c],'Q':Q[c].tolist(),'R':R[c].tolist()} for cs in cells for c in cs],'signed_incidence_count':len(incidences),'E2_rows':tables,'betti_after_separate_collapse':betti,'homology_details':details,'complexes':matrices,'limits':['Independent verification of the finite E1/E2 inference. The quotient topology and logarithmic collapse comparison remain separately proved inputs.','The only possible higher differential is(3,0) to(1,1); the angular section kills it as a filtered splitting. Image ranks(1,3,9,9,9,3,1) of specialization are distinct from central-fibre Betti numbers.']}
parser=argparse.ArgumentParser(description='Exact coordinate-complement calculation for Paper V 02QK; requires SymPy.')
parser.add_argument('--output',type=Path,default=Path('central_E2_complement_basis.json'),help='Output JSON path (default: current working directory).')
args=parser.parse_args()
out=args.output;out.parent.mkdir(parents=True,exist_ok=True)
out.write_text(json.dumps(result,indent=2,default=int)+'\n')
print(json.dumps({k:result[k] for k in ['utc','status','checks','signed_incidence_count','E2_rows','betti_after_separate_collapse']}))
