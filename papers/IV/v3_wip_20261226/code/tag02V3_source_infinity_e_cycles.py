"""Central E cycles, local intersections and the determinant of the normal bundle.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from pathlib import Path
from fractions import Fraction as Q
from math import gcd
import json,gc
ROOT = Path(__file__).resolve().parents[1] / 'results'
ROOT.mkdir(exist_ok=True)

def quad(v,I):
 return sum(v[i]*I[i][j]*v[j] for i in range(len(v)) for j in range(len(v)))
def det(v,w):return v[0]*w[1]-w[0]*v[1]

def one(a,b,N):
 src=ROOT/f'source_infinity_fixed_charts_{a}_{b}_{N}.json'
 data=json.loads(src.read_text(encoding='utf-8'))
 charts={c['id']:c for c in data['charts']}
 comps=[c for c in data['components'] if c['boundary_tag']=='E']
 rows=[];total=Q(0);checks=0
 for c in comps:
  v=c['canonical_vectors']
  assert len(v)==2 and all(t[0]==0 and t[2:]==[1,0] for t in v)
  j=min(t[1] for t in v)
  assert sorted(t[1] for t in v)==[j,j+1]
  rays={};edges=[]
  for name in c['charts']:
   lifted=[]
   ch=charts[name];assert ch['sector']=='E'
   n1,n2=ch['period_from_canonical']
   for col in ch['zero_weight_columns']:
    Z,V,r,s=[ch['matrix'][i][col] for i in range(4)]
    Z-=s*(2*n1+b*n2)
    V-=r*N*n2+s*(-a*n1+(N-2)*n2)
    assert s>0 and gcd(Z,s)==1
    lifted.append((Z,s))
    l=Z//(2*s)
    Z-=2*l*s;V+=a*l*s
    # The order of the inverse frame is minus that of the functional.
    db=(2*j+1)*r-2*V-a*Z
    assert [Z,V,r,s] in ([0,2*j+1,2,1],[1,a*j,a,1])
    checks+=1
    key=(Z,s)
    val={'ray':[Z,s],'ambient_unwrapped':[Z,V,r,s],
         'determinant_normal_divisor':db}
    if key in rays:assert rays[key]['determinant_normal_divisor']==db
    else:rays[key]=val
    checks+=3
   lifted.sort()
   i=lifted[0][0]
   assert lifted==[(i,1),(i+1,1)]
   edges.append(i%2)
   checks+=1
  assert sorted(edges)==[0,1]
  checks+=1
  ordered=sorted(rays.values(),key=lambda t:Q(t['ray'][0],t['ray'][1]))
  R=len(ordered);assert R>=2
  I=[[0]*R for _ in range(R)]
  for i in range(R):
   prev=ordered[(i-1)%R]['ray'][:]
   cur=ordered[i]['ray']
   nxt=ordered[(i+1)%R]['ray'][:]
   if i==0:prev[0]-=2*prev[1]
   if i==R-1:nxt[0]+=2*nxt[1]
   assert det(prev,cur)==-1 and det(cur,nxt)==-1
   I[i][i]=det(prev,nxt)
   I[i][(i-1)%R]+=1;I[i][(i+1)%R]+=1
   checks+=2
  mult=[t['ray'][1] for t in ordered]
  assert all(sum(I[i][j]*mult[j] for j in range(R))==0 for i in range(R))
  K=[s-1 for s in mult]
  D=[t['determinant_normal_divisor'] for t in ordered]
  K2=quad(K,I);D2=quad(D,I)
  assert K2==-(R-2)
  p1=K2-2*R
  res=Q(p1-3*D2,24)
  total+=res
  rows.append({'id':c['id'],'chain_index':j,'curve_count':R,
    'curves':ordered,'intersection_matrix':I,'fibre_multiplicities':mult,
    'canonical_divisor':K,'canonical_square':K2,
    'determinant_normal_divisor':D,'determinant_normal_square':D2,
    'relative_euler':R,'relative_p1':p1,
    'relative_normal_link_residue':str(res)})
  checks+=R+3
 summary={
  'parameters':{'a':a,'b':b,'N':N},
  'status':'PASS: actual local E cycles, intersections and explicit relative normal marking',
  'checks':checks,'component_count':len(rows),
  'relative_E_residue':str(total),
  'scope':'Local E patch with dlog(Z) wedge dt and determinant functional given by '
           'Z^a V^2 / xi_E^(2j+1) after removal of the local normal quotient. '
    'The cap component permutation and global boundary orientation are not identified.'}
 stem=ROOT/f'source_infinity_e_cycles_{a}_{b}_{N}'
 Path(str(stem)+'.json').write_text(json.dumps({'summary':summary,'components':rows},
  separators=(',',':'))+'\n', encoding='utf-8')
 Path(str(stem)+'_summary.json').write_text(json.dumps(summary,indent=2)+'\n', encoding='utf-8')
 print(json.dumps(summary,indent=2),flush=True)
 del data,charts
 gc.collect()
if __name__=='__main__':
 for case in ((2,1,6),(1,2,8)):one(*case)
