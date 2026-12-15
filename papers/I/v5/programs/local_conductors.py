#!/usr/bin/env python3
"""Exact Tate-algorithm traces for the eleven printed integral models.

This is a finite arithmetic replay of Cremona, Algorithms for Modular
Elliptic Curves, 2nd ed., pp.62--68. It prints every coordinate translation
and stopping test at 2 or 3. The mathematical validity of Tate's algorithm
is a cited theoretical input, not a consequence of this program.
"""
from pathlib import Path
import json,datetime,hashlib,math
B=Path(__file__).resolve().parent
def residue(x,p):
    t=x%p
    return t-p if 2*t>p else t
def exact(a,b):
    assert a%b==0,(a,b)
    return a//b
def valuation(a,p):
    if a==0:return 10000
    v=0
    while a%p==0:a//=p;v+=1
    return v
def inv(a):
    a1,a2,a3,a4,a6=a
    b2=a1*a1+4*a2;b4=a1*a3+2*a4;b6=a3*a3+4*a6
    b8=a1*a1*a6-a1*a3*a4+4*a2*a6+a2*a3*a3-a4*a4
    c4=b2*b2-24*b4;c6=-b2**3+36*b2*b4-216*b6
    delta=-b2*b2*b8-8*b4**3-27*b6*b6+9*b2*b4*b6
    assert c4**3-c6*c6==1728*delta
    return b2,b4,b6,b8,c4,c6,delta
def transform(a,r,s,t):
    a1,a2,a3,a4,a6=a
    out=[a1+2*s,a2-s*a1+3*r-s*s,a3+r*a1+2*t,
         a4-s*a3+2*r*a2-(t+r*s)*a1+3*r*r-2*s*t,
         a6+r*a4+r*r*a2+r**3-t*a3-t*t-r*t*a1]
    assert inv(out)[4:]==inv(a)[4:]
    return out
def local(initial,p):
    a=initial[:];n=valuation(inv(a)[-1],p);trace=[]
    def move(r,s,t,stage):
        nonlocal a
        a=transform(a,r,s,t)
        trace.append({'stage':stage,'translation':[r,s,t],'a':a[:]})
    def done(kind,f,test):
        return {'p':p,'v_delta':n,'type':kind,'conductor_exponent':f,
                'trace':trace,'stopping_test':test,'final_a':a}
    if n==0:return done('I0',0,{'v_delta':0})
    b2,b4,b6,b8,c4,c6,delta=inv(a)
    if p==2:
        if b2%2==0:r=residue(a[3],2);t=residue(r*(1+a[1]+a[3])+a[4],2)
        else:r=residue(a[2],2);t=residue(r+a[3],2)
    else:
        assert p==3
        r=residue(-b6 if b2%3==0 else -b2*b4,3)
        t=residue(a[0]*r+a[2],3)
    move(r,0,t,'18')
    b2,b4,b6,b8,c4,c6,delta=inv(a)
    assert c4%p==0
    if a[4]%(p*p):return done('II',n,{'a6_mod_p2':a[4]%(p*p)})
    if b8%(p**3):return done('III',n-1,{'b8_mod_p3':b8%(p**3)})
    if b6%(p**3):return done('IV',n-2,{'b6_mod_p3':b6%(p**3)})
    if p==2:s=residue(a[1],2);t=2*residue(exact(a[4],4),2)
    else:s=-a[0]*pow(2,-1,p);t=-a[2]*pow(2,-1,p)
    move(0,s,t,'33')
    b=exact(a[1],p);cc=exact(a[3],p*p);d=exact(a[4],p**3)
    w=27*d*d-b*b*cc*cc+4*b**3*d-18*b*cc*d+4*cc**3
    x=3*cc-b*b
    trace.append({'stage':'35--36','cubic':[1,b,cc,d],'w_mod_p':w%p,'x_mod_p':x%p})
    if w%p:return done('I0*',n-4,{'w_mod_p':w%p})
    if x%p:
        r=cc if p==2 else b*cc
        move(p*residue(r,p),0,0,'41')
        m=1;mx=p*p;my=p*p
        while m<30:
            a2=exact(a[1],p);a3=exact(a[2],my);a4=exact(a[3],p*mx);a6=exact(a[4],mx*my)
            dd=a3*a3+4*a6
            trace.append({'stage':'45--46','m':m,'mx':mx,'my':my,'scaled':[a2,a3,a4,a6],'test_mod_p':dd%p})
            if dd%p:return done(f'I{m}*',n-m-4,{'quadratic_test_mod_p':dd%p,'m':m})
            # Only the residue is prescribed by this lifting step. Reducing
            # a6 modulo 2 keeps the chosen integral translations compact.
            t=my*residue(a6,2) if p==2 else my*residue(-a3*pow(2,-1,p),p)
            move(0,0,t,'50');my*=p;m+=1
            a2=exact(a[1],p);a3=exact(a[2],my);a4=exact(a[3],p*mx);a6=exact(a[4],mx*my)
            dd=a4*a4-4*a2*a6
            trace.append({'stage':'52--53','m':m,'mx':mx,'my':my,'scaled':[a2,a3,a4,a6],'test_mod_p':dd%p})
            if dd%p:return done(f'I{m}*',n-m-4,{'quadratic_test_mod_p':dd%p,'m':m})
            r=mx*residue(a6*a2,2) if p==2 else mx*residue(-a4*pow(2*a2,-1,p),p)
            move(r,0,0,'59');mx*=p;m+=1
        raise AssertionError('unbounded branch')
    rp=-d if p==3 else -b*pow(3,-1,p)
    move(p*residue(rp,p),0,0,'68')
    x3=exact(a[2],p*p);x6=exact(a[4],p**4)
    if (x3*x3+4*x6)%p:return done('IV*',n-6,{'x3_square_plus_4x6_mod_p':(x3*x3+4*x6)%p})
    t=x6 if p==2 else x3*pow(2,-1,p)
    move(0,0,-p*p*residue(t,p),'76')
    if a[3]%(p**4):return done('III*',n-7,{'a4_mod_p4':a[3]%(p**4)})
    if a[4]%(p**6):return done('II*',n-8,{'a6_mod_p6':a[4]%(p**6)})
    raise AssertionError('printed model nonminimal')
def factors(n):
    n=abs(n);out={};p=2
    while p*p<=n:
        if n%p==0:
            e=0
            while n%p==0:n//=p;e+=1
            out[p]=e
        p+=1
    if n>1:out[n]=1
    return out
rows=[]
models=json.loads((B/'input.json').read_text())['models']
for i,j,a3,a4,a6,_ in models:
    a=[0,0,a3,a4,a6];b2,b4,b6,b8,c4,c6,delta=inv(a)
    ff=factors(delta);small=[];large=[];N=1
    for p,e in ff.items():
        if p in (2,3):
            r=local(a,p);small.append(r);N*=p**r['conductor_exponent']
        else:
            assert e<12 and c4%p==0
            large.append({'p':p,'v_delta':e,'conductor_exponent':2,
                          'minimality':'v_delta<12','additive':'p divides c4'})
            N*=p*p
    expected=30285563**2 if i==11 else int((B/f'coeff_{i:02}.txt').read_text().split()[0])
    assert N==expected,(i,N,expected)
    row={'row':i,'a':a,'c4':c4,'c6':c6,'delta':delta,'factor_delta':ff,
         'local_small':small,'local_large':large,'N':N,'N_check':True}
    rows.append(row)
    print(i,N,[(r['p'],r['type'],r['conductor_exponent']) for r in small])
out={'identity':'GPT-6 Astra (OpenAI), ChatGPT Pro mode',
     'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
     'source':'Cremona1997 author-hosted second-edition Chapter3, pp62--68, formulas3.1.3 and printed Tate algorithm',
     'status':'PASS: exact arithmetic of all eleven conductor inputs; cited Tate-algorithm theorem is a separate primary-source input',
     'input_sha256':hashlib.sha256((B/'input.json').read_bytes()).hexdigest(),'rows':rows}
(B/'local_conductors.json').write_text(json.dumps(out,indent=2)+'\n')
