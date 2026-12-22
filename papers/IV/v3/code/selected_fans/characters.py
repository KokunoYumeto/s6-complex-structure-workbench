"""Character pullback, cocharacter transport and units in the conormal line.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
import sympy as S
checks = 0


def equal(left, right):
    global checks
    difference = left - right
    if isinstance(difference, S.MatrixBase):
        for entry in difference:
            assert S.cancel(entry) == 0, entry
            checks += 1
    else:
        assert S.simplify(difference) == 0, difference
        checks += 1


a,b,r,h,c,d,s,k,n1,n2,l1,l2 = S.symbols('a b r h c d s k n1 n2 l1 l2')
Fminus = S.Matrix([0,0,1,0])
Fplus = S.Matrix([0,1,1,0])
delta = S.Matrix([0,1,0,0])
N = S.Matrix.hstack(Fminus,Fplus,S.Matrix([a,b,r,h]),S.Matrix([c,d,s,k]))
inverse = N.inv()
equal(N*inverse,S.eye(4))
equal(inverse*N,S.eye(4))
mplus = S.Matrix([-2,1,0,0])
mminus = S.Matrix([2,-1,1,0])
for character in (mplus,mminus):
    equal(inverse.T*(N.T*character),character)
    equal(N.T*(inverse.T*character),character)
equal(inverse*delta,S.Matrix([-1,1,0,0]))
equal(N.T*mplus,S.Matrix([0,1,b-2*a,d-2*c]))
equal(N.T*mminus,S.Matrix([1,0,2*a-b+r,2*c-d+s]))
print('N =',N.tolist())
print('det N =',S.factor(N.det()))
print('N inverse =',[[str(S.factor(x)) for x in inverse.row(i)] for i in range(4)])
print('CHARACTER_COLUMNS',list(N.T*mplus),list(N.T*mminus))
print('COCHARACTER_COLUMN',list(inverse*delta))
print('Both torus exponent compositions and N^t/N^{-t} character compositions are exact.')

ray_names = ['F_minus','F_plus','vertical(a,2a,0,h)','positive_horizontal','negative_horizontal']
rays = [Fminus,Fplus,S.Matrix([a,2*a,0,h]),S.Matrix([1,0,1,0]),S.Matrix([-1,1,1,0])]
expected = [(0,1),(1,0),(0,0),(-2,3),(3,-2)]
for name,ray,want in zip(ray_names,rays,expected):
    got = (S.expand(mplus.dot(ray)),S.expand(mminus.dot(ray)))
    equal(got[0],want[0]);equal(got[1],want[1])
    print('RAY',name,'=',list(ray),'CHARACTER_EVALUATIONS',got)

# This is one explicit regular matrix assembled from the displayed rays. It
# witnesses the direction issue without claiming membership in an unread list.
example = S.Matrix.hstack(Fminus,Fplus,rays[3],S.Matrix([0,0,0,1]))
assert abs(example.det()) == 1
assert example.T*mplus != example.inv()*mplus
checks += 2
print('DIRECTION_WITNESS_N',example.tolist(),'det',example.det())
print('DIRECTION_WITNESS_character_pullback',list(example.T*mplus),
      'inverse_matrix_on_same_numeric_column',list(example.inv()*mplus))


def period(i,j):
    return S.Matrix([[1,0,i,3*i-j],[0,1,j,6*i+2*j],[0,0,1,0],[0,0,0,1]])


M = period(n1,n2)
opposite = period(-n1,-n2)
unit = S.Matrix([0,n2,0,0])
inverse_unit = -unit
equal(M*opposite,S.eye(4))
equal(opposite*M,S.eye(4))
equal(M*period(l1,l2),period(n1+l1,n2+l2))
equal(unit+M*inverse_unit,S.zeros(4,1))
equal(inverse_unit+opposite*unit,S.zeros(4,1))
equal(M.row(2),S.eye(4).row(2));equal(M.row(3),S.eye(4).row(3))
for character,expected_exponent,expected_unit in (
    (mplus,S.Matrix([0,0,n2-2*n1,4*n2]),n2),
    (mminus,S.Matrix([0,0,2*n1-n2,-4*n2]),-n2)):
    difference = S.simplify(M.T*character-character)
    equal(difference,expected_exponent)
    equal(character.dot(unit),expected_unit)
    print('PERIOD_CHARACTER',list(character),'FACTOR_EXPONENT_(Z,V,p,P)',list(difference),
          'c0_EXPONENT',S.expand(character.dot(unit)))
equal(M.T*(mplus+mminus),mplus+mminus)
equal((mplus+mminus).dot(unit),0)

# N is the aligned matrix. The preceding chart has ray matrix beth=M(-n)*N;
# its full period comparison has exponent matrix C=M(n)*beth=N and c0^unit.
# Both reciprocal substitutions use c0 at the same source p,P.
before_matrix = opposite*N
C = M*before_matrix
D = inverse
equal(C,N)
equal(C*D,S.eye(4));equal(D*C,S.eye(4))
equal(unit-C*(D*unit),S.zeros(4,1))
equal(-D*unit+D*unit,S.zeros(4,1))
equal(C.row(2)*D*unit,S.zeros(1,1))
equal(C.row(3)*D*unit,S.zeros(1,1))
print('FULL_CHART',"beth=M(-n)*N; C=M(n)*beth=N; x_i=c0^(n2*delta_i2) product_j t_j^N_ij")
print('FULL_CHART_INVERSE_UNIT_EXPONENT',list(S.simplify(-D*unit)))
print('Both full chart composites cancel every unit exponent and preserve p,P, hence the complete c0 argument.')
for word in [(0,0),(1,0)]:
    substitution = {n1:word[0],n2:word[1]}
    coefficient = unit.subs(substitution)
    equal(coefficient,S.zeros(4,1))
    print('SELECTED_ALIGNMENT',word,'c0_EXPONENTS',list(coefficient),
          'Fplus_FACTOR',list((M.T*mplus-mplus).subs(substitution)),
          'Fminus_FACTOR',list((M.T*mminus-mminus).subs(substitution)))
    raw_matrix = before_matrix.subs(substitution)
    for character in (mplus,mminus):
        period_character = (M.T*character-character).subs(substitution)
        raw_orders = raw_matrix.T*character
        factor_orders = raw_matrix.T*period_character
        equal(raw_orders+factor_orders,N.T*character)
        print('ALIGNMENT_NORMAL_ORDERS',word,'CHARACTER',list(character),
              'PRECEDING',list(raw_orders[:2]),'PERIOD_FACTOR',list(factor_orders[:2]),
              'ALIGNED',list((N.T*character)[:2]))

nm,np,t1,t2 = S.symbols('n_minus n_plus t1 t2')
U = S.Function('U')(nm,np,t1,t2)
G = S.Function('G')(t1,t2)
U0 = U.subs({nm:0,np:0})
for name,function,want in (
    ('plus',np*U*G,S.Matrix([0,U0*G,0,0])),
    ('minus',nm*U*G,S.Matrix([U0*G,0,0,0]))):
    derivative = S.Matrix([S.diff(function,x).subs({nm:0,np:0}) for x in (nm,np,t1,t2)])
    equal(derivative,want)
    print('CONORMAL_RESTRICTION',name,list(derivative))
print('Full unit value retained; unit derivatives have the normal-coordinate factor before restriction.')
print('Character, cocharacter, full unit and conormal checks:',checks)
