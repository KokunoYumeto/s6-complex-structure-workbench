"""Fixed strata and normal clutches. Section degrees use all three endpoints.
Surface intersections use quotient stars, including the order-three reference line.

Program: GPT-6.0 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cmp_to_key, reduce
from itertools import combinations, product
from pathlib import Path
import json
import reconstruct_common as C
import reconstruct_ends as E

OUT=Path(__file__).resolve().parents[2]/'results'/'periodic_fans'
mv=E.mv


def load(name):return json.loads((OUT/(name+'.json')).read_text())


def columns(t):return tuple(tuple(map(int,v)) for v in t)


def canonical(face,end):
    x,y,r,z=map(sum,zip(*face));assert r>0
    m=E.period_matrix(end,r,z);d=m[0][0]*m[1][1]-m[0][1]*m[1][0]
    i=-F(m[1][1]*x-m[0][1]*y,d).__floor__()
    j=-F(-m[1][0]*x+m[0][0]*y,d).__floor__()
    return tuple(sorted(E.period(v,end,i,j) for v in face)),(i,j)


def common_key(face):
    p=(sum(F(v[0],v[2]) for v in face)/len(face),sum(F(v[1],v[2]) for v in face)/len(face))
    q=mv(C.MINV,p);i,j=(-x.__floor__() for x in q)
    return tuple(sorted((v[0]+(9*i+4*j)*v[2],v[1]+(3*i+3*j)*v[2],v[2]) for v in face)),(i,j)


def group_end(data,end):
    delta={'zero':(-1,0,0,0),'one':(0,1,0,0),'infinity':(1,0,0,0)}[end]
    groups=defaultdict(dict);lower=defaultdict(dict)
    charts=[columns(r['cone']) for r in data['charts']]
    for index,t in enumerate(charts):
        w=mv(E.inv(t),delta);face=tuple(t[i] for i,a in enumerate(w) if a)
        assert len(face)>=2
        if not sum(v[2] for v in face):
            assert end=='one' and len(face)==2
            key=tuple(sorted(face));target=t;word=(0,0);pool=lower
        else:
            key,word=canonical(face,end);target=tuple(E.period(v,end,*word) for v in t);pool=groups
        k=tuple(sorted(target))
        rec=pool[key].setdefault(k,{'cone':target,'occurrences':[]})
        rec['occurrences'].append({'chart':index,'word':word,'unit_columns':E.unit_columns(end,*word),
                                   'inverse_word':tuple(-a for a in word)})
    return {k:list(v.values()) for k,v in groups.items()},{k:list(v.values()) for k,v in lower.items()},delta


def full_common_rows(end,owners):
    _,(k0,i0,j0),(k1,i1,j1)=owners
    if end=='zero':
        i,j=i0,j0
        return ((-1,-1,9*i+4*j,-3*i-2*j),(0,1,3*i+3*j,3*i+2*j),(0,0,1,0)),{'f0':(2*i+j,0,0)}
    if end=='one':
        i,j=i1,j1
        return ((0,1,9*i+4*j,6*(2*i+j)),(-1,0,3*i+3*j,0),(0,0,1,0)),{'p':(-3*i-2*j,3*i+2*j,0),'f1':(2*i+j,0,0)}
    return ((1,0,0,0),(0,1,0,0),(0,0,1,1)),{}


def generic_sections(common,ends):
    boundary={}
    for end,data in ends.items():
        b={}
        for index,row in enumerate(data['charts']):
            t=columns(row['cone']);f=tuple(sorted(v for v in t if v[3]==0))
            if len(f)==3:
                assert f not in b;b[f]=(index,t)
        boundary[end]=b
    records=[];curves=[];surfaces=defaultdict(list)
    for index,(t,owners) in enumerate(common):
        inverse=C.inverse_columns(t);maps=[];orders=[];lower_heights=[]
        for end in ['zero','one','infinity']:
            up=E.upper(t,owners,end);ci,chart=boundary[end][tuple(sorted(up))]
            low=next(v for v in chart if v not in up);assert low[3]==1
            rows,units=full_common_rows(end,owners);d=mv(rows,low);a=mv(inverse,d)
            assert all(x.denominator==1 for x in a)
            assert tuple(mv(rows,v) for v in up)==t
            maps.append({'end':end,'chart':ci,'upper':up,'complement':low,'common_rows':rows,'unit_columns':units,
                         'normal_parameter_orders':a,'common_lower_column':d})
            orders.append(a);lower_heights.append(low[2])
        deg=tuple(-sum(a[i] for a in orders) for i in range(3));w=mv(inverse,(1,0,0));aux=mv(inverse,(0,1,0))
        assert sum((2*v[2]-1)*d for v,d in zip(t,deg))+2*sum(lower_heights)==-2-sum(deg)
        rec={'index':index,'cone':t,'inverse':inverse,'owners':owners,'maps':maps,'degrees':deg,'weights':w,'auxiliary_weights':aux}
        records.append(rec);nz=[i for i,a in enumerate(w) if a]
        if len(nz)==3:
            den=reduce(lambda a,b:a*b,w);S=sum(d/a for d,a in zip(deg,w));Q=sum(a*a for a in w)
            pair=(S/den,(Q*S-2*sum(a*d for a,d in zip(w,deg)))/den)
            curves.append({'section':index,'physical_pair':pair})
        else:
            assert len(nz)==2
            key,word=common_key(tuple(t[i] for i in nz));surfaces[key].append((index,word))
    assert all(len(v)==2 for v in surfaces.values())
    print('Generic strata:',len(curves),'complete three-end curves;',len(surfaces),'two-section surfaces; all volume adjunctions passed.',flush=True)
    return records,curves,surfaces


def surface_pair(w,c,p1):
    a,b=w;x,y,z=c
    B=x/a**2+y/(a*b)+z/b**2
    return -B/(a*b),-(p1-x-z-2*(a/b+b/a)*y+(a*a+b*b)*B)/(a*b)


def open_star_geometry(face,star):
    first=star[0]['cone'];others=tuple(v for v in first if v not in face);B=face+others;I=E.inv(B)
    q={v:mv(I,v)[2:] for rec in star for v in rec['cone'] if v not in face}
    edges={tuple(sorted(q[v] for v in rec['cone'] if v not in face)) for rec in star}
    incidence=Counter(v for e in edges for v in e)
    ends=[v for v,n in incidence.items() if n==1]
    assert len(ends)==2 and ends[0]==tuple(-x for x in ends[1])
    assert all(n in [1,2] for n in incidence.values()) and len(edges)==len(q)-1
    assert all(abs(a[0]*b[1]-a[1]*b[0])==1 for a,b in edges)
    assert len(q)==len(set(q.values()))
    return {'basis':B,'inverse':I,'quotient_rays':sorted(q.items()),'quotient_edges':sorted(edges),'boundary_rays':ends}


def generic_surfaces(records,surfaces,groups,deltas,common):
    out=[];matched={end:set() for end in groups}
    auxes={'zero':(-1,1,0,0),'one':(-1,0,0,0),'infinity':(0,1,0,0)}
    for face,occurrences in sorted(surfaces.items()):
        sections=[];weights=None
        for index,word in occurrences:
            r=records[index];nz=[i for i,a in enumerate(r['weights']) if a];nz.sort(key=lambda i:r['weights'][i]);zero=next(i for i,a in enumerate(r['weights']) if not a)
            w=tuple(r['weights'][i] for i in nz)
            if weights is None:weights=w
            assert w==weights
            sections.append({'index':index,'period':word,'normal_indices':nz,'tangent_index':zero,
                             'normal_degrees':tuple(r['degrees'][i] for i in nz),'self_degree':r['degrees'][zero],
                             'normal_auxiliary':tuple(r['auxiliary_weights'][i] for i in nz),'tangent_auxiliary':r['auxiliary_weights'][zero]})
        end_records=[];totals=[]
        for shift in [0,1]:
            c=[F(0)]*3;p1=F(0)
            for s in sections:
                k=s['tangent_auxiliary'];a,b=(s['normal_auxiliary'][i]+shift*weights[i] for i in range(2));d,e=s['normal_degrees'];h=s['self_degree']
                c[0]+=2*a*d/k-a*a*h/k**2;c[1]+=(a*e+b*d)/k-a*b*h/k**2;c[2]+=2*b*e/k-b*b*h/k**2;p1+=h
            current=[]
            for end in ['zero','one','infinity']:
                keys=[];ordered=None
                for s in sections:
                    t,owners=common[s['index']];up=E.upper(t,owners,end);f=tuple(up[i] for i in s['normal_indices']);key,word=canonical(f,end)
                    normal=tuple(E.period(v,end,*word) for v in f)
                    if ordered is None:ordered=normal
                    assert normal==ordered;keys.append(key)
                assert keys[0]==keys[1];key=keys[0];star=groups[end][key]
                if shift==0:
                    assert key not in matched[end];matched[end].add(key)
                    geometry=open_star_geometry(ordered,star)
                else:geometry=None
                aux=tuple(auxes[end][i]+shift*deltas[end][i] for i in range(4));points=[]
                for rec in star:
                    t=rec['cone'];a=mv(E.inv(t),aux);w=mv(E.inv(t),deltas[end])
                    normal_indices=[t.index(v) for v in ordered];tangent=[i for i,v in enumerate(t) if v not in ordered]
                    assert tuple(w[i] for i in normal_indices)==weights
                    v,z=(a[i] for i in tangent)
                    if not v or not z:continue
                    b,d=(a[i] for i in normal_indices);den=v*z
                    c[0]+=b*b/den;c[1]+=b*d/den;c[2]+=d*d/den;p1+=(v*v+z*z)/den
                    points.append({'cone':t,'normal_auxiliary':(b,d),'tangent_auxiliary':(v,z),'occurrences':rec['occurrences']})
                current.append({'end':end,'face':key,'ordered_normal_rays':ordered,'star':star,'geometry':geometry,'isolated_auxiliary_points':points})
            totals.append((tuple(c),p1))
            if shift==0:end_records=current
        assert totals[0]==totals[1]
        c,p1=totals[0];assert all(x.denominator==1 for x in c+(p1,))
        out.append({'face':face,'weights':weights,'sections':sections,'ends':end_records,'normal_intersections':c,'tangent_p1':p1,'physical_pair':surface_pair(weights,c,p1)})
    print('Generic surfaces: every endpoint quotient star is a complete half-plane; both auxiliary cocharacters give identical integral intersections.',flush=True)
    return out,matched


def angle(a,b):
    h=lambda v:0 if v[1]>0 or (v[1]==0 and v[0]>0) else 1
    if h(a)!=h(b):return -1 if h(a)<h(b) else 1
    d=a[0]*b[1]-a[1]*b[0];return -1 if d>0 else (1 if d<0 else 0)


def compact_curve(face,star,delta):
    assert len(star)==2,(face,len(star))
    a,b=(rec['cone'] for rec in star);ra=next(v for v in a if v not in face);rb=next(v for v in b if v not in face)
    B=face+(ra,);coef=mv(E.inv(B),rb);assert coef[-1]==-1
    degrees=tuple(-x for x in coef[:-1]);weights=mv(E.inv(B),delta)[:-1]
    den=reduce(lambda a,b:a*b,weights);S=sum(d/w for d,w in zip(degrees,weights));Q=sum(w*w for w in weights)
    pair=(S/den,(Q*S-2*sum(w*d for w,d in zip(weights,degrees)))/den)
    return {'face':face,'star':star,'basis':B,'inverse':E.inv(B),'opposite_ray':rb,'wall_coefficients':coef,'degrees':degrees,'weights':weights,'physical_pair':pair}


def compact_surface(face,star,delta):
    t=star[0]['cone'];B=face+tuple(v for v in t if v not in face);I=E.inv(B);weights=mv(I,delta)[:2]
    rays=set();edges=set();values=[{},{}];chart_records=[]
    for rec in star:
        t=rec['cone'];a=E.inv(t);rr=[mv(I,v)[2:] for v in t if v not in face];rays.update(rr);edges.add(tuple(sorted(rr)))
        chars=[]
        for j,n in enumerate(face):
            d=tuple(x-y for x,y in zip(a[t.index(n)],I[j]));z=tuple(sum(x*y for x,y in zip(d,v)) for v in B[2:]);chars.append(z)
            for r in rr:
                value=sum(x*y for x,y in zip(z,r))
                if r in values[j]:assert values[j][r]==value
                values[j][r]=value
        chart_records.append({'cone':t,'quotient':rr,'normal_characters':chars,'occurrences':rec['occurrences']})
    rays=sorted(rays,key=cmp_to_key(angle));n=len(rays)
    assert edges=={tuple(sorted((rays[i],rays[(i+1)%n]))) for i in range(n)}
    J=[[F(0)]*n for _ in range(n)]
    for i,r in enumerate(rays):
        a,b=rays[i-1],rays[(i+1)%n];assert r[0]*b[1]-r[1]*b[0]==1
        J[i][i]=-(a[0]*b[1]-a[1]*b[0]);J[i][(i+1)%n]=J[(i+1)%n][i]=1
    a,b=([v[r] for r in rays] for v in values)
    pairing=lambda a,b:sum(a[i]*J[i][j]*b[j] for i,j in product(range(n),repeat=2))
    c=(pairing(a,a),pairing(a,b),pairing(b,b));p1=sum(sum(row) for row in J)-2*n
    return {'face':face,'basis':B,'inverse':I,'weights':weights,'rays':rays,'charts':chart_records,'intersection_matrix':J,
            'normal_divisors':(a,b),'normal_intersections':c,'tangent_p1':p1,'physical_pair':surface_pair(weights,c,p1)}


def compact_ends(groups,matched,deltas):
    result={}
    for end,pool in groups.items():
        pts=[];curves=[];surfaces=[];generic_curves=0
        for face,star in sorted(pool.items()):
            if all(v[3]==0 for v in face):
                if len(face)==2:assert face in matched[end]
                else:assert len(face)==3;generic_curves+=1
                continue
            if len(face)==4:
                assert len(star)==1;w=mv(E.inv(star[0]['cone']),deltas[end]);den=reduce(lambda a,b:a*b,w)
                pts.append({'face':face,'star':star,'weights':w,'physical_pair':(-1/den,-sum(x*x for x in w)/den)})
            elif len(face)==3:curves.append(compact_curve(face,star,deltas[end]))
            else:surfaces.append(compact_surface(face,star,deltas[end]))
        result[end]={'points':pts,'curves':curves,'surfaces':surfaces,'pair':pair_sum(pts+curves+surfaces)}
        print(end,'compact strata:',len(pts),'points,',len(curves),'curves,',len(surfaces),'surfaces; physical pair',result[end]['pair'],flush=True)
    return result


def normal_coefficients(v,face):
    l=face[0][1];assert face==((0,l,0,1),(0,l+1,0,1)) and v[0]==v[2]==0
    return ((l+1)*v[3]-v[1],v[1]-l*v[3])


def lower_surface(face,star):
    l=face[0][1];by_ray={};edges=set()
    for rec in star:
        t=rec['cone'];rr=[]
        for v in t:
            if v in face:continue
            q=(v[0],v[2]);assert q[1]>0 and 0<=q[0]<=3*q[1]
            if q in by_ray:assert by_ray[q]==v
            by_ray[q]=v;rr.append(q)
        edges.add(tuple(sorted(rr)))
    rays=sorted(by_ray,key=lambda q:F(q[0],q[1]));assert rays[0]==(0,1) and rays[-1]==(3,1)
    assert edges=={tuple(sorted((a,b))) for a,b in zip(rays,rays[1:])}
    assert all(a[1]*b[0]-a[0]*b[1]==1 for a,b in zip(rays,rays[1:]))
    keep={(0,1),(1,1),(2,1),(3,1)};assert keep<=set(rays)
    current=list(rays);blowdowns=[]
    while len(current)>4:
        choices=[(q,i) for i,q in enumerate(current[1:-1],1) if q not in keep and q==tuple(x+y for x,y in zip(current[i-1],current[i+1]))]
        assert choices
        q,i=min(choices);a,b=by_ray[current[i-1]],by_ray[current[i+1]];v=by_ray[q]
        d=normal_coefficients(tuple(v[k]-a[k]-b[k] for k in range(4)),face)
        parent=face+(a,b);children=[face+(a,v),face+(v,b)]
        assert abs(E.det(parent))==1
        maps=[tuple(tuple(mv(E.inv(parent),col)[k] for col in child) for k in range(4)) for child in children]
        assert all(x>=0 and x.denominator==1 for m in maps for row in m for x in row)
        inverses=[E.inv(tuple(zip(*m))) for m in maps]
        blowdowns.append({'ray':q,'full_ray':v,'neighbours':(a,b),'normal_degrees':d,'parent':parent,'children':children,'maps':maps,'inverses':inverses})
        current.pop(i)
    minimal=[by_ray[q] for q in current];assert minimal[-1]==E.period(minimal[0],'one',1,0)
    deg=[]
    for i,v in enumerate(minimal[:3]):
        a=minimal[i-1] if i else E.period(minimal[2],'one',-1,0);b=minimal[i+1]
        deg.append(normal_coefficients(tuple(2*v[k]-a[k]-b[k] for k in range(4)),face))
    minus=tuple(d[0] for d in deg);plus=tuple(d[1] for d in deg)
    assert sum(minus)==sum(plus)==0
    Iinv=((F(-2,3),F(-1,3)),(F(-1,3),F(-2,3)))
    pairing=lambda a,b:sum(a[i+1]*Iinv[i][j]*b[j+1] for i,j in product(range(2),repeat=2))
    parent_pair=(pairing(minus,minus),pairing(minus,plus),pairing(plus,plus))
    change=tuple(-sum(r['normal_degrees'][i]*r['normal_degrees'][j] for r in blowdowns) for i,j in [(0,0),(0,1),(1,1)])
    collision=tuple(a+b for a,b in zip(parent_pair,change));reference=(F(-2,3),F(2,3),F(-2,3))
    double=tuple(a-b for a,b in zip(collision,reference));p1=F(-3*len(blowdowns));pair=surface_pair((F(-1),F(1)),double,p1)
    assert all(x.denominator==1 for x in double+(p1,))
    return {'face':face,'star':star,'quotient_rays':rays,'ray_lifts':sorted(by_ray.items()),'blowdowns':blowdowns,'minimal_rays':minimal,
            'minimal_degrees':(minus,plus),'parent_intersections':parent_pair,'blowup_changes':change,'collision_intersections':collision,
            'reference_intersections':reference,'double_intersections':double,'tangent_p1':p1,'physical_pair':pair}


def pair_sum(rows):return tuple(sum((r['physical_pair'][i] for r in rows),F(0)) for i in range(2))


def main():
    raw=load('common_reconstruction');common=[(columns(r['cone']),r['owners']) for r in raw['regular']['charts']]
    ends={end:load('end_reconstruction_'+end) for end in ['zero','one','infinity']}
    groups={};lowers={};deltas={}
    for end,data in ends.items():groups[end],lowers[end],deltas[end]=group_end(data,end)
    records,curves,surfaces=generic_sections(common,ends)
    surfaces,matched=generic_surfaces(records,surfaces,groups,deltas,common)
    compact=compact_ends(groups,matched,deltas)
    assert not lowers['zero'] and not lowers['infinity']
    lower=[lower_surface(face,star) for face,star in sorted(lowers['one'].items())];assert len(lower)==6
    for row in lower:print('Lower',row['face'][0][1],':',len(row['star']),'charts,',len(row['blowdowns']),'blowdowns; parent degrees',row['minimal_degrees'],'double',row['double_intersections'],'pair',row['physical_pair'],flush=True)
    generic_pair=pair_sum(curves+surfaces);corner_pair=tuple(sum(compact[e]['pair'][i] for e in compact) for i in range(2));lower_pair=pair_sum(lower)
    total=tuple(generic_pair[i]+corner_pair[i]+lower_pair[i] for i in range(2))
    print('Generic pair:',generic_pair,flush=True);print('Compact corner pair:',corner_pair,flush=True);print('Lower/reference pair:',lower_pair,flush=True);print('Complete inner pair:',total,flush=True)
    assert total==(3,12),total
    physical=tuple(-x for x in total)
    native=(physical[1]/4,physical[0]-physical[1]/4)
    sphere_index=(4*physical[0]-physical[1])/24
    assert all(x.denominator==1 for x in native+(sphere_index,))
    print('Physical pair:',physical,'; native pair:',native,'; integer sphere index:',sphere_index,flush=True)
    result={'scope':'Normal products on the generic, corner and reference strata.',
            'generic_sections':records,'generic_curves':curves,'generic_surfaces':surfaces,'compact_ends':compact,
            'lower_doubles':lower,'generic_pair':generic_pair,'corner_pair':corner_pair,'lower_pair':lower_pair,'inner_pair':total,
            'physical_pair':physical,'native_pair':native,'sphere_index':sphere_index}
    (OUT/('normal_reconstruction.json')).write_text(C.compact_json(result)+'\n')


if __name__=='__main__':main()
