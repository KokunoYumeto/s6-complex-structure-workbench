#!/usr/bin/env python3
"""Exact K38 rewrite comparison and cap arithmetic from the attached F53 inputs.

The order progressions are copied from the complete F53 root-order table and
its coprimality paragraph, not inferred from K38's denominator column.
Residues modulo the central point order/component count cover every integer
parameter.  No bounded parameter sampling is used.
"""
from pathlib import Path
from dataclasses import dataclass
from itertools import product
from hashlib import sha256
import csv
import re
import sympy as s
from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application

HERE=Path(__file__).resolve().parent.parent/'agents/continuation13_IV_K38'
OLD=HERE/'S6_SERIES_PUBLISH_IV_K38_predecessor.tex'
NEW=HERE/'S6_SERIES_PUBLISH_IV_K38_receiving.tex'
old=OLD.read_text(); new=NEW.read_text()
k,l=s.symbols('k l', integer=True)
checks=0

def eq(a,b):
    global checks
    assert s.expand(a-b)==0,(a,b)
    checks+=1

def tex(expr):
    expr=expr.replace(r'\left','').replace(r'\right','')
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

# All 31 F53 source/root branches, including the excluded good/good branch.
# Values a,b are independent source-catalogue inputs, checked against K38.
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

rows={}
for line in old.splitlines():
    if not re.match(r'CS\d+ & ',line): continue
    ident,profile,ab,denoms,winding=line.removesuffix(r' \\').split(' & ')
    pair=tuple(map(int,re.fullmatch(r'\((\d+),(\d+)\)',ab).groups()))
    ds=[tex(t) for t in re.findall(r'\\\((.*?)\\\)',denoms)]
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
    results.append({'old_branch':ident,'source_profile':profile,'a':a,'b':b,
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

# The source row correspondence is exact; no old row is collapsed.
new_table=new[new.index(r'\paragraph{The complete winding table}'):]
new_rows=[line for line in new_table.splitlines() if line.startswith(r'\(') and ' & ' in line]
old_rows=[re.sub(r'^CS\d+ & ','',line) for line in old.splitlines() if re.match(r'CS\d+ & ',line)]
assert new_rows==old_rows

# Every labelled old equation has exactly the same body under the declared
# scoped notation dictionary; equation labels replace printed IM tags.
old_eq={}
for match in re.finditer(r'\\\[(.*?)\\\]',old,re.S):
    body=match.group(1);tag=re.search(r'\\tag\{IM\.(\d+)\}',body)
    if tag:old_eq[int(tag.group(1))]=body[:tag.start()]+body[tag.end():]
new_eq={}
for match in re.finditer(r'\\begin\{equation\}(.*?)\\end\{equation\}',new,re.S):
    body=match.group(1);tag=re.search(r'\\label\{iv:k38:eq:IM\.(\d+)\}',body)
    if tag:new_eq[int(tag.group(1))]=body[:tag.start()]+body[tag.end():]
assert set(old_eq)==set(new_eq)==set(range(1,27))
for number,body in old_eq.items():
    if 5<=number<=14:
        body=re.sub(r'(?<![A-Za-z\\])D(?![A-Za-z])',r'\\alpha',body).replace('Dz+R',r'\alpha z+R')
        body=re.sub(r'(?<![A-Za-z\\])t(?![A-Za-z])',r'\\nu',body)
    if 15<=number<=20:
        body=re.sub(r'(?<![A-Za-z\\])r(?![A-Za-z])',r'\\rho',body)
    body=body.replace('t_i',r'\nu_i').replace('r_i',r'\rho_i')
    assert re.sub(r'\s+','',body)==re.sub(r'\s+','',new_eq[number]),number
    checks+=1

# Replay the generated literal edit payload against the recorded complete old
# source and invert it. This tests the payload without reading its rows.
with (HERE/'S6_SERIES_PUBLISH_IV_K38_defect_proposals.tsv').open(newline='') as f:
    edits=list(csv.DictReader(f,delimiter='\t'))
replayed=old
for row in edits:
    a,b=map(int,row['old_location'].split()[-1].split(':'))
    assert replayed[a:b]==row['old_text']
    replayed=replayed[:a]+row['new_text']+replayed[b:]
assert replayed==new
for row in reversed(edits):
    a,b=map(int,row['old_location'].split()[-1].split(':'))
    assert replayed[a:a+len(row['new_text'])]==row['new_text']
    replayed=replayed[:a]+row['old_text']+replayed[a+len(row['new_text']):]
assert replayed==old

with (HERE/'S6_SERIES_PUBLISH_K38_branch_check.tsv').open('w',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=list(results[0]),delimiter='\t',lineterminator='\n')
    writer.writeheader();writer.writerows(results)
print(f'30 complete branch rows: exact local gcd denominators and products M/b verified.')
print(f'Complete congruence classes checked: {residue_count}; algebraic identities checked: {checks}.')
print('Commuting-generator quotient maps: forward/inverse products and determinant verified.')
print('Good-cap period basis and both component-supported norm signs: verified.')
print('26 equation bodies and all 30 full mathematical table rows: preserved exactly under the recorded dictionary.')
print(f'{len(edits)} edit payload rows: complete forward and reverse replay verified.')
print('Old SHA256:',sha256(old.encode()).hexdigest())
print('New SHA256:',sha256(new.encode()).hexdigest())
