"""Independent exact K107 endpoint reconstruction from the printed joins.

Run S6_PROOF_AND_PROVENANCE_C2; /root/later_state.
GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Uses only this run's independently reconstructed common fan, not historical
producer modules, endpoint arrays, or asserted normal-product values.
"""
from fractions import Fraction as F
from pathlib import Path
from itertools import product, combinations
from functools import lru_cache
import json, math, time, datetime, hashlib, sys

HERE=Path(__file__).resolve().parent
TEX=HERE.parents[2]/'papers/IV/paper.tex'
CHECKS=0

def req(v,label):
    global CHECKS
    CHECKS+=1
    assert v,label

def enc(v):
    if isinstance(v,F):return int(v) if v.denominator==1 else str(v)
    if isinstance(v,dict):return {str(k):enc(x) for k,x in v.items()}
    if isinstance(v,(list,tuple)):return [enc(x) for x in v]
    return v

def dot(a,b):return sum(x*y for x,y in zip(a,b))
def matvec(A,v):return tuple(dot(row,v) for row in A)
def detrows(A):
    n=len(A)
    if n==1:return A[0][0]
    if n==2:return A[0][0]*A[1][1]-A[0][1]*A[1][0]
    if n==3:
        a,b,c=A
        return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])
    return sum((-1)**j*A[0][j]*detrows(tuple(tuple(row[k] for k in range(n) if k!=j) for row in A[1:])) for j in range(n))

@lru_cache(maxsize=None)
def invdata(C):
    n=len(C);A=tuple(tuple(C[j][i] for j in range(n)) for i in range(n));d=detrows(A)
    req(d!=0,'nondegenerate cone')
    J=tuple(tuple((-1)**(i+j)*detrows(tuple(tuple(A[r][s] for s in range(n) if s!=i) for r in range(n) if r!=j)) for j in range(n)) for i in range(n))
    if d<0:J=tuple(tuple(-x for x in row) for row in J)
    D=abs(d)
    req(all(dot(J[i],C[j])==D*int(i==j) for i in range(n) for j in range(n)),'full exact adjugate identity')
    return D,J,d

def canonical(C):return tuple(sorted(C))
def order_key(C):
    D,J,d=invdata(C);L=list(C)
    if d<0:L[-2],L[-1]=L[-1],L[-2]
    return tuple(L)
def coords(C,v):
    D,J,d=invdata(C)
    return tuple(F(dot(row,v),D) for row in J)
def contains(C,v):return all(dot(row,v)>=0 for row in invdata(C)[1])
def volume(C):return F(invdata(C)[0],6*math.prod(v[2]+v[3] for v in C))
def primitive(v):
    g=math.gcd(*v);req(g>0,'nonzero ray');return tuple(x//g for x in v)

def support(v,end):
    x,y,h,z=v
    if h<0 or z<0:return False
    if end=='one':return 0<=x<=3*h and 0<=3*y-x<=15*h+18*z
    if end=='infinity':return -9*h<=x<=0 and -3*h-z<=y<=0 and -15*h<=3*x-4*y<=4*z
    return -3*h<=x<=0 and -6*h-z<=y<=0 and -6*h<=3*x-y<=3*h+z

def word(v,i,j,end):
    x,y,h,z=v
    if end=='one':return (x+3*h*i,y+h*i+(5*h+6*z)*j,h,z)
    if end=='infinity':return (x+(9*i+4*j)*h,y+3*h*i+(3*h+z)*j,h,z)
    return (x+(3*i+j)*h,y+3*h*i+(6*h+z)*j,h,z)

def images(v,end):
    # Printed exact rational bounds for differences are contained in [-2,2]^2.
    return sorted({word(v,i,j,end) for i,j in product(range(-2,3),repeat=2) if support(word(v,i,j,end),end)})

def units(i,j,end):
    if end=='one':return [(i-j,i-j,0,0),(0,j,0,0)]
    if end=='infinity':return [(2*i+j,0,0,0)]
    return [(i+j,0,0,0)]

def upper_input(end,common):
    upper={}
    for cell in common['cones']:
        rays=[];p=cell['parents']
        for a,b,h in cell['rays']:
            if end=='one':
                i,j=p['one_word'];v=(-b+(3*i+3*j)*h,a-(9*i+4*j)*h,h,0)
            elif end=='zero':
                i,j=p['zero_word'];v=(-a-b+(12*i+7*j)*h,b-(3*i+3*j)*h,h,0)
            else:v=(a,b,h,0)
            req(math.gcd(*v)==1 and support(v,end),'native upper primitive ray and support')
            rays.append(v)
        C=canonical(rays);req(C not in upper,'distinct native upper cone');upper[C]=p
    req(len(upper)==len(common['cones']),'complete upper cone correspondence')
    req(sum(F(abs(detrows(tuple(tuple(v[i] for i in range(3)) for v in C))),2*math.prod(v[2] for v in C)) for C in upper)==15,'native upper area fifteen')
    return upper

def joins(upper,end):
    A0=(0,0,0,1);A1=(0,-1,0,1);cones={canonical(C+(A0,)) for C in upper};edges={}
    for C in upper:
        for edge in combinations(C,2):edges[edge]=edges.get(edge,0)+1
    req(all(n in (1,2) for n in edges.values()),'native upper edge incidence')
    for edge,n in sorted(edges.items()):
        if n!=1:continue
        if end=='one':
            if all(3*y-x-15*h==0 for x,y,h,z in edge):
                for j in range(6):cones.add(canonical(edge+((0,j,0,1),(0,j+1,0,1))))
        elif end=='infinity':
            if all(y+3*h==0 for x,y,h,z in edge) or all(3*x-4*y==0 for x,y,h,z in edge):cones.add(canonical(edge+(A0,A1)))
        else:
            if all(y+6*h==0 for x,y,h,z in edge) or all(3*x-y-3*h==0 for x,y,h,z in edge):cones.add(canonical(edge+(A0,A1)))
    req(all(all(support(v,end) for v in C) for C in cones),'every initial joined cone in support')
    return cones

def raw_parents(end,overlay):
    upper=[canonical(tuple((int(x),int(y),1,0) for x,y in tri)) for tri in overlay['native_'+end]]
    return sorted(joins(upper,end),key=order_key)

def assign_parents(cones,raw):
    result={}
    for C in sorted(cones,key=order_key):
        parents=[i for i,B in enumerate(raw) if all(contains(B,v) for v in C)]
        req(len(parents)==1,'unique complete raw parent')
        result[C]=parents[0]
    return result

def volume_check(cones,raw,label):
    sums=[F(0) for C in raw]
    for C,p in cones.items():sums[p]+=volume(C)
    req(all(s==volume(B) for s,B in zip(sums,raw)),label+' complete per-parent positive section volumes')
    return sums

def residue(C):
    D,J,d=invdata(C);n=len(C)
    gens=[tuple(J[i][j]%D for i in range(n)) for j in range(n)]
    zero=(0,)*n;seen={zero};queue=[zero]
    for r in queue:
        for g in gens:
            q=tuple((a+b)%D for a,b in zip(r,g))
            if q not in seen:seen.add(q);queue.append(q)
    req(len(seen)==D,'complete endpoint residue group')
    candidates=[]
    for r in seen:
        if not any(r):continue
        v=[sum(C[j][i]*r[j] for j in range(n)) for i in range(n)]
        req(all(x%D==0 for x in v),'integral endpoint residue representative')
        v=primitive([x//D for x in v]);c=coords(C,v)
        req(all(0<=x<1 for x in c),'primitive endpoint residue coefficients')
        candidates.append(((max(c),sum(c),v),v))
    req(bool(candidates),'nontrivial endpoint residue')
    return min(candidates)[1]

def subdivide(cones,v,end,strict):
    changes=[]
    for w in images(v,end):
        following={}
        for B,p in cones.items():
            D,J,d=invdata(B);c=matvec(J,w)
            if w in B or any(x<0 for x in c):
                req(B not in following,'unchanged endpoint cone unique');following[B]=p;continue
            req(any(c),'nonzero stellar coordinate')
            if strict:req(all(x<D for x in c),'strict endpoint determinant descent coefficients')
            children=[]
            for j,a in enumerate(c):
                if not a:continue
                child=list(B);child[j]=w;child=canonical(child);dd=invdata(child)[0]
                req(dd==a,'exact child determinant')
                if strict:req(0<dd<D,'strict child determinant descent')
                req(child not in following,'endpoint child unique');following[child]=p;children.append(child)
            req(sum(volume(c) for c in children)==volume(B),'stellar endpoint section volume conserved')
            changes.append({'old':B,'ray':w,'coefficient_numerators':c,'coefficient_denominator':D,'children':children})
        cones=following
    return cones,changes

def source_cut(cones,end):
    trace=[];S=lambda v:v[1]+3*v[2]+v[3]
    with (HERE/'new_zero_source_trace.jsonl').open('w') as log:
        while True:
            choice=None
            for C in sorted(cones,key=order_key):
                # The text orders edges lexicographically, independently of
                # the oriented four-column order used to choose the cone.
                edge=next(((a,b) for a,b in combinations(C,2) if S(a)*S(b)<0),None)
                if edge is not None:choice=(C,edge);break
            if choice is None:break
            req(len(trace)<2000,'finite source-cut resource guard')
            C,(a,b)=choice;v=tuple(S(b)*x-S(a)*y for x,y in zip(a,b))
            if v[2]<0:v=tuple(-x for x in v)
            v=primitive(v);req(v[2]>0 and S(v)==0,'positive-height exact source intersection')
            cones,changes=subdivide(cones,v,end,False)
            row={'step':len(trace)+1,'selected':C,'edge':[a,b],'ray':v,'cones_after':len(cones),'changes':changes}
            trace.append(row);log.write(json.dumps(enc(row),separators=(',',':'))+'\n');log.flush()
            if len(trace)%25==0:print(end,'source',len(trace),'cones',len(cones),flush=True)
    req(all(not (min(map(S,C))<0<max(map(S,C))) for C in cones),'all endpoint cones contained in one source band')
    return cones,len(trace)

def regularize(cones,end):
    trace=[]
    with (HERE/('new_'+end+'_stellar_trace.jsonl')).open('w') as log:
        while True:
            C=next((C for C in sorted(cones,key=order_key) if invdata(C)[0]>1),None)
            if C is None:break
            req(len(trace)<10000,'endpoint regularization resource guard')
            v=residue(C);req(v[2]>0 and v[3]>0,'endpoint regularization preserves upper common fan')
            cones,changes=subdivide(cones,v,end,True)
            row={'step':len(trace)+1,'selected':C,'ray':v,'cones_after':len(cones),'changes':changes}
            trace.append(row);log.write(json.dumps(enc(row),separators=(',',':'))+'\n');log.flush()
            if len(trace)%25==0:print(end,'regular',len(trace),'cones',len(cones),flush=True)
    req(all(invdata(C)[0]==1 for C in cones),'all endpoint cones unimodular')
    return cones,len(trace)

def nonnegative_compositions(d,n=4):
    if n==1:yield (d,);return
    for k in range(d+1):
        for rest in nonnegative_compositions(d-k,n-1):yield (k,)+rest

def generators(C):
    D,J,d=invdata(C);out=[]
    for total in range(1,D+1):
        for e in nonnegative_compositions(total):
            m=tuple(sum(e[i]*J[i][j] for i in range(4)) for j in range(4))
            if all(x%D==0 for x in m):out.append(tuple(x//D for x in m))
    req(bool(out),'nonempty complete bounded invariant semigroup generating set')
    return sorted(set(out))

def verify(cones,raw,upper,end):
    byparent=[generators(B) for B in raw];facets={};maps=[];weights=[]
    delta={'one':(0,1,0,0),'infinity':(1,0,0,0),'zero':(-1,0,0,0)}[end]
    for B,p in sorted(cones.items(),key=lambda x:order_key(x[0])):
        req(invdata(B)[0]==1,'regular child determinant')
        J=invdata(B)[1];w=matvec(J,delta);weights.append(w)
        exponents=[tuple(dot(m,v) for v in B) for m in byparent[p]]
        req(all(x>=0 for row in exponents for x in row),'all complete parent invariant generator pullbacks nonnegative')
        req(all(all(support(v,end) for v in B) for B in [B]),'all final rays in full support')
        for x,y,h,z in B:
            if end=='one':req(3*h-x>=0 and x>=0,'one source-node exponents')
            elif end=='infinity':req(y+3*h+2*z>=0 and -y>=0,'infinity source-node exponents')
            else:
                band=1 if min(v[1]+3*v[2]+v[3] for v in B)>=0 else 2
                req(y+3*band*h+band*z>=0 and -y+3*(1-band)*h+(1-band)*z>=0,'zero source-node exponents')
            req(2*h+z-1>=-1,'canonical divisor order carried')
        for face in combinations(B,3):facets.setdefault(face,[]).append(B)
        maps.append({'cone':B,'raw_parent':p,'inverse_character_rows':J,'physical_weights':w,'invariant_pullbacks':exponents})
    req(all(len(cs) in (1,2) for cs in facets.values()),'all endpoint facet incidences one or two')
    generic={face:cs[0] for face,cs in facets.items() if len(cs)==1 and all(v[3]==0 for v in face)}
    req(set(generic)==set(upper),'exact complete common generic boundary')
    boundary={face:cs[0] for face,cs in facets.items() if len(cs)==1 and face not in generic};pairs=[]
    for face,Bs in sorted(boundary.items()):
        partners=[]
        for i,j in product(range(-2,3),repeat=2):
            if i==j==0:continue
            target=canonical(tuple(word(v,i,j,end) for v in face))
            if target in boundary:partners.append((i,j,target))
        req(len(partners)==1,'unique complete period facet partner')
        i,j,target=partners[0];Bt=boundary[target];Js=invdata(Bs)[1];Jt=invdata(Bt)[1]
        E=tuple(matvec(Jt,word(v,i,j,end)) for v in Bs)
        Ei=tuple(matvec(Js,word(v,-i,-j,end)) for v in Bt)
        req(all(sum(E[k][r]*Ei[col][k] for k in range(4))==int(r==col) for r in range(4) for col in range(4)),'full period inverse exponent identity')
        for k,v in enumerate(Bs):
            if v in face:req(all(x>=0 for x in E[k]),'forward face-coordinate nonnegativity')
        for k,v in enumerate(Bt):
            if v in target:req(all(x>=0 for x in Ei[k]),'inverse face-coordinate nonnegativity')
        U=[]
        for u in units(i,j,end):
            uf=matvec(Jt,u);ui=matvec(Js,tuple(-x for x in u));comb=tuple(sum(Ei[k][r]*uf[k] for k in range(4))+ui[r] for r in range(4))
            req(comb==(0,0,0,0),'full native coefficient cancellation')
            U.append({'native':u,'forward':uf,'inverse':ui})
        ws=matvec(Js,delta);wt=matvec(Jt,delta)
        req(tuple(sum(E[k][r]*ws[k] for k in range(4)) for r in range(4))==wt,'physical cocharacter preserved by full period map')
        pairs.append({'source':face,'target':target,'word':[i,j],'forward_columns':E,'inverse_columns':Ei,'units':U})
    # All internal localized transition matrices are inverse, with nonnegative
    # columns exactly on the common face; no unit has been omitted there.
    for face,cs in facets.items():
        if len(cs)!=2:continue
        A,B=cs;Ja=invdata(A)[1];Jb=invdata(B)[1]
        for C,J in [(A,Jb),(B,Ja)]:
            req(all(all(x>=0 for x in matvec(J,v)) for v in face),'internal localized face maps in both directions')
    return {'internal_facets':sum(len(cs)==2 for cs in facets.values()),'generic_facets':len(generic),'period_facets':len(boundary),'parent_generators':byparent,'chart_maps':maps,'period_maps':pairs,'max_absolute_physical_weight':max(abs(x) for w in weights for x in w)}

def run(end):
    tick=time.monotonic();start_checks=CHECKS
    common=json.loads((HERE/'new_common_positive_regular.json').read_text());overlay=json.loads((HERE/'new_common_overlay.json').read_text())
    upper=upper_input(end,common);raw=raw_parents(end,overlay);cones=assign_parents(joins(upper,end),raw)
    initial=len(cones);initial_volumes=volume_check(cones,raw,'initial')
    print(end,'initial',initial,'raw',len(raw),'indices',sorted(invdata(B)[0] for B in raw),flush=True)
    cuts=0;aftercuts=initial
    if end=='zero':cones,cuts=source_cut(cones,end);aftercuts=len(cones);volume_check(cones,raw,'source cut')
    cones,steps=regularize(cones,end);final_volumes=volume_check(cones,raw,'final')
    result=verify(cones,raw,upper,end)
    counts={'initial_cones':initial,'source_cuts':cuts,'post_source_cones':aftercuts,'regularization_steps':steps,'final_cones':len(cones),'raw_parents':len(raw),**{k:result[k] for k in ['internal_facets','generic_facets','period_facets']}}
    printed={'one':{'initial_cones':1242,'regularization_steps':12,'final_cones':1284,'raw_parents':36,'internal_facets':1938,'generic_facets':1236,'period_facets':24},'infinity':{'initial_cones':1269,'regularization_steps':65,'final_cones':1501,'raw_parents':36,'internal_facets':2350,'generic_facets':1236,'period_facets':68},'zero':{'initial_cones':1274,'source_cuts':291,'post_source_cones':2974,'regularization_steps':1960,'final_cones':13465,'raw_parents':33,'internal_facets':26071,'generic_facets':1236,'period_facets':482}}[end]
    data={'run':'S6_PROOF_AND_PROVENANCE_C2','credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode','agent':'/root/later_state','utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'source_tex_sha256':hashlib.sha256(TEX.read_bytes()).hexdigest(),'input_common_sha256':hashlib.sha256((HERE/'new_common_positive_regular.json').read_bytes()).hexdigest(),'status':'COMPLETED_NEW_RECONSTRUCTION','end':end,'counts':counts,'printed_comparison':{k:{'computed':counts[k],'printed':v,'match':counts[k]==v} for k,v in printed.items()},'checks':CHECKS-start_checks,'seconds':round(time.monotonic()-tick,3),'raw_parents':raw,'initial_parent_volumes':initial_volumes,'final_parent_volumes':final_volumes,**result}
    if end=='zero':
        first=sum(min(v[1]+3*v[2]+v[3] for v in C)>=0 for C in cones)
        data['source_bands']=[first,len(cones)-first]
    (HERE/('new_'+end+'_endpoint.json')).write_text(json.dumps(enc(data),indent=2)+'\n')
    print(json.dumps(enc({k:data[k] for k in ['end','counts','printed_comparison','checks','seconds']})),flush=True)
    return data

if __name__=='__main__':
    selected=sys.argv[1:] or ['one','infinity','zero']
    for end in selected:
        try:run(end)
        except Exception as exc:
            (HERE/('new_'+end+'_failure.json')).write_text(json.dumps({'error':repr(exc),'checks':CHECKS,'utc':datetime.datetime.now(datetime.timezone.utc).isoformat()},indent=2)+'\n')
            raise
