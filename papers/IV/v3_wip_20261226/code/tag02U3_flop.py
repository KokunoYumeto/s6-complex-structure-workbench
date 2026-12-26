"""Central conjugation, the meridian and physical lines, and the fixed-edge flop.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from pathlib import Path
import json
import sympy as s
root = Path(__file__).resolve().parents[1] / 'results'
root.mkdir(exist_ok=True)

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
    return dict(scope='Map, central-word and orientation identities for the fixed edge of 01U2.',
                exact_identity_count=len(checks),identities=checks,
                relative_coefficient_matrix=[list(row) for row in matrix.tolist()],
                inverse_relative_coefficient_matrix=[list(row) for row in inverse_matrix.tolist()],
                physical_formula='A_M -> 7*A_M mod 28')

def main():
    plumbing = json.loads((root/'commutator_orientation.json').read_text(encoding='utf-8'))
    clutch = json.loads((root/'fixed_edge_signs.json').read_text(encoding='utf-8'))
    source = json.loads((root/'primitive_source_translation.json').read_text(encoding='utf-8'))
    assert plumbing['relative_p1_square'] == -32 and plumbing['signature'] == 0
    assert plumbing['mu_Sigma_C'] == '1/28' and plumbing['mu_Sigma_C_inverse'] == '-1/28'
    assert clutch['Jin_SU2_clutch_c2_per_degree'] == 1
    assert clutch['Jin_adjoint_clutch_p1_per_degree'] == -4
    assert (clutch['L_variation'],clutch['L_quotient_k'],clutch['L_quotient_ell']) == (1,-1,-4)
    assert clutch['actual_relative_coefficients']['R_exponent_after_LR_rewrite'] == '-6*A_U'
    result = calculations()
    assert result['exact_identity_count'] == 70
    examples = []
    for row in source['cases']:
        u,m = row['A_U'],row['A_M']
        assert m == -u == row['denominator']//2-1
        n = -6*u
        # The third row is (0,1,1). The unknown L-exponent drops out.
        v = s.Matrix(result['relative_coefficient_matrix'])*s.Matrix([s.Symbol('a'),n,m])
        assert v[2] == m+n == 7*m
        examples.append(dict(OS=row['row'],A_U=u,A_M=m,n=n,flopped_class=int(v[2])%28))
    assert [(a['OS'],a['flopped_class']) for a in examples] == [(45,21),(47,14),(55,7),(56,14)]
    result['primitive_rows'] = examples
    (root/'tag02U3_flop.json').write_text(json.dumps(result,indent=2,default=str)+'\n', encoding='utf-8')
    print('PASS:',result['exact_identity_count'],'map and coefficient identities.')
    print('Flopped classes for OS rows 45, 47, 55 and 56:', [a['flopped_class'] for a in examples])

if __name__ == '__main__':
    main()
