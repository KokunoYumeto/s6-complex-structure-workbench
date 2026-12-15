#!/usr/bin/env python3
"""Fresh directed central-value and height enclosures for the six rows of0014.

Finite CM moments/direct point counts are inputs. Identification with the
elliptic L-functions, Manin factors, denominator and source joins are separate.
Uses python-flint0.9.0 with512-bit outward balls, never floating L-value zeros.
"""
import json,hashlib,datetime
from pathlib import Path
from fractions import Fraction
import flint
from flint import arb,ctx
from ball_derivatives import real_period
B=Path(__file__).resolve().parent
ctx.prec=512
pi=arb.pi()
models=json.loads((B/'input.json').read_text())['models']
inputs=json.loads((B/'auxiliary_inputs.json').read_text())
ratios={2:64,4:64,6:8,9:16,10:400,11:64}
q_expected={2:8,4:32,6:8,9:16,10:16,11:576}
printed_central_errors={2:'3e-24',4:'3e-22',6:'3e-24',9:'4e-23',10:'2e-22',11:'5e-17'}
printed_fricke_intervals={2:((410,411),(820,821)),4:((237,238),(475,476)),6:((-100,-99),(-199,-198)),9:((54,55),(108,109)),10:((1097,1098),(2194,2195)),11:((1080751,1080752),(2161502,2161503))}
height_factors={2:6912,4:4096,6:729,9:1,10:1,11:1}
Ds=[-8,-12,-16,-28,-7,-11,-19,-27,-43,-67,-163]

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def a_fraction(f):return arb(f.numerator)/f.denominator
def height(i):
    T=arb(abs(Ds[i-1])).sqrt()/2
    Q=(-2*pi*T).exp();q=Q if i<=4 else -Q
    Y=arb(2)/5;M=40;a=Q*(2*pi*Y).exp()
    ftail=16/(1-Q)*a**(M+1)*(M+1-M*a)/(1-a)**2
    def fun(y):
        z=1/(pi*y).cosh()**2-arb(1)/3;qn=q
        for n in range(1,M+1):
            z+=8*n*qn/(1-qn)*(1-(-1)**n*(2*pi*n*y).cosh());qn*=q
        return z+arb(0,ftail)
    lo,hi=Fraction(1,3),Fraction(2,5)
    assert fun(a_fraction(lo))>0 and fun(a_fraction(hi))<0
    for k in range(160):
        mid=(lo+hi)/2;z=fun(a_fraction(mid))
        if z>0:lo=mid
        elif z<0:hi=mid
        else:raise AssertionError('increase precision, midpoint sign unresolved')
    y=a_fraction((lo+hi)/2);rad=a_fraction((hi-lo)/2)
    logN=(2*(pi*y).cosh()).log()-pi*T/6-pi*y*y/T
    qn=q
    for n in range(1,M+1):
        plus=1+qn*(2*pi*y).exp();minus=1+qn*(-2*pi*y).exp()
        assert plus>0 and minus>0
        logN+=plus.log()+minus.log();qn*=q
    tail=2*(2*pi*Y).exp()*Q**(M+1)/((1-Q)*(1-(2*pi*Y).exp()*Q**(M+1)))
    logN+=arb(0,tail+6*rad)
    h=arb(height_factors[i]).log()/12-logN
    assert h>0 and h.rad()<arb('1e-45')
    return h,dict(bisections=160,terms=M,root_bracket=[str(lo),str(hi)],F_tail=str(ftail),log_product_tail=str(tail),logN_ball=str(logN))

def tail_fricke(c,M):
    q=(-c).exp()
    return 2*q**(M+1)*((M+1)/(1-q)+q/(1-q)**2)

results=[]
for spec in inputs:
    i=spec['i'];M=spec['cutoff'];c=2*pi/spec['sqrtN']
    assert c*M>=65 and c*M<66
    scales=[arb(1),arb(2).sqrt(),1/arb(2).sqrt()]
    values=[arb(0),arb(0),arb(0)]
    if i==2:
        path=B/'auxiliary_row2_coefficients.json';data=json.loads(path.read_text());coeff=data['coefficients']
        assert len(coeff)==M==data['limit']
        for n,an in enumerate(coeff,1):
            if an:
                for j,scale in enumerate(scales):values[j]+=an*(-c*scale*n).exp()/(n if j==0 else 1)
        taylor=[arb(0)]*3;blocks=0
    else:
        path=B/f'auxiliary_row{i}_moments.jsonl';data=[json.loads(s) for s in path.read_text().splitlines()]
        assert data[0]['limit']==M and data[0]['D']==spec['CM_prime'] and data[0]['d']==spec['fundamental_twist']
        assert data[-1]['type']=='complete'
        for n,an in enumerate(data[1]['coefficients'],1):
            for j,scale in enumerate(scales):values[j]+=an*(-c*scale*n).exp()/(n if j==0 else 1)
        last=256
        for row in data[2:-1]:
            lo,hi,n0,R=[row[k] for k in ['lo','hi','center','radius']]
            assert lo==last+1 and R==lo//127 and n0==lo+R and hi==min(M,lo+2*R) and 128*R<=n0
            moments=list(map(int,row['moments']));assert len(moments)==25
            for j,scale in enumerate(scales):
                x=c*scale*n0;ec=(-x).exp();g=ec;power=arb(1)/n0 if j==0 else arb(1)
                total=g*moments[0]*power
                for k in range(1,25):
                    ec=-ec*x/k;g=ec-g if j==0 else ec;power/=n0;total+=g*moments[k]*power
                values[j]+=total
            last=hi
        assert last==M
        taylor=[2*arb(M)*(M+1)/257/64**25/(1-arb(1)/64),arb(M)*(M+1)/64**25/(1-arb(1)/64),arb(M)*(M+1)/64**25/(1-arb(1)/64)]
        blocks=len(data)-3;assert blocks==data[-1]['blocks']
    tails=[2*(-c*(M+1)).exp()/(1-(-c).exp()),tail_fricke(c*scales[1],M),tail_fricke(c*scales[2],M)]
    finite_radii=[str(v.rad()) for v in values]
    for j in range(3):values[j]+=arb(0,taylor[j]+tails[j])
    central=2*values[0]
    assert values[1]*values[2]>0 and (values[2]-2*values[1]).contains(0)
    for value,(lower,upper) in zip(values[1:],printed_fricke_intervals[i]):
        assert value>lower and value<upper, (i,str(value),lower,upper)
    _,_,a3,a4,a6,_=models[i-1];D=spec['auxiliary_D']
    aux_a4=D*D*a4;aux_a6=(D**3*(a3*a3+4*a6)-a3*a3)//4
    assert 4*aux_a6+a3*a3==D**3*(a3*a3+4*a6)
    # Original models have c6<0; all six twisting parameters D are negative.
    # The discriminant sign is preserved by D^6 (positive in rows two and four).
    # The twist reverses c6, so the real generator becomes kappa, instead of
    # T*kappa (rectangular) or2T*kappa (triangular), and kappa scales by|D|^-1/2.
    target_omega,period_tail=real_period(i,a3,a4,a6)
    T=arb(abs(Ds[i-1])).sqrt()/2
    omega=target_omega/(arb(abs(D)).sqrt()*(T if i<=4 else 2*T))
    r=central/omega
    assert abs(r-ratios[i])<arb(printed_central_errors[i])
    h,height_receipt=height(i)
    # Derivative centres and radius certified separately in0011, including row11.
    derivative_centres={2:'5.134398425738',4:'31.810139794199',6:'3.428873379051',9:'9.629273918234',10:'16.042388578306',11:'1247.321806154531'}
    derivative=arb(derivative_centres[i])+arb(0,arb('1e-12'))
    quotient=derivative/h;assert abs(quotient-q_expected[i])<arb('4e-12'), (i,str(h),str(derivative),str(quotient))
    # This isolation is CONDITIONAL on the separately proved denominator bound.
    denominator_bound=4*ratios[i]
    assert abs(quotient-q_expected[i])<arb(1)/(2*denominator_bound*denominator_bound)
    results.append(dict(row=i,spec=spec,input_sha256=sha(path),blocks=blocks,finite_radii=finite_radii,
                        taylor_radii=[str(t) for t in taylor],infinite_tails=[str(t) for t in tails],
                        Fricke_A=str(values[1]),Fricke_B=str(values[2]),Fricke_root_number_plus_one=True,
                        central_ball=str(central),full_real_period=str(omega),period_tail=str(period_tail),
                        central_ratio_ball=str(r),central_integer_candidate=ratios[i],printed_central_error_bound=printed_central_errors[i],printed_quotient_error_bound='4e-12',printed_Fricke_intervals=printed_fricke_intervals[i],
                        height_ball=str(h),height_certificate=height_receipt,
                        target_quotient_ball=str(quotient),target_integer_candidate=q_expected[i],
                        denominator_bound_if_Manin_join_passes=denominator_bound))
    print(i,str(r),str(h),str(quotient),flush=True)
out={'identity':'GPT-6 Astra (OpenAI), ChatGPT Pro mode','utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
     'precision_bits':ctx.prec,'python_flint':flint.__version__,'status':'Finite interval calculations PASS; exact central integers/leading factors require separate Manin, conductor, torsion and source-theorem joins. No closure by numerical matching.',
     'script_sha256':sha(Path(__file__)),'moment_generator_sha256':sha(B/'auxiliary_moments.cpp'),'point_counter_sha256':sha(B/'auxiliary_point_counts.cpp'),
     'results':results}
(B/'auxiliary_balls.json').write_text(json.dumps(out,indent=2)+'\n')
