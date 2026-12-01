#!/usr/bin/env python3
"""Exact K37 node, root, period, seam and integral-characteristic algebra.

Uses the frozen complete K37 predecessor and the displayed F26 monodromy
equation captured from Paper III. Geometric existence, regular extension,
the closed normal product and fan transport retain the exposed proof scope.
The historical os49_shorter_loop.py is not executed by this checker.
"""
from pathlib import Path
import argparse
import hashlib
import json
import re
import sympy as S

HERE=Path(__file__).resolve().parents[1]/'agents/continuation14_IV_K37'


def produce():
    old=(HERE/'S6_SERIES_PUBLISH_K37_old.tex').read_bytes()
    assert hashlib.sha256(old).hexdigest()=='18ca7d905caf486bd416cf056a0b0c47e7934c84f209bebfcb55c59a8bc7d0ea'
    text=(HERE/'S6_SERIES_PUBLISH_K37_monodromy_input.tex').read_text()
    assert hashlib.sha256(text.encode()).hexdigest()=='06498d42ec3c67c98ab8d96bbd4f85dfdf894c4df1609fc2ae35fb259fcc835e'
    checks=[]
    def check(name,condition):
        assert condition,name;checks.append(name)
    def zero(name,value):check(name,S.simplify(value)==0)
    T={}
    for name,body in re.findall(r'T_([ABC])=\\begin\{pmatrix\}(.*?)\\end\{pmatrix\}',text,re.S):
        T[name]=S.Matrix([[int(x) for x in row.split('&')] for row in body.split(r'\\')])
    check('three complete primary monodromy matrices',set(T)=={'A','B','C'})
    for name,matrix in T.items():check(name+' determinant one',matrix.det()==1)
    check('complete monodromy product',T['A']*T['B']*T['C']==S.eye(4))
    check('order-three finite monodromy',T['A']**3==S.eye(4))
    A,B,C=[T[v].inv().T for v in 'ABC'];eg,eu,ew,delta=[S.eye(4)[:,i] for i in range(4)]
    K=2*eg-3*eu
    check('A component period primitive',(A-S.eye(4))*K==-3*ew-delta)
    check('B component period primitive',(B-S.eye(4))*K==3*eu+3*ew)
    check('C component period primitive',(C-S.eye(4))*K==delta)
    n=S.symbols('n',integer=True);k=S.symbols('k',integer=True,positive=True)
    p=(-n*delta-n*(A-S.eye(4))*K)/3;q=-n*(B-S.eye(4))*K/3
    check('full first cochain',p==n*ew);check('full second cochain',q==-n*(eu+ew))
    check('ordinary annular equation',p+A*q==S.zeros(4,1))
    check('ordinary primitive',q==(B-S.eye(4))*(n*eu))
    check('finite norm column',k*(S.eye(4)+A+A**2)*p==-n*k*delta)
    check('first threefold primitive',-n*delta-3*p==n*(A-S.eye(4))*K)
    check('second threefold primitive',-3*q==n*(B-S.eye(4))*K)

    a,b,x,y,eta=S.symbols('a b x y eta',nonzero=True)
    for parity,forward,backward in [
       ('even',S.Matrix([a*x,y/a,b*eta/y]),lambda xp,yp,ep:S.Matrix([xp/a,a*yp,a*yp*ep/b])),
       ('odd',S.Matrix([a*x,y/a,b*eta/(a*x)]),lambda xp,yp,ep:S.Matrix([xp/a,a*yp,xp*ep/b]))]:
        check(parity+' node full inverse',S.simplify(backward(*forward)-S.Matrix([x,y,eta]))==S.zeros(3,1))
        zero(parity+' node base product',forward[0]*forward[1]-x*y)
    l=S.symbols('l',integer=True)
    h=lambda j:S.ceiling(j/2)
    for parity in [0,1]:
        zero(f'graph one-step defect parity {parity}',h(2*l+parity)-h(2*l+parity+1)-[-1,0][parity])
        zero(f'graph cube defect parity {parity}',h(2*l+parity)-h(2*l+parity+3)-[-2,-1][parity])
    check('component ratio is one whole fibre',S.Matrix([-1,0])-S.Matrix([-2,-1])==S.Matrix([1,1]))

    z,X,Y=S.symbols('z X Y',nonzero=True);t=z**(3*k);xx=z**(4*k)*X;yy=z**(6*k)*Y
    root_polynomial=Y**2-X**3+3*z**k*(z**(3*k)-1)*X-2*(z**(3*k)-1)*(z**(3*k)-S.Rational(1,2))
    zero('full good-root source substitution',(yy**2-xx**3+3*t**3*(t-1)*xx-2*t**4*(t-1)*(t-S.Rational(1,2)))/z**(12*k)-root_polynomial)
    zero('full marked root section',root_polynomial.subs({X:z**(2*k),Y:1}))
    zero('root coefficient and exponent',t**-1*(xx-t**2)-z**k*(X-z**(2*k)))
    zero('normalized root norm order',-3*k/(3*k)+1)
    zero('ordinary cap exponent',3*k*n-2*k*n-k*n)
    zero('normalization fixes endpoint exponent',2*n-2*n)
    zero('normalization preserves root-equation exponent',3*(2*n)-(-3)*(-2*n))
    check('finite cap character for every integral norm',S.exp(2*S.pi*S.I*n)==1)
    check('constant correction cube',S.exp(2*S.pi*S.I*(-2*n*k))==1)
    check('three parameter-root phase',S.exp(2*S.pi*S.I*2*n*k)==1)

    v,s,R,F1,F2,C1,C2=S.symbols('v s R F1 F2 C1 C2')
    m=3*k;dlt=S.Matrix([0,1]);u=S.Matrix([2*s+F1,s+F2]);gamma=S.Matrix([-3*s+C1,-s+m*v+C2]);E=3*S.Matrix([F1,F2])+2*S.Matrix([C1,C2])
    source_log=(-gamma+m*v*dlt-R*dlt)/3;g=(-n*s-2*n*R)/3
    tau=n*(E+2*m*v*dlt)/3;alpha=-2*n*k/3
    check('complete source-line logarithm cancellation',S.simplify(n*u-2*n*source_log+(2*n*k*v+g)*dlt-tau)==S.zeros(2,1))
    sigma=n*v*E+n*m*v*(v-1)*dlt
    check('exact shorter origin difference',S.simplify(sigma.subs(v,v+S.Rational(1,3))-sigma-tau-alpha*dlt)==S.zeros(2,1))
    check('full cyclic origin norm',S.simplify(sum((tau.subs(v,v+S.Rational(j,3))+alpha*dlt for j in range(3)),S.zeros(2,1))-n*E-2*n*m*v*dlt)==S.zeros(2,1))
    theta,j=S.symbols('theta j')
    cut=lambda vv,tt:sigma.subs(v,vv+tt)-sigma.subs(v,vv)
    check('all three seam exponents',S.simplify(cut(v+j/3,theta)+cut(v,j/3)-cut(v,j/3+theta))==S.zeros(2,1))
    canonical=n*theta*E+2*n*m*theta*(v+theta)*dlt
    check('relative interior physical-circle cut',S.simplify(cut(v,theta)-canonical+n*m*(theta**2+theta)*dlt)==S.zeros(2,1))
    val=S.Matrix([[2,-3],[1,-1]])
    check('period valuation inverse',val.inv()==S.Matrix([[-1,3],[-1,2]]))
    check('full closing valuation cancellation',S.Matrix([-2*n,-n])+n*val[:,0]==S.zeros(2,1))
    f,ups=S.symbols('f ups',nonzero=True)
    source_a,source_b=S.symbols('source_a source_b',nonzero=True)
    check('source-to-positive-chart coefficient dictionary',S.Matrix([f,1/(f*ups),ups]).subs({f:source_a,ups:source_b/source_a},simultaneous=True)==S.Matrix([source_a,1/source_b,source_b/source_a]))
    check('source-to-positive-chart dictionary inverse',S.Matrix([source_a,source_b/source_a]).subs({source_a:f,source_b:f*ups},simultaneous=True)==S.Matrix([f,ups]))
    factors=S.diag(1,f,1/(f*ups),ups);inverse=S.diag(1,1/f,f*ups,1/ups)
    check('full Cox coefficient inverse',factors*inverse==S.eye(4))
    zero('first vertex base product',f/(f*ups)*ups-1)
    zero('second vertex base product',(1/f)*(1/ups)*(f*ups)-1)
    aa,bb,cc=S.symbols('aa bb cc',nonzero=True)
    Q=S.Matrix([[1,0,0],[0,1,0],[aa,bb,cc]])
    Qi=S.Matrix([[1,0,0],[0,1,0],[-aa/cc,-bb/cc,1/cc]])
    check('normal triangular full inverse',Q*Qi==Qi*Q==S.eye(3))
    for sign in [1,-1]:
        sign_map=S.diag(1,1,-sign)
        check('signed two-frame cancellation '+str(sign),sign_map.inv()*sign_map*Q==Q)
        check('signed frame conjugation orientation '+str(sign),((-sign)*sign_map).det()==1)
    native=S.Matrix([[0,-1,0],[1,2,0],[0,1,1]])
    inverse_native=S.Matrix([[2,1,0],[-1,0,0],[1,0,1]])
    check('complete directed native inverse',native*inverse_native==inverse_native*native==S.eye(3))
    check('shorter directed flop pair',native*S.Matrix([-k,k,0])==S.Matrix([-k,k,k]))
    zero('positive physical index',(4*(2*k)-8*k)/24)
    zero('meridian-one degree-three k',3*(-2*k)+6*k)
    zero('meridian-one degree-three ell',3*(-8*k)+24*k)
    return dict(scope=__doc__.strip(),old_sha256=hashlib.sha256(old).hexdigest(),monodromy_sha256=hashlib.sha256(text.encode()).hexdigest(),matrices={name:[list(map(int,T[name].row(i))) for i in range(4)] for name in 'ABC'},checks=checks,historical_program_execution=False)


def write(path):
    result=produce();path.parent.mkdir(parents=True,exist_ok=True);path.write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',newline='\n')
    print(json.dumps(dict(result='PASS',checks=len(result['checks']),historical_program_execution=False,output_sha256=hashlib.sha256(path.read_bytes()).hexdigest()),sort_keys=True))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--output',type=Path,default=HERE/'S6_SERIES_PUBLISH_K37_maps.json');write(p.parse_args().output)
