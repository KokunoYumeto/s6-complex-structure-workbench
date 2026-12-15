"""New exact reconstruction from IV E150--E151, without the missing producers.

Run S6_PROOF_AND_PROVENANCE_C2. GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Agent /root/later_state. Polygon and character inputs are transcribed from
OZ.9, OP.6, OI.7 and OMF.1--OMF.7. Expected counts are comparisons only.
"""
from fractions import Fraction as F
from pathlib import Path
from itertools import product, combinations
from functools import lru_cache
import math, json, hashlib, datetime, time

HERE=Path(__file__).resolve().parent
TEX=HERE.parents[2]/'papers/IV/paper.tex'
CHECKS=0

def require(ok,label):
    global CHECKS
    CHECKS+=1
    assert ok,label

def point(v): return tuple(F(x) for x in v)
def cross(a,b,c): return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
def area2(poly): return sum(poly[i][0]*poly[(i+1)%len(poly)][1]-poly[(i+1)%len(poly)][0]*poly[i][1] for i in range(len(poly)))
def canonical(poly,remove_collinear=False):
    result=[]
    for p in poly:
        if not result or p!=result[-1]:result.append(p)
    if len(result)>1 and result[0]==result[-1]:result.pop()
    if len(result)<3:return ()
    if area2(result)<0:result.reverse()
    if remove_collinear:
        while len(result)>3:
            at=next((i for i in range(len(result)) if cross(result[i-1],result[i],result[(i+1)%len(result)])==0),None)
            if at is None:break
            result.pop(at)
    if not area2(result):return ()
    i=min(range(len(result)),key=result.__getitem__)
    return tuple(result[i:]+result[:i])

def inside(p,poly):return all(cross(poly[i],poly[(i+1)%len(poly)],p)>=0 for i in range(len(poly)))

def ears(poly):
    poly=list(canonical(poly));answer=[]
    while len(poly)>3:
        candidates=[]
        for i,b in enumerate(poly):
            a,c=poly[i-1],poly[(i+1)%len(poly)]
            if cross(a,b,c)<=0:continue
            tri=(a,b,c)
            if any(inside(p,tri) for j,p in enumerate(poly) if j not in {i,(i-1)%len(poly),(i+1)%len(poly)}):continue
            candidates.append(((b,a,c),i,canonical(tri)))
        require(bool(candidates),'an admissible ear exists')
        _,i,triangle=min(candidates)
        answer.append(triangle);poly.pop(i)
    require(area2(poly)>0,'positive final ear')
    answer.append(canonical(poly))
    return sorted(answer)

def lattice_triangles(vertices):
    poly=canonical([point(v) for v in vertices]);triangles=ears(poly)
    points=[(F(x),F(y)) for x in range(math.ceil(min(p[0] for p in poly)),math.floor(max(p[0] for p in poly))+1)
                         for y in range(math.ceil(min(p[1] for p in poly)),math.floor(max(p[1] for p in poly))+1) if inside((F(x),F(y)),poly)]
    for p in sorted(points):
        following=[]
        for tri in triangles:
            if p in tri or not inside(p,tri):following.append(tri);continue
            for i in range(3):
                t=canonical([tri[i],tri[(i+1)%3],p])
                if t:following.append(t)
        triangles=sorted(set(following))
    require(sum(area2(t) for t in triangles)==area2(poly),'native area preserved')
    require(all(area2(t)==1 for t in triangles),'native triangles unimodular')
    return triangles

def clip(poly,triangle):
    out=list(poly)
    for i,a in enumerate(triangle):
        b=triangle[(i+1)%len(triangle)];result=[]
        if not out:return ()
        for j,s in enumerate(out):
            e=out[(j+1)%len(out)];fs,fe=cross(a,b,s),cross(a,b,e)
            if fs>=0:result.append(s)
            if (fs<0 and fe>0) or (fs>0 and fe<0):
                t=fs/(fs-fe);result.append(tuple(s[k]+t*(e[k]-s[k]) for k in range(2)))
        out=result
    return canonical(out,True)

H=canonical([point(v) for v in [(0,0),(-5,0),(-9,-3),(-4,-3)]])
def minv(v):return ((3*v[0]-4*v[1])/15,(-3*v[0]+9*v[1])/15)
def shift(p,i,j):return (p[0]+9*i+4*j,p[1]+3*i+3*j)
def bbox(poly):return (min(p[0] for p in poly),max(p[0] for p in poly),min(p[1] for p in poly),max(p[1] for p in poly))
def overlap_box(A,B):return max(A[0],B[0])<=min(A[1],B[1]) and max(A[2],B[2])<=min(A[3],B[3])

def translated(triangles):
    answer=[]
    for parent,Q in enumerate(triangles):
        differences=[minv((v[0]-w[0],v[1]-w[1])) for v in H for w in Q]
        ranges=[range(math.ceil(min(t[k] for t in differences)),math.floor(max(t[k] for t in differences))+1) for k in range(2)]
        for i,j in product(*ranges):
            tri=tuple(shift(v,i,j) for v in Q)
            if clip(H,tri):answer.append({'triangle':tri,'box':bbox(tri),'parent':parent,'word':[i,j]})
    return answer

def encode(x):
    if isinstance(x,F):return int(x) if x.denominator==1 else str(x)
    if isinstance(x,dict):return {str(k):encode(v) for k,v in x.items()}
    if isinstance(x,(tuple,list)):return [encode(v) for v in x]
    return x

def primitive_ray(v):
    d=math.lcm(*(x.denominator for x in v));r=[int(x*d) for x in v]+[d];g=math.gcd(*r)
    return tuple(x//g for x in r)

def det3(columns):
    a,b,c=columns
    return a[0]*(b[1]*c[2]-b[2]*c[1])-b[0]*(a[1]*c[2]-a[2]*c[1])+c[0]*(a[1]*b[2]-a[2]*b[1])

def vcross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
@lru_cache(maxsize=None)
def inverse3(C):
    a,b,c=C;d=det3(C)
    require(d!=0,'invertible cone matrix')
    rows=[tuple(F(x,d) for x in v) for v in [vcross(b,c),vcross(c,a),vcross(a,b)]]
    require(all(sum(rows[i][k]*C[j][k] for k in range(3))==int(i==j) for i in range(3) for j in range(3)),'complete inverse identity')
    return tuple(rows)

def mv(M,v):return tuple(sum(M[i][j]*v[j] for j in range(3)) for i in range(3))
def on_columns(M,C):return tuple(mv(M,c) for c in C)
def in_H_ray(v):return inside((F(v[0],v[2]),F(v[1],v[2])),H)
def word_ray(v,i,j):return (v[0]+(9*i+4*j)*v[2],v[1]+(3*i+3*j)*v[2],v[2])

def period_images(v):
    point=(F(v[0],v[2]),F(v[1],v[2]))
    differences=[minv((h[0]-point[0],h[1]-point[1])) for h in H]
    ranges=[range(math.ceil(min(t[k] for t in differences)),math.floor(max(t[k] for t in differences))+1) for k in range(2)]
    return sorted({word_ray(v,i,j) for i,j in product(*ranges) if in_H_ray(word_ray(v,i,j))})

def residue_ray(C):
    D=abs(det3(C));I=inverse3(C)
    gens=[tuple(int(I[i][j]*D)%D for i in range(3)) for j in range(3)]
    seen={(0,0,0)};queue=[(0,0,0)]
    for r in queue:
        for g in gens:
            q=tuple((a+b)%D for a,b in zip(r,g))
            if q not in seen:seen.add(q);queue.append(q)
    require(len(seen)==D,'complete fundamental parallelepiped group')
    candidates=[]
    for r in seen:
        if not any(r):continue
        v0=[sum(C[j][i]*r[j] for j in range(3)) for i in range(3)]
        require(all(a%D==0 for a in v0),'integral parallelepiped representative')
        v0=[a//D for a in v0];g=math.gcd(*v0);v=tuple(a//g for a in v0)
        c=tuple(F(a,D*g) for a in r)
        require(mv(I,v)==c,'primitive residue barycentric coordinates')
        candidates.append(((max(c),sum(c),v[2],v),v))
    require(bool(candidates),'nontrivial residue candidate')
    return min(candidates)[1]

def section_area(C):return F(abs(det3(C)),2*math.prod(v[2] for v in C))

def parent_columns(result,p,kind):
    if kind=='infinity':
        triangle=result['native_infinity'][p['infinity_parent']]
        return tuple(sorted((int(x),int(y),1) for x,y in triangle)),(0,0)
    triangle=result['native_'+kind][p[kind+'_parent']];i,j=p[kind+'_word']
    if kind=='zero':points=[(-x-y,y) for x,y in triangle]
    else:points=[(y,-x) for x,y in triangle]
    return tuple(sorted((int(x)+9*i+4*j,int(y)+3*i+3*j,1) for x,y in points)),(i,j)

def verify_common_maps(cones,result):
    facets={};parent_maps=[];weight_max=0
    for C,p in sorted(cones.items()):
        I=inverse3(C);w=mv(I,(1,0,0));weight_max=max(weight_max,*(abs(x) for x in w))
        require(all(x.denominator==1 for x in w),'integral physical weights')
        for face in combinations(C,2):facets.setdefault(face,[]).append(C)
        arrows=[]
        for kind in ['zero','one','infinity']:
            N,word=parent_columns(result,p,kind);J=inverse3(N);E=on_columns(J,C);Einv=on_columns(I,N)
            require(all(x.denominator==1 and x>=0 for col in E for x in col),'nonnegative integral full parent map')
            require(all(x.denominator==1 for col in Einv for x in col),'integral dense-torus inverse')
            if kind=='infinity':
                units=[(0,0,1)];sign=1
            else:
                i,j=word;units=[(-3*i-2*j,3*i+2*j,0),(2*i+j,0,0)];sign=-1
            full=[]
            for u in units:
                up=tuple(sign*x for x in mv(J,u));ui=tuple(-sign*x for x in mv(I,u))
                require(all(x.denominator==1 for x in up+ui),'integral full coefficient columns')
                # Einv is stored by columns.
                transformed=tuple(sum(Einv[j][i]*up[j] for j in range(3)) for i in range(3))
                require(all(transformed[i]+ui[i]==0 for i in range(3)),'full inverse coefficient cancellation')
                full.append({'source_unit':u,'forward':up,'inverse':ui})
            arrows.append({'end':kind,'parent':N,'word':word,'exponent_columns':E,'inverse_columns':Einv,'units':full})
        parent_maps.append({'cone':C,'physical_weights':w,'arrows':arrows})
    require(all(len(v) in (1,2) for v in facets.values()),'face incidence one or two')
    boundary={face:cs[0] for face,cs in facets.items() if len(cs)==1};periods=[]
    forms=[(lambda v:v[1]+3*v[2],(0,1)),(lambda v:v[1],(0,-1)),
           (lambda v:3*v[0]-4*v[1]+15*v[2],(1,-1)),(lambda v:3*v[0]-4*v[1],(-1,1))]
    for face,C in sorted(boundary.items()):
        matching=[word for form,word in forms if all(form(v)==0 for v in face)]
        require(len(matching)==1,'unique boundary side')
        i,j=matching[0];target=tuple(sorted(word_ray(v,i,j) for v in face))
        require(target in boundary,'exact period partner')
        T=boundary[target];J=inverse3(T);I=inverse3(C)
        E=on_columns(J,tuple(word_ray(v,i,j) for v in C));Ei=on_columns(I,tuple(word_ray(v,-i,-j) for v in T))
        require(all(x.denominator==1 for col in E+Ei for x in col),'integral boundary character and inverse')
        for k,v in enumerate(C):
            if v in face:require(all(x>=0 for x in E[k]),'forward vanishing-coordinate column')
        for k,v in enumerate(T):
            if v in target:require(all(x>=0 for x in Ei[k]),'inverse vanishing-coordinate column')
        units=[(-3*i-2*j,3*i+2*j,0),(2*i+j,0,0)];uc=[]
        for u in units:
            a=mv(J,u);b=mv(I,tuple(-x for x in u));comb=tuple(sum(Ei[k][l]*a[k] for k in range(3))+b[l] for l in range(3))
            require(comb==(0,0,0),'boundary full unit cancellation')
            uc.append({'forward':a,'inverse':b})
        ws=mv(I,(1,0,0));wt=mv(J,(1,0,0));carried=tuple(sum(E[k][l]*ws[k] for k in range(3)) for l in range(3))
        require(carried==wt,'physical circle carried by period map')
        periods.append({'source_face':face,'target_face':target,'word':[i,j],'source_chart':C,'target_chart':T,'exponent_columns':E,'inverse_columns':Ei,'units':uc})
    return {'internal_edges':sum(len(v)==2 for v in facets.values()),'boundary_edges':len(boundary),'parent_maps':parent_maps,'period_maps':periods,'maximum_absolute_physical_weight':weight_max}

def orientation_key(C):
    C=list(C)
    if det3(C)<0:C[-2],C[-1]=C[-1],C[-2]
    return tuple(C)

def regularize(result,positive_order=False):
    cones=dict(zip(result['cones'],result['parents']));trace=[];tick=time.monotonic()
    prefix='new_common_positive' if positive_order else 'new_common'
    log=(HERE/(prefix+'_stellar_trace.jsonl')).open('w')
    try:
        while True:
            C=next((c for c in sorted(cones,key=orientation_key if positive_order else None) if abs(det3(c))>1),None)
            if C is None:break
            require(len(trace)<5000,'explicit computation limit')
            v=residue_ray(C);images=period_images(v);changes=[]
            for w in images:
                following={}
                for B,p in sorted(cones.items()):
                    c=mv(inverse3(B),w)
                    if w in B or any(x<0 for x in c):
                        require(B not in following,'unchanged cone not duplicated');following[B]=p;continue
                    require(all(0<=x<1 for x in c) and any(c),'strictly decreasing simultaneous stellar coefficients')
                    children=[]
                    for j,a in enumerate(c):
                        if not a:continue
                        child=list(B);child[j]=w;child=tuple(sorted(child));dc=abs(det3(child))
                        require(dc==a*abs(det3(B)) and 0<dc<abs(det3(B)),'strict determinant descent')
                        require(child not in following,'stellar child not duplicated');following[child]=p;children.append(child)
                    require(sum(section_area(c) for c in children)==section_area(B),'stellar section area conservation')
                    changes.append({'old':B,'ray':w,'coefficients':c,'children':children})
                cones=following
            step={'step':len(trace)+1,'selected':C,'ray':v,'period_images':images,'changed_cones':len(changes),'cones_after':len(cones),'changes':changes}
            trace.append(step);log.write(json.dumps(encode(step),separators=(',',':'))+'\n');log.flush()
            if len(trace)%25==0:print('stellar',len(trace),'cones',len(cones),flush=True)
        require(all(abs(det3(c))==1 for c in cones),'every final cone unimodular')
        require(sum(section_area(c) for c in cones)==15,'final common area fifteen')
        maps=verify_common_maps(cones,result)
        counts={'periodic_insertions':len(trace),'regular_cones':len(cones),'internal_edges':maps['internal_edges'],'boundary_edges':maps['boundary_edges'],'maximum_height':max(v[2] for C in cones for v in C),'maximum_absolute_physical_weight':maps['maximum_absolute_physical_weight']}
        printed={'periodic_insertions':388,'regular_cones':1236,'internal_edges':1821,'boundary_edges':66,'maximum_height':24,'maximum_absolute_physical_weight':51}
        order='positively oriented sorted-ray cone (last two swapped when determinant is negative)' if positive_order else 'canonical sorted-ray cone'
        data={'run':'S6_PROOF_AND_PROVENANCE_C2','checker':'GPT-6 Astra (OpenAI), ChatGPT Pro mode','agent':'/root/later_state','utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'COMPLETED_NEW_RECONSTRUCTION','counts':counts,'printed_comparison':{k:{'computed':counts[k],'printed':v,'match':counts[k]==v} for k,v in printed.items()},'checks':CHECKS,'seconds':round(time.monotonic()-tick,3),'cone_selection':'Lexicographically least '+order+' of absolute determinant exceeding one. Residue key exactly (max coefficient, sum coefficients, height, primitive ray).','cones':[{'rays':c,'parents':p} for c,p in sorted(cones.items())],**maps}
        (HERE/(prefix+'_regular.json')).write_text(json.dumps(encode(data),indent=2)+'\n')
        print(json.dumps(encode({'counts':counts,'printed_comparison':data['printed_comparison'],'checks':CHECKS,'seconds':data['seconds']})),flush=True)
        return data
    except Exception as e:
        failure={'error':repr(e),'completed_steps':len(trace),'remaining_cones':len(cones),'checks':CHECKS,'last_selected_cone':C if 'C' in locals() else None,'last_ray':v if 'v' in locals() else None}
        (HERE/(prefix+'_failure.json')).write_text(json.dumps(encode(failure),indent=2)+'\n')
        raise
    finally:log.close()

def overlay():
    zero=[]
    for poly in [[(0,0),(-2,0),(-3,-3),(0,-3)],[(-3,-3),(-3,-6),(-1,-6),(0,-3)]]:zero+=lattice_triangles(poly)
    one=lattice_triangles([(0,0),(3,1),(3,6),(0,5)])
    infinity=lattice_triangles([(0,0),(-5,0),(-9,-3),(-4,-3)])
    require([len(zero),len(one),len(infinity)]==[30,30,30],'thirty native triangles each')
    zero_native=zero;one_native=one
    zero=[canonical([(-x-y,y) for x,y in t]) for t in zero]
    one=[canonical([(y,-x) for x,y in t]) for t in one]
    Z=translated(zero);O=translated(one);first=[]
    for h,tri in enumerate(infinity):
        box=bbox(tri)
        for z in Z:
            if not overlap_box(box,z['box']):continue
            poly=clip(tri,z['triangle'])
            if poly:first.append({'poly':poly,'infinity_parent':h,'zero_parent':z['parent'],'zero_word':z['word']})
    require(sum(area2(c['poly']) for c in first)==30,'first overlay area fifteen')
    triple=[]
    for f in first:
        box=bbox(f['poly'])
        for o in O:
            if not overlap_box(box,o['box']):continue
            poly=clip(f['poly'],o['triangle'])
            if poly:triple.append(dict(f,poly=poly,one_parent=o['parent'],one_word=o['word']))
    require(sum(area2(c['poly']) for c in triple)==30,'triple overlay area fifteen')
    vertices={v for c in triple for v in c['poly']};all_vertices=set(vertices)
    for v in sorted(vertices):
        differences=[minv((h[0]-v[0],h[1]-v[1])) for h in H]
        ranges=[range(math.ceil(min(t[k] for t in differences)),math.floor(max(t[k] for t in differences))+1) for k in range(2)]
        for i,j in product(*ranges):
            w=shift(v,i,j)
            if inside(w,H):all_vertices.add(w)
    cones=[];parents=[]
    for cell in triple:
        poly=cell['poly'];boundary=[]
        for j,a in enumerate(poly):
            b=poly[(j+1)%len(poly)];axis=0 if b[0]!=a[0] else 1
            edge=[]
            for v in all_vertices:
                if cross(a,b,v)==0:
                    t=(v[axis]-a[axis])/(b[axis]-a[axis])
                    if 0<=t<1:edge.append((t,v))
            boundary += [v for _,v in sorted(edge)]
        triangles=ears(boundary)
        require(sum(area2(t) for t in triangles)==area2(poly),'compatible cell triangulation area')
        for t in triangles:
            cone=tuple(sorted(primitive_ray(v) for v in t));require(det3(cone)!=0,'nondegenerate primitive cone')
            cones.append(cone);parents.append({k:v for k,v in cell.items() if k!='poly'})
    require(len(set(cones))==len(cones),'distinct common cones')
    counts={'native_triangles':[len(zero),len(one),len(infinity)],'first_intersections':len(first),'triple_intersections':len(triple),'compatible_vertices':len(all_vertices),'initial_cones':len(cones),'maximum_determinant':max(abs(det3(c)) for c in cones)}
    expected={'first_intersections':213,'triple_intersections':304,'compatible_vertices':251,'initial_cones':460,'maximum_determinant':99}
    result={'credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode','agent':'/root/later_state','run':'S6_PROOF_AND_PROVENANCE_C2','utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'source_tex_sha256':hashlib.sha256(TEX.read_bytes()).hexdigest(),'tie_convention':'Ear key is (apex, previous vertex, next vertex), all in lexicographic coordinates; lattice points lexicographic; positive orientation retained. No tuning to expected counts.','counts':counts,'printed_comparison':{k:{'computed':counts[k],'printed':v,'match':counts[k]==v} for k,v in expected.items()},'checks':CHECKS,'native_zero':zero_native,'native_one':one_native,'native_infinity':infinity,'vertices':sorted(all_vertices),'cells':triple,'cones':cones,'parents':parents}
    (HERE/'new_common_overlay.json').write_text(json.dumps(encode(result),indent=2)+'\n')
    print(json.dumps({'counts':counts,'printed_comparison':result['printed_comparison'],'checks':CHECKS}),flush=True)
    return result

if __name__=='__main__':
    import sys
    tick=time.monotonic();result=overlay();regularize(result,positive_order='--positive-order' in sys.argv);print('total_seconds',round(time.monotonic()-tick,3),flush=True)
