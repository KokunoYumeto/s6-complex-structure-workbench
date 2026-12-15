#!/usr/bin/env python3
"""Outward interval evaluation of every exact row-11 moment.

Run with python-flint==0.9.0 after row11_moments.cpp. The result certifies
the finite CM derivative sum and its error bounds. Its interpretation as
the elliptic-curve derivative additionally uses the separately stated
conductor, root number, coefficient identity, and functional equation.
"""
from pathlib import Path
import json, hashlib, datetime
import flint
from flint import arb,ctx
from ball_derivatives import E1,real_period

B=Path(__file__).resolve().parent
ctx.prec=512
PI=arb.pi();c=2*PI/30285563
M=313306309;K=24
assert c*M>=65 and c*M<66
assert c>arb(1)/5000000
f=B/'row11_moments.jsonl'
lines=[json.loads(line) for line in f.read_text().splitlines()]
assert lines[0]['limit']==M and lines[0]['degree']==K
assert lines[1]['type']=='direct' and len(lines[1]['coefficients'])==256
assert lines[-1]['type']=='complete'
blocks=lines[2:-1];assert len(blocks)==lines[-1]['blocks']
total=arb(0)
for n,an in enumerate(lines[1]['coefficients'],1):
    total+=arb(an)*E1(c*n)/n
taylor_error=arb(0);count=256;last=256
for row in blocks:
    lo,hi,n0,R=[row[k] for k in ('lo','hi','center','radius')]
    assert row['type']=='block' and lo==last+1
    assert R==lo//127 and n0==lo+R and hi==min(M,lo+2*R)
    assert 128*R<=n0 and 0<R<n0
    moments=list(map(int,row['moments']));assert len(moments)==K+1
    for k,moment in enumerate(moments):
        assert abs(moment)<=row['sumabs']*R**k
    x=c*n0
    assert x>0 and x<66
    ec=(-x).exp();g=ec;phi=E1(x)
    invn=arb(1)/n0;power=invn
    subtotal=phi*moments[0]*power
    for k in range(1,K+1):
        phi=-phi-g/k
        ec=-ec*x/k
        g=ec-g
        power*=invn
        subtotal+=phi*moments[k]*power
    total+=subtotal
    q=arb(2)*R/n0
    # |E1(x(1+s))/(1+s)| < 24 for |s|=1/2, by the printed
    # elementary integral bound at x/2>1/40000. Cauchy's inequality.
    taylor_error+=2*24*row['sumabs']/arb(n0)*q**25/(1-q)
    count+=hi-lo+1;last=hi
assert last==M and count==M
assert sum(r['hi']-r['lo']+1 for r in blocks)==lines[-1]['block_coefficient_count']
assert sum(r['nonzero'] for r in blocks)==lines[-1]['block_nonzero']
assert sum(r['sumabs'] for r in blocks)==lines[-1]['block_sumabs']
total*=2
finite_radius=total.rad()
assert finite_radius<arb('1e-100')
uniform_taylor=48*arb(M)*(M+1)/257/64**25/(1-arb(1)/64)
assert taylor_error<uniform_taylor and uniform_taylor<arb('1.31e-29')
total+=arb(0,uniform_taylor)
x=c*(M+1)
tail=4*(-x).exp()/(x*(1-(-c).exp()))
total+=arb(0,tail)
model=json.loads((B/'input.json').read_text())['models'][10]
_,_,a3,a4,a6,_=model
d=185801
assert -48*a4==d*d*(-48*(-2174420))
assert -216*(a3*a3+4*a6)==d**3*(-216*(1+4*1234136692))
omega,period_tail=real_period(11,a3,a4,a6)
rho=total/omega
assert total>0 and rho>0
assert abs(rho-arb('1247.32180615'))<arb('1e-8')
assert abs(rho-arb('1247.321806154531'))<arb('1e-12')
out={'identity':'GPT-6 Astra (OpenAI), ChatGPT Pro mode',
     'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
     'python_flint':flint.__version__,'precision_bits':ctx.prec,
     'status':'PASS: exact full CM moments, finite outward kernel/period arithmetic, global Taylor and infinite tails; analytic theorem/local-data joins remain separate',
     'input_sha256':hashlib.sha256((B/'input.json').read_bytes()).hexdigest(),
     'moments_sha256':hashlib.sha256(f.read_bytes()).hexdigest(),
     'coefficient_generator_sha256':hashlib.sha256((B/'row11_moments.cpp').read_bytes()).hexdigest(),
     'limit':M,'direct_count':256,'blocks':len(blocks),'degree':K,
     'block_statistics':lines[-1],
     'finite_kernel_and_rounding_radius':str(finite_radius),
     'summed_taylor_error':str(taylor_error),
     'uniform_taylor_error':str(uniform_taylor),
     'Taylor_bound_used_in_derivative':'uniform_taylor_error; independent of block sumabs statistics',
     'derivative_infinite_tail':str(tail),'derivative_ball':str(total),
     'full_real_period_ball':str(omega),'E4_tail':str(period_tail),'ratio_ball':str(rho),
     'printed_8_decimal_check':True,'printed_12_decimal_centre':'1247.321806154531',
     'printed_1e-12_error_check':True,'strictly_positive':True}
(B/'row11_ball.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
