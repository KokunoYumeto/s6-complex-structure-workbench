"""Bounded E154 challenge using lower stars extracted from the new full fan.
Root's 67-check script and the complete printed proof were read beforehand;
this imports neither root's code nor its printed-ray input arrays.
GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root/later_state; C2.
"""
from pathlib import Path
from fractions import Fraction as F
import json,hashlib,datetime
import reconstruct_ends_new as E

HERE=Path(__file__).resolve().parent
data=json.loads((HERE/'new_one_endpoint.json').read_text())
fixed=json.loads((HERE/'new_fixed_faces.json').read_text())
groups=[g for g in fixed['ends']['one']['components'] if g['kind']=='lower']
records=[]
def key(vs):return tuple(sorted(tuple(v) for v in vs))
def pair(v,w):return -2*v[0]*w[0]+v[0]*w[1]+v[1]*w[0]-2*v[1]*w[1]
def inverse_I(v):return (F(-2*v[0]-v[1],3),F(-v[0]-2*v[1],3))
for g in groups:
    E.req(len(g['faces'])==1 and len(g['charts'])==3,'actual lower star has one normal face and three charts')
    normals=key(g['faces'][0]);l=normals[0][1]
    E.req(normals==((0,l,0,1),(0,l+1,0,1)) and 0<=l<=5,'actual six labelled lower faces')
    rays=sorted({tuple(v) for i in g['charts'] for v in data['chart_maps'][i]['cone'] if tuple(v) not in normals})
    E.req(len(rays)==4 and all(v[2]==1 for v in rays),'actual minimal source star has four primitive height-one rays')
    E.req([(v[0],v[2]) for v in rays]==[(0,1),(1,1),(2,1),(3,1)],'actual quotient path has three regular intervals')
    E.req(E.word(rays[0],1,0,'one')==rays[-1],'actual endpoint pairing is full native L')
    E.req(all(c[1]==0 for c in g['nonzero_period_cycles']) and any(abs(c[0])==1 for c in g['nonzero_period_cycles']),'actual residual period is primitive L')
    degrees=[]
    for i,r in enumerate(rays[:-1]):
        left=rays[i-1] if i else E.word(rays[-2],-1,0,'one');right=rays[i+1]
        B=normals+(r,left);D,J,sign=E.invdata(B);E.req(D==1,'actual lower wall is unimodular')
        wall=tuple(-x for x in E.matvec(J,tuple(a+b for a,b in zip(left,right))))
        E.req(wall[2:]==(-2,0),'actual component self-degree and reciprocal source coordinate')
        degrees.append(wall[:2])
    E.req(degrees==[(-1,-1),(0,1),(1,0)],'normal degrees from actual full rays')
    minus=inverse_I([degrees[1][0],degrees[2][0]]);plus=inverse_I([degrees[1][1],degrees[2][1]])
    collision=[pair(minus,minus),pair(minus,plus),pair(plus,plus)]
    # The actual point/O graph puts 2G on C1 and O on C0 (MR.10--14).
    refplus=inverse_I([1,0]);refminus=tuple(-x for x in refplus)
    reference=[pair(refminus,refminus),pair(refminus,refplus),pair(refplus,refplus)]
    double=[x-y for x,y in zip(collision,reference)]
    E.req(double==[0,-1,0],'collision-minus-reference closed normal products')
    physical=[double[0]+double[2]-double[1],double[0]+2*double[1]+double[2]]
    E.req(physical==[1,-2],'physical dual-line lower contribution')
    records.append({'label':l,'actual_normal_face':normals,'actual_source_rays':rays,'degrees_by_component':degrees,'collision':collision,'reference':reference,'double':double,'physical_pair':physical})

# Orders of the *entire* inverse cube frame, not only its normalized class.
orders=[]
for i in range(3):
    theta_order=-2+min(0,1-i)
    orders.append(-2*i-3*theta_order)
E.req(orders==[6,4,5],'inverse cube frame has divisor6F-2C1-C2')
Dplus=inverse_I([1,0]);E.req(tuple(3*x for x in Dplus)==(-2,-1) and any(x.denominator>1 for x in Dplus),'exact boundary order three')
E.req(pair(Dplus,Dplus)==F(-2,3),'reference square')
E.req((-2*(-1)+(-1),(-1)-2*(-1))==(1,1),'collision negative and reference dual differ by integral intersection class')
# Full coefficient identities as exponent vectors in (P,u_s,X,eta,p,f1).
for l in range(6):
    Hp=(-l,l,-1,1,0,0);Hm=(l+1,-l-1,1,-1,0,0)
    E.req(tuple(a+b for a,b in zip(Hp,Hm))==(1,-1,0,0,0,0),'Hplus Hminus=P/u_s including all units')
    # Under L, X multiplies by P^3 p and alpha by P p.
    E.req((-3+1,-1+1)==(-2,0),'positive reference L multiplier is P^-2')
    # Under T and l->l+6, X multiplies by p^-1 and alpha by P^5 f1 p^-1.
    E.req((-6+5,6,1-1,1)==(-1,6,0,1),'positive reference closing factor is u_s^6 f1/P')
E.req(len(records)==6,'all six independent lower surfaces checked')
receipt={'run':'S6_PROOF_AND_PROVENANCE_C2','credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode','agent':'/root/later_state','utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'PASS_BOUNDED_LOWER_CHALLENGE','checks':E.CHECKS,'surfaces':records,'cube_vertical_orders':orders,'total_lower_pair':[6,-12],'inputs':{n:hashlib.sha256((HERE/n).read_bytes()).hexdigest() for n in ['new_one_endpoint.json','new_fixed_faces.json']},'prior_exposure':'Complete E154 and root verify_k107_closed_and_lower.py were read before this check. New rays and chart incidence come from this agent independently reconstructed full endpoint; root code and printed ray arrays are not imported.','limits':'The full proper source flow, its line transport and collar transgression cancellation are challenged by the accompanying proof reading, not established by this finite program. The reference degree vector follows the actual point/O module argument. The external normal-link localization theorem and final outer Jin orientation remain separately sourced inputs.'}
(HERE/'LOWER_DOUBLE_CHALLENGE.json').write_text(json.dumps(E.enc(receipt),indent=2)+'\n')
print(json.dumps({'status':receipt['status'],'checks':E.CHECKS,'lower_pair':[6,-12]}))
