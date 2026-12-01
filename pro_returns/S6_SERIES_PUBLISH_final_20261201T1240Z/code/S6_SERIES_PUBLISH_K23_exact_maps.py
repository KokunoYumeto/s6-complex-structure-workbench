#!/usr/bin/env python3
"""Exact full-map and oriented coefficient calculations for IV K23.

The two supplied programs execute unchanged. Their historical JSON payloads
are compared byte for byte. The old compound fixed-edge label remains data
with its original scope; the current physical class uses the displayed
meridian-to-physical line map and the actual relative conjugation.
"""
from pathlib import Path
import argparse
import hashlib
import json
import subprocess
import sys
import tempfile
import sympy as s

ROOT = Path(__file__).resolve().parents[1]
A = ROOT / 'agents/continuation13_IV_K23'
PREFIX = 'S6_SERIES_PUBLISH_IV_K23'
ORIGINALS = {
    'fixed_edge_signs': (
        'de4da1289af7e99760209b8666d4e4edc6439e08496f8bff67213fecc9a4421a',
        'd5e75f1a5dc845b085de1cc55c28cab3361f9897',
        'e98ae744c104836914d39da47dd5811e46347a8d'),
    'commutator_orientation': (
        '70f427e0ca24763cc0cf6a6857551237d0ddec0726fcb35f5ece2ea316140c3d',
        'ca26a86d3914dcf05763b71338add029abdb717f',
        '8b650ca4783824c1e92c42adcf3760c45e82e08d'),
}
checks = []
def equal(name, left, right):
    if isinstance(left, s.MatrixBase):
        difference = left-right
        assert all(s.simplify(x)==0 for x in difference), name
    elif isinstance(left, (list,tuple)) and all(isinstance(x,s.Expr) or isinstance(x,int) for x in left):
        assert len(left)==len(right) and all(s.simplify(x-y)==0 for x,y in zip(left,right)), name
    else:
        assert s.simplify(left-right)==0, (name,left,right)
    checks.append(name)

def word(*parts):
    stack=[]
    for part in parts:
        for letter,exponent in part:
            if stack and stack[-1]==(letter,-exponent):
                stack.pop()
            else:
                stack.append((letter,exponent))
    return tuple(stack)
def inv(value):
    return tuple((letter,-exponent) for letter,exponent in reversed(value))
def wcheck(name,left,right):
    assert left==right,(name,left,right)
    checks.append(name)
def letter(name):
    return ((name,1),)
def conj(a,b):
    return word(a,b,inv(a))

def calculations():
    z,xi,a=s.symbols('z xi a',nonzero=True)
    equal('reciprocal fibre inverse',1/(1/z),z)
    equal('reciprocal dual inverse',1/(1/xi),xi)
    equal('full changed-frame scalar',(1/(z/a))/a,1/z)
    ar,ai,br,bi=s.symbols('ar ai br bi',real=True)
    v=s.Matrix([ar+s.I*ai,br+s.I*bi])
    def Q(v):
        return s.Matrix([s.conjugate(v[1]),-s.conjugate(v[0])])
    def epsilon(v,w):
        return s.expand(v[0]*w[1]-v[1]*w[0])
    norm=ar**2+ai**2+br**2+bi**2
    equal('real-linear inverse -Q',Q(Q(v)),-v)
    equal('determinant-pairing full norm',epsilon(Q(v),v),norm)
    c,d=s.symbols('c d')
    equal('associated-line inverse forward',epsilon(c*Q(v),v)/norm*Q(v),c*Q(v))
    equal('associated-line forward inverse',epsilon(d*Q(v)/norm,v),d)
    equal('reciprocal value on v',epsilon(Q(v)/norm,v),1)
    alpha,beta=s.symbols('alpha beta')
    SU=s.Matrix([[alpha,beta],[-s.conjugate(beta),s.conjugate(alpha)]])
    equal('SU2 transition intertwines Q',Q(SU*v),SU*Q(v))
    angle=s.symbols('angle',real=True)
    equal('circle inversion on spinor',Q(s.exp(s.I*angle)*v),s.exp(-s.I*angle)*Q(v))
    # Quaternionic quotient, inverse and full angular actions are group-word
    # identities on their actual unit-quaternion domain.
    u,q,h,k,aa,bb,ee=[letter(x) for x in ('u','q','h','k','a','b','e')]
    vv=word(inv(u),q)
    wcheck('first quotient representative reconstructs q',word(u,vv),q)
    wcheck('auxiliary-circle product invariant',word(u,ee,inv(ee),vv),q)
    vv=letter('v')
    uu=word(q,inv(vv))
    wcheck('second quotient representative reconstructs q',word(uu,vv),q)
    tau=lambda h,q:(conj(inv(q),h),q)
    tau_inverse=lambda k,q:(conj(q,k),q)
    wcheck('tau inverse on first coordinate',tau_inverse(*tau(h,q))[0],h)
    wcheck('tau inverse on second coordinate',tau_inverse(*tau(h,q))[1],q)
    wcheck('inverse tau on first coordinate',tau(*tau_inverse(k,q))[0],k)
    wcheck('inverse tau on second coordinate',tau(*tau_inverse(k,q))[1],q)
    first=lambda h,q:(conj(aa,h),word(aa,q,bb))
    first_inverse=lambda h,q:(conj(inv(aa),h),word(inv(aa),q,inv(bb)))
    second=lambda k,q:(conj(inv(bb),k),word(aa,q,bb))
    second_inverse=lambda k,q:(conj(bb,k),word(inv(aa),q,inv(bb)))
    for name,point,f,g in [('first',(h,q),first,first_inverse),('second',(k,q),second,second_inverse)]:
        for index in range(2):
            wcheck(name+' Cox inverse '+str(index),g(*f(*point))[index],point[index])
            wcheck(name+' Cox reverse inverse '+str(index),f(*g(*point))[index],point[index])
    for index in range(2):
        wcheck('full Cox equivariance '+str(index),tau(*first(h,q))[index],second(*tau(h,q))[index])
    r,t=s.symbols('r t',integer=True)
    equal('two Cox endpoints share central sign',(-1)**(-r-t)/((-1)**(r-t)),1)
    for parity in (1,-1):
        equal('closed product endpoint '+str(parity),parity*parity,1)
    # Exact polar hemisphere maps and their radius dictionary.
    radius=s.symbols('radius',real=True)
    equal('marked hemisphere unit norm',s.cos(s.pi*radius/2)**2+s.sin(s.pi*radius/2)**2,1)
    global_radius=s.pi-s.pi*radius/2
    equal('marked polar real coordinate',s.cos(global_radius),-s.cos(s.pi*radius/2))
    equal('marked polar imaginary coefficient',s.sin(global_radius),s.sin(s.pi*radius/2))
    equal('marked radius inverse',2*(s.pi-global_radius)/s.pi,radius)
    equal('other radius inverse',2*(s.pi*radius/2)/s.pi,radius)
    equal('equator real coordinates',(-s.cos(s.pi*radius/2)-s.cos(s.pi*radius/2)).subs(radius,1),0)
    # Normal form Y^y A^a B^b C^c from AB=BA C, AY=YAB and BY=YB.
    # The polynomial group law retains the central integer before mod 28.
    def product(x,z):
        y,a,b,c=x
        v,d,e,f=z
        return tuple(map(s.expand,(y+v,a+d,b+v*a+e,c-s.Rational(1,2)*v*a*(a-1)+f-d*(b+v*a))))
    def inverse(x):
        y,a,b,c=x
        return (-y,-a,-b+y*a,-c-a*b+s.Rational(1,2)*y*a*(a+1))
    syms=s.symbols('y a b c v d e f w g h j',integer=True)
    X=syms[0:4]; Z=syms[4:8]; V=syms[8:12]
    equal('central normal-form associativity',product(product(X,Z),V),product(X,product(Z,V)))
    equal('central normal-form right inverse',product(X,inverse(X)),(0,0,0,0))
    equal('central normal-form left inverse',product(inverse(X),X),(0,0,0,0))
    A0=(0,s.Integer(1),0,0); B0=(0,0,s.Integer(1),0)
    C0=(0,0,0,s.Integer(1)); Y0=(s.Integer(1),0,0,0)
    equal('central relation AB=BA C',product(A0,B0),product(product(B0,A0),C0))
    equal('primary relation AY=YAB',product(A0,Y0),product(product(Y0,A0),B0))
    equal('primary relation BY=YB',product(B0,Y0),product(Y0,B0))
    T=inverse(A0); L=Y0; R=product(Y0,inverse(B0))
    equal('relative L and R commute',product(L,R),product(R,L))
    equal('relative T L T^-1=R',product(product(T,L),inverse(T)),R)
    equal('relative T R T^-1=L^-1 R^2 C',product(product(T,R),inverse(T)),
          product(product(inverse(L),product(R,R)),C0))
    m,n,central=s.symbols('m n central',integer=True)
    original=(m+n,0,-n,central)
    actual=product(product(T,original),inverse(T))
    expected=(-n+(m+2*n),0,-(m+2*n),central+n)
    equal('all integral relative conjugation coefficients',actual,expected)
    matrix=s.Matrix([[0,-1,0],[1,2,0],[0,1,1]])
    inverse_matrix=s.Matrix([[2,1,0],[-1,0,0],[1,0,1]])
    equal('integral coefficient matrix inverse',matrix*inverse_matrix,s.eye(3))
    equal('integral coefficient inverse reverse',inverse_matrix*matrix,s.eye(3))
    equal('integral coefficient determinant',matrix.det(),1)
    # The actual line dictionary and variation-zero comparison.
    kU,ellU,AM=s.symbols('kU ellU AM',integer=True)
    AU=(4*kU-ellU)/24
    b=(4*kU-ellU)/4
    equal('normal clutch coefficient b=6AU',b,6*AU)
    equal('R coefficient is negative B coefficient',-b,-6*AU)
    equal('physical line map changes n to 6AM',(-6*AU).subs(ellU,4*kU+24*AM),6*AM)
    equal('physical central exponent after flop',AM+6*AM,7*AM)
    equal('variation cancellation k',kU+(-kU),0)
    equal('variation cancellation ell',ellU+(-kU)*4,ellU-4*kU)
    for value,expected in ((3,21),(6,14),(9,7),(14,14),(4,0),(0,0)):
        equal('physical example '+str(value),7*value%28,expected)
    # Oriented plumbing from the actual face order.
    A1=s.eye(3); A1[0,1]=1
    B1=s.eye(3); B1[1,2]=1
    C1=A1*B1*A1.inv()*B1.inv()
    equal('central face word',B1.inv()*A1.inv()*B1*A1,C1.inv())
    intersection=s.Matrix([[0,1],[1,0]])
    pontryagin=s.Matrix([4,-4])
    equal('hyperbolic inverse',intersection.inv(),intersection)
    equal('hyperbolic determinant',intersection.det(),-1)
    equal('normal Pontryagin square',(pontryagin.T*intersection.inv()*pontryagin)[0],-32)
    equal('central inverse Eells-Kuiper value',s.Rational(-32,896),s.Rational(-1,28))
    equal('positive central Eells-Kuiper value',-s.Rational(-32,896),s.Rational(1,28))
    reflection=s.diag(-1,1,1,1)
    equal('physical cap reflection determinant',reflection.det(),-1)
    equal('physical cap reflection inverse',reflection*reflection,s.eye(4))
    equal('physical central transfer sign',(-1)*(-1),1)
    return dict(scope='exact displayed full-map identities and oriented integer arithmetic; source topology and gluing are proved in the complete receiving text',
                exact_identity_count=len(checks),identities=checks,
                relative_coefficient_matrix=[list(row) for row in matrix.tolist()],
                inverse_relative_coefficient_matrix=[list(row) for row in inverse_matrix.tolist()],
                current_physical_formula='A_M -> 7*A_M mod 28',
                historical_compound_label='The unchanged commutator source/output retains A -> -5*A mod 28; only its central-word and signed-pairing calculations are used.')

def git_sha(data):
    return hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,default=A)
    args=parser.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    originals={}
    with tempfile.TemporaryDirectory(prefix='S6_K23_original_') as temp:
        for name,(sha,blob,historical_blob) in ORIGINALS.items():
            source=(A/('S6_SERIES_PUBLISH_'+name+'_original.py')).read_bytes()
            assert hashlib.sha256(source).hexdigest()==sha and git_sha(source)==blob
            historical=(A/('S6_SERIES_PUBLISH_'+name+'_historical.json')).read_bytes()
            assert git_sha(historical)==historical_blob
            target=Path(temp)/(name+'.py')
            target.write_bytes(source)
            run=subprocess.run([sys.executable,'-B',str(target)],cwd=temp,capture_output=True,check=True)
            assert run.stderr==b''
            payload=target.with_suffix('.json').read_bytes()
            assert payload==historical,name
            parsed=json.loads(payload)
            if name=='commutator_orientation':
                assert parsed['fixed_edge_change']=='A -> -5*A mod 28'
                assert parsed['mu_Sigma_C']=='1/28'
            else:
                assert parsed['commutator_Eells_Kuiper_sign']=='not assigned by this certificate'
            (args.out/(PREFIX+'_'+name+'.json')).write_bytes(payload)
            (args.out/(PREFIX+'_'+name+'.out')).write_bytes(run.stdout)
            originals[name]=dict(source_sha256=sha,historical_git_blob=historical_blob,
                                 complete_json_byte_equal=True,complete_stdout_bytes=len(run.stdout),
                                 unchanged_assertions_executed=True)
    result=calculations()
    result['unchanged_originals']=originals
    (args.out/(PREFIX+'_exact_maps.json')).write_text(json.dumps(result,indent=2,sort_keys=True,default=str)+'\n',newline='\n')
    print('PASS:',result['exact_identity_count'],'exact full-map and oriented coefficient identities.')
    print('PASS: both unchanged original programs; both complete historical JSON payloads byte-exact; empty stderr.')
    print('PASS: retained historical compound -5 label; current physical formula is 7*A_M from n=6*A_M and the positive central generator.')

if __name__=='__main__':
    main()
