"""Fresh exposed-proof recomputation for IV Theorem C's two-cap sector.

Uses the full four-generator presentation for the explicit counterexample,
and solves the complete target equations for fan witnesses instead of using
the printed closed-form target formulas. No canonical source is edited.
"""
from pathlib import Path
from math import gcd
import json
import re
import sympy as s
from sympy.matrices.normalforms import smith_normal_form

ROOT = Path(__file__).resolve().parents[2]
checks = []

def checked(name, condition):
    if not bool(condition):
        raise AssertionError(name)
    checks.append(name)

# All four actual clockwise peripheral generators: alpha_A, alpha_B,
# alpha_1, gamma. The ordinary-to-disc inverse fixes its positive sign.
R = s.Matrix([[3, 0, 0, 2], [0, 7, 0, 2], [0, 0, 1, 1], [1, 1, 1, 0]])
images = s.Matrix([13, 29, -1, 1])
checked('all original four relations vanish modulo 41', all(int(x) % 41 == 0 for x in R * images))
inverse_witnesses = []
for j in range(4):
    v = s.eye(4)[:, j] - images[j] * s.eye(4)[:, 3]
    coeff = R.T.inv() * v
    checked(f'generator {j} inverse composite has an integral full-relation witness', all(x.q == 1 for x in coeff))
    checked(f'generator {j} witness recovers exact difference', R.T * coeff == v)
    inverse_witnesses.append([int(x) for x in coeff])
period_witness = R.T.inv() * (41 * s.eye(4)[:, 3])
checked('41 gamma is an integral full relation', all(x.q == 1 for x in period_witness))
checked('full determinant has absolute value 41', abs(R.det()) == 41)
snf = smith_normal_form(R, domain=s.ZZ)
checked('separate full-matrix Smith check', [abs(snf[i, i]) for i in range(4)] == [1, 1, 1, 41])
checked('original plus input equals one', 7 * (-2) + 3 * (-2) + 21 == 1)
checked('actual signed input equals minus41', 7 * (-2) + 3 * (-2) - 21 == -41)
checked('both finite norm entries are units at the specified orders', gcd(3, -2) == gcd(7, -2) == 1)

# General exact eliminations and their inverse maps, independent of the
# special datum. Polynomial identities are reduced only by ah+bm=1.
m, h, na, nb, sig, a, b = s.symbols('m h n_A n_B sigma a b', integer=True)
delta = h * na + m * nb - m * h * sig
c = b * na + a * (h * sig - nb)
constraint = a * h + b * m - 1
G = s.groebner([constraint], a, b, m, h, na, nb, sig)
for name, value in [
    ('first norm under cyclic quotient', m*c-na+a*delta),
    ('second norm under cyclic quotient', h*c-(h*sig-nb)-b*delta),
    ('general determinant', s.Matrix([[m,-na],[-h,h*sig-nb]]).det()+delta),
    ('redistribution preserves actual integer', h*(na-m*sig)+m*nb-delta),
]:
    checked(name, G.reduce(s.expand(value))[1] == 0)
aa, ab, ai, gam = s.symbols('alpha_A alpha_B alpha_i gamma')
relations = s.Matrix([m*aa-na*gam, h*ab-nb*gam, ai+sig*gam, aa+ab+ai])
sub = {ai:-sig*gam, ab:sig*gam-aa}
checked('full ordinary and base eliminations vanish', relations[2].subs(sub) == 0 and relations[3].subs(sub) == 0)
checked('full reduced first norm', s.expand(relations[0].subs(sub)-(m*aa-na*gam)) == 0)
checked('full reduced second norm', s.expand(relations[1].subs(sub)-(-h*aa+(h*sig-nb)*gam)) == 0)

# The fixed period matrices and primitive kernel used to pass from the
# full fibre group to the gamma generator.
A = s.Matrix([[1,0,0,0],[0,1,-1,0],[3,3,-2,0],[1,1,-1,1]])
B = s.Matrix([[1,0,0,0],[0,0,1,0],[0,-1,1,0],[0,0,0,1]])
C = s.Matrix([[1,0,0,0],[0,1,0,0],[-3,-2,1,0],[-1,-1,0,1]])
e0,u,w,d = [s.eye(4)[:,i] for i in range(4)]
checked('period product ABC and finite powers', A*B*C == s.eye(4) and A**3 == s.eye(4) and B**6 == s.eye(4))
checked('primitive u relation', (B-s.eye(4))*w == u)
checked('primitive w relation', -(B-s.eye(4))*(u+w) == w)
checked('primitive delta relation', 2*(B-s.eye(4))*(u+w)-(C-s.eye(4))*u == d)

# Fan reconstruction by solving its defining linear system. The printed
# closed-form C,E divisions are not used in this implementation.
Q = [s.Matrix([[1,-1],[0,1]]), s.Matrix([[1,0],[-1,1]])]
x = s.symbols('v00 v01 v02 v11 v12 v22 d0 d1 d2')
VX = s.Matrix([[x[0],x[1],x[2]],[x[1],x[3],x[4]],[x[2],x[4],x[5]]])
dX = s.Matrix(x[6:9])

def run_word(n, word, degree, seed):
    P = s.Matrix([[1,0],[n,1]])
    V = s.Matrix([[12*degree*(n-1)**2,8*degree*(1-n),8*degree*(n-1)],
                  [8*degree*(1-n),4*degree,0],[8*degree*(n-1),0,4*degree]])
    dv = s.Matrix([24*seed-12*degree*(n-1)**2,8*degree*(n-1),8*degree*(1-n)])
    result = s.Integer(seed-degree*(n-1)**2)
    for digit in word:
        i = int(digit)
        av, bv = V[i,i], dv[i]
        P = P * Q[i]
        Wmat = 2*degree*P.inv()*s.Matrix([[0,0],[-1,2]])*P
        lamb = [Wmat[1,1]-Wmat[1,0],Wmat[0,0]-Wmat[0,1],Wmat[1,1]]
        cx,cy = P.inv()*s.Matrix([0,1])
        weight = s.Matrix([cx,cy,-cx-cy])
        deriv = s.Matrix([-cx-2*cy,-2*cx-cy,cx-cy])
        if any(z == 0 for z in weight): raise AssertionError('zero target weight')
        Iv = s.Matrix([2*degree*weight[j]+deriv[j]*(lamb[j]-2*degree) for j in range(3)])
        Wv = s.Matrix([2*degree*weight[j]-deriv[j]*(lamb[j]-2*degree) for j in range(3)])
        equations=[]
        for j in (1,2):
            ej=s.eye(3)[:,j]; efirst=s.eye(3)[:,0]
            equations.extend(VX*(weight[j]*ej-weight[0]*efirst)-(Iv[j]*ej-Iv[0]*efirst))
            equations.append(weight[j]*dX[j]-weight[0]*dX[0]-(Wv[j]-Wv[0]))
        equations.extend([VX[2,2]-av,dX[2]-(2*av-bv)])
        mat,rhs=s.linear_eq_to_matrix(equations,x)
        sol,params=mat.gauss_jordan_solve(rhs)
        if params.rows: raise AssertionError('nonunique complete target')
        assignment=dict(zip(x,sol))
        V=VX.subs(assignment); dv=dX.subs(assignment)
        result += (bv-av)/4
        if any(z.q != 1 for z in list(V)+list(dv)+[result]): raise AssertionError('nonintegral geometric target')
    return P,V,dv,result

source=(ROOT/'S6_SERIES_PUBLISH_IV.tex').read_text()
start=source.index(r'\label{night:P3K.87}')
end=source.index(r'\end{proof}',start)
body=source[start:end]
table=body.split('%% WITNESS_TABLE_BEGIN',1)[1].split('%% WITNESS_TABLE_END',1)[0]
pattern=re.compile(r'\\\(([-\d]+)\\\)\s*&\s*\\\(([-\d]+)\\\)\s*&\s*\\\((.*?)\\\)\s*&\s*\\\(([-\d]+)\\\)\s*&\s*\\\(([-\d]+)\\\)\s*&\s*\\\(([-\d]+)\\\)\s*&\s*\\\(([-\d]+)\\\)\s*&\s*\\\(([-\d]+)\\\)')
rows=pattern.findall(table)
checked('all 28 witness rows parsed',len(rows)==28)
outputs=[]
for row in rows:
    residue,n,word,p11,p12,p21,p22,S=row
    n=int(n); word='' if word==r'\varnothing' else word
    full=run_word(n,word,21,3); short=run_word(n,word,7,1)
    expected=s.Matrix([[int(p11),int(p12)],[int(p21),int(p22)]])
    checked(f'fan{residue}: full actual basis and integer',full[0]==expected and full[0].det()==1 and full[3]==int(S) and int(S)%28==int(residue))
    checked(f'fan{residue}: complete degree-three arrays',full[1]==3*short[1] and full[2]==3*short[2] and full[3]==3*short[3])
    outputs.append({'full_residue':int(residue),'short_integer':int(short[3]),'short_residue':int(short[3])%28})
checked('all 28 shorter residues realized',sorted(x['short_residue'] for x in outputs)==list(range(28)))

report={'checks':len(checks),'counterexample_full_relation_matrix':R.tolist(),
        'generator_images_mod41':list(images),'inverse_composite_relation_coefficients':inverse_witnesses,
        'period41_relation_coefficients':list(period_witness),'general_integer':str(delta),
        'fan_witnesses':outputs,'scope':'Exposed-source recomputation only. No statement-only independent proof; no final rendered-page credit; no canonical source edits.'}
print(json.dumps(report,indent=2,default=str))
print('PASS',len(checks),'exact presentation, inverse-map, period-kernel and complete fan-system checks')
