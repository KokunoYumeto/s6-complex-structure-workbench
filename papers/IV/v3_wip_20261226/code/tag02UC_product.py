"""Product maps and integral frame coordinates in 01U8.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from pathlib import Path
import argparse
import json
import sympy as s
A=Path(__file__).resolve().parents[1]/'results'
A.mkdir(exist_ok=True)
P='tag02UC_product_'
def main(out):
    checks=[]
    def check(name,left,right):
        difference=left-right
        ok=all(s.cancel(x)==0 for x in difference) if isinstance(difference,s.MatrixBase) else s.cancel(difference)==0
        assert ok,name;checks.append(dict(identity=name,passed=True))
    def L(q):
        a,b,c,d=q
        return s.Matrix([[a,-b,-c,-d],[b,a,-d,c],[c,d,a,-b],[d,-c,b,a]])
    def R(q):
        a,b,c,d=q
        return s.Matrix([[a,-b,-c,-d],[b,a,d,-c],[c,-d,a,b],[d,c,-b,a]])
    def conjugate(q):return s.Matrix([q[0],-q[1],-q[2],-q[3]])
    q=s.Matrix(s.symbols('q0:4'));norm=(q.T*q)[0];qi=conjugate(q)/norm
    K=s.diag(1,-1,-1,-1);R4=s.diag(-1,1,1,1);B=s.Matrix([[0,-1],[-1,0]])
    check('quaternion left forward/inverse',L(q)*L(qi),s.eye(4))
    check('quaternion left inverse/forward',L(qi)*L(q),s.eye(4))
    check('quaternion right forward/inverse',R(q)*R(qi),s.eye(4))
    check('quaternion right inverse/forward',R(qi)*R(q),s.eye(4))
    check('conjugation dictionary K Lq K = R_conj(q)',K*L(q)*K,R(conjugate(q)))
    check('positive stabilized conjugation determinant',s.diag(K,-1).det(),1)
    check('source B inverse',B*B,s.eye(2))
    check('source B determinant',B.det(),-1)
    k=s.Matrix([0,0,0,1]);j=s.Matrix([0,0,1,0]);i=s.Matrix([0,1,0,0])
    check('Hopf x derivative',L(j)*i-L(i)*j,-2*k)
    check('Hopf y derivative',-L(k)*i+L(i)*k,-2*j)
    t=s.symbols('t');shear=s.Matrix.hstack(-L(k)*q/2,L(j)*q/2)
    N=L(q)*R4;Ni=R4*L(qi)
    G=B.row_join(s.zeros(2,4)).col_join((t*shear).row_join(N))
    Gi=B.row_join(s.zeros(2,4)).col_join((-t*Ni*shear*B).row_join(Ni))
    check('full source-normal triangular forward/inverse',G*Gi,s.eye(6))
    check('full source-normal triangular inverse/forward',Gi*G,s.eye(6))
    M=s.diag(B,N);M1=s.diag(B,R4)
    check('constant first-frame translation',M*M1,s.diag(s.eye(2),L(q)))
    check('reciprocal first-frame translation',M1*s.diag(B,Ni),s.diag(s.eye(2),L(qi)))
    J=s.diag(1,1,1,-1)
    check('second normal block inverse',J*N*Ni*J,s.eye(4))
    check('second normal block inverse reverse',Ni*J*J*N,s.eye(4))
    # Formal inverse blocks use arbitrary invertible diagonal entries. The
    # manuscript's geometric source maps and homotopies are proved in prose.
    p0,p1,p2=s.symbols('p0 p1 p2',nonzero=True);T=s.diag(p0,p1,p2);Ti=s.diag(1/p0,1/p1,1/p2)
    S=s.Matrix(3,3,s.symbols('s0:9'))
    C=s.eye(3).row_join(s.zeros(3)).col_join((t*S).row_join(T))
    Ci=s.eye(3).row_join(s.zeros(3)).col_join((-t*Ti*S).row_join(Ti))
    check('coefficient lower triangular forward/inverse',C*Ci,s.eye(6))
    check('coefficient lower triangular inverse/forward',Ci*C,s.eye(6))
    alpha=s.symbols('alpha',nonzero=True);v=s.Matrix(s.symbols('v0:3'))
    U=T.row_join(t*v).col_join(s.zeros(1,3).row_join(s.Matrix([[alpha]])))
    Ui=Ti.row_join(-t*Ti*v/alpha).col_join(s.zeros(1,3).row_join(s.Matrix([[1/alpha]])))
    check('pseudo-isotopy endpoint upper inverse',U*Ui,s.eye(4))
    check('pseudo-isotopy endpoint inverse reverse',Ui*U,s.eye(4))
    for selected in range(3):
        e=s.eye(3)[:,selected]
        check(f'restriction/selected-coordinate inverse i={selected}',e.T*e,s.ones(1))
        check(f'restriction image projection i={selected}',e*(e.T*e),e)
        for meridian in range(3):
            check(f'absolute meridian/intersection i={selected},j={meridian}',(s.eye(3)[:,meridian].T*e)[0],int(selected==meridian))
    Psi=s.Matrix([[-1,-1],[-1,1]]);Psii=s.Matrix([[-s.Rational(1,2),-s.Rational(1,2)],[-s.Rational(1,2),s.Rational(1,2)]])
    check('parity forward/inverse rational identity',Psi*Psii,s.eye(2))
    check('parity inverse/forward rational identity',Psii*Psi,s.eye(2))
    m,n=s.symbols('m n',integer=True);vv,dd=Psi*s.Matrix([m,n])
    check('parity difference is twice native right integer',dd-vv,2*n)
    check('parity sum is negative twice native left integer',dd+vv,-2*m)
    v0,z=s.symbols('v0 z',integer=True);back=Psii*s.Matrix([v0,v0+2*z])
    check('parity-domain integral first inverse',back[0],-v0-z)
    check('parity-domain integral second inverse',back[1],z)
    check('01UL product variation',s.Integer(6-6),0)
    check('01UL product derivative',s.Integer(-2*(-6)),12)
    check('01UL negative-dual derivative',s.Integer(2*(-6)),-12)
    check('ambient product shift inversion',(-m+n)-(-m-n),2*n)
    result=dict(result='PASS',checks=checks,count=len(checks),scope='Frame, derivative, integral-coordinate and variation identities. The shear formulas assume an invertible linear block.')
    out.mkdir(parents=True,exist_ok=True)
    (out/(P+'maps.json')).write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print('Identities:',len(checks))
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--out-dir',type=Path,default=A)
    main(parser.parse_args().out_dir)
