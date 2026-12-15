#!/usr/bin/env python3
"""Strict-sign interval certificate for the Fricke eigenvalue.

Conditional input is the modularity/conductor identification: for a
weight-two normalized newform of level N with functional-equation sign w,
f(i/(sqrt(2)*sqrt(N)))=2*w*f(i*sqrt(2)/sqrt(N)).
No numerical zero is used to infer a sign.
"""
from pathlib import Path
import json,ast,hashlib,datetime
import flint
from flint import arb,ctx
B=Path(__file__).resolve().parent
ctx.prec=512
PI=arb.pi();SQRT2=arb(2).sqrt()
PRINTED=[('-14.365','-14.364','-28.730','-28.728'),
         ('-2.123','-2.122','4.244','4.245'),
         ('-.071','-.070','.140','.141'),
         ('-16.384','-16.383','32.767','32.769'),
         ('.515','.516','-1.032','-1.030'),
         ('3.805','3.806','-7.612','-7.611'),
         ('.261','.262','-.524','-.523'),
         ('10.290','10.291','20.580','20.582'),
         ('1.024','1.025','-2.050','-2.049'),
         ('-4.734','-4.733','9.466','9.467'),
         ('-82222.052','-82222.050','164444.102','164444.104')]
def tail(c,M):
    q=(-c).exp()
    return 2*q**(M+1)*((M+1)/(1-q)+q/(1-q)**2)
def dense(coeff,c):
    A=arb(0);B=arb(0)
    for n,an in enumerate(coeff,1):
        if an:
            A+=an*(-c*SQRT2*n).exp()
            B+=an*(-c/SQRT2*n).exp()
    A+=arb(0,tail(c*SQRT2,len(coeff)))
    B+=arb(0,tail(c/SQRT2,len(coeff)))
    return A,B
def moments(c):
    lines=[json.loads(line) for line in (B/'row11_moments.jsonl').read_text().splitlines()]
    values=[];errors=[]
    for factor in (SQRT2,1/SQRT2):
        value=arb(0);error=arb(0)
        for n,an in enumerate(lines[1]['coefficients'],1):
            value+=an*(-c*factor*n).exp()
        last=256
        for row in lines[2:-1]:
            lo,hi,n0,R=[row[k] for k in ('lo','hi','center','radius')]
            assert lo==last+1 and R==lo//127 and 128*R<=n0
            terms=list(map(int,row['moments']));assert len(terms)==25
            x=c*factor*n0;ec=(-x).exp();power=arb(1)
            for k,m in enumerate(terms):
                if k:ec=-ec*x/k;power/=n0
                value+=ec*m*power
            q=arb(2)*R/n0
            error+=row['sumabs']*q**25/(1-q)
            last=hi
        assert last==313306309
        uniform_error=arb(last)*(last+1)/64**25/(1-arb(1)/64)
        assert error<uniform_error
        value+=arb(0,uniform_error)
        error_tail=tail(c*factor,last)
        value+=arb(0,error_tail)
        values.append(value);errors.append({'weighted_control':str(error),
            'uniform_Taylor_bound_used':str(uniform_error),'infinite_tail':str(error_tail)})
    return values,errors
rows=[]
for i in range(1,12):
    if i<11:
        text=(B/f'coeff_{i:02}.txt').read_text().splitlines()
        N,M,_=map(int,text[0].split());coeff=ast.literal_eval(text[1]);assert len(coeff)==M
        c=2*PI/arb(N).sqrt();A,BB=dense(coeff,c);errors=None
    else:
        N=30285563**2;M=313306309;c=2*PI/30285563
        (A,BB),errors=moments(c)
    assert A>0 or A<0,(i,A)
    assert BB>0 or BB<0,(i,BB)
    w=1 if (A>0)==(BB>0) else -1
    assert w==(1 if i in (1,8) else -1)
    assert (BB-2*w*A).contains(0),(i,A,BB)
    al,ah,bl,bh=map(arb,PRINTED[i-1])
    assert A>al and A<ah and BB>bl and BB<bh
    row={'row':i,'N':N,'M':M,'A_ball':str(A),'B_ball':str(BB),'w':w,
         'signs_strict':True,'Fricke_identity_interval_control':True,
         'printed_rational_intervals':PRINTED[i-1],'printed_interval_check':True,
         'row11_Taylor_and_infinite_tail_bounds':errors}
    rows.append(row);print(i,A,BB,w)
out={'identity':'GPT-6 Astra (OpenAI), ChatGPT Pro mode',
     'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
     'python_flint':flint.__version__,'precision_bits':ctx.prec,
     'status':'PASS: eleven strict sign comparisons; modularity and correct conductor are separate theorem/local inputs',
     'moments_sha256':hashlib.sha256((B/'row11_moments.jsonl').read_bytes()).hexdigest(),
     'rows':rows}
(B/'fricke_signs.json').write_text(json.dumps(out,indent=2)+'\n')
