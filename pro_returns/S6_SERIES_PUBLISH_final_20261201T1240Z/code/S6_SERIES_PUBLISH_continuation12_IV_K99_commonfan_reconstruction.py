#!/usr/bin/env python3
"""Exposed reconstruction of K99's printed common-fan construction.

GPT-6.0 Astra (OpenAI), ChatGPT Pro mode, continuation 12.
This is new source-based evidence, not an execution of the unavailable
historical programs or a fresh proof-unexposed check.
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

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "agents/continuation12_IV_K99_text"
PREFIX = "S6_SERIES_PUBLISH_IV_K99_"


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


def translated(p,i,j):
    return tuple((x+5*i+j,y+i+2*j) for x,y in p)


H=polygon([(0,0),(-4,0),(-5,-1),(-5,-2),(-1,-2),(0,-1)])
A0=((-4,-3),(1,1))
A1=((-1,1),(1,0))
P0=[]
for k in range(-9,0):
    for p in [((-1,k),(0,k),(-1,k+1)),((0,k),(-1,k+1),(0,k+1))]:
        P0.append(polygon([matvec(A0,v) for v in p]))
P1=[]
for i,k in product(range(3),repeat=2):
    for p in [((i+1,k+1),(i+1,k),(i,0)),((i+1,3),(i,k+1),(i,k))]:
        P1.append(polygon([matvec(A1,v) for v in p]))
PI=[]
for i,j in product(range(-6,1),range(-3,1)):
    for p in [((i,j),(i+1,j),(i+1,j+1)),((i,j),(i+1,j+1),(i,j+1))]:
        p=polygon(p)
        if all(all(cross(a,b,c)>=0 for a,b in zip(H,H[1:]+H[:1])) for c in p): PI.append(p)
assert len(P0)==len(P1)==len(PI)==18
assert twice_area(H)==18


def relevant(parents):
    out=[]
    for k,p in enumerate(parents):
        # M^{-1}(H-p) bounds every translate meeting the closed hexagon.
        coefficients=[((2*(x-u)-(y-v))/9,(-(x-u)+5*(y-v))/9) for x,y in H for u,v in p]
        imin=min(x for x,y in coefficients).__floor__()-1
        imax=max(x for x,y in coefficients).__ceil__()+1
        jmin=min(y for x,y in coefficients).__floor__()-1
        jmax=max(y for x,y in coefficients).__ceil__()+1
        for i,j in product(range(imin,imax+1),range(jmin,jmax+1)):
            t=polygon(translated(p,i,j))
            if overlap(bbox(t),bbox(H)) and clip(t,H): out.append((k,i,j,t))
    return out


def overlay():
    z0,z1=relevant(P0),relevant(P1)
    first=[]
    for a,p in enumerate(PI):
        for k,i,j,q in z0:
            if not overlap(bbox(p),bbox(q)): continue
            r=clip(p,q)
            if r: first.append((r,a,(k,i,j)))
    second=[]
    for p,a,b in first:
        for k,i,j,q in z1:
            if not overlap(bbox(p),bbox(q)): continue
            r=clip(p,q)
            if r: second.append((r,a,b,(k,i,j)))
    assert len({p for p,*rest in second})==len(second)
    assert sum(twice_area(p) for p,*rest in first)==18
    assert sum(twice_area(p) for p,*rest in second)==18
    print(f"Overlay: {len(first)} first polygons; {len(second)} triple polygons; area 9.")
    return second


def on_segment(p,a,b):
    return cross(a,b,p)==0 and min(a[0],b[0])<=p[0]<=max(a[0],b[0]) and min(a[1],b[1])<=p[1]<=max(a[1],b[1])


def close_vertices(cells):
    vertices={v for p,*rest in cells for v in p}
    # Every period translate of a polygon vertex that lies in H is included.
    vertices|={q for p in tuple(vertices) for i,j in product(range(-2,3),repeat=2)
               for q in [translated((p,),i,j)[0]]
               if all(cross(a,b,q)>=0 for a,b in zip(H,H[1:]+H[:1]))}
    closed=[]
    for p,*parents in cells:
        q=[]
        for a,b in zip(p,p[1:]+p[:1]):
            points=[v for v in vertices if v!=b and on_segment(v,a,b)]
            points.sort(key=lambda v:(v[0]-a[0])**2+(v[1]-a[1])**2)
            q.extend(points)
        closed.append((polygon(q,collinear=True),*parents))
    return closed


def triangulate(p):
    # Every closed polygon here has three or four vertices, no collinear edge.
    # The least vertex is the root of the fan triangulation.
    assert all(cross(p[i-1],p[i],p[(i+1)%len(p)])>0 for i in range(len(p)))
    return [cone([ray(p[0]),ray(p[i]),ray(p[i+1])]) for i in range(1,len(p)-1)]


def fractional(q): return tuple(x-x.__floor__() for x in q)


def candidate(v):
    I=inverse_columns(v)
    generators=[fractional(tuple(I[i][j] for i in range(3))) for j in range(3)]
    zero=(F(0),)*3
    known={zero}; todo=[zero]
    while todo:
        x=todo.pop()
        for g in generators:
            y=fractional(tuple(a+b for a,b in zip(x,g)))
            if y not in known: known.add(y); todo.append(y)
    assert len(known)==det3(v)
    choices=[]
    for q in known-{zero}:
        w=tuple(sum(q[j]*v[j][i] for j in range(3)) for i in range(3))
        assert all(x.denominator==1 for x in w)
        w=tuple(map(int,w)); g=reduce(gcd,w); w=tuple(x//g for x in w)
        q=matvec(I,w)
        choices.append((max(q),sum(q),w[2],w))
    return min(choices)[-1]


def periodic_rays(v):
    p=section(v)
    out=set()
    for i,j in product(range(-2,3),repeat=2):
        q=translated((p,),i,j)[0]
        if all(cross(a,b,q)>=0 for a,b in zip(H,H[1:]+H[:1])):
            out.add((v[0]+v[2]*(5*i+j),v[1]+v[2]*(i+2*j),v[2]))
    return sorted(out)


def refine(triangles):
    cones={t:parents for t,parents in triangles}
    history=[]
    while True:
        bad=next((t for t in sorted(cones) if det3(t)>1),None)
        if bad is None: break
        w=candidate(bad)
        images=periodic_rays(w)
        changed=[]
        for image in images:
            for t in sorted(tuple(cones)):
                if image in t: continue
                q=matvec(inverse_columns(t),image)
                if min(q)<0: continue
                assert max(q)<1,(t,image,q)
                parents=cones.pop(t)
                children=[]
                for i in range(3):
                    if not q[i]: continue
                    child=cone(t[:i]+(image,)+t[i+1:])
                    assert 0<det3(child)<det3(t)
                    assert det3(child)==q[i]*det3(t)
                    assert child not in cones
                    cones[child]=parents; children.append(child)
                changed.append((t,q,children))
        assert changed
        history.append({"chosen_cone":bad,"ray":w,"images":images,"subdivisions":changed})
    print(f"Regularization: {len(history)} periodic insertions; {len(cones)} determinant-one cones.")
    return sorted(cones.items()),history


def validate_regular(cones):
    faces=Counter(tuple(sorted(face)) for t,parents in cones for face in combinations(t,2))
    assert set(faces.values())<={1,2}
    interior=sum(n==2 for n in faces.values()); boundary=sum(n==1 for n in faces.values())
    assert sum(twice_area(tuple(map(section,t))) for t,parents in cones)==18
    heights={r[2] for t,parents in cones for r in t}
    weights=[matvec(inverse_columns(t),(1,0,0)) for t,parents in cones]
    assert all(sum(w_i*r[2] for w_i,r in zip(w,t))==0 for (t,_),w in zip(cones,weights))
    assert all(3*r[2]+r[1]>=0 and -r[1]>=0 for t,parents in cones for r in t)
    print(f"Regular incidence: {interior} interior edges; {boundary} boundary edges; heights {min(heights)} through {max(heights)}; maximum physical weight {max(abs(x) for w in weights for x in w)}.")
    return {"interior_edges":interior,"boundary_edges":boundary,"heights":sorted(heights),"weights":weights}


def parent_maps(cones):
    out=[]
    for t,parents in cones:
        a,(k0,i0,j0),(k1,i1,j1)=parents
        native0=P0[k0]; native1=P1[k1]
        par0=tuple(ray(p) for p in translated(native0,i0,j0))
        par1=tuple(ray(p) for p in translated(native1,i1,j1))
        pari=tuple(ray(p) for p in PI[a])
        maps=[]
        for parent,units,sign in [(par0,((-6-3*i0-3*j0,i0+j0,0),(-2*i0-j0,0,0)),-1),
                                  (par1,((-6-3*i1-3*j1,i1+j1,0),(-2*i1-j1,0,0)),-1),
                                  (pari,((0,0,1),),1)]:
            I=inverse_columns(parent)
            E=tuple(tuple(matvec(I,v)[r] for v in t) for r in range(3))
            assert all(x>=0 and x.denominator==1 for row in E for x in row)
            U=tuple(tuple(sign*x for x in matvec(I,u)) for u in units)
            assert all(x.denominator==1 for row in U for x in row)
            maps.append({"parent_columns":parent,"monomial_rows":E,
                         "parent_coordinate_unit_columns":U,"input_character_unit_columns":units,
                         "inverse_character_rows":I,"unit_sign":sign})
        out.append(maps)
    print(f"Parent morphisms: all {3*len(cones)} nonnegative integral exponent matrices and full p/b height-unit vectors verified.")
    return out


def translate_ray(v,i,j): return (v[0]+(5*i+j)*v[2],v[1]+(i+2*j)*v[2],v[2])


def canonical_face(face):
    bx=sum(F(v[0],v[2]) for v in face)/len(face)
    by=sum(F(v[1],v[2]) for v in face)/len(face)
    i=-((2*bx-by)/9).__floor__()
    j=-((-bx+5*by)/9).__floor__()
    return tuple(sorted(translate_ray(v,i,j) for v in face)),(i,j)


def generic_normals(cones):
    sections=[]; surfaces=defaultdict(list); curves=[]
    totals=[F(0),F(0)]
    for index,(t,parents) in enumerate(cones):
        a,(k0,i0,j0),(k1,i1,j1)=parents
        I=inverse_columns(t)
        d0=(-6-3*i0-3*j0,i0+j0,0)
        d1=(4*(2*i1+j1),0,0)
        di=(0,0,1)
        orders=[matvec(I,d) for d in (d0,d1,di)]
        deg=tuple(-sum(a[i] for a in orders) for i in range(3))
        assert all(d.denominator==1 for d in deg)
        w=matvec(I,(1,0,0)); aux=matvec(I,(0,1,0))
        heights=tuple(v[2] for v in t)
        assert sum(h*d for h,d in zip(heights,deg))==-1
        assert sum((2*h-1)*d for h,d in zip(heights,deg))==-2-sum(deg)
        rec={"index":index,"cone":t,"parents":parents,"lower_exponents":[d0,d1,di],
             "coordinate_orders":orders,"degrees":deg,"weights":w,"auxiliary_weights":aux}
        sections.append(rec)
        nz=[i for i,x in enumerate(w) if x]
        assert len(nz) in [2,3]
        if len(nz)==3:
            pw=w[0]*w[1]*w[2]; sw=sum(x*x for x in w); ad=sum(d/x for d,x in zip(deg,w))
            pair=(ad/pw,(sw*ad-2*sum(x*d for x,d in zip(w,deg)))/pw)
            curves.append({**rec,"physical_pair":pair})
            totals=[a+b for a,b in zip(totals,pair)]
        else:
            key,period=canonical_face(tuple(t[i] for i in nz))
            surfaces[key].append((rec,period))
    assert all(len(v)==2 for v in surfaces.values()),Counter(map(len,surfaces.values()))
    print(f"Generic normal clutches: {len(sections)} full three-end maps and adjunction identities; {len(curves)} curves with physical pair {tuple(totals)}; {len(surfaces)} two-chart physical surface faces.")
    surface_records=[]; stotal=[F(0),F(0)]; blowup_counts=Counter()
    for face,occurrences in sorted(surfaces.items()):
        info=[]
        for rec,period in occurrences:
            w=rec['weights']; deg=rec['degrees']
            minus=next(i for i,x in enumerate(w) if x<0)
            plus=next(i for i,x in enumerate(w) if x>0)
            zero=next(i for i,x in enumerate(w) if not x)
            rays=tuple(translate_ray(v,*period) for v in rec['cone'])
            info.append({"section_index":rec['index'],"period":period,"rays":rays,
                         "normal_rays":(rays[minus],rays[plus]),"fibre_ray":rays[zero],
                         "self_intersection":deg[zero],"normal_degrees":(deg[minus],deg[plus]),
                         "weights":(w[minus],w[plus]),"auxiliary_normal_weights":(rec['auxiliary_weights'][minus],rec['auxiliary_weights'][plus]),
                         "auxiliary_fibre_weight":rec['auxiliary_weights'][zero]})
        f0,f1=info
        assert f0['normal_rays']==f1['normal_rays']
        assert f0['weights']==f1['weights']
        B=f0['normal_rays']+(f0['fibre_ray'],)
        co=matvec(inverse_columns(B),f1['fibre_ray'])
        assert co[2]==-1
        fd=(-co[0],-co[1])
        s0,s1=f0['self_intersection'],f1['self_intersection']
        q0,q1=f0['normal_degrees'],f1['normal_degrees']
        blowups=-(s0+s1)
        assert blowups in [0,1],(face,s0,s1)
        blowup_counts[int(blowups)]+=1
        # This algebraic intersection evaluation is released only after the
        # native two-/three-cone stars and their actual blowdown maps are checked.
        ce=tuple(q0[i]-s0*fd[i]-q1[i] for i in range(2))
        if not blowups: assert ce==(0,0)
        C=tuple(tuple(q0[i]*fd[j]+q0[j]*fd[i]-s0*fd[i]*fd[j]-blowups*ce[i]*ce[j] for j in range(2)) for i in range(2))
        w0,w1=f0['weights']; pw=w0*w1; sw=w0*w0+w1*w1
        Bf=C[0][0]/w0**2+C[0][1]/pw+C[1][1]/w1**2
        p1=-3*blowups
        pair=(-Bf/pw,-(p1-C[0][0]-C[1][1]-2*(w0/w1+w1/w0)*C[0][1]+sw*Bf)/pw)
        stotal=[a+b for a,b in zip(stotal,pair)]
        surface_records.append({"face":face,"sections":info,"fibre_normal_degrees":fd,
                                "predicted_blowups":blowups,"exceptional_normal_degrees":ce,
                                "normal_intersections":C,"tangent_p1":p1,"physical_pair":pair})
    print(f"Surface intersection algebra pending native-star verification: {dict(blowup_counts)} blowup distribution; physical pair {tuple(stotal)}.")
    return {"sections":sections,"curves":curves,"surfaces":surface_records,
            "curve_pair":totals,"surface_pair_pending_geometry":stotal}


def det4(v):
    return sum((-1)**i*v[0][i]*det3(tuple(tuple(r[j] for j in range(4) if j!=i) for r in v[1:])) for i in range(4))


def cone4(v):
    v=list(sorted(v)); d=det4(v)
    assert d
    if d<0: v[-2],v[-1]=v[-1],v[-2]
    return tuple(v)


@lru_cache(None)
def inv4(v):
    # Input consists of columns, output of rows.
    A=[[F(v[j][i]) for j in range(4)]+[F(i==j) for j in range(4)] for i in range(4)]
    for k in range(4):
        p=next(i for i in range(k,4) if A[i][k])
        A[k],A[p]=A[p],A[k]
        q=A[k][k]; A[k]=[x/q for x in A[k]]
        for i in range(4):
            if i==k: continue
            q=A[i][k]; A[i]=[x-q*y for x,y in zip(A[i],A[k])]
    return tuple(tuple(r[4:]) for r in A)


def upper_native(t,parents,end):
    a,(k0,i0,j0),(k1,i1,j1)=parents
    if end=='infinity': return tuple(v+(0,) for v in t)
    i,j=(i0,j0) if end=='zero' else (i1,j1)
    out=[]
    for x,y,h in t:
        x,y=x-(5*i+j)*h,y-(i+2*j)*h
        out.append((-x-3*y,x+4*y,h,0) if end=='zero' else (y,x+y,h,0))
    return tuple(out)


def native_period(v,end,i,j):
    x,y,h,t=v
    if end=='zero': return x+i*h,y+j*(9*h+t),h,t
    if end=='one': return x+(3*i-j)*h,y+j*(3*h+4*t),h,t
    return x+(5*i+j)*h,y+(i+2*j)*h+j*t,h,t


def native_unit_columns(end,i,j):
    if end=='zero': return {"b":(-i-6*j,i+6*j,0,0)}
    if end=='one': return {"p":(i,-2*i,0,0),"c":(0,j,0,0)}
    return {"f":(2*i+j,0,0,0)}


def native_corners(cones):
    A=(0,0,0,1); B=(0,-1,0,1)
    corners={}
    for end in ['zero','one','infinity']:
        uppers=[upper_native(t,p,end) for t,p in cones]
        assert len({tuple(sorted(t)) for t in uppers})==len(cones)
        charts=[{"cone":cone4(t+(A,)),"generic_index":i,"upper":True} for i,t in enumerate(uppers)]
        faces={tuple(sorted(e)) for t in uppers for e in combinations(t,2)}
        lower=[]
        if end=='zero':
            edges=sorted(e for e in faces if all(v[1]==-9*v[2] for v in e))
            lower=[cone4(e+(A,B)) for e in edges]
        elif end=='infinity':
            edges=sorted(e for e in faces if all(v[1]==-2*v[2] for v in e) or all(v[0]-v[1]==v[2] for v in e))
            lower=[cone4(e+(A,B)) for e in edges]
        else:
            edges=sorted(e for e in faces if all(v[1]==3*v[2] for v in e))
            lower=[cone4(e+((0,k,0,1),(0,k+1,0,1))) for e in edges for k in range(4)]
        charts.extend({"cone":t,"generic_index":None,"upper":False} for t in lower)
        assert len({tuple(sorted(r['cone'])) for r in charts})==len(charts)
        assert all(det4(r['cone'])==1 for r in charts)
        # Rebuild every original native parent, without reading any generated file.
        if end=='zero':
            orig_upper=[tuple((-v[0]-3*v[1],v[0]+4*v[1],1,0) for v in p) for p in P0]
            parents=[cone4(t+(A,)) for t in orig_upper]+[cone4((A,B,(-1,-9,1,0),(0,-9,1,0)))]
        elif end=='infinity':
            parents=[cone4(tuple((x,y,1,0) for x,y in p)+(A,)) for p in PI]
            parents += [cone4((A,B,(j,-2,1,0),(j+1,-2,1,0))) for j in range(-5,-1)]
            parents += [cone4((A,B,(-1,-2,1,0),(0,-1,1,0)))]
        else:
            orig_upper=[tuple((v[1],v[0]+v[1],1,0) for v in p) for p in P1]
            parents=[cone4(t+(A,)) for t in orig_upper]
            parents += [cone4(((i,3,1,0),(i+1,3,1,0),(0,k,0,1),(0,k+1,0,1))) for i in range(3) for k in range(4)]
        volume=lambda t:F(abs(det4(t)),6*reduce(lambda a,b:a*b,(v[2]+v[3] for v in t),1))
        volumes=defaultdict(F)
        delta={'zero':(-1,1,0,0),'one':(0,1,0,0),'infinity':(1,0,0,0)}[end]
        for r in charts:
            t=r['cone']; matches=[]
            for k,p in enumerate(parents):
                E=tuple(tuple(matvec(inv4(p),v)[i] for v in t) for i in range(4))
                if all(x>=0 for row in E for x in row): matches.append((k,E))
            assert len(matches)==1,(end,t,matches)
            k,E=matches[0]
            assert all(x.denominator==1 for row in E for x in row)
            # The parent-coordinate map is an isomorphism after the native
            # height P (R at infinity) is inverted. Its literal inverse may
            # use negative exponents only in parent coordinates dividing it.
            Ecols=tuple(tuple(E[a][b] for a in range(4)) for b in range(4))
            Einv=inv4(Ecols)
            assert all(x.denominator==1 for row in Einv for x in row)
            assert all(Einv[a][b]>=0 or parents[k][b][2]>0 for a,b in product(range(4),repeat=2))
            r.update(parent_index=k,parent_coordinate_rows=E,inverse_character_rows=inv4(t),
                     parent_coordinate_inverse_rows=Einv,parent_inverted_indices=tuple(i for i,v in enumerate(parents[k]) if v[2]>0),
                     physical_weights=matvec(inv4(t),delta),canonical_orders=tuple(2*v[2]+v[3]-1 for v in t))
            gi=r['generic_index']
            if gi is None:
                upper_rays={v for v in t if v[3]==0}
                gi=next(i for i,up in enumerate(uppers) if upper_rays<=set(up))
            _,(k0,i0,j0),(k1,i1,j1)=cones[gi][1]
            if end=='zero':
                Frows=((-4,-3,5*i0+j0,-6-3*i0-3*j0),(1,1,i0+2*j0,i0+j0),(0,0,1,0),(0,0,0,1))
                coeff={"b":(-2*i0-j0,0,0,0)}
            elif end=='one':
                Frows=((-1,1,5*i1+j1,4*(2*i1+j1)),(1,0,i1+2*j1,0),(0,0,1,0),(0,0,0,1))
                coeff={"p":(-6-3*i1-3*j1,i1+j1,0,0),"c":(2*i1+j1,0,0,0)}
            else:
                Frows=((1,0,0,0),(0,1,0,0),(0,0,1,1),(0,0,0,-1));coeff={}
            Fcols=tuple(zip(*Frows)); Finv=inv4(Fcols)
            assert abs(det4(Fcols))==1
            assert all(matvec(Finv,matvec(Frows,v))==v for v in t)
            r.update(common_reference_generic_index=gi,full_common_character_rows=Frows,
                     full_common_chart_rows=tuple(tuple(matvec(Frows,v)[a] for v in t) for a in range(4)),
                     full_common_unit_columns=coeff,native_inverse_character_rows=Finv,
                     native_inverse_unit_columns={name:tuple(-x for x in matvec(Finv,u)) for name,u in coeff.items()},
                     common_fourth_character='v' if end=='one' else 'p')
            volumes[k]+=volume(t)
            if end=='infinity': assert all(v[1]+3*v[2]+2*v[3]>=0 and -v[1]>=0 for v in t)
            if end=='one': assert all(v[0]>=0 and 3*v[2]-v[0]>=0 for v in t)
        assert all(volumes[k]==volume(p) for k,p in enumerate(parents))
        incidence=defaultdict(list)
        for i,r in enumerate(charts):
            for face in combinations(r['cone'],3): incidence[tuple(sorted(face))].append(i)
        assert all(len(v) in [1,2] for v in incidence.values())
        boundary={f:v[0] for f,v in incidence.items() if len(v)==1}
        generic={f for f in boundary if all(v[3]==0 for v in f)}
        other=set(boundary)-generic
        assert len(generic)==len(cones)
        pairings=[]
        for face in sorted(other):
            matches=[]
            for i,j in product(range(-1,2),repeat=2):
                if (i,j)==(0,0):continue
                target=tuple(sorted(native_period(v,end,i,j) for v in face))
                if target in other: matches.append((i,j,target))
            assert len(matches)==1,(end,face,matches)
            i,j,target=matches[0]; cs=charts[boundary[face]]['cone']; ct=charts[boundary[target]]['cone']
            E=tuple(tuple(matvec(inv4(ct),native_period(v,end,i,j))[a] for v in cs) for a in range(4))
            U={name:matvec(inv4(ct),u) for name,u in native_unit_columns(end,i,j).items()}
            Ecols=tuple(zip(*E)); Einv=inv4(Ecols)
            Uinv={name:tuple(-x for x in matvec(Einv,u)) for name,u in U.items()}
            assert all(x.denominator==1 for row in E for x in row)
            for b,v in enumerate(cs):
                if v in face: assert all(E[a][b]>=0 for a in range(4))
            back=tuple(native_period(native_period(v,end,i,j),end,-i,-j) for v in cs)
            assert back==cs
            pairings.append({"source_face":face,"target_face":target,"period":(i,j),
                             "source_chart":boundary[face],"target_chart":boundary[target],
                             "coordinate_rows":E,"unit_columns":U,"inverse_period":(-i,-j),
                             "inverse_coordinate_rows":Einv,"inverse_unit_columns":Uinv})
        points=[]
        for index,r in enumerate(charts):
            w=r['physical_weights']
            if not r['upper']: assert sum(x!=0 for x in w) in [2,4]
            if all(w):
                pw=reduce(lambda a,b:a*b,w,F(1)); pair=(-1/pw,-sum(x*x for x in w)/pw)
                points.append({"chart":index,"weights":w,"physical_pair":pair})
        pointpair=tuple(sum(p['physical_pair'][i] for p in points) for i in range(2))
        print(f"{end.capitalize()} corner: {len(charts)} regular charts; {len(parents)} exact parent volumes; {sum(len(v)==2 for v in incidence.values())} interior facets; {len(boundary)} boundary facets; {len(pairings)} full paired non-generic faces; {len(points)} isolated points, pair {pointpair}.")
        corners[end]={"charts":charts,"parents":parents,"lower_edges":edges,
                      "period_pairings":pairings,"isolated_points":points,"point_pair":pointpair}
    return corners


def native_face_key(face,end):
    x,y,h,t=map(sum,zip(*face))
    assert h>0
    if end=='zero': a,b,c,d=h,0,0,9*h+t
    elif end=='one': a,b,c,d=3*h,-h,0,3*h+4*t
    else: a,b,c,d=5*h,h,h,2*h+t
    det=a*d-b*c
    i=-F(d*x-b*y,det).__floor__(); j=-F(-c*x+a*y,det).__floor__()
    return tuple(sorted(native_period(v,end,i,j) for v in face)),(i,j)


def surface_stars(cones,normals,corners):
    allstars=[]
    for end in ['zero','one','infinity']:
        groups=defaultdict(list); lower=[]
        for index,r in enumerate(corners[end]['charts']):
            nz=[i for i,w in enumerate(r['physical_weights']) if w]
            if len(nz)!=2:continue
            face=tuple(r['cone'][i] for i in nz)
            if not sum(v[2] for v in face): lower.append((index,face));continue
            key,word=native_face_key(face,end)
            transported=tuple(native_period(v,end,*word) for v in r['cone'])
            groups[key].append({"chart":index,"period":word,"cone":transported,
                                "unit_columns":native_unit_columns(end,*word)})
        matched=set(); dist=Counter()
        for si,s in enumerate(normals['surfaces']):
            sec0,sec1=s['sections']
            ordered_normals=None; section_rays=[]; expected_key=None
            for sec in [sec0,sec1]:
                index=sec['section_index']; t,parents=cones[index]
                native=upper_native(t,parents,end)
                w=normals['sections'][index]['weights']
                mi=next(i for i,x in enumerate(w) if x<0)
                pi=next(i for i,x in enumerate(w) if x>0)
                zi=next(i for i,x in enumerate(w) if not x)
                key,word=native_face_key((native[mi],native[pi]),end)
                ordered=tuple(native_period(native[i],end,*word) for i in [mi,pi])
                fibre=native_period(native[zi],end,*word)
                if expected_key is None:expected_key=key;ordered_normals=ordered
                assert key==expected_key and ordered==ordered_normals
                section_rays.append(fibre)
            assert expected_key in groups and expected_key not in matched
            matched.add(expected_key); star=groups[expected_key]
            dist[len(star)]+=1
            assert len(star) in [2,3]
            nminus,nplus=ordered_normals
            rem=[v for v in star[0]['cone'] if v not in ordered_normals]
            B=ordered_normals+tuple(rem); I=inv4(B)
            assert abs(det4(B))==1
            rays=sorted({v for rec in star for v in rec['cone'] if v not in ordered_normals})
            quotient={v:matvec(I,v)[2:] for v in rays}
            assert all(reduce(gcd,tuple(map(int,q)))==1 for q in quotient.values())
            boundary=[v for v in rays if v[3]==0]; interior=[v for v in rays if v[3]>0]
            assert len(boundary)==2 and len(interior)==len(star)-1
            assert set(boundary)==set(section_rays)
            qb=[quotient[v] for v in boundary]
            assert tuple(-x for x in qb[0])==qb[1]
            assert all(v[3]==1 for v in interior)
            quotient_cones=[]
            for rec in star:
                rr=[v for v in rec['cone'] if v not in ordered_normals]
                q0,q1=(quotient[v] for v in rr)
                assert abs(q0[0]*q1[1]-q0[1]*q1[0])==1
                quotient_cones.append([q0,q1])
            # The adjacency graph must be the entire path between the two
            # opposite primitive boundary rays, with all interior base rays.
            adjacency=Counter(v for rec in star for v in rec['cone'] if v not in ordered_normals)
            assert all(adjacency[v]==1 for v in boundary)
            assert all(adjacency[v]==2 for v in interior)
            record={"surface":si,"end":end,"normal_rays":ordered_normals,
                    "star":star,"quotient_basis_columns":B,"quotient_inverse_rows":I,
                    "quotient_rays":[(v,quotient[v]) for v in rays],"quotient_cones":quotient_cones,
                    "section_boundary_rays":section_rays}
            if len(star)==3:
                assert end=='infinity' and s['predicted_blowups']==1
                first=next(rec for rec in star if section_rays[0] in rec['cone'])
                adjacent=next(v for v in interior if v in first['cone'])
                exceptional=next(v for v in interior if v!=adjacent)
                assert tuple(a+b for a,b in zip(quotient[adjacent],quotient[section_rays[1]]))==quotient[exceptional]
                neighbours=[rec for rec in star if exceptional in rec['cone']]
                assert len(neighbours)==2
                other=[next(v for v in rec['cone'] if v not in ordered_normals and v!=exceptional) for rec in neighbours]
                basis=ordered_normals+(exceptional,other[0])
                coeff=matvec(inv4(basis),other[1])
                assert coeff[-1]==-1 and coeff[2]==1
                ce=(-coeff[0],-coeff[1])
                assert ce==s['exceptional_normal_degrees']
                record.update(exceptional_ray=exceptional,other_interior_ray=adjacent,
                              exceptional_wall_coefficients=(-coeff[0],-coeff[1],-coeff[2]),
                              exceptional_basis_columns=basis,exceptional_normal_degrees=ce,
                              blowdown_quotient_maps=[[[1,0],[1,1]],[[1,1],[0,1]]])
            else:
                assert end!='infinity' or s['predicted_blowups']==0
            allstars.append(record)
        assert matched==set(groups)
        if end in ['zero','infinity']: assert not lower
        print(f"{end.capitalize()} fixed-surface stars: all {len(groups)} exact face orbits matched; maximal-cone distribution {dict(dist)}; saturated quotient supports, primitive boundary rays and full normal/period maps verified.")
        if end=='one':
            assert len(lower)==48
            normal_intervals={tuple(sorted(face)) for index,face in lower}
            assert normal_intervals=={((0,k,0,1),(0,k+1,0,1)) for k in range(4)}
            print("One lower fixed set: four literal E_k E_(k+1) faces, each carried through twelve source charts; all 48 lower charts retained.")
    stotal=normals.pop('surface_pair_pending_geometry')
    normals['surface_pair']=stotal
    point_pair=tuple(sum(corners[end]['point_pair'][i] for end in corners) for i in range(2))
    compact=tuple(normals['curve_pair'][i]+stotal[i]+point_pair[i] for i in range(2))
    print(f"Verified compact physical subtotal: curves {tuple(normals['curve_pair'])}; surfaces {tuple(stotal)}; points {point_pair}; total {compact}.")
    assert compact==(-45,120)
    return {"stars":allstars,"compact_pair":compact}


def dump(value):
    if isinstance(value,F): return str(value)
    raise TypeError(type(value).__name__)


def readable_json(value,indent=0):
    """One complete record per line; dictionaries retain their named sections."""
    pad=' '*indent
    if isinstance(value,dict):
        rows=[pad+'  '+json.dumps(k)+': '+readable_json(v,indent+2).lstrip() for k,v in value.items()]
        return pad+'{\n'+',\n'.join(rows)+'\n'+pad+'}'
    if isinstance(value,list):
        return pad+'[\n'+',\n'.join(pad+'  '+json.dumps(v,default=dump,separators=(',',':')) for v in value)+'\n'+pad+']'
    return pad+json.dumps(value,default=dump,separators=(',',':'))


def main():
    cells=close_vertices(overlay())
    triangles=[(t,parents) for p,*parents in cells for t in triangulate(p)]
    print(f"Triangulation: {len(triangles)} cones; maximum determinant {max(det3(t) for t,parents in triangles)}.")
    final,history=refine(triangles)
    validation=validate_regular(final)
    maps=parent_maps(final)
    normals=generic_normals(final)
    corners=native_corners(final)
    stars=surface_stars(final,normals,corners)
    data={"scope":"exposed reconstruction from the printed K99 fan; no historical execution credit",
          "parent_infinity":PI,"parent_zero":P0,"parent_one":P1,
          "overlay":cells,"initial_cones":triangles,"regular_cones":final,
          "subdivisions":history,"validation":validation,"full_parent_maps":maps,
          "generic_normal_calculation":normals,"native_corners":corners,
          "surface_geometry":stars}
    (OUT/(PREFIX+"commonfan_reconstruction.json")).write_text(readable_json(data)+"\n")


if __name__=="__main__": main()
