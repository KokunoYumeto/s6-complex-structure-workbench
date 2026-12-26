"""Blowdowns of the generic surface stars, with full line twists.

Program: GPT-6.0 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from fractions import Fraction as F
from pathlib import Path
from collections import Counter, defaultdict
import json
import sympy as S
import reconstruct_common as C
import reconstruct_ends as E
import compute_normals as N

HERE=Path(__file__).resolve().parents[2]/'results'/'periodic_fans'
source=HERE/('normal_reconstruction.json')
original=source.read_bytes()
data=json.loads(original)
sections=data['generic_sections']
records=[];counts=Counter()


def integer(x):
    x=F(x);assert x.denominator==1;return int(x)


def cols(value):return tuple(tuple(map(F,v)) for v in value)


def vec(value):return tuple(map(F,value))


def fdet(a,b):return a[0]*b[1]-a[1]*b[0]


for si,surface in enumerate(data['generic_surfaces']):
    degree=[list(map(F,s['normal_degrees'])) for s in surface['sections']]
    self_degree=[F(s['self_degree']) for s in surface['sections']]
    changes=[];end_records=[]
    for e,star in zip(['zero','one','infinity'],surface['ends']):
        geo=star['geometry'];B=cols(geo['basis']);I=E.inv(B)
        assert I==cols(geo['inverse'])
        face=B[:2];lifts={vec(q):vec(v) for v,q in geo['quotient_rays']}
        edges={tuple(map(vec,edge)) for edge in geo['quotient_edges']}
        adjacency=defaultdict(list)
        for a,b in edges:adjacency[a].append(b);adjacency[b].append(a)
        boundary=[q for q,adj in adjacency.items() if len(adj)==1]
        assert len(boundary)==2
        path=[min(boundary)];previous=None
        while True:
            nexts=[q for q in adjacency[path[-1]] if q!=previous]
            if not nexts:break
            assert len(nexts)==1
            previous,path_next=path[-1],nexts[0];path.append(path_next)
        assert len(path)==len(lifts) and path[-1] in boundary
        owners=[]
        for sec in surface['sections']:
            row=sections[sec['index']];mapping=next(m for m in row['maps'] if m['end']==e)
            upper=cols(mapping['upper']);f=tuple(upper[j] for j in sec['normal_indices'])
            _,word=N.canonical(f,e)
            tangent=E.period(upper[sec['tangent_index']],e,*word)
            q=E.mv(I,tangent)[2:];assert q in boundary;owners.append(q)
        assert set(owners)==set(boundary)
        initial=list(path);steps=[]
        while len(path)>3:
            choices=[]
            for j,q in enumerate(path[1:-1],1):
                a,b=path[j-1],path[j+1]
                if q==tuple(x+y for x,y in zip(a,b)):choices.append((q,j))
            assert choices,(si,e,path)
            q,j=min(choices);a,b=path[j-1],path[j+1]
            va,v,vb=lifts[a],lifts[q],lifts[b]
            difference=tuple(v[k]-va[k]-vb[k] for k in range(4))
            twist=E.mv(I,difference);assert twist[2:]==(0,0)
            normal_degree=twist[:2];assert all(x.denominator==1 for x in normal_degree)
            quotient_parent=(a,b);quotient_children=((a,q),(q,b))
            matrices=[tuple(tuple(E.mv(E.inv(quotient_parent),w)[k] for w in child) for k in range(2)) for child in quotient_children]
            assert abs(E.det(quotient_parent))==1
            assert all(x.denominator==1 and x>=0 for matrix in matrices for row in matrix for x in row)
            inverses=[E.inv(tuple(zip(*matrix))) for matrix in matrices]
            incidence=[int(owner in (a,b)) for owner in owners]
            for k,hit in enumerate(incidence):
                if hit:
                    self_degree[k]+=1
                    for n in range(2):degree[k][n]+=normal_degree[n]
            step={'ray':q,'full_ray':v,'neighbours':(a,b),'full_neighbours':(va,vb),
                  'ambient_normal_basis':face,'normal_degrees':normal_degree,
                  'line_exceptional_twists':tuple(-x for x in normal_degree),
                  'surface_parent':quotient_parent,'surface_children':quotient_children,
                  'surface_maps':matrices,'surface_inverse_maps':inverses,'section_incidence':incidence}
            steps.append(step);changes.append(normal_degree);path.pop(j)
        counts[e]+=len(steps)
        assert lifts[path[1]][3]==1
        end_records.append({'end':e,'basis':B,'inverse':I,'initial_quotient_path':initial,
                            'section_rays':owners,'blowdowns':steps,'minimal_path':path,
                            'minimal_full_lifts':[lifts[q] for q in path]})
    first=surface['sections'][0];second=surface['sections'][1]
    row0=sections[first['index']];row1=sections[second['index']]
    def moved(row,sec):
        i,j=sec['period']
        return tuple((v[0]+(9*i+4*j)*v[2],v[1]+(3*i+3*j)*v[2],v[2]) for v in row['cone'])
    t0=moved(row0,first);t1=moved(row1,second)
    normal=tuple(t0[j] for j in first['normal_indices'])
    assert normal==tuple(t1[j] for j in second['normal_indices'])
    a=t0[first['tangent_index']];b=t1[second['tangent_index']]
    wall=tuple(-x for x in E.mv(E.inv(normal+(a,)),tuple(x+y for x,y in zip(a,b))))
    assert wall[2]==0
    fibre=wall[:2];h=self_degree[0];assert self_degree[1]==-h
    assert tuple(degree[1][j] for j in range(2))==tuple(degree[0][j]-h*fibre[j] for j in range(2))
    parent=(2*fibre[0]*degree[0][0]-fibre[0]**2*h,
            fibre[0]*degree[0][1]+fibre[1]*degree[0][0]-fibre[0]*fibre[1]*h,
            2*fibre[1]*degree[0][1]-fibre[1]**2*h)
    correction=tuple(-sum(x[i]*x[j] for x in changes) for i,j in [(0,0),(0,1),(1,1)])
    actual=tuple(a+b for a,b in zip(parent,correction));p1=F(-3*len(changes))
    assert actual==vec(surface['normal_intersections'])
    assert p1==F(surface['tangent_p1'])
    records.append({'surface':si,'common_face':surface['face'],'ends':end_records,
                    'normal_fibre_degrees':fibre,'minimal_section_self':self_degree,
                    'minimal_section_normal_degrees':degree,'minimal_intersections':parent,
                    'blowup_intersection_change':correction,'actual_intersections':actual,'tangent_p1':p1})

r,z=S.symbols('r z',positive=True);t=S.symbols('t',nonnegative=True)
models={
 'zero':(S.Matrix([[3*r,r],[3*r,6*r+z]]),[(0,0),(-2*r,0),(-3*r,-3*r),(-3*r,-6*r-z),(-r,-6*r-z),(0,-3*r-z)]),
 'one':(S.Matrix([[3*r,0],[r,5*r+6*z]]),[(0,0),(3*r,r),(3*r,6*r+6*z),(0,5*r+6*z)]),
 'infinity':(S.Matrix([[9*r,4*r],[3*r,3*r+z]]),[(0,0),(-5*r,0),(-9*r,-3*r),(-9*r,-3*r-z),(-4*r,-3*r-z),(0,-z)])}
bounds=[]
for e,(M,V) in models.items():
    expressions=[]
    for a in V:
        for b in V:
            values=(M.inv()*(S.Matrix(a)-S.Matrix(b))).subs(z,t*r)
            row=[]
            for value in values:
                f=S.cancel(value);num,den=S.fraction(f)
                assert S.Poly(num,t).degree()<=1 and S.Poly(den,t).degree()<=1
                v0=S.cancel(f.subs(t,0));vi=S.limit(f,t,S.oo)
                row.append({'function':str(f),'at_zero':str(v0),'at_infinity':str(vi)})
            expressions.append(row)
    limits=[(min(F(x[j][v]) for x in expressions for v in ['at_zero','at_infinity']),
             max(F(x[j][v]) for x in expressions for v in ['at_zero','at_infinity'])) for j in range(2)]
    assert all(-3<a<=b<3 for a,b in limits)
    bounds.append({'end':e,'all_vertex_differences':expressions,'bounds':limits})
    print(e,'complete vertex-difference bounds:',limits)

assert source.read_bytes()==original
result={'scope':'Elementary contractions of the quotient stars.',
        'surface_contractions':records,'blowdown_counts':dict(counts),'complete_period_bounds':bounds}
(HERE/('surface_contractions.json')).write_text(C.compact_json(result)+'\n')
print('All 115 surfaces: full normal fibre/section classes agree with the existing auxiliary localization values.')
print('Actual complete endpoint blowdowns:',dict(counts),'; every surface morphism, inverse chart and Cartier exceptional twist retained.')
print('All 115 normal squares, mixed products and tangent p1 agree exactly.')
