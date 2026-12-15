"""Independent fixed-face incidence and full generic ownership for K107 E152.
GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root/later_state; C2.
No historical fixed-locus list or normal-product array is read.
"""
from pathlib import Path
from collections import defaultdict,deque,Counter
from itertools import combinations
import json, hashlib, datetime
import reconstruct_ends_new as E

HERE=Path(__file__).resolve().parent
def facekey(face):return tuple(sorted(tuple(v) for v in face))
def load(name):return json.loads((HERE/name).read_text())
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))

def components(charts,periods,word):
    faces={};bychart={}
    for i,chart in enumerate(charts):
        rays=chart.get('cone',chart.get('rays'));w=chart['physical_weights']
        F=facekey(v for v,a in zip(rays,w) if a)
        E.req(len(F)>=2,'minimal fixed face has at least two rays')
        faces.setdefault(F,[]).append(i);bychart[facekey(rays)]=F
    adjacency=defaultdict(list);period_edges=[]
    for pair in periods:
        sf=facekey(pair.get('source',pair.get('source_face')));tf=facekey(pair.get('target',pair.get('target_face')))
        i,j=pair['word']
        for size in range(2,len(sf)+1):
            for candidate in combinations(sf,size):
                f=facekey(candidate)
                if f not in faces:continue
                g=facekey(word(v,i,j) for v in f)
                E.req(g in faces and set(g)<=set(tf),'transported minimal fixed face occurs in target chart')
                adjacency[f].append((g,(i,j)));adjacency[g].append((f,(-i,-j)))
                period_edges.append({'source':f,'target':g,'word':[i,j]})
    seen={};groups=[]
    for start in sorted(faces):
        if start in seen:continue
        number=len(groups);pot={start:(0,0)};queue=deque([start]);cycles=set();members=[]
        while queue:
            f=queue.popleft();seen[f]=number;members.append(f)
            for g,w in adjacency[f]:
                v=add(pot[f],w)
                if g in pot:
                    cycle=sub(v,pot[g])
                    if any(cycle):cycles.add(cycle)
                else:pot[g]=v;queue.append(g)
        E.req(len({len(f) for f in members})==1,'fixed component dimension consistent')
        groups.append({'normal_rank':len(start),'faces':members,'charts':sorted(i for f in members for i in faces[f]),'period_potentials':[{'face':f,'word':pot[f]} for f in members],'nonzero_period_cycles':sorted(cycles)})
    return seen,groups,bychart,period_edges

common=load('new_common_positive_regular.json')
cf,cgroups,cc,cedges=components(common['parent_maps'],common['period_maps'],lambda v,i,j:(v[0]+(9*i+4*j)*v[2],v[1]+(3*i+3*j)*v[2],v[2]))
ccount=Counter({4-n:sum(g['normal_rank']==n for g in cgroups) for n in (2,3)})
E.req(dict(ccount)=={1:1006,2:115},'generic curve and surface counts from actual fan')
E.req(all(not g['nonzero_period_cycles'] for g in cgroups),'closed generic fixed components have no residual period cycles')
outputs={};summary={}

for end in ['one','infinity','zero']:
    data=load('new_'+end+'_endpoint.json')
    fg,groups,chartfaces,pedges=components(data['chart_maps'],data['period_maps'],lambda v,i,j: E.word(v,i,j,end))
    counts=Counter()
    for g in groups:
        kinds=set()
        for f in g['faces']:
            kinds.add('generic' if all(v[3]==0 for v in f) else 'lower' if all(v[2]==0 for v in f) else 'compact')
        E.req(len(kinds)==1,'fixed component generic/compact/lower type is consistent')
        kind=kinds.pop();dim=4-g['normal_rank'];g['kind']=kind;g['dimension']=dim;counts[(kind,dim)]+=1
        if kind!='lower':E.req(not g['nonzero_period_cycles'],'closed fixed component has no residual native period cycle')
        else:E.req(bool(g['nonzero_period_cycles']),'each lower component carries a nonzero native period cycle')
    expected={'one':{('generic',1):1006,('generic',2):115,('compact',0):30,('lower',2):6},'infinity':{('generic',1):1006,('generic',2):115,('compact',0):200,('compact',1):30},'zero':{('generic',1):1006,('generic',2):115,('compact',0):9567,('compact',1):916,('compact',2):52}}[end]
    E.req(dict(counts)==expected,'complete '+end+' fixed component counts')
    generic_owners={}
    for chart in data['chart_maps']:
        B=facekey(chart['cone'])
        for face in combinations(B,3):
            if all(v[3]==0 for v in face):
                E.req(face not in generic_owners,'unique upper facet owner');generic_owners[face]=B
    images=defaultdict(set);owner_arrows=[]
    for cell in common['cones']:
        p=cell['parents'];C=facekey(cell['rays'])
        if end=='one':
            i,j=p['one_word'];A=((0,1,9*i+4*j,6*(2*i+j)),(-1,0,3*i+3*j,0),(0,0,1,0),(0,0,0,1))
        elif end=='zero':
            i,j=p['zero_word'];A=((-1,-1,9*i+4*j,-3*i-2*j),(0,1,3*i+3*j,3*i+2*j),(0,0,1,0),(0,0,0,1))
        else:i=j=0;A=((1,0,0,0),(0,1,0,0),(0,0,1,1),(0,0,0,-1))
        columns=tuple(tuple(A[r][s] for r in range(4)) for s in range(4));J=E.invdata(columns)[1]
        native=facekey(E.matvec(J,v+(0,)) for v in C)
        E.req(native in generic_owners,'each common chart has an endpoint upper owner')
        B=generic_owners[native];normal=chartfaces[B]
        E.req(set(normal)<=set(native),'upper owner fixed face is generic')
        transported=facekey(E.matvec(A,v)[:3] for v in normal)
        E.req(transported==cc[C],'full owner maps precisely the minimal physical face')
        source_id=fg[normal];target_id=cf[transported];images[source_id].add(target_id)
        owner_arrows.append({'native_upper':native,'owner':B,'parent_word':[i,j],'native_fixed_face':normal,'common_fixed_face':transported,'native_component':source_id,'common_component':target_id})
    generic_ids={i for i,g in enumerate(groups) if g['kind']=='generic'}
    E.req(set(images)==generic_ids and all(len(v)==1 for v in images.values()),'every generic endpoint component has one consistent common owner')
    E.req({next(iter(v)) for v in images.values()}==set(range(len(cgroups))),'every common component is owned at endpoint')
    E.req(len(images)==len(cgroups),'generic component ownership is bijective')
    summary[end]={kind+'_'+str(dim):n for (kind,dim),n in sorted(counts.items())}
    outputs[end]={'counts':summary[end],'components':groups,'period_face_edges':pedges,'generic_owner_arrows':owner_arrows}

receipt={'run':'S6_PROOF_AND_PROVENANCE_C2','credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode','agent':'/root/later_state','utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'PASS','checks':E.CHECKS,'generic_counts':dict(ccount),'endpoint_counts':summary,'inputs':{name:hashlib.sha256((HERE/name).read_bytes()).hexdigest() for name in ['new_common_positive_regular.json','new_one_endpoint.json','new_infinity_endpoint.json','new_zero_endpoint.json']},'common_components':cgroups,'common_period_face_edges':cedges,'ends':outputs,'scope':'New fixed-face incidence reconstruction and exact generic ownership from complete rays, physical weights and actual period identifications. It checks residual period cycles of the six lower surfaces. It does not derive point-graph analytic extension, normal-line intersection products, contraction histories or physical localization formulas.'}
(HERE/'new_fixed_faces.json').write_text(json.dumps(E.enc(receipt),indent=2)+'\n')
print(json.dumps(E.enc({'status':'PASS','checks':E.CHECKS,'generic_counts':dict(ccount),'endpoint_counts':summary})),flush=True)
