"""Scalar vertical fans, inverse products and recurrence in E032.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from pathlib import Path
import argparse
import json
import sympy as s
A=Path(__file__).resolve().parents[1]/'results'
A.mkdir(exist_ok=True)
P='tag02UC_scalar_'
def main(out):
    checks=[]
    def check(name,left,right):
        diff=left-right
        good=all(s.cancel(x)==0 for x in diff) if isinstance(diff,s.MatrixBase) else s.cancel(diff)==0
        assert good,name;checks.append(dict(identity=name,passed=True))
    n=s.symbols('n',integer=True);q,tc=s.symbols('q tc',nonzero=True)
    t=tc/(1-q);check('primitive inverse base map',(t-tc)/t,q)
    t0=s.symbols('t0',nonzero=True);check('primitive forward base map',tc/(1-(t0-tc)/t0),t0)
    Pn=s.Matrix([[1,0],[n,1]]);PnI=s.Matrix([[1,0],[-n,1]])
    check('vertical character forward/inverse',Pn*PnI,s.eye(2))
    check('vertical character inverse/forward',PnI*Pn,s.eye(2))
    check('physical cocharacter preserved',PnI*s.Matrix([0,1]),s.Matrix([0,1]))
    units=s.Matrix([[1,0,n,0],[-n,1,-n*n,n],[0,0,1,0],[0,0,-n,1]])
    unitsI=s.Matrix([[1,0,-n,0],[n,1,-n*n,-n],[0,0,1,0],[0,0,n,1]])
    check('full vertical logarithmic-unit dictionary',units*unitsI,s.eye(4))
    check('full vertical logarithmic-unit inverse',unitsI*units,s.eye(4))
    a,b,c,d=s.symbols('a b c d');Pmat=s.Matrix([[a,b],[c,d]]);Pi=Pmat.inv()
    check('general character inverse',Pi*Pmat,s.eye(2))
    check('general period inverse',Pmat*Pi,s.eye(2))
    tensor=s.kronecker_product(Pi,Pmat.T);tensorI=s.kronecker_product(Pmat,Pi.T)
    check('full unit-matrix exponent inverse',tensor*tensorI,s.eye(4))
    check('full unit-matrix reverse exponent inverse',tensorI*tensor,s.eye(4))
    check('height valuation matrix preserved',Pi*s.eye(2)*Pmat,s.eye(2))
    lt,lc=s.symbols('log_t log_t_minus_tc');g0,g1=s.symbols('gamma0 gamma1')
    gamma=s.Matrix([g0,g1]);delta=s.Matrix([0,1]);z=s.Matrix(s.symbols('z0:2'))
    ordinary=z+lt*gamma-(lc-lt)*delta
    cap=z-lc*delta+lt*(gamma+delta)
    check('full primitive cap closing square',ordinary,cap)
    check('inverse primitive cap closing square',z+(lc-lt)*delta-lt*gamma,
      z-lt*(gamma+delta)+lc*delta)
    L,E=s.symbols('log_g log_eta');C=s.diag(s.exp(-L),s.exp(-E));CI=s.diag(s.exp(L),s.exp(E))
    check('full terminal collar cancellation',C*CI,s.eye(2))
    check('reciprocal terminal collar cancellation',CI*C,s.eye(2))
    A0,D0=s.symbols('A D',nonzero=True)
    for index,row in enumerate([[1/(A0*D0),A0,D0],[A0*D0,1/D0,1/A0],
                               [1,A0,1/(A0*D0),D0],[1,D0,1/(A0*D0),A0],[1,1/(A0*D0),A0,D0]]):
        M=s.diag(*row);MI=s.diag(*(1/x for x in row))
        check(f'full vertex/Cox row{index} inverse',M*MI,s.eye(len(row)))
        check(f'full vertex/Cox row{index} reciprocal',MI*M,s.eye(len(row)))
        check(f'full vertex/Cox row{index} height',s.prod(row),1)
    # Quaternion matrices include both full flop/reset inverse compositions.
    def Lq(q):
        a,b,c,d=q;return s.Matrix([[a,-b,-c,-d],[b,a,-d,c],[c,d,a,-b],[d,-c,b,a]])
    def Rq(q):
        a,b,c,d=q;return s.Matrix([[a,-b,-c,-d],[b,a,d,-c],[c,-d,a,b],[d,c,-b,a]])
    def invq(q):return s.Matrix([q[0],-q[1],-q[2],-q[3]])/(q.T*q)[0]
    qv=s.Matrix(s.symbols('q0:4'));J=s.diag(1,1,1,-1)
    forward=J*Lq(invq(qv))*Rq(qv)
    inverse=Lq(J*qv)*Rq(invq(J*qv))*J
    check('flop/reset forward then full inverse',Lq(qv)*Rq(invq(qv))*J*forward,s.eye(4))
    check('flop/reset inverse then full forward',J*Lq(invq(J*qv))*Rq(J*qv)*inverse,s.eye(4))
    check('reset reciprocal',J*J,s.eye(4))
    raw=s.Matrix([[0,-1,0],[1,2,0],[0,1,1]])
    rawI=s.Matrix([[2,1,0],[-1,0,0],[1,0,1]])
    reset=s.Matrix([[0,1,0],[1,0,0],[0,0,1]])
    full=s.Matrix([[1,2,0],[0,-1,0],[0,1,1]])
    check('raw native flop inverse',raw*rawI,s.eye(3))
    check('raw native flop inverse reverse',rawI*raw,s.eye(3))
    check('native reset after raw flop',reset*raw,full)
    check('full native involutive inverse',full*full,s.eye(3))
    cv=s.symbols('central');point=s.Matrix([n,-n,cv])
    check('selected raw flop pair',raw*point,s.Matrix([n,-n,cv-n]))
    check('selected full reset pair',full*point,s.Matrix([-n,n,cv-n]))
    x1,y1,x2,y2=s.symbols('x1 y1 x2 y2',real=True)
    xi=s.Matrix([x1+s.I*y1,x2+s.I*y2]);Qxi=s.Matrix([s.conjugate(xi[1]),-s.conjugate(xi[0])])
    check('spinor line comparison inverse evaluation',Qxi[0]*xi[1]-Qxi[1]*xi[0],x1*x1+y1*y1+x2*x2+y2*y2)
    QQ=s.Matrix([s.conjugate(Qxi[1]),-s.conjugate(Qxi[0])])
    check('spinor Q inverse is negative Q',-QQ,xi)
    check('independent page arithmetic',s.Rational(12*(-8)-(-24),24),-3)
    check('physical dual cap arithmetic',-s.Rational(12*(-8)-(-24),24),3)
    polynomial=3-n*(n-1)/2
    check('all-integer forward recurrence',polynomial.subs(n,n+1)-polynomial,-n)
    check('all-integer reverse recurrence',polynomial.subs(n,n-1)-polynomial,n-1)
    check('primitive first fan value',polynomial.subs(n,0),3)
    check('primitive second fan value',polynomial.subs(n,2),2)
    check('common cocharacter norm',s.Integer(0**2-0*1+1**2),1)
    result=dict(result='PASS',count=len(checks),checks=checks,
      scope='Exact symbolic coefficients, inverse products, logarithmic exponents and the polynomial recurrence with prescribed initial value three.')
    out.mkdir(parents=True,exist_ok=True)
    (out/(P+'maps.json')).write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print('Identities:',len(checks))
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--out-dir',type=Path,default=A)
    main(parser.parse_args().out_dir)
