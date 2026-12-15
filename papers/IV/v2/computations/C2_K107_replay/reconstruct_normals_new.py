"""Independent K107 normal products from new fans and printed character maps.

No historical normal table or contraction output is imported. Generic surface
products use E153's auxiliary localization, independently of contraction lists.
GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root/later_state; C2.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations
from functools import cmp_to_key
from collections import defaultdict
import json, math, hashlib, datetime, time
import reconstruct_ends_new as E

HERE=Path(__file__).resolve().parent
def load(name):return json.loads((HERE/name).read_text())
def key(vs):return tuple(sorted(tuple(v) for v in vs))
def vecsum(*vs):return tuple(sum(v[i] for v in vs) for i in range(len(vs[0])))
def addto(a,b):
    for i,x in enumerate(b):a[i]+=x
def inverse(C):
    d,J,s=E.invdata(C);E.req(d==1,'normal calculation uses a regular primitive basis');return J
def columns(A):return tuple(tuple(A[r][s] for r in range(len(A))) for s in range(len(A)))
def curve_pair(w,d):
    W=math.prod(w);H=sum(F(a,b) for a,b in zip(d,w));T=sum(a*b for a,b in zip(w,d));Q=sum(a*a for a in w)
    return (H/W,(Q*H-2*T)/W)
def surface_pair(w,classes):
    a,b=w;x,y,z,p=classes;B=x/F(a*a)+y/F(a*b)+z/F(b*b)
    return (-B/F(a*b),-(p-x-z-2*(F(a,b)+F(b,a))*y+(a*a+b*b)*B)/F(a*b))

def native_matrix(end,p):
    if end=='zero':
        i,j=p['zero_word'];A=((-1,-1,9*i+4*j,-3*i-2*j),(0,1,3*i+3*j,3*i+2*j),(0,0,1,0),(0,0,0,1));U=[(2*i+j,0,0)]
    elif end=='one':
        i,j=p['one_word'];A=((0,1,9*i+4*j,6*(2*i+j)),(-1,0,3*i+3*j,0),(0,0,1,0),(0,0,0,1));U=[(-3*i-2*j,3*i+2*j,0),(2*i+j,0,0)]
    else:i=j=0;A=((1,0,0,0),(0,1,0,0),(0,0,1,1),(0,0,0,-1));U=[]
    return A,U,(i,j)

def angle_cmp(a,b):
    ha=0 if a[1]>0 or (a[1]==0 and a[0]>=0) else 1
    hb=0 if b[1]>0 or (b[1]==0 and b[0]>=0) else 1
    if ha!=hb:return -1 if ha<hb else 1
    d=a[0]*b[1]-a[1]*b[0]
    return -1 if d>0 else 1 if d<0 else 0

def transported_group(group,data,end):
    potentials={key(r['face']):tuple(r['word']) for r in group['period_potentials']}
    chartlist=[];reference=None
    for idx in group['charts']:
        row=data['chart_maps'][idx];B=key(row['cone']);normal=key(v for v,w in zip(row['cone'],row['physical_weights']) if w)
        i,j=potentials[normal];C=key(E.word(v,-i,-j,end) for v in B);N=key(E.word(v,-i,-j,end) for v in normal)
        if reference is None:reference=N
        E.req(N==reference,'complete period word aligns normal rays to reference')
        chartlist.append((idx,C))
    E.req(not group['nonzero_period_cycles'],'closed normal component has no period cycle')
    return reference,chartlist

tick=time.monotonic()
common=load('new_common_positive_regular.json');fixed=load('new_fixed_faces.json')
ends={e:load('new_'+e+'_endpoint.json') for e in ['zero','one','infinity']}
owners={}
for end,data in ends.items():
    owner={}
    for row in data['chart_maps']:
        B=key(row['cone'])
        for face in combinations(B,3):
            if all(v[3]==0 for v in face):
                E.req(face not in owner,'unique complete lower-column owner');owner[face]=B
    owners[end]=owner

# All three clutches, including positive zero-end lower heights and P=Ru.
clutches={};curve_rows=[];curve_sum=[F(0),F(0)];max_zero_height=0
for cell in common['cones']:
    C=key(cell['rays']);J=inverse(C);w=E.matvec(J,(1,0,0));aux=E.matvec(J,(0,1,0));d=[0,0,0];lower_heights=0;records=[]
    for end in ['zero','one','infinity']:
        A,U,word=native_matrix(end,cell['parents']);Ainv=inverse(columns(A))
        native=key(E.matvec(Ainv,v+(0,)) for v in C);B=owners[end][native]
        lower=[v for v in B if v not in native];E.req(len(lower)==1 and lower[0][3]==1,'one primitive transverse disc column')
        l=lower[0];lower_heights+=l[2]
        if end=='zero':max_zero_height=max(max_zero_height,l[2])
        image=E.matvec(A,l)[:3];c=E.matvec(J,image)
        for k in range(3):d[k]-=c[k]
        unit_columns=[E.matvec(J,u) for u in U]
        for v in native:E.req(E.matvec(J,E.matvec(A,v)[:3]) in [(1,0,0),(0,1,0),(0,0,1)],'normal coordinate permutation is exact')
        records.append({'end':end,'word':word,'owner':B,'lower':l,'clutch_exponents':c,'full_unit_columns':unit_columns})
    E.req(sum((2*v[2]-1)*x for v,x in zip(C,d))+2*lower_heights==-2-sum(d),'full volume adjunction with every exceptional lower height')
    clutches[C]={'normal_degrees':d,'physical_weights':w,'auxiliary_weights':aux,'ends':records}
    if all(w):
        pair=curve_pair(w,d);addto(curve_sum,pair);curve_rows.append({'cone':C,'weights':w,'degrees':d,'pair':pair,'ends':records})
E.req(len(curve_rows)==1006 and max_zero_height==24,'all generic curves and exact maximum zero lower height')

# Generic surfaces: two labelled section curves plus all isolated auxiliary
# fixed points. This route does not use any blowdown product or history.
surface_data={}
for gid,g in enumerate(fixed['common_components']):
    if g['normal_rank']!=2:continue
    E.req(len(g['charts'])==2,'two complete labelled generic section charts')
    values=[F(0),F(0),F(0),F(0)];sections=[];physical=None
    for index in g['charts']:
        C=key(common['parent_maps'][index]['cone']);row=clutches[C];w=row['physical_weights'];u=row['auxiliary_weights'];d=row['normal_degrees']
        neg=next(i for i,a in enumerate(w) if a<0);pos=next(i for i,a in enumerate(w) if a>0);t=next(i for i,a in enumerate(w) if not a)
        ww=(w[neg],w[pos])
        if physical is None:physical=ww
        E.req(ww==physical,'labelled generic normal physical weights constant')
        r,s,a=u[neg],u[pos],u[t];x,y,h=d[neg],d[pos],d[t];E.req(a!=0,'nonzero auxiliary tangent weight on section')
        term=(F(2*r*x,a)-F(r*r*h,a*a),F(r*y+s*x,a)-F(r*s*h,a*a),F(2*s*y,a)-F(s*s*h,a*a),F(h))
        addto(values,term);sections.append({'cone':C,'normal_auxiliary_weights':[r,s],'tangent_auxiliary_weight':a,'normal_degrees':[x,y],'section_self_degree':h,'contribution':term})
    surface_data[gid]={'physical_weights':physical,'values':values,'sections':sections,'isolated_points':[]}

isolated_count=0
for end,data in ends.items():
    group_ids={chart:gid for gid,g in enumerate(fixed['ends'][end]['components']) for chart in g['charts']}
    generic_to_common={r['native_component']:r['common_component'] for r in fixed['ends'][end]['generic_owner_arrows']}
    aux_delta={'zero':(-1,1,0,0),'one':(-1,0,0,0),'infinity':(0,1,0,0)}[end]
    for i,row in enumerate(data['chart_maps']):
        gid=group_ids[i];g=fixed['ends'][end]['components'][gid]
        if g['kind']!='generic' or g['dimension']!=2:continue
        target=surface_data[generic_to_common[gid]];B=key(row['cone']);w=row['physical_weights'];u=E.matvec(inverse(B),aux_delta)
        normal=[j for j,a in enumerate(w) if a];tangent=[j for j,a in enumerate(w) if not a]
        E.req(len(normal)==len(tangent)==2,'complete generic surface tangent and normal split')
        z=[u[j] for j in tangent]
        E.req(any(z),'auxiliary action is nontrivial on every generic surface chart')
        if not all(z):continue
        neg=next(j for j in normal if w[j]<0);pos=next(j for j in normal if w[j]>0)
        E.req((w[neg],w[pos])==tuple(target['physical_weights']),'isolated auxiliary point retains labelled physical weights')
        r,s=u[neg],u[pos];den=z[0]*z[1];term=(F(r*r,den),F(r*s,den),F(s*s,den),F(z[0]*z[0]+z[1]*z[1],den))
        addto(target['values'],term);target['isolated_points'].append({'end':end,'cone':B,'normal_auxiliary':[r,s],'tangent_auxiliary':z,'contribution':term});isolated_count+=1
E.req(isolated_count==363,'all isolated auxiliary surface points')
surface_sum=[F(0),F(0)];inferred_blowdowns=0
for gid,row in surface_data.items():
    E.req(all(x.denominator==1 for x in row['values']),'integral generic surface normal products and tangent Pontryagin number')
    E.req(row['values'][3]<=0 and row['values'][3]%3==0,'ruled surface tangent Pontryagin number is negative three times blowup count')
    inferred_blowdowns-=int(row['values'][3]/3)
    row['physical_pair']=surface_pair(row['physical_weights'],row['values']);addto(surface_sum,row['physical_pair'])
E.req(inferred_blowdowns==363,'auxiliary tangent products recover total 363 blowups')

# Compact corner strata, with exact reciprocal curve maps and complete
# regular two-dimensional quotient fans for compact surfaces.
compact_sums={};compact_records={}
for end,data in ends.items():
    delta={'zero':(-1,0,0,0),'one':(0,1,0,0),'infinity':(1,0,0,0)}[end]
    total=[F(0),F(0)];records=[]
    for gid,g in enumerate(fixed['ends'][end]['components']):
        if g['kind']!='compact':continue
        dim=g['dimension'];normal,charts=transported_group(g,data,end)
        if dim==0:
            E.req(len(charts)==1,'compact point has one full regular chart')
            B=charts[0][1];w=E.matvec(inverse(B),delta);E.req(all(w),'compact point has four nonzero weights');W=math.prod(w)
            pair=(-F(1,W),-F(sum(a*a for a in w),W));record={'dimension':0,'chart':B,'weights':w,'pair':pair}
        elif dim==1:
            E.req(len(charts)==2,'compact curve has two reciprocal tangent charts')
            t=[next(v for v in B if v not in normal) for idx,B in charts];B=tuple(normal)+(t[0],);J=inverse(B)
            wall=tuple(-x for x in E.matvec(J,vecsum(*t)));E.req(wall[-1]==0,'compact curve quotient rays are primitive opposites')
            w=E.matvec(J,delta);E.req(w[-1]==0 and all(w[:-1]),'compact curve physical tangent-normal split')
            pair=curve_pair(w[:-1],wall[:-1]);record={'dimension':1,'normal_rays':normal,'tangent_lifts':t,'weights':w[:-1],'degrees':wall[:-1],'pair':pair}
        else:
            E.req(dim==2 and len(normal)==2,'compact corner has at most surface dimension')
            B0=charts[0][1];I0=inverse(B0);w0=E.matvec(I0,delta);nminus=B0[next(i for i,w in enumerate(w0) if w<0)];nplus=B0[next(i for i,w in enumerate(w0) if w>0)]
            base=(nminus,nplus)+tuple(v for v in B0 if v not in normal);Jbase=inverse(base);physical=E.matvec(Jbase,delta)[:2]
            local=[];qverts=set();qedges=set()
            for idx,C in charts:
                B=(nminus,nplus)+tuple(v for v in C if v not in normal);J=inverse(B)
                E.req(E.matvec(J,delta)==physical+(0,0),'labelled compact surface physical normal weights constant')
                quotient=[E.matvec(Jbase,v)[2:] for v in B[2:]]
                E.req(all(math.gcd(*q)==1 for q in quotient),'primitive compact quotient rays')
                E.req(abs(quotient[0][0]*quotient[1][1]-quotient[0][1]*quotient[1][0])==1,'regular compact quotient cone')
                qverts.update(quotient);edge=key(quotient);E.req(edge not in qedges,'unique compact quotient cone');qedges.add(edge);local.append((B,J))
            ordered=sorted(qverts,key=cmp_to_key(angle_cmp));E.req(len(ordered)==len(qedges)==len(charts),'full cyclic compact surface chart graph')
            for i,a in enumerate(ordered):
                b=ordered[(i+1)%len(ordered)];E.req(a[0]*b[1]-a[1]*b[0]==1 and key((a,b)) in qedges,'complete positively ordered quotient fan')
            for k in range(1,1001):
                aux=tuple(base[2][i]+k*base[3][i] for i in range(4))
                if all(all(E.matvec(J,aux)[2:]) for B,J in local):break
            else:raise AssertionError('no bounded generic auxiliary cocharacter')
            values=[F(0),F(0),F(0),F(0)];point_rows=[]
            for B,J in local:
                r,s,a,b=E.matvec(J,aux);den=a*b;term=(F(r*r,den),F(r*s,den),F(s*s,den),F(a*a+b*b,den))
                addto(values,term);point_rows.append({'cone':B,'auxiliary_weights':[r,s,a,b],'contribution':term})
            E.req(all(x.denominator==1 for x in values),'integral compact surface products')
            E.req(values[3]==12-3*len(charts),'compact toric tangent Pontryagin check from fan Euler number')
            pair=surface_pair(physical,values);record={'dimension':2,'normal_rays':[nminus,nplus],'physical_weights':physical,'quotient_rays':ordered,'auxiliary_cocharacter':aux,'normal_squares_mixed_tangent_p1':values,'isolated_points':point_rows,'pair':pair}
        addto(total,pair);record['component']=gid;records.append(record)
    compact_sums[end]=total;compact_records[end]=records

expected_curves=[F(-22185893699497035018068251,585209205153798559488000),F(3004030813267808219605753,34424070891399915264000)]
expected_surfaces=[F(4781015843,177811200),F(22829165231,889056000)]
expected_compact={'zero':[F(5345300294108331663024931,585209205153798559488000),F(-3031194659484189521871217,34424070891399915264000)],'one':[F(6),F(44)],'infinity':[F(-64,9),F(-404,9)]}
E.req(curve_sum==expected_curves,'complete printed generic curve pair')
E.req(surface_sum==expected_surfaces,'complete printed generic surface pair')
E.req(compact_sums==expected_compact,'all complete printed compact corner pairs')
closed=curve_sum.copy();addto(closed,surface_sum)
for pair in compact_sums.values():addto(closed,pair)
E.req(closed==[F(-3),F(24)],'closed physical contribution before lower doubles')
receipt={'run':'S6_PROOF_AND_PROVENANCE_C2','credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode','agent':'/root/later_state','utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'PASS','seconds':round(time.monotonic()-tick,3),'checks':E.CHECKS,'generic_curve_sum':curve_sum,'generic_surface_sum':surface_sum,'compact_sums':compact_sums,'closed_pair':closed,'generic_auxiliary_isolated_points':isolated_count,'tangent_p1_inferred_blowups':inferred_blowdowns,'maximum_zero_clutch_height':max_zero_height,'curve_records':curve_rows,'generic_surface_records':surface_data,'compact_records':compact_records,'all_common_clutches':[{'cone':C,**v} for C,v in clutches.items()],'input_hashes':{n:hashlib.sha256((HERE/n).read_bytes()).hexdigest() for n in ['new_common_positive_regular.json','new_zero_endpoint.json','new_one_endpoint.json','new_infinity_endpoint.json','new_fixed_faces.json']},'scope':'New exact normal-product reconstruction from newly produced complete fans and printed full character maps. Generic surface products use independently implemented auxiliary localization, not a stored contraction list. Compact surface products use their reconstructed complete toric quotient fans and a generic auxiliary cocharacter. The analytic source/point Cartier modules, geometric smoothness/properness of the atlas, normal-link localization theorem, physical orientation and six lower/reference doubles remain separate proof inputs. No historical source arrays or supplied normal producer was imported.'}
(HERE/'new_normal_products.json').write_text(json.dumps(E.enc(receipt),indent=2)+'\n')
print(json.dumps(E.enc({k:receipt[k] for k in ['status','seconds','checks','generic_curve_sum','generic_surface_sum','compact_sums','closed_pair','generic_auxiliary_isolated_points','tangent_p1_inferred_blowups']})),flush=True)
