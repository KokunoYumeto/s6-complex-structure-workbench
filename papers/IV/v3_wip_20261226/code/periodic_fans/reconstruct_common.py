"""Common fan of the three native polygons, with full integral parent maps.

Program: GPT-6.0 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from __future__ import annotations

from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import reduce, lru_cache
from itertools import combinations, product
from math import gcd, lcm
from pathlib import Path
import json
import sys

OUT = Path(__file__).resolve().parents[2]/'results'/'periodic_fans'


def cross(a, b, c):
    return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])


def twice_area(p):
    return sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(p,p[1:]+p[:1]))


def polygon(p, collinear=False):
    q=[]
    for a in p:
        a=tuple(map(F,a))
        if not q or a!=q[-1]: q.append(a)
    if q and q[0]==q[-1]: q.pop()
    if len(q)<3 or twice_area(q)==0: return ()
    if twice_area(q)<0: q.reverse()
    if not collinear:
        q=[a for i,a in enumerate(q) if cross(q[i-1],a,q[(i+1)%len(q)])]
    k=min(range(len(q)),key=q.__getitem__)
    return tuple(q[k:]+q[:k])


def clip(p,q):
    p=list(p)
    for a,b in zip(q,q[1:]+q[:1]):
        z=[]
        if not p: return ()
        for c,d in zip(p,p[1:]+p[:1]):
            u,v=cross(a,b,c),cross(a,b,d)
            if u>=0: z.append(c)
            if (u<0<v) or (v<0<u):
                t=u/(u-v)
                z.append((c[0]+t*(d[0]-c[0]),c[1]+t*(d[1]-c[1])))
        p=z
    return polygon(p)


def bbox(p):
    return min(x for x,y in p),max(x for x,y in p),min(y for x,y in p),max(y for x,y in p)


def overlap(a,b):
    return a[0]<b[1] and b[0]<a[1] and a[2]<b[3] and b[2]<a[3]


def matvec(A,v):
    return tuple(sum(a*b for a,b in zip(r,v)) for r in A)


def det3(v):
    a,b,c=v
    return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])


@lru_cache(None)
def inverse_columns(v):
    d=det3(v)
    a,b,c=v
    cr=lambda x,y:(x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0])
    return tuple(tuple(F(x,d) for x in r) for r in (cr(b,c),cr(c,a),cr(a,b)))


def ray(p):
    z=lcm(p[0].denominator,p[1].denominator)
    v=(int(p[0]*z),int(p[1]*z),z)
    g=reduce(gcd,v)
    return tuple(x//g for x in v)


def section(v): return F(v[0],v[2]),F(v[1],v[2])


def cone(v):
    v=list(sorted(v))
    d=det3(v)
    assert d
    if d<0: v[-2],v[-1]=v[-1],v[-2]
    return tuple(v)


M=((9,4),(3,3))
MINV=((F(1,5),F(-4,15)),(F(-1,5),F(3,5)))
H=polygon([(0,0),(-5,0),(-9,-3),(-4,-3)])
HZ=polygon([(0,0),(-2,0),(-3,-3),(-3,-6),(-1,-6),(0,-3)])
HO=polygon([(0,0),(3,1),(3,6),(0,5)])
AZ=((-1,-1),(0,1))
AO=((0,1),(-1,0))


def on_segment(p,a,b):
    return cross(a,b,p)==0 and all(min(a[i],b[i])<=p[i]<=max(a[i],b[i]) for i in range(2))


def contains(p,q):
    return all(cross(a,b,q)>=0 for a,b in zip(p,p[1:]+p[:1]))


def ears(p):
    p=list(p); out=[]
    while len(p)>3:
        choices=[]
        for i,b in enumerate(p):
            a,c=p[i-1],p[(i+1)%len(p)]
            if cross(a,b,c)<=0: continue
            other=[q for j,q in enumerate(p) if j not in {(i-1)%len(p),i,(i+1)%len(p)}]
            if any(cross(a,b,q)>=0 and cross(b,c,q)>=0 and cross(c,a,q)>=0 for q in other): continue
            choices.append((b,i,(a,b,c)))
        assert choices
        _,i,t=min(choices);out.append(cone(tuple(ray(q) for q in t)));p.pop(i)
    out.append(cone(tuple(ray(q) for q in p)))
    return out


def integral_triangles(poly):
    """Least ear, followed by all integral points in lexicographic order."""
    fan=set(ears(poly)); history=[]
    box=bbox(poly)
    points=[(F(x),F(y)) for x,y in product(range(int(box[0]),int(box[1])+1),range(int(box[2]),int(box[3])+1)) if contains(poly,(x,y))]
    for p in sorted(points):
        w=(int(p[0]),int(p[1]),1); changes=[]
        for t in sorted(tuple(fan)):
            if w in t: continue
            q=matvec(inverse_columns(t),w)
            if min(q)<0:continue
            fan.remove(t);children=[]
            for i,c in enumerate(q):
                if not c:continue
                child=cone(t[:i]+(w,)+t[i+1:]);fan.add(child);children.append(child)
            changes.append((t,q,children))
        if changes:history.append((w,changes))
    assert all(det3(t)==1 for t in fan)
    assert sum(twice_area(tuple(map(section,t))) for t in fan)==twice_area(poly)
    return [polygon(tuple(map(section,t))) for t in sorted(fan)],history


ZHALVES=[polygon([(0,0),(-2,0),(-3,-3),(0,-3)]),polygon([(-3,-3),(-3,-6),(-1,-6),(0,-3)])]
PZ=[]; parent_history={}
for k,p in enumerate(ZHALVES):
    t,h=integral_triangles(p);PZ.extend(t);parent_history['zero_'+str(k)]=h
PO,parent_history['one']=integral_triangles(HO)
PI,parent_history['infinity']=integral_triangles(H)
P0=[polygon([matvec(AZ,v) for v in p]) for p in PZ]
P1=[polygon([matvec(AO,v) for v in p]) for p in PO]
assert len(P0)==len(P1)==len(PI)==30


def translated(p,i,j):
    return tuple((x+9*i+4*j,y+3*i+3*j) for x,y in p)


def translation_bounds(target,source):
    c=[matvec(MINV,(a[0]-b[0],a[1]-b[1])) for a in target for b in source]
    return tuple((min(v[k] for v in c).__ceil__(),max(v[k] for v in c).__floor__()) for k in range(2))


def relevant(parents):
    out=[];bounds=[]
    for k,p in enumerate(parents):
        (i0,i1),(j0,j1)=translation_bounds(H,p);bounds.append(((i0,i1),(j0,j1)))
        for i,j in product(range(i0,i1+1),range(j0,j1+1)):
            q=polygon(translated(p,i,j))
            if overlap(bbox(q),bbox(H)) and clip(q,H):out.append((k,i,j,q))
    return out,bounds


def overlay():
    z0,b0=relevant(P0);z1,b1=relevant(P1);first=[];second=[]
    for a,p in enumerate(PI):
        for k,i,j,q in z0:
            if not overlap(bbox(p),bbox(q)):continue
            r=clip(p,q)
            if r:first.append((r,a,(k,i,j)))
    for p,a,b in first:
        for k,i,j,q in z1:
            if not overlap(bbox(p),bbox(q)):continue
            r=clip(p,q)
            if r:second.append((r,a,b,(k,i,j)))
    assert len({p for p,*_ in second})==len(second)
    assert sum(twice_area(p) for p,*_ in first)==sum(twice_area(p) for p,*_ in second)==30
    print('Native parents: 30 determinant-one triangles each; complete integral-point insertion histories retained.',flush=True)
    print('Periodic overlay:',len(first),'first cells;',len(second),'triple cells; exact area 15.',flush=True)
    return second,{'zero':b0,'one':b1}


def images_point(p):
    (i0,i1),(j0,j1)=translation_bounds(H,[p])
    return [(i,j,translated([p],i,j)[0]) for i,j in product(range(i0,i1+1),range(j0,j1+1)) if contains(H,translated([p],i,j)[0])]


def close_vertices(cells):
    vertices={v for p,*_ in cells for v in p}
    vertices|={q for p in tuple(vertices) for i,j,q in images_point(p)}
    out=[]
    for p,*owners in cells:
        new=[]
        for a,b in zip(p,p[1:]+p[:1]):
            edge=[v for v in vertices if v!=b and on_segment(v,a,b)]
            edge.sort(key=lambda v:sum((v[i]-a[i])**2 for i in range(2)));new.extend(edge)
        out.append((polygon(new,collinear=True),*owners))
    return out


def fractional(q):return tuple(x-x.__floor__() for x in q)


def candidate(t):
    inv=inverse_columns(t);generators=[fractional(tuple(inv[i][j] for i in range(3))) for j in range(3)]
    zero=(F(0),)*3;seen={zero};todo=[zero]
    while todo:
        x=todo.pop()
        for g in generators:
            y=fractional(tuple(a+b for a,b in zip(x,g)))
            if y not in seen:seen.add(y);todo.append(y)
    assert len(seen)==det3(t)
    choices=[]
    for q in seen-{zero}:
        v=tuple(sum(q[j]*t[j][i] for j in range(3)) for i in range(3))
        assert all(x.denominator==1 for x in v)
        g=reduce(gcd,map(int,v));v=tuple(int(x)//abs(g) for x in v)
        q=matvec(inv,v);choices.append((max(q),sum(q),v[2],v,q))
    return min(choices)[-2:]


def refine(fan):
    history=[]
    while True:
        bad=next((t for t in sorted(fan) if det3(t)>1),None)
        if bad is None:break
        w,q=candidate(bad);images=[(w[0]+(9*i+4*j)*w[2],w[1]+(3*i+3*j)*w[2],w[2]) for i,j,p in images_point(section(w))]
        changes=[]
        for v in sorted(images):
            for t in sorted(tuple(fan)):
                if v in t:continue
                c=matvec(inverse_columns(t),v)
                if min(c)<0:continue
                assert max(c)<1,(t,v,c)
                owners=fan.pop(t);children=[]
                for i,a in enumerate(c):
                    if not a:continue
                    child=cone(t[:i]+(v,)+t[i+1:]);assert 0<det3(child)<det3(t)
                    assert child not in fan;fan[child]=owners;children.append(child)
                changes.append((t,c,children))
        assert changes;history.append({'chosen':bad,'ray':w,'coordinates':q,'images':images,'changes':changes})
        if len(history)%100==0: print('Regularization stage',len(history),'current cones',len(fan),flush=True)
    return fan,history


def validate(fan):
    facets=Counter(tuple(sorted(f)) for t in fan for f in combinations(t,2))
    assert set(facets.values())<={1,2}
    assert sum(twice_area(tuple(map(section,t))) for t in fan)==30
    boundary={f for f,n in facets.items() if n==1};pairs=[]
    for f in sorted(boundary):
        p=section(f[0]);matches=[]
        for i,j,q in images_point(p):
            if (i,j)==(0,0):continue
            target=tuple(sorted((v[0]+(9*i+4*j)*v[2],v[1]+(3*i+3*j)*v[2],v[2]) for v in f))
            if target in boundary:matches.append((i,j,target))
        assert len(matches)==1,(f,matches);pairs.append((f,matches[0]))
    records=[]
    for t,(a,(k0,i0,j0),(k1,i1,j1)) in sorted(fan.items()):
        maps=[]
        for end,parent,units in [
            ('zero',tuple(ray(p) for p in translated(P0[k0],i0,j0)),{'p':(-3*i0-2*j0,3*i0+2*j0,0),'f0':(2*i0+j0,0,0)}),
            ('one',tuple(ray(p) for p in translated(P1[k1],i1,j1)),{'p':(-3*i1-2*j1,3*i1+2*j1,0),'f0':(2*i1+j1,0,0)}),
            ('infinity',tuple(ray(p) for p in PI[a]),{'p':(0,0,-1)})]:
            inv=inverse_columns(parent);E=tuple(tuple(matvec(inv,v)[i] for v in t) for i in range(3))
            assert all(x>=0 and x.denominator==1 for row in E for x in row)
            U={k:tuple(-x for x in matvec(inv,v)) for k,v in units.items()}
            assert all(x.denominator==1 for v in U.values() for x in v)
            maps.append({'end':end,'parent':parent,'monomial_rows':E,'input_units':units,'coordinate_units':U,'inverse_rows':inv})
        records.append({'cone':t,'owners':(a,(k0,i0,j0),(k1,i1,j1)),'inverse':inverse_columns(t),'weights':matvec(inverse_columns(t),(1,0,0)),'parents':maps})
    print('Common regular fan:',len(fan),'cones;',sum(v==2 for v in facets.values()),'internal edges;',len(boundary),'fully paired boundary edges.',flush=True)
    print('Full parent maps:',3*len(fan),'nonnegative integral matrices, complete p/f0 columns and inverse character rows.',flush=True)
    return {'charts':records,'boundary_pairings':pairs,'facets':sorted(facets.items())}


def encode(v):
    if isinstance(v,F):return v.numerator if v.denominator==1 else str(v)
    if isinstance(v,dict):return {k:encode(x) for k,x in v.items()}
    if isinstance(v,(list,tuple)):return [encode(x) for x in v]
    return v


def compact_json(v,indent=0):
    pad=' '*indent
    if isinstance(v,dict):
        return pad+'{\n'+',\n'.join(pad+'  '+json.dumps(k)+': '+compact_json(x,indent+2).lstrip() for k,x in v.items())+'\n'+pad+'}'
    if isinstance(v,list):
        return pad+'[\n'+',\n'.join(pad+'  '+json.dumps(encode(x),separators=(',',':')) for x in v)+'\n'+pad+']'
    return pad+json.dumps(encode(v),separators=(',',':'))


def main():
    cells,bounds=overlay();cells=close_vertices(cells)
    fan={t:owners for p,*owners in cells for t in ears(p)}
    assert len(fan)==sum(len(p)-2 for p,*_ in cells)
    initial=sorted(fan.items());print('Closed overlay triangulation:',len(fan),'cones; maximum determinant',max(det3(t) for t in fan),flush=True)
    fan,history=refine(fan);data=validate(fan)
    result={'scope':'Common fan and its three parent maps.',
            'period_matrix':M,'inverse_period':MINV,'fundamental_polygon':H,
            'zero_native':PZ,'one_native':PO,'infinity_native':PI,
            'parent_insertion_histories':parent_history,'translation_bounds':bounds,
            'overlay':cells,'initial':initial,'refinements':history,'regular':data}
    (OUT/('common_reconstruction.json')).write_text(compact_json(result)+'\n')
    print('Saved every input, choice, refinement, chart and full parent morphism.',flush=True)


if __name__=='__main__':main()


