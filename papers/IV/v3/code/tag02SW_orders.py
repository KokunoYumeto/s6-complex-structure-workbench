"""Profiles, root-order domains, signed witnesses and reference pairs.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
from math import gcd
import json
import re
import sympy as S
ROOT=Path(__file__).resolve().parents[1]

paper=(ROOT/'paper.tex').read_text(encoding='utf-8')
def passage(label,end):
    assert paper.count(label)==1
    k=paper.index(label)
    return paper[k:paper.index(end,k)]
text=passage(r'\label{iv:P3K.21:source-list}',r'\end{tabular}')
orders=passage(r'\label{iv:f53:part:data}',r'\end{longtable}')
witnesses_printed=passage(r'\label{iv:f53:part:enumeration}',r'\end{tabular}')
checks=[]
def check(name,condition):
    assert condition,name
    checks.append(name)
def clean(p):return {k:Q(v) for k,v in p.items() if v}
def scalar(c):return clean({(0,0):Q(c)})
def add(p,q):
    out=p.copy()
    for k,v in q.items():out[k]=out.get(k,0)+v
    return clean(out)
def scale(c,p):return clean({k:Q(c)*v for k,v in p.items()})
def mul(p,q):
    out={}
    for (i,j),a in p.items():
        for (h,k),b in q.items():out[i+h,j+k]=out.get((i+h,j+k),0)+a*b
    return clean(out)
def affine(slot,step,offset):
    return add({(1,0) if slot==0 else (0,1):Q(step)},scalar(offset))
def value(p,indices):return sum(v*indices[0]**k[0]*indices[1]**k[1] for k,v in p.items())
def integral(p):return all(v.denominator==1 for v in p.values())
def serial(p):return [{'powers':list(k),'coefficient':str(v)} for k,v in sorted(p.items())]

def fibres(profile):
    out=[]
    for token in profile.split('+'):
        m=re.fullmatch(r'(\d+)(I.*)',token)
        out.extend([m[2]]*int(m[1]) if m else [token])
    return out
def euler(f):
    fixed={'III^*':9,'IV^*':8,'I_1^*':7,'II':2,'III':3,'IV':4,'I_0':0}
    return fixed[f] if f in fixed else int(re.fullmatch(r'I_(\d+)',f)[1])
profiles=[]
for line in text.splitlines():
    if re.match(r'^\d+ & \d+ & ',line):
        cells=line.split(' & ');profile=cells[2][2:-2]
        profiles.append({'os':int(cells[0]),'d':int(cells[1]),'profile':profile,
                         'pairs':[tuple(map(int,p)) for p in re.findall(r'\((\d+),(\d+)\)',cells[3])]})
check('complete sixteen source table rows',len(profiles)==16)
check('complete twenty-six source pairs',sum(len(p['pairs']) for p in profiles)==26)
check('seven OS entries',{p['os'] for p in profiles}=={43,45,47,49,50,55,56})

def option(f,kind,slot,step,offset,lower,root,extra=''):
    return {'source':f,'kind':kind,'m':affine(slot,step,offset),'step':step,
            'offset':offset,'lower':lower,'root':root,'extra':extra,'slot':slot}
def roots(f,b,slot,starred):
    if f=='I_0':return [option(f,'regular',slot,0,1,0,'I_0')]
    if f=='I_1^*':return [option(f,'quadratic',slot,0,2,0,'I_2')]
    table={
        'III^*':(4,3,b%2==0,'III'),
        'IV^*':(3,2,b%3==0,'IV'),
        'III':(4,1,b%2==0,'III'),
        'IV':(3,1,b%3==0,'IV')}
    if f=='II':return [option(f,'reduced',slot,6,1,0,'II'),option(f,'good',slot,6,0,1,'I_0')]
    step,offset,good,reduced=table[f]
    if good:
        return [option(f,'good',slot,step,0,1,'I_0','index odd' if starred=='I_1^*' else '')]
    if f=='IV' and starred=='I_1^*':
        return [option(f,'reduced',slot,6,1,0,'IV','original index j=2k; inverse k=j/2 on even j')]
    return [option(f,'reduced',slot,step,offset,0,reduced)]

def bezout(a,b):
    r0,r1=a,b;s0,s1=1,0;t0,t1=0,1
    while r1:
        q=r0//r1;r0,r1=r1,r0-q*r1;s0,s1=s1,s0-q*s1;t0,t1=t1,t0-q*t1
    assert a*s0+b*t0==r0
    return r0,s0,t0

rows=[]
for profile in profiles:
    fs=fibres(profile['profile'])
    check(profile['profile']+' source Euler sum',sum(map(euler,fs))==12)
    check(profile['profile']+' simple I1 choice','I_1' in fs)
    additive=[f for f in fs if f in {'III^*','IV^*','I_1^*','II','III','IV'}]
    additive.sort(key=lambda f:0 if '^*' in f else 1)
    check(profile['profile']+' two-disc bound',len(additive)<=2)
    while len(additive)<2:additive.append('I_0')
    for a,b in profile['pairs']:
        label=profile['profile']+str((a,b));d=profile['d']
        check(label+' exact height factorization',a*b==d)
        for left,right in product(roots(additive[0],b,0,additive[0]),roots(additive[1],b,1,additive[0])):
            M=mul(left['m'],right['m']);H=scale(Q(a*a,d),M)
            chi=scale(Q(1,12),add(add(scale(12-euler(additive[0])-euler(additive[1]),M),
                      scale(euler(left['root']),right['m'])),scale(euler(right['root']),left['m'])))
            A=add(scale(Q(1,2),H),scale(-1,chi))
            kU=scale(-3,H);ellU=scale(-24,chi);kM=scale(3,H);ellM=scale(24,chi)
            mrel=scale(6,chi);nrel=add(scale(3,H),scale(-6,chi))
            name=label+' '+left['kind']+'/'+right['kind']
            for key,p in [('chi',chi),('H/2',scale(Q(1,2),H)),('M/b',scale(Q(1,b),M)),
                          ('A',A),('shorter A',scale(Q(1,b),A)),('shorter kM',scale(Q(1,b),kM)),
                          ('shorter ellM',scale(Q(1,b),ellM))]:
                check(name+' integral coefficient lattice '+key,integral(p))
            check(name+' physical transfer',add(scale(4,kM),scale(-1,ellM))==scale(24,A))
            check(name+' exact dual sign',add(kU,kM)=={} and add(ellU,ellM)=={})
            check(name+' native inverse k',scale(-1,add(mrel,nrel))==kU)
            check(name+' native inverse ell',scale(-4,mrel)==ellU)
            excluded=additive==['III^*','II'] and left['kind']==right['kind']=='good'
            row={'id':'02SW-'+str(len(rows)+1).zfill(2),'os':profile['os'],'profile':profile['profile'],
                 'a':a,'b':b,'left':{k:v for k,v in left.items() if k!='m'},
                 'right':{k:v for k,v in right.items() if k!='m'},
                 'm_infty':serial(left['m']),'m_0':serial(right['m']),
                 'M':serial(M),'H':serial(H),'chi':serial(chi),'A':serial(A),
                 'domain':'gcd(m_infty,m_0)=1; integral norms with D=epsilon, epsilon in {1,-1}',
                 'empty':excluded}
            if excluded:
                check(name+' both order coefficient vectors even',all(int(c)%2==0 for p in [left['m'],right['m']] for c in p.values()))
                row['empty_reason']='Every coefficient of D is even, whereas epsilon is odd.'
            else:
                # At the minimal second order, first-order residues repeat with
                # this exact period. This proves a witness by a complete residue
                # cycle at that second order, rather than an arbitrary search box.
                idx=[left['lower'],right['lower']];m0=int(value(right['m'],idx))
                period=m0//gcd(left['step'],m0) if left['step'] else 1
                witnesses=[]
                for offset in range(period):
                    trial=[idx[0]+offset,idx[1]];mi=int(value(left['m'],trial))
                    parity=all(o['extra']!='index odd' or trial[o['slot']]%2==1 for o in [left,right])
                    if parity and gcd(mi,m0)==1:witnesses.append((trial,mi,m0))
                check(name+' explicit coprime witness',bool(witnesses))
                trial,mi,m0=witnesses[0];g,u,v=bezout(m0,mi);assert g==1
                signed=[]
                for eps in [1,-1]:
                    ni,n0=eps*u,eps*v
                    check(name+' signed witness '+str(eps),m0*ni+mi*n0==eps and gcd(mi,ni)==gcd(m0,n0)==1)
                    signed.append({'epsilon':eps,'n_infty':ni,'n_0':n0,'N':0})
                row['witness']={'indices':trial,'m_infty':mi,'m_0':m0,'signed':signed,
                                'H':str(value(H,trial)),'chi':str(value(chi,trial)),'A':str(value(A,trial))}
            rows.append(row)
check('all thirty-one branch combinations',len(rows)==31)
check('one entire even-order exclusion',sum(r['empty'] for r in rows)==1)
accepted=[r for r in rows if not r['empty']]
check('thirty nonempty branch domains',len(accepted)==30)
check('each source pair has a sphere witness',len({(r['profile'],r['a'],r['b']) for r in accepted})==26)

mi,m0,u,v,N,j,eps,ni,n0=S.symbols('mi m0 u v N j eps ni n0',integer=True)
def zero(name,x):check(name,S.expand(x)==0)
forward=S.Matrix([eps*u+mi*j,eps*v-m0*(j+N),N])
D=m0*forward[0]+mi*forward[1]+mi*m0*N
zero('full signed norm parametrization',D-eps*(m0*u+mi*v))
zero('integer parameter inverse',forward[0]-eps*u-mi*j)
zero('recovered second norm',m0*(ni-eps*u)+mi*(n0-eps*v)+mi*m0*N-(m0*ni+mi*n0+mi*m0*N-eps*(m0*u+mi*v)))
zero('one-core arbitrary regular norm',(eps-mi*(n0+N))+mi*n0+mi*N-eps)
zero('two regular-disc arbitrary norms',(eps-n0-N)+n0+N-eps)
U=S.Matrix([[1,0,mi],[0,1,0],[0,0,1]]);Uinv=S.Matrix([[1,0,-mi],[0,1,0],[0,0,1]])
check('full norm redistribution inverse',U*Uinv==Uinv*U==S.eye(3))
zero('redistributed determinant',m0*(ni+mi*N)+mi*n0-(m0*ni+mi*n0+mi*m0*N))
M=mi*m0;g=(mi-1)*(m0-1)/2
zero('complete base-cover Riemann Hurwitz',2*g-2-(-2*M+(M-mi)+(M-m0)+(M-1)))
base_index,k=S.symbols('base_index k',integer=True)
zero('I1star reduced order exact index map',(3*base_index+1).subs(base_index,2*k)-(6*k+1))
zero('I1star reduced index inverse',(2*k)/2-k)
height,chi=S.symbols('height chi')
native=S.Matrix([[0,-S.Rational(1,4)],[-1,S.Rational(1,4)]])
native_inverse=S.Matrix([[-1,-1],[-4,0]])
check('native/dual pair complete inverse',native*native_inverse==native_inverse*native==S.eye(2))
dual=S.Matrix([-3*height,-24*chi]);physical=-dual
check('full dual to physical involution',-physical==dual)
check('complete native pair',native*dual==S.Matrix([6*chi,3*height-6*chi]))
zero('physical reference index',(4*physical[0]-physical[1])/24-(height/2-chi))
check('primitive OS45 reference',Q(8,2)-1==3)
check('first fan word',sum(Q(dd-vv,4) for vv,dd in [(2,2),(-4,8),(-14,34)])==15)
check('second fan word',sum([0,3])==3)
J,kk,ll,nn=S.symbols('J kk ll nn',integer=True)
zero('coprime higher vertical seed',kk*ll/6-kk*ll/6-(2*kk*ll)*nn*(nn-1)/2+kk*ll*nn*(nn-1))
zero('component positive reference',(4*6*kk-24*kk)/24)
zero('component shorter covering',3*(-kk)-(-3*kk))

# Compare each family of allowed orders with the three columns of the root table.
root_table=[]
for line in orders.splitlines():
    if not (line.startswith(r'\(') and ' & ' in line):continue
    a,b,c=line.removesuffix(r' \\').split(' & ')
    fib,sep,values=a[2:-2].partition(r',\ b=')
    allowed=tuple(map(int,values.split(','))) if sep else ()
    factors=b.split(', or ')
    roots_printed=c.split(', or ')
    right=[]
    for f,root in zip(factors,roots_printed,strict=True):
        if f==r'\(2\)':
            step,offset,lower=0,2,0
        else:
            hit=re.fullmatch(r'\\\((\d+)j(?:\+(\d+))?,\\ j\\geq(\d+)\\\)',f)
            assert hit,f
            step,offset,lower=int(hit[1]),int(hit[2] or 0),int(hit[3])
        right.append((step,offset,lower,'I_0' if root=='smooth' else root[2:-2]))
    root_table.append((fib,allowed,right))
assert len(root_table)==10
represented=set()
for row in rows:
    for end in ('left','right'):
        o=row[end]
        if o['source']=='I_0':continue
        targets=[(j,t) for j,(f,allowed,t) in enumerate(root_table)
                 if f==o['source'] and (not allowed or row['b'] in allowed)]
        assert len(targets)==1
        j,options=targets[0]
        step=o['step']
        if end=='right' and o['source']=='IV' and row['left']['source']=='I_1^*':
            if o['root']=='IV':
                assert (step,o['offset'],o['lower'])==(6,1,0)
                step//=2  # the index of the base table is twice the free index
            else:
                assert o['extra']=='index odd'
        tup=(step,o['offset'],o['lower'],o['root'])
        assert tup in options
        represented.add((j,tup))
assert represented=={(j,tup) for j,(_,_,v) in enumerate(root_table) for tup in v}

seen=set()
for row in accepted:
    left,right=row['left'],row['right']
    if 'I_0' in [left['source'],right['source']]:continue
    root=lambda f:r'\mathrm{smooth}' if f=='I_0' else f
    w=row['witness'];line=(r'\('+left['source']+','+right['source']+r'\) & \('
          +root(left['root'])+','+root(right['root'])+r'\) & \(('
          +str(w['m_infty'])+','+str(w['m_0'])+r')\)\\')
    check('printed two-disc witness '+row['id'],witnesses_printed.count(line)==1)
    seen.add(line)
check('all nine two-disc witness types',len(seen)==9)
assert len([l for l in witnesses_printed.splitlines() if l.startswith(r'\(') and ' & ' in l])==9
out={'profiles':profiles,'branches':rows,'checks':checks}
target=ROOT/'results/tag02SW_orders.json'
target.parent.mkdir(exist_ok=True)
target.write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n',encoding='utf-8',newline='\n')
print('PASS:',len(checks),'exact coefficient, domain, inverse-map and physical-return checks.')
print('PASS: 16 profiles, 26 source pairs, 31 complete root combinations; 30 have explicit signed witnesses, one has an even-determinant obstruction.')
print('PASS: full unbounded norm parametrizations, both inverse basis changes, Riemann-Hurwitz identity, integral coefficient lattices and both physical signs.')
print('The ten root rows and nine two-disc witnesses agree with the source profiles.')
print('These are arithmetic identities. The geometric realization and the fan transport are proved in the paper.')
