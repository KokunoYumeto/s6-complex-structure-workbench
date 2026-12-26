"""Full-height maps, circle commutants, and normal determinants in 02US.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
import re
import sympy as S

checks=[]
def eq(name,a,b):
    if isinstance(a,S.MatrixBase):
        assert a.shape==b.shape and all(S.cancel(x)==0 for x in a-b),(name,a,b)
    else:assert S.simplify(a-b)==0,(name,a,b)
    checks.append(name)

# Reconstruct the inverse full-height arrows independently from their monomials.
a,b,c,u,v,w,k,alpha,g,eta=S.symbols('a b c u v w k alpha g eta',nonzero=True)
src=S.Matrix([a,b,c]);tar=S.Matrix([u,v,w])
forward=[S.Matrix([k*alpha*b*c,a*b/alpha,1/(k*b)]),
 S.Matrix([g*eta*b*c,1/(eta*c),a*c/g]),S.Matrix([1/a,a*b,a*c])]
inverse=[S.Matrix([k*alpha*v*w,1/(k*w),u*w/alpha]),
 S.Matrix([g*eta*v*w,u*v/g,1/(eta*v)]),S.Matrix([1/u,u*v,u*w])]
for i,(f,h) in enumerate(zip(forward,inverse)):
    eq(f'C{i} inverse after forward',h.subs(dict(zip(tar,f)),simultaneous=True),src)
    eq(f'C{i} forward after inverse',f.subs(dict(zip(src,h)),simultaneous=True),tar)
    eq(f'C{i} physical height in forward map',S.prod(f),a*b*c)
    eq(f'C{i} physical height in inverse map',S.prod(h),u*v*w)
eq('C2 pointed unit',forward[2][0],1/a)
eq('C1 pointed unit',forward[1][1],1/(eta*c))

# The circle commutant fixes the complex-linear form on a labelled real plane.
p,q,r,t=S.symbols('p q r t',real=True)
J=S.Matrix([[0,-1],[1,0]]);M=S.Matrix([[p,q],[r,t]])
comm=M*J-J*M
assert S.solve(list(comm),(r,t),dict=True)==[{r:-q,t:p}]
checks.append('complete two-dimensional circle commutant')
eq('complex scalar real determinant',M.subs({r:-q,t:p}).det(),p*p+q*q)

# Conjugating the negative-weight line produces the ordered positive-weight map.
abar,bbar=S.symbols('alpha_bar b_bar',nonzero=True)
D=S.diag(bbar/abar,k*alpha*b)
eq('normal derivative from the C0 row',
 S.Matrix([forward[0][1],forward[0][0]]).jacobian([a,c]).subs({a:0,c:0}),
 S.diag(b/alpha,k*alpha*b))
eq('positive-weight determinant',D.det(),k*alpha/abar*b*bbar)
eq('normal transition inverse',D*S.diag(abar/bbar,1/(k*alpha*b)),S.eye(2))

# The determinant identity is verified with a full matrix, including off-diagonals.
z0,z1,z2,z3=S.symbols('z0 z1 z2 z3')
G=S.Matrix([[z0,z1],[z2,z3]])
eq('full-matrix determinant square',(G*D).det(),G.det()*D.det())
x0,y0,x1,y1,x2,y2,x3,y3=S.symbols('x0 y0 x1 y1 x2 y2 x3 y3',real=True)
C=S.Matrix([[x0+S.I*y0,x1+S.I*y1],[x2+S.I*y2,x3+S.I*y3]])
R=S.Matrix([[x0,-y0,x1,-y1],[y0,x0,y1,x1],
 [x2,-y2,x3,-y3],[y2,x2,y3,x3]])
J4=S.diag(J,J)
eq('full complex matrix intertwines the positive-weight circle generator',R*J4,J4*R)
entries=S.symbols('m0:16',real=True);arbitrary=S.Matrix(4,4,entries)
dependent=[entries[i] for i in [4,5,6,7,12,13,14,15]]
solutions=S.solve(list(arbitrary*J4-J4*arbitrary),dependent,dict=True)
assert len(solutions)==1
eq('complete four-dimensional circle commutant',arbitrary.subs(solutions[0]),
 R.subs({x0:entries[0],y0:-entries[1],x1:entries[2],y1:-entries[3],
 x2:entries[8],y2:-entries[9],x3:entries[10],y3:-entries[11]}))
eq('real determinant of the complete normal map',R.det(),S.expand(C.det()*S.conjugate(C.det())))

# Explicit nowhere-zero reference determinant section in both affine charts.
radius=S.Symbol('radius',positive=True);d=S.Symbol('d',nonzero=True)
splus=1/(1+radius);sminus=d/(1+1/radius)
eq('reference determinant section gluing',sminus,d*radius*splus)
eq('reference determinant section inverse gluing',sminus/(d*radius),splus)
eq('first reference vertex coefficient',splus.subs(radius,0),1)
eq('second reference vertex coefficient',S.limit(sminus,radius,S.oo),d)

# Endpoint derivative relation from the two exact reciprocal coordinates.
xi,xi0,z,P0,Q0=S.symbols('xi xi0 z P0 Q0',nonzero=True)
zminus=1/(xi*z);targetminus=1/(xi0*(P0*z))
eq('second endpoint derivative for a fixed ratio',targetminus/zminus,xi/(xi0*P0))
eq('endpoint product carries the source/reference unit',P0*xi/(xi0*P0),xi/xi0)

# An integer left null vector supplies an independent consistency calculation.
matrix=S.Matrix([[1,0,1,0],[0,1,0,1],[1,-1,1,-1]])
left=S.Matrix([[-1,1,1]])
eq('integer dependence of the three derivative equations',left*matrix,S.zeros(1,4))
rhs=S.Matrix([0,0,6])
eq('selected-source inconsistent right side',left*rhs,S.Matrix([6]))
assert matrix.rank()==2 and matrix.row_join(rhs).rank()==3
checks.append('exact augmented-rank obstruction with arbitrary integer endpoint windings')
A,Cw,U,V,K,Aw,E=S.symbols('A C U V K Aw E')
detexpr=(-V+U)+K+2*Aw-(-A+Cw)
eq('general determinant elimination',detexpr,(A+U)-(Cw+V-E)+(K+2*Aw-E))
eq('selected-source winding combination',(K+2*Aw-E).subs({K:-6,Aw:0,E:0}),-6)
print('Exact algebraic checks:',len(checks))
