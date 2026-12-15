#!/usr/bin/env python3
"""Fresh outward-ball replay of the first ten printed derivative ratios.

Run with python-flint==0.9.0. The coefficient files are separately checked;
this file certifies finite kernel/period arithmetic and explicit tails only.
It does not prove root numbers, modularity, or the Coates--Wiles theorem.
"""
from pathlib import Path
import ast, math, json, hashlib, datetime
import flint
from flint import arb,ctx

B=Path(__file__).resolve().parent
ctx.prec=512
PI=arb.pi();GAMMA=arb.const_euler()
TWO=arb(2)
D=[8,12,16,28,7,11,19,27,43,67,163]
EXPECTED=['28.71408723','5.13439843','2.13412085','31.81013979','1.86946271','3.42887338','0.36258335','78.03222042','9.62927392','16.04238858']
PRINTED_CENTRES=['28.714087227581','5.134398425738','2.134120849045','31.810139794199','1.869462708726','3.428873379051','0.362583348072','78.032220416370','9.629273918234','16.042388578306']
FAC401=math.factorial(401)
def G(x):
    total=((x.log()+GAMMA)**2)/2+PI**2/12
    term=-x
    total+=term
    for k in range(1,400):
        term=-term*x*(k*k)/((k+1)**3)
        total+=term
    error=x**401/(401*401*FAC401)
    assert x<66
    return total+arb(0,error)
def E1(x):
    total=-x.log()-GAMMA
    term=-x
    total-=term
    for k in range(1,400):
        term=-term*x*k/((k+1)**2)
        total-=term
    error=x**401/(401*FAC401)
    assert x<66
    return total+arb(0,error)
def real_period(i,a3,a4,a6):
    T=arb(D[i-1]).sqrt()/2
    r=(-2*PI*T).exp();q=r if i<=4 else -r
    E4=arb(1);qn=q
    for n in range(1,101):
        sig=sum(k**3 for k in range(1,n+1) if n%k==0)
        E4+=240*sig*qn;qn*=q
    A=101
    tail=480*r**A*(A**3/(1-r)+3*A*A*r/(1-r)**2+3*A*r*(1+r)/(1-r)**3+r*(1+4*r+r*r)/(1-r)**4)
    E4+=arb(0,tail)
    c4=-48*a4;c6=-216*(a3*a3+4*a6)
    delta=-64*a4**3-27*(a3*a3+4*a6)**2
    assert E4>0 and c6<0
    kappa=2*PI*(E4/c4).sqrt().sqrt()
    factor=(T if i<=4 else 2*T)*(2 if delta>0 else 1)
    return factor*kappa,tail
def main():
    inp=json.loads((B/'input.json').read_text());rows=[]
    for i,j,a3,a4,a6,yp in inp['models'][:10]:
        f=B/f'coeff_{i:02}.txt';lines=f.read_text().splitlines()
        assert len(lines)==2,'Re-running the GP writer appends; use a fresh directory'
        N,M,w=map(int,lines[0].split());coeff=ast.literal_eval(lines[1]);assert len(coeff)==M
        order=2 if i in (1,8) else 1
        assert w==(1 if order==2 else -1)
        c=2*PI/arb(N).sqrt();total=arb(0);count=0
        assert c*M>=65 and c*M<66
        for n,an in enumerate(coeff,1):
            if not an:continue
            x=c*n
            total+=an*(G(x) if order==2 else E1(x))/n
            count+=1
        total*=4 if order==2 else 2
        finite_radius=total.rad()
        assert finite_radius<arb('1e-100')
        x=c*(M+1)
        tail=(8 if order==2 else 4)*(-x).exp()/((x*x if order==2 else x)*(1-(-c).exp()))
        total+=arb(0,tail)
        omega,period_tail=real_period(i,a3,a4,a6)
        ratio=total/omega
        assert total>0 and ratio>0
        assert abs(ratio-arb(EXPECTED[i-1]))<arb('1e-8'),(i,str(ratio))
        assert abs(ratio-arb(PRINTED_CENTRES[i-1]))<arb('1e-12'),(i,str(ratio))
        row={'row':i,'N':N,'cutoff':M,'derivative_order':order,'nonzero_coefficients':count,
             'coefficient_sha256':hashlib.sha256(f.read_bytes()).hexdigest(),
             'derivative_ball':str(total),'derivative_infinite_tail':str(tail),
             'finite_kernel_and_rounding_radius':str(finite_radius),
             'full_real_period_ball':str(omega),'E4_tail':str(period_tail),'ratio_ball':str(ratio),
             'printed_8_decimal_check':True,'printed_12_decimal_centre':PRINTED_CENTRES[i-1],
             'printed_1e-12_error_check':True,'strictly_positive':True}
        rows.append(row);print(i,'ratio',ratio,flush=True)
    out={'identity':'GPT-6 Astra (OpenAI), ChatGPT Pro mode','utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
         'source_sha256':inp['source_sha256'],'python_flint':flint.__version__,'precision_bits':ctx.prec,
         'status':'PASS: ten outward-ball derivative/period ratios; coefficient provenance and analytic theorem/source gates are separate',
         'kernel_G_terms':400,'kernel_G_remainder':'x^401/(401^2*401!), alternating monotone tail; 0<x<66',
         'kernel_E1_terms':400,'kernel_E1_remainder':'x^401/(401*401!), alternating monotone tail; 0<x<66',
         'rows':rows}
    (B/'ball_derivatives.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
