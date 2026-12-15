"""New exact period-bound and generic full-unit comparison for IV E151.
GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root/later_state; C2.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json, datetime, hashlib
import reconstruct_ends_new as E

HERE=Path(__file__).resolve().parent
vertices={
 'one':[(0,0,0),(3,1,0),(3,6,6),(0,5,6)],
 'infinity':[(0,0,0),(-5,0,0),(-9,-3,0),(-9,-3,-1),(-4,-3,-1),(0,0,-1)],
 'zero':[(0,0,0),(-2,0,0),(-3,-3,0),(-3,-6,-1),(-1,-6,-1),(0,-3,-1)]}
printed={'one':[[-1,1],[-1,1]],'infinity':[[F(-13,9),F(13,9)],[-2,2]],'zero':[[F(-4,3),F(4,3)],[F(-7,5),F(7,5)]]}
bounds={};bounds_details={}
for end,verts in vertices.items():
    values=[[],[]];details=[]
    for v,w in product(verts,repeat=2):
        x,y0,y1=(v[k]-w[k] for k in range(3))
        if end=='one':n=[(5*x,6*x),(-x+3*y0,3*y1)];d=(15,18)
        elif end=='infinity':n=[(3*x-4*y0,x-4*y1),(-3*x+9*y0,9*y1)];d=(15,9)
        else:n=[(6*x-y0,x-y1),(-3*x+3*y0,3*y1)];d=(15,3)
        rows=[]
        for k,(a,b) in enumerate(n):
            ends=(F(a,d[0]),F(b,d[1]));values[k].extend(ends)
            rows.append({'numerator_coefficients':[a,b],'denominator_coefficients':d,'derivative_numerator':b*d[0]-a*d[1],'values_zero_infinity':ends})
        details.append({'vertices':[v,w],'coordinates':rows})
    actual=[[min(v),max(v)] for v in values]
    E.req(actual==printed[end],'exact complete period-search extrema for '+end)
    E.req(all(-2<=a<=b<=2 for a,b in actual),'finite [-2,2] search contains every integral period word')
    bounds[end]=actual;bounds_details[end]=details

common=json.loads((HERE/'new_common_positive_regular.json').read_text())
comparisons=[]
for cell in common['cones']:
    C=cell['rays'];p=cell['parents']
    for end in ['one','zero','infinity']:
        if end=='one':
            i,j=p['one_word'];A=((0,1,9*i+4*j,6*(2*i+j)),(-1,0,3*i+3*j,0),(0,0,1,0),(0,0,0,1))
            U=[(-3*i-2*j,3*i+2*j,0,0),(2*i+j,0,0,0)]
            stated_inverse=((0,-1,3*i+3*j,0),(1,0,-9*i-4*j,-6*(2*i+j)),(0,0,1,0),(0,0,0,1))
            stated_units=[(3*i+2*j,3*i+2*j,0,0),(0,-2*i-j,0,0)]
            delta=(0,1,0,0)
        elif end=='zero':
            i,j=p['zero_word'];A=((-1,-1,9*i+4*j,-3*i-2*j),(0,1,3*i+3*j,3*i+2*j),(0,0,1,0),(0,0,0,1))
            U=[(2*i+j,0,0,0)]
            stated_inverse=((-1,-1,12*i+7*j,0),(0,1,-3*i-3*j,-3*i-2*j),(0,0,1,0),(0,0,0,1))
            stated_units=[(2*i+j,0,0,0)]
            delta=(-1,0,0,0)
        else:
            i=j=0;A=((1,0,0,0),(0,1,0,0),(0,0,1,1),(0,0,0,-1));U=[]
            stated_inverse=A;stated_units=[];delta=(1,0,0,0)
        columns=tuple(tuple(A[r][s] for r in range(4)) for s in range(4))
        d,J,sign=E.invdata(columns);E.req(d==1,'unimodular native/common full character arrow')
        E.req(J==stated_inverse,'complete printed native/common inverse exponent matrix')
        inverse_units=[E.matvec(J,tuple(-x for x in u)) for u in U]
        E.req(inverse_units==stated_units,'complete printed reciprocal coefficient columns')
        E.req(E.matvec(A,delta)==(1,0,0,0),'same original physical cocharacter')
        preimages=[E.matvec(J,tuple(v)+(0,)) for v in C]
        E.req(all(E.matvec(A,v)==tuple(c)+(0,) for v,c in zip(preimages,C)),'both compositions on every primitive upper ray')
        E.req(all(E.support(v,end) and v[3]==0 for v in preimages),'full generic upper ray lies in correct native support')
        comparisons.append({'end':end,'word':[i,j],'common':C,'native':preimages,'matrix':A,'inverse':J,'units':U,'inverse_units':inverse_units})

data={'run':'S6_PROOF_AND_PROVENANCE_C2','credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode','agent':'/root/later_state','utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'PASS','checks':E.CHECKS,'input_common_sha256':hashlib.sha256((HERE/'new_common_positive_regular.json').read_bytes()).hexdigest(),'period_bounds':bounds,'rational_extrema':bounds_details,'full_upper_arrows':comparisons,'scope':'Every vertex difference gives a linear-fractional coordinate whose denominator is positive and whose derivative has constant sign on t>=0. Hence endpoints give exact global bounds. Every common cone is compared to all three native upper charts with complete integer matrices and printed unit columns. Analytic extension of Tate/source/point functions remains a separate manuscript argument.'}
(HERE/'period_bounds_and_units.json').write_text(json.dumps(E.enc(data),indent=2)+'\n')
print(json.dumps(E.enc({'status':data['status'],'checks':E.CHECKS,'period_bounds':bounds,'full_upper_arrows':len(comparisons)})),flush=True)
