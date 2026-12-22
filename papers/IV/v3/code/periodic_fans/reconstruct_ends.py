"""Endpoint fans above the common fan, with period arrows and inverse coefficients.

Program: GPT-6.0 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache, reduce
from itertools import combinations, product
from math import gcd, lcm
from pathlib import Path
import json
import reconstruct_common as C

OUT=Path(__file__).resolve().parents[2]/'results'/'periodic_fans'


@lru_cache(None)
def det(columns):
    n=len(columns);a=[[F(columns[j][i]) for j in range(n)] for i in range(n)];d=F(1)
    for k in range(n):
        p=next((i for i in range(k,n) if a[i][k]),None)
        if p is None:return F(0)
        if p!=k:a[p],a[k]=a[k],a[p];d=-d
        v=a[k][k];d*=v
        for i in range(k+1,n):
            q=a[i][k]/v
            for j in range(k+1,n):a[i][j]-=q*a[k][j]
    return d


@lru_cache(None)
def inv(columns):
    n=len(columns);a=[[F(columns[j][i]) for j in range(n)]+[F(i==j) for j in range(n)] for i in range(n)]
    for k in range(n):
        p=next(i for i in range(k,n) if a[i][k]);a[k],a[p]=a[p],a[k]
        v=a[k][k];a[k]=[x/v for x in a[k]]
        for i in range(n):
            if i==k:continue
            v=a[i][k];a[i]=[x-v*y for x,y in zip(a[i],a[k])]
    return tuple(tuple(row[n:]) for row in a)


def cone(columns):
    t=list(sorted(columns));d=det(tuple(t));assert d
    if d<0:t[-1],t[-2]=t[-2],t[-1]
    return tuple(t)


def primitive(v):
    d=lcm(*(F(x).denominator for x in v));v=tuple(int(d*x) for x in v)
    g=abs(reduce(gcd,v));return tuple(x//g for x in v)


mv=C.matvec


def upper(t,owners,end):
    _,(k0,i0,j0),(k1,i1,j1)=owners
    if end=='infinity':return tuple(v+(0,) for v in t)
    i,j=(i0,j0) if end=='zero' else (i1,j1)
    return tuple((-x-y+(12*i+7*j)*h,y-(3*i+3*j)*h,h,0) if end=='zero'
                 else (-y+(3*i+3*j)*h,x-(9*i+4*j)*h,h,0) for x,y,h in t)


def hull(end,r,z):
    if end=='zero':p=[(0,0),(-2*r,0),(-3*r,-3*r),(-3*r,-6*r-z),(-r,-6*r-z),(0,-3*r-z)]
    elif end=='one':p=[(0,0),(3*r,r),(3*r,6*r+6*z),(0,5*r+6*z)]
    else:p=[(0,0),(-5*r,0),(-9*r,-3*r),(-9*r,-3*r-z),(-4*r,-3*r-z),(0,-z)]
    return C.polygon(p)


def period(v,end,i,j):
    x,y,r,z=v
    if end=='zero':return x+(3*i+j)*r,y+(3*i+6*j)*r+j*z,r,z
    if end=='one':return x+3*i*r,y+(i+5*j)*r+6*j*z,r,z
    return x+(9*i+4*j)*r,y+(3*i+3*j)*r+j*z,r,z


def unit_columns(end,i,j):
    if end=='zero':return {'f0':(i+j,0,0,0)}
    if end=='one':return {'p':(i-j,i-j,0,0),'f1':(0,j,0,0)}
    return {'finfinity':(2*i+j,0,0,0)}


def period_matrix(end,r,z):
    if end=='zero':return ((3*r,r),(3*r,6*r+z))
    if end=='one':return ((3*r,0),(r,5*r+6*z))
    return ((9*r,4*r),(3*r,3*r+z))


def images(v,end):
    x,y,r,z=v;assert r>0,(end,v)
    p=hull(end,r,z);m=period_matrix(end,r,z)
    d=m[0][0]*m[1][1]-m[0][1]*m[1][0]
    mi=((F(m[1][1],d),F(-m[0][1],d)),(F(-m[1][0],d),F(m[0][0],d)))
    coefficients=[mv(mi,(a-x,b-y)) for a,b in p]
    bounds=[(min(c[k] for c in coefficients).__ceil__(),max(c[k] for c in coefficients).__floor__()) for k in range(2)]
    return sorted({period(v,end,i,j) for i,j in product(range(bounds[0][0],bounds[0][1]+1),range(bounds[1][0],bounds[1][1]+1)) if C.contains(p,period(v,end,i,j)[:2])})


@lru_cache(None)
def inward_rows(t):
    # Clearing a positive denominator leaves the closed half-space unchanged.
    rows = []
    for row in inv(t):
        m = lcm(*(x.denominator for x in row))
        row = tuple(x*m for x in row)
        assert all(x.denominator == 1 for x in row)
        rows.append(tuple(int(x) for x in row))
    return tuple(rows)


def contains_ray(t, w):
    x, y, z, h = w
    for a, b, c, d in inward_rows(t):
        if a*x + b*y + c*z + d*h < 0:
            return False
    return True


def star(fan,w,decrease=False):
    changes=[]
    for t in sorted(tuple(fan)):
        if w in t:continue
        if not contains_ray(t, w):continue
        q=mv(inv(t),w)
        assert min(q)>=0
        owners=fan.pop(t);children=[]
        for j,a in enumerate(q):
            if not a:continue
            child=cone(t[:j]+(w,)+t[j+1:])
            assert det(child)==a*det(t)
            if decrease:assert 0<det(child)<det(t),(t,w,q)
            assert child not in fan;fan[child]=owners;children.append(child)
        changes.append({'old':t,'coordinates':q,'children':children})
    return changes


def residue(t):
    a=inv(t);n=len(t);generators=[C.fractional(tuple(a[i][j] for i in range(n))) for j in range(n)]
    zero=(F(0),)*n;seen={zero};todo=[zero]
    while todo:
        x=todo.pop()
        for g in generators:
            y=C.fractional(tuple(a+b for a,b in zip(x,g)))
            if y not in seen:seen.add(y);todo.append(y)
    assert len(seen)==det(t)
    choices=[]
    for q in seen-{zero}:
        v=primitive(tuple(sum(q[j]*t[j][i] for j in range(n)) for i in range(n)))
        q=mv(a,v);choices.append((max(q),sum(q),v,q))
    return min(choices)[-2:]


def lower_edges(uppers,end):
    faces={tuple(sorted(f)) for t in uppers for f in combinations(t,2)}
    if end=='zero':return sorted(f for f in faces if all(v[1]==-6*v[2] for v in f) or all(3*v[0]-v[1]==3*v[2] for v in f))
    if end=='one':return sorted(f for f in faces if all(3*v[1]-v[0]==15*v[2] for v in f))
    return sorted(f for f in faces if all(v[1]==-3*v[2] for v in f) or all(3*v[0]-4*v[1]==0 for v in f))


def initial(uppers,end):
    A=(0,0,0,1);B=(0,-1,0,1)
    fan={cone(t+(A,)):('upper',i) for i,t in enumerate(uppers)}
    edges=lower_edges(uppers,end)
    for i,e in enumerate(edges):
        intervals=[((0,j,0,1),(0,j+1,0,1)) for j in range(6)] if end=='one' else [(A,B)]
        for j,ab in enumerate(intervals):
            t=cone(e+ab);assert t not in fan;fan[t]=('lower',i,j)
    return fan,edges


def build(common,end):
    uppers=[upper(t,o,end) for t,o in common]
    assert len({tuple(sorted(t)) for t in uppers})==len(common)
    fan,edges=initial(uppers,end);raw_common=dict(fan);cuts=[]
    if end=='zero':
        S=lambda v:v[1]+3*v[2]+v[3]
        while True:
            crossing=next(((a,b) for t in sorted(fan) for a,b in combinations(t,2) if S(a)*S(b)<0),None)
            if crossing is None:break
            a,b=crossing;w=primitive(tuple(S(b)*a[i]-S(a)*b[i] for i in range(4)))
            if w[2]<0:w=tuple(-x for x in w)
            assert S(w)==0 and w[2]>0 and w[3]>0
            changes=[];imgs=images(w,end)
            for v in imgs:changes.extend(star(fan,v))
            assert changes;cuts.append({'edge':crossing,'ray':w,'images':imgs,'changes':changes})
            assert len(cuts)<10000
        print('Zero source cut:',len(cuts),'complete periodic insertions;',len(fan),'cones before regularization.',flush=True)
    steps=[]
    while True:
        bad=next((t for t in sorted(fan) if det(t)>1),None)
        if bad is None:break
        w,q=residue(bad);assert w[2]>0 and w[3]>0,(end,bad,w)
        imgs=images(w,end);changes=[]
        for v in imgs:changes.extend(star(fan,v,True))
        assert changes;steps.append({'chosen':bad,'ray':w,'coordinates':q,'images':imgs,'changes':changes})
        if len(steps)%100==0:print(end,'regularization',len(steps),'current cones',len(fan),flush=True)
    assert all(det(t)==1 for t in fan)
    facets=defaultdict(list)
    ordered=sorted(fan)
    for index,t in enumerate(ordered):
        for f in combinations(t,3):facets[tuple(sorted(f))].append(index)
    assert set(map(len,facets.values()))<={1,2}
    boundary={f:v[0] for f,v in facets.items() if len(v)==1}
    generic={f for f in boundary if all(v[3]==0 for v in f)}
    assert generic=={tuple(sorted(t)) for t in uppers}
    pairs=[]
    for f in sorted(set(boundary)-generic):
        representative=primitive(tuple(sum(v[i] for v in f) for i in range(4)))
        matches=[]
        for i,j in product(range(-3,4),repeat=2):
            if (i,j)==(0,0):continue
            target=tuple(sorted(period(v,end,i,j) for v in f))
            if target in boundary and target not in generic:matches.append((i,j,target))
        assert len(matches)==1,(end,f,matches)
        i,j,target=matches[0];s=ordered[boundary[f]];t=ordered[boundary[target]]
        E=tuple(tuple(mv(inv(t),period(v,end,i,j))[k] for v in s) for k in range(4))
        U={name:mv(inv(t),v) for name,v in unit_columns(end,i,j).items()};Einv=inv(tuple(zip(*E)))
        Uinv={name:tuple(-x for x in mv(Einv,v)) for name,v in U.items()}
        assert all(x.denominator==1 for row in E+Einv for x in row)
        assert all(E[a][b]>=0 for a,b in product(range(4),repeat=2) if s[b] in f)
        assert all(Einv[a][b]>=0 for a,b in product(range(4),repeat=2) if t[b] in target)
        pairs.append({'source':f,'target':target,'word':(i,j),'source_chart':boundary[f],'target_chart':boundary[target],
                      'coordinate_rows':E,'unit_columns':U,'inverse_rows':Einv,'inverse_units':Uinv})
    native={'zero':C.PZ,'one':C.PO,'infinity':C.PI}[end]
    native_upper=[tuple((int(x),int(y),1,0) for x,y in t) for t in native]
    parents,_=initial(native_upper,end);parents=sorted(parents)
    parent_data=[]
    for t in parents:
        d=int(det(t));a=inv(t);generators=[]
        for e in product(range(d+1),repeat=4):
            if not 1<=sum(e)<=d:continue
            m=tuple(sum(e[i]*a[i][j] for i in range(4)) for j in range(4))
            if all(x.denominator==1 for x in m):generators.append((e,m))
        assert generators;parent_data.append({'cone':t,'index':d,'inverse':a,'invariant_generators':generators})
    volume=lambda t:det(t)/(6*reduce(lambda a,b:a*b,(v[2]+v[3] for v in t),1))
    volumes=defaultdict(F);records=[]
    delta={'zero':(-1,0,0,0),'one':(0,1,0,0),'infinity':(1,0,0,0)}[end]
    for t in ordered:
        matches=[]
        for k,p in enumerate(parents):
            if not all(contains_ray(p, v) for v in t):continue
            E=tuple(zip(*(mv(inv(p),v) for v in t)))
            if all(x>=0 for row in E for x in row):matches.append((k,E))
        assert len(matches)==1,(end,t,matches)
        k,E=matches[0];volumes[k]+=volume(t)
        arrows=[(e,tuple(sum(m[i]*v[i] for i in range(4)) for v in t)) for e,m in parent_data[k]['invariant_generators']]
        assert all(x>=0 and x.denominator==1 for e,row in arrows for x in row)
        weights=mv(inv(t),delta)
        if end=='zero':
            S=[v[1]+3*v[2]+v[3] for v in t];assert min(S)>=0 or max(S)<=0
            band=1 if min(S)>=0 else 2
            source=[tuple(v[1]+band*(3*v[2]+v[3]) for v in t),tuple(-v[1]+(1-band)*(3*v[2]+v[3]) for v in t)]
        elif end=='one':band=1;source=[tuple(3*v[2]-v[0] for v in t),tuple(v[0] for v in t)]
        else:band=1;source=[tuple(v[1]+3*v[2]+2*v[3] for v in t),tuple(-v[1] for v in t)]
        assert all(x>=0 for row in source for x in row)
        records.append({'cone':t,'inverse':inv(t),'weights':weights,'raw_parent':k,'parent_rows':E,'invariant_arrows':arrows,
                        'source_band':band,'source_rows':source,'volume_orders':tuple(2*v[2]+v[3]-1 for v in t)})
    assert all(volumes[k]==volume(t) for k,t in enumerate(parents))
    print(end,'endpoint:',len(fan),'regular cones;',len(parents),'complete parent volumes;',len(generic),'generic faces;',len(pairs),'full period face arrows.',flush=True)
    return {'initial_common':sorted(raw_common.items()),'source_cuts':cuts,'regularizations':steps,
            'raw_parents':parent_data,'charts':records,'period_faces':pairs,'facets':sorted(facets.items()),
            'generic_uppers':uppers,'source_band_counts':sorted(Counter(r['source_band'] for r in records).items())}


def main():
    data=json.loads((OUT/('common_reconstruction.json')).read_text())
    common=[(tuple(tuple(map(int,v)) for v in r['cone']),r['owners']) for r in data['regular']['charts']]
    result={'scope':'Endpoint fans over the common fan.'}
    for end in ['zero','one','infinity']:
        result[end]=build(common,end)
        (OUT/('end_reconstruction_'+end+'.json')).write_text(C.compact_json(result[end])+'\n')
    print('All source bands, finite quotient semigroups, proper parent morphisms, complete face coefficients and inverses passed.',flush=True)


if __name__=='__main__':main()
