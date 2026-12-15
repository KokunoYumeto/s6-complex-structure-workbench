#!/usr/bin/env python3
"""Check every coefficient in rows6,9,10 from the printed IA08 identity."""
from pathlib import Path
import json,ast,hashlib,datetime,math
B=Path(__file__).resolve().parent
def table(p):
    t=[-1]*p;t[0]=0
    for r in range(1,p):t[r*r%p]=1
    return t
def inv(a2,a3,a4,a6):
    b2=4*a2;b4=2*a4;b6=a3*a3+4*a6
    return b2*b2-24*b4,-b2**3+36*b2*b4-216*b6
def main():
    inp=json.loads((B/'input.json').read_text());out=[]
    bases={6:(11,21,-1,-7,10,[3,7]),9:(43,21,0,-860,9707,[3,7]),10:(67,217,0,-7370,243528,[7,31])}
    for i,(s,d,a2,a4base,a6base,primes) in bases.items():
        _,j,a3,a4,a6,yp=inp['models'][i-1]
        c4,c6=inv(0,a3,a4,a6);b4,b6=inv(a2,1,a4base,a6base)
        assert c4==d*d*b4 and c6==d**3*b6
        f=B/f'coeff_{i:02}.txt';lines=f.read_text().splitlines();N,M,w=map(int,lines[0].split());expected=ast.literal_eval(lines[1])
        assert N==(s*d)**2
        chi=table(s);twists=[(p,table(p)) for p in primes]
        def twist(n):
            v=1
            for p,t in twists:v*=t[n%p]
            return v
        got=[0]*(M+1)
        for a in range(1,math.isqrt(M)+1):got[a*a]+=chi[a%s]*a*twist(a*a)
        pairs=0
        for v in range(1,math.isqrt(4*M//s)+1):
            top=math.isqrt(4*M-s*v*v)
            for u in range(1 if v%2 else 2,top+1,2):
                n=(u*u+s*v*v)//4
                got[n]+=chi[((s+1)*u//2)%s]*u*twist(n);pairs+=1
        assert got[1:]==expected
        out.append({'row':i,'s':s,'d':d,'cutoff':M,'conjugate_pairs':pairs,'model_invariant_twist_identity':True,'coefficient_sha256':hashlib.sha256(f.read_bytes()).hexdigest()})
        print(i,'PASS all',M,'coefficients',flush=True)
    (B/'cm_coefficient_replay.json').write_text(json.dumps({'identity':'GPT-6 Astra (OpenAI), ChatGPT Pro mode','utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'source_sha256':inp['source_sha256'],'status':'PASS: three complete coefficient vectors checked against the all-coefficient theorem IA08','rows':out},indent=2)+'\n')
if __name__=='__main__':main()
