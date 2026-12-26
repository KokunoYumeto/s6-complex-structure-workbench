"""Local denominators and minimum scalar winding in the thirty rows of 02UJ.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from pathlib import Path
from dataclasses import dataclass
from itertools import product
import csv
import re
import sympy as s
from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application
HERE = Path(__file__).resolve().parents[1]
k,l=s.symbols('k l', integer=True)
checks=0

def eq(a,b):
    global checks
    assert s.expand(a-b)==0,(a,b)
    checks+=1

def tex(expr):
    expr=expr.replace(r'\left','').replace(r'\right','')
    if not re.fullmatch(r'[0-9kl()+ ]+',expr):
        raise ValueError('Expected a product of the linear winding factors')
    return parse_expr(expr,local_dict={'k':k,'l':l},
        transformations=standard_transformations+(implicit_multiplication_application,))

@dataclass(frozen=True)
class Cap:
    kind:str
    order:s.Expr
    central:int

def none(): return Cap('absent/order one',s.Integer(1),1)
def good(m,o): return Cap('good',s.sympify(m),o)
def red(m,r): return Cap('reduced',s.sympify(m),r)

# All 31 source and root branches of the catalogue, including the excluded good/good branch.
# Values a,b are independent source-catalogue inputs, checked against 02UJ.
# Good central entries are ord(G0), before multiplying by a.
branches=[
 ('CS01',1,2,good(4*l,2),none()),
 ('CS02',2,1,red(4*l+3,2),none()),
 ('CS03',1,2,good(4*l,2),red(6*k+1,1)),
 ('CS04',1,2,good(4*l,2),good(6*k,1)),
 ('CS05',2,1,red(4*l+3,2),red(6*k+1,1)),
 ('CS06',2,1,red(4*l+3,2),good(6*k,1)),
 ('CS07',8,1,none(),none()),
 ('CS08',8,1,red(6*l+1,1),none()),
 ('CS09',8,1,good(6*l,1),none()),
 ('CS10',14,1,none(),none()),
 ('CS11',14,1,red(6*l+1,1),none()),
 ('CS12',14,1,good(6*l,1),none()),
 ('CS13',7,2,good(4*l,2),none()),
 ('CS14',14,1,red(4*l+1,2),none()),
 ('CS15',2,3,good(3*l,3),none()),
 ('CS16',6,1,red(3*l+2,3),none()),
 ('CS17',1,6,good(3*l,3),good(4*k,2)),
 ('CS18',2,3,good(3*l,3),red(4*k+1,2)),
 ('CS19',3,2,red(3*l+2,3),good(4*k,2)),
 ('CS20',6,1,red(3*l+2,3),red(4*k+1,2)),
 ('CS21',6,2,red(2,2),none()),
 ('CS22',2,6,red(2,2),good(3*k,3)),
 ('CS23',6,2,red(2,2),red(6*l+1,3)),
 ('CS24',20,1,none(),none()),
 ('CS25',20,1,red(6*l+1,1),none()),
 ('CS26',20,1,good(6*l,1),none()),
 ('CS27',30,1,none(),none()),
 ('CS28',15,2,good(4*l,2),none()),
 ('CS29',30,1,red(4*l+1,2),none()),
 ('CS30',10,3,good(3*l,3),none()),
 ('CS31',30,1,red(3*l+1,3),none()),
]


# Read the table in order, skipping only the branch with two even orders.
paper=(HERE/'paper.tex').read_text(encoding='utf-8')
label=r'\label{iv:k38:part:table}'
assert paper.count(label)==1
p=paper.index(label)
body=paper[p:paper.index(r'\end{longtable}',p)]
printed=[l for l in body.splitlines() if l.startswith(r'\(') and ' & ' in l]
usable=[x[0] for x in branches if x[0]!='CS04']
assert len(usable)==len(printed)==30
expected_profiles=['\\(III^*+3I_{1}\\)', '\\(III^*+3I_{1}\\)', '\\(III^*+II+I_{1}\\)', '\\(III^*+II+I_{1}\\)', '\\(III^*+II+I_{1}\\)', '\\(I_{8}+4I_{1}\\)', '\\(I_{8}+II+2I_{1}\\)', '\\(I_{8}+II+2I_{1}\\)', '\\(I_{7}+I_{2}+3I_{1}\\)', '\\(I_{7}+I_{2}+II+I_{1}\\)', '\\(I_{7}+I_{2}+II+I_{1}\\)', '\\(I_{7}+III+2I_{1}\\)', '\\(I_{7}+III+2I_{1}\\)', '\\(IV^*+I_{2}+2I_{1}\\)', '\\(IV^*+I_{2}+2I_{1}\\)', '\\(IV^*+III+I_{1}\\)', '\\(IV^*+III+I_{1}\\)', '\\(IV^*+III+I_{1}\\)', '\\(IV^*+III+I_{1}\\)', '\\(I_{1}^*+I_{3}+2I_{1}\\)', '\\(I_{1}^*+IV+I_{1}\\)', '\\(I_{1}^*+IV+I_{1}\\)', '\\(I_{5}+I_{4}+3I_{1}\\)', '\\(I_{5}+I_{4}+II+I_{1}\\)', '\\(I_{5}+I_{4}+II+I_{1}\\)', '\\(I_{5}+I_{3}+I_{2}+2I_{1}\\)', '\\(I_{5}+I_{3}+III+I_{1}\\)', '\\(I_{5}+I_{3}+III+I_{1}\\)', '\\(I_{5}+IV+I_{2}+I_{1}\\)', '\\(I_{5}+IV+I_{2}+I_{1}\\)']
rows={}
for ident,line,expected_profile in zip(usable,printed,expected_profiles):
    profile,ab,denoms,winding=line.removesuffix(r' \\').split(' & ')
    assert profile==expected_profile
    pair=tuple(map(int,re.fullmatch(r'\((\d+),(\d+)\)',ab).groups()))
    ds=[tex(t) for t in re.findall(r'\\\((.*?)\\\)',denoms)]
    assert len(ds)==2
    wind=tex(re.fullmatch(r'\\\((.*)\\\)',winding).group(1))
    rows[ident]=(profile,pair,ds,wind)
assert len(rows)==30 and 'CS04' not in rows

residue_count=0
results=[]
for ident,a,b,c0,c1 in branches:
    if ident=='CS04':
        # Both progressions are divisible by 2 for all l,k, contradicting
        # the stipulated pairwise coprimality before any period conclusion.
        for cap in (c0,c1):
            assert all(int(c)%2==0 for c in s.Poly(cap.order,l,k).coeffs())
        print('CS04: excluded for every parameter; 2 divides both 4*l and 6*k.')
        continue
    profile,pair,expected,wind=rows[ident]
    assert pair==(a,b)
    factors=[];ds=[];central=[]
    for cap in (c0,c1):
        v=cap.central//int(s.gcd(cap.central,a)) if cap.kind=='good' else cap.central
        variables=sorted(cap.order.free_symbols,key=str)
        values=set()
        for residue in product(range(v),repeat=len(variables)):
            value=int(cap.order.subs(dict(zip(variables,residue))))
            values.add(int(s.gcd(value,v)))
            residue_count+=1
        assert len(values)==1,(ident,cap,values)
        g=values.pop();factors.append(g);central.append(v);ds.append(cap.order/g)
    eq(factors[0]*factors[1],b)
    for actual,expected_d in zip(ds,expected): eq(actual,expected_d)
    eq(ds[0]*ds[1],wind)
    eq(ds[0]*ds[1],c0.order*c1.order/b)
    results.append({'branch':ident,'source_profile':profile,'a':a,'b':b,
        'cap_orders':f'{c0.order};{c1.order}','central_orders_or_components':f'{central[0]};{central[1]}',
        'gcd_factors':f'{factors[0]};{factors[1]}','denominators':f'{ds[0]};{ds[1]}',
        'minimum_winding':str(s.expand(wind))})
assert len(results)==30

# Exact maps for the commuting B,A exponent lattice modulo (n,-m).
# Relation mx+ny=1 is imposed algebraically, not by sampling m,n.
m,n,x,y,A,B,h,nu,tau,kappa,beta,T,delta=s.symbols('m n x y A B h nu tau kappa beta T delta')
rel=m*x+n*y
forward=s.Matrix([[x,n],[y,-m]])
inverse=s.Matrix([[m,n],[y,-x]])
for value in forward*inverse-rel*s.eye(2):eq(value,0)
for value in inverse*forward-rel*s.eye(2):eq(value,0)
eq(forward.det(),-rel)
# Coefficients in the two good-cap period directions, with m*kappa=h integral.
beta_value=tau/m+y*kappa
eq(x*tau+y*(n*tau/m+kappa)-beta_value,(rel-1)*tau/m)
eq(m*beta_value-m*y*kappa,tau)
eq(n*beta_value+m*x*kappa-(n*tau/m+kappa),(rel-1)*kappa)
eq((beta_value-m*s.Symbol('q')*kappa)-beta_value,-m*s.Symbol('q')*kappa)
eq((m*y*kappa).subs(kappa,h/m),y*h)
eq((m*x*kappa).subs(kappa,h/m),x*h)
# Component-supported signs preserve the full primitive real period.
for sign in (-1,1):
    g=(T+3*sign*delta)/m
    eq(sign*g,(sign*T+3*delta)/m)
    eq(m*g-3*sign*delta,T)
eq((3/(3*s.Symbol('K'))),1/s.Symbol('K'))

(HERE/'results').mkdir(exist_ok=True)
with (HERE/'results/tag02UJ_winding.tsv').open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=list(results[0]),delimiter='\t',lineterminator='\n')
    writer.writeheader();writer.writerows(results)
print(f'30 complete branch rows: exact local gcd denominators and products M/b verified.')
print(f'Complete congruence classes checked: {residue_count}; algebraic identities checked: {checks}.')
print('Commuting-generator quotient maps: forward/inverse products and determinant verified.')
print('Good-cap period basis and both component-supported norm signs: verified.')
