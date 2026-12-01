"""Fresh exact arithmetic for K38's complete scalar-winding calculation.
The geometric proof and its source table were read before this computation.
"""
from fractions import Fraction
from math import gcd,lcm
from itertools import product
from pathlib import Path
import json,sympy as S

profiles=[('III*+3I1',2,[(1,2),(2,1)],['III*']),('III*+II+I1',2,[(1,2),(2,1)],['III*','II']),
 ('I8+4I1',8,[(8,1)],[]),('I8+II+2I1',8,[(8,1)],['II']),('I7+I2+3I1',14,[(14,1)],[]),
 ('I7+I2+II+I1',14,[(14,1)],['II']),('I7+III+2I1',14,[(7,2),(14,1)],['III']),
 ('IV*+I2+2I1',6,[(2,3),(6,1)],['IV*']),('IV*+III+I1',6,[(1,6),(2,3),(3,2),(6,1)],['IV*','III']),
 ('I1*+I3+2I1',12,[(6,2)],['I1*']),('I1*+IV+I1',12,[(2,6),(6,2)],['I1*','IV']),
 ('I5+I4+3I1',20,[(20,1)],[]),('I5+I4+II+I1',20,[(20,1)],['II']),
 ('I5+I3+I2+2I1',30,[(30,1)],[]),('I5+I3+III+I1',30,[(15,2),(30,1)],['III']),
 ('I5+IV+I2+I1',30,[(10,3),(30,1)],['IV'])]
# Each tuple records type, progression slope/constant, and point/component order.
def roots(f,b):
    if f=='III*':return [('good',4,0,2)]if b==2 else [('reduced',4,3,2)]
    if f=='IV*':return [('good',3,0,3)]if b in [3,6]else [('reduced',3,2,3)]
    if f=='I1*':return [('reduced',0,2,2)]
    if f=='II':return [('reduced',6,1,1),('good',6,0,1)]
    if f=='III':return [('good',4,0,2)]if b in [2,6]else [('reduced',4,1,2)]
    if f=='IV':return [('good',3,0,3)]if b in [3,6]else [('reduced',3,1,3)]
    raise AssertionError(f)
rows=[];cases=0
assert len(profiles)==16 and sum(len(r[2])for r in profiles)==26
for profile,d,pairs,fs in profiles:
    for a,b in pairs:
        assert a*b==d
        for choices in product(*(roots(f,b)for f in fs)):
            choices=choices or (('regular',0,1,1),)
            # gcd(Aj+B,r) is determined by the complete finite residue classes j mod r.
            factors=[]
            for kind,A,B,o in choices:
                r=o//gcd(o,a)if kind=='good'else o
                residues={gcd(A*j+B,r)for j in range(r)}
                assert len(residues)==1
                factors.append(residues.pop())
            factor=1
            for f in factors:factor*=f
            assert factor==b,(profile,a,b,choices,factors)
            excluded=profile=='III*+II+I1'and a==1 and all(x[0]=='good'for x in choices)
            if excluded:assert all(A%2==0 and B%2==0 for _,A,B,_ in choices)
            admissible=0
            for js in product(range(1,13),repeat=len(choices)):
                orders=[A*j+B for (_,A,B,_),j in zip(choices,js)]
                if any(gcd(x,y)>1 for i,x in enumerate(orders)for y in orders[i+1:]):continue
                assert not excluded
                den=[m//f for m,f in zip(orders,factors)]
                M=1;D=1
                for m,di in zip(orders,den):M*=m;D*=di
                assert Fraction(M,b)==D and D==lcm(*den)
                # Direct integer winding condition equals the resulting subgroup.
                for N in range(-2*D,2*D+1):
                    assert all((N*f)%m==0 for m,f in zip(orders,factors))==(N%D==0)
                admissible+=1;cases+=1
            assert excluded or admissible>0
            rows.append(dict(profile=profile,a=a,b=b,root_choices=choices,divisor_factors=factors,
                             excluded_even_orders=excluded,finite_parameter_cases=admissible))
assert len(rows)==31 and sum(not r['excluded_even_orders']for r in rows)==30

# Symbolic period-lattice arrows modulo the sole Bezout relation mx+ny=1.
m,n,x,y,tau,kappa=S.symbols('m n x y tau kappa');beta=tau/m+y*kappa
assert S.expand(m*beta-m*y*kappa-tau)==0
assert S.expand((n*beta+m*x*kappa-(n*tau/m+kappa))-kappa*(m*x+n*y-1))==0
assert S.expand((x*tau+y*(n*tau/m+kappa)-beta)-tau*(m*x+n*y-1)/m)==0
# H=B^x A^y: exact exponent quotient for H^m=B and H^n=A.
for mm in range(2,35):
    for nn in range(-20,21):
        if gcd(mm,nn)!=1:continue
        xx,yy,g=S.gcdex(S.Integer(mm),S.Integer(nn));assert g==1
        assert mm*xx+nn*yy==1
        assert Fraction(int(xx))+Fraction(nn*int(yy),mm)==Fraction(1,mm)
        for kk in range(mm):
            kap=Fraction(kk,mm)
            assert (mm*int(yy)*kap).denominator==1
            assert (mm*int(xx)*kap).denominator==1
# Component-supported invariant holomorphic row and full added period.
b,tE,T,dd=S.symbols('b tE T dd');mu=tE/3
Pi=S.Matrix([[-3*mu,-tE,1,0],[b,-mu,0,1]])
row=S.Matrix([[-1,3]])*Pi
assert row==S.Matrix([[3*b+tE,0,-1,3]])
for sign in [-1,1]:
    assert S.expand(sign*(T+3*sign*dd)-(sign*T+3*dd))==0
    assert S.expand((T+3*sign*dd)-T)==3*sign*dd
assert S.expand(3*(2*S.Symbol('l'))+1-(6*S.Symbol('l')+1))==0
result={'status':'PASS','profiles':16,'source_pairs':26,'root_branches':31,'nonempty_branches':30,
        'finite_admissible_parameter_cases':cases,'scope':'Complete residue-class proof of all local gcd factors; finite complete-table consistency samples and winding checks; symbolic Bezout and invariant period identities. Geometric endpoint necessity/sufficiency remain supplied by the read proof.'}
Path(__file__).with_suffix('.json').write_text(json.dumps({'summary':result,'rows':rows},indent=2)+'\n')
print(json.dumps(result))
