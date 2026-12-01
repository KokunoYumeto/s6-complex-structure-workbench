#!/usr/bin/env python3
"""Exact algebra checks for the three K59 chart arrows; bounded scope only."""
from pathlib import Path
import hashlib
import json
import sympy as S

A=Path(__file__).resolve().parent
P='S6_SERIES_PUBLISH_K59_charts_'
raw=(A/(P+'math_input.tex')).read_bytes()
assert hashlib.sha256(raw).hexdigest()=='03a2011c2a3430a7b5a869bd4342fb48ee69c5314ed8516d53bde677fa56f20e'
assert b'\r'not in raw and len(raw.splitlines())==329
checks=[]

def equal(name,actual,expected):
    aa=list(actual)if isinstance(actual,(tuple,list,S.MatrixBase))else[actual]
    bb=list(expected)if isinstance(expected,(tuple,list,S.MatrixBase))else[expected]
    assert len(aa)==len(bb)
    assert all(S.cancel(x-y)==0 for x,y in zip(aa,bb)),name
    checks.append(name)

Z,V,q=S.symbols('Z V q',nonzero=True)
a,b,c=S.symbols('a b c',nonzero=True)
x,y,z=S.symbols('x y z',nonzero=True)
Q=[S.Matrix([[1,-1],[0,1]]),S.Matrix([[1,0],[-1,1]]),S.Matrix([[1,1],[0,1]])]
units=S.Matrix(2,2,S.symbols('A11 A12 A21 A22',nonzero=True))

def characters(M,p):
    return tuple(S.prod(p[h]**M[r,h]for h in range(2))for r in range(2))

def coefficients(U,M):
    R=M.inv()
    return S.Matrix(2,2,lambda r,s:S.prod(U[h,t]**(R[r,h]*M[t,s])for h in range(2)for t in range(2)))

def period(k,p):
    return(q**k[0]*units[0,0]**k[0]*units[0,1]**k[1]*p[0],
           q**k[1]*units[1,0]**k[0]*units[1,1]**k[1]*p[1])

first=[lambda a,b,c:(a/c,b*c,c),lambda a,b,c:(a/b,b,b*c),lambda a,b,c:(a*c,b/c,c)]
first_inverse=[lambda a,b,c:(a*c,b/c,c),lambda a,b,c:(a*b,b,c/b),lambda a,b,c:(a/c,b*c,c)]
A11,A12,A21,A22=list(units)
displayed=[S.Matrix([[A11*A21,A12*A22/(A11*A21)],[A21,A22/A21]]),
 S.Matrix([[A11/A12,A12],[A11*A21/(A12*A22),A12*A22]]),
 S.Matrix([[A11/A21,A11*A12/(A21*A22)],[A21,A21*A22]])]
second=[lambda a,b,c:(c/a,a*b,a),lambda a,b,c:(b/a,a,a*c),
        lambda a,b,c:(A11*b,a*b/A21,A21*c/(A11*b))]
second_inverse=[lambda s,t,u:(u,t/u,s*u),lambda s,t,u:(t,s*t,u/t),
                lambda s,t,u:(A11*A21*t/s,s/A11,s*u/A21)]
for i,M in enumerate(Q):
    R=M.inv()
    equal(f'Q{i} determinant',M.det(),1)
    equal(f'Q{i} left matrix inverse',M*R,S.eye(2))
    equal(f'Q{i} right matrix inverse',R*M,S.eye(2))
    equal(f'character{i} inverse after forward',characters(M,characters(R,(Z,V))),(Z,V))
    equal(f'character{i} forward after inverse',characters(R,characters(M,(Z,V))),(Z,V))
    equal(f'first vertex{i} inverse after forward',first_inverse[i](*first[i](a,b,c)),(a,b,c))
    equal(f'first vertex{i} forward after inverse',first[i](*first_inverse[i](a,b,c)),(a,b,c))
    equal(f'first vertex{i} physical height',S.prod(first[i](a,b,c)),a*b*c)
    U=coefficients(units,M)
    equal(f'full coefficient matrix{i}',U,displayed[i])
    equal(f'full coefficient inverse{i}',coefficients(U,R),units)
    for s in range(2):
        lhs=characters(R,period(M[:,s],(Z,V)))
        zp,vp=characters(R,(Z,V))
        rhs=(q**int(s==0)*U[0,s]*zp,q**int(s==1)*U[1,s]*vp)
        equal(f'full period square{i},{s}',lhs,rhs)
    equal(f'second vertex{i} inverse after forward',second_inverse[i](*second[i](a,b,c)),(a,b,c))
    equal(f'second vertex{i} forward after inverse',second[i](*second_inverse[i](a,b,c)),(a,b,c))
    equal(f'second vertex{i} physical height',S.prod(second[i](a,b,c)),a*b*c)
    sig,tau,up=second[i](a,b,c)
    native=(sig,tau,up)if i!=2 else(U[0,0]*up,U[1,0]*tau,sig/(U[0,0]*U[1,0]))
    expected=[(c/a,a*b,a),(b/a,a,a*c),(c/b,a*b,b)][i]
    equal(f'complete second-native unit cancellation{i}',native,expected)
    B=S.Matrix(2,2,S.symbols('B11 B12 B21 B22'))
    equal(f'winding reciprocal{i}',M*(R*B*M)*R,B)

native=[lambda z,x,y:(x/y,z*y,y),lambda z,x,y:(y/x,z*x,x),
        lambda t,X,Y:(X/Y,Y,t*Y),lambda t,X,Y:(Y/X,X,t*X)]
native_inv=[lambda e,u,v:(u/v,e*v,v),lambda e,u,v:(u/v,v,e*v),
            lambda e,u,v:(v/u,e*u,u),lambda e,u,v:(v/u,u,e*u)]
for k in range(4):
    equal(f'native{k} inverse after forward',native_inv[k](*native[k](z,x,y)),(z,x,y))
    equal(f'native{k} forward after inverse',native[k](*native_inv[k](z,x,y)),(z,x,y))
    equal(f'native{k} height',S.prod(native[k](z,x,y)),z*x*y)
    swap=lambda e,u,v:(e,v,u)
    f=lambda z,x,y:swap(*native[k](z,x,y))
    g=lambda e,u,v:native_inv[k](*swap(e,u,v))
    equal(f'C1 native{k} inverse after forward',g(*f(z,x,y)),(z,x,y))
    equal(f'C1 native{k} forward after inverse',f(*g(z,x,y)),(z,x,y))
    equal(f'C1 native{k} height',S.prod(f(z,x,y)),z*x*y)
equal('old second to target first overlap',native[2](1/z,z*x,z*y),native[0](z,x,y))
equal('old second to target second overlap',native[3](1/z,z*x,z*y),native[1](z,x,y))
e,u,v=native[0](z,x,y)
equal('target transition',native[1](z,x,y),(1/e,e*u,e*v))
equal('rank-one matrix target first',S.Matrix([[x,y],[z*x,z*y]]),S.Matrix([[e*v,v],[e*u,u]]))

co,si=S.symbols('co si',real=True)
ring=S.groebner([co**2+si**2-1],co,si,domain=S.QQ)

def reduced(x):
    return ring.reduce(S.expand(x))[1]

def path_equal(name,X,Y):
    assert all(reduced(x-y)==0 for x,y in zip(X,Y)),name
    checks.append(name)

def multiply(p,q):
    a,b,c,d=p;e,f,g,h=q
    return S.Matrix([a*e-b*f-c*g-d*h,a*f+b*e+c*h-d*g,
                     a*g-b*h+c*e+d*f,a*h+b*g-c*f+d*e])

I4=S.eye(4);l=S.Matrix([co,si,0,0]);r=S.Matrix([co,0,0,-si])
spin=S.Matrix.hstack(*(multiply(multiply(l,I4[:,j]),r)for j in range(4)))
ar=(1+co**2-si**2)/2;ai=co*si;br=(1-co**2+si**2)/2;bi=-co*si
exchange=S.Matrix([[ar,-ai,br,-bi],[ai,ar,bi,br],[br,-bi,ar,-ai],[bi,br,ai,ar]])
path_equal('full quaternion lift of normal exchange',spin,exchange)
path_equal('exchange reciprocal left',exchange*exchange.subs(si,-si),I4)
path_equal('exchange reciprocal right',exchange.subs(si,-si)*exchange,I4)
path_equal('exchange real orientation',[exchange.det()],[S.Integer(1)])
equal('exchange path initial',exchange.subs({co:1,si:0}),I4)
equal('exchange path final',exchange.subs({co:0,si:1}),S.Matrix([[0,0,1,0],[0,0,0,1],[1,0,0,0],[0,1,0,0]]))

def word_reduce(word):
    out=[]
    for letter in word:
        if out and out[-1]==-letter:out.pop()
        else:out.append(letter)
    return out

for name,forward,reverse in [('source',[2,3,-1],[1,-3,-2]),
 ('cap',[1,2],[-2,-1]),('period translate',[2,3,-1],[1,-3,-2]),
 ('boundary',[-2,3,1],[-1,-3,2])]:
    assert not word_reduce(forward+reverse)and not word_reduce(reverse+forward)
    checks.append(name+' typed full-arrow reciprocal word')

result={'source_sha256':hashlib.sha256(raw).hexdigest(),'source_lines':329,
 'scope':'exact algebra on the stated nonzero chart domains; full units are formal functions at the common preserved height; no original-program, smooth extension, homotopy degree, cap construction or independent proof credit',
 'checks':checks,'count':len(checks),'result':'PASS'}
(A/(P+'maps.json')).write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
print(f'PASS:{len(checks)} exact character, lattice, full-period, native-chart, reciprocal, height, Spin-path and composition identities;complete329-line source bound.')
print('SCOPE:algebraic only;complete units use the preserved height;no original-program,geometric-extension,integral-degree,independent or final-page credit.')
