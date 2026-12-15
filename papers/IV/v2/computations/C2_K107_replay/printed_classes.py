"""Independent exact check of the actual E157 table and E156 prism equations.

Run S6_PROOF_AND_PROVENANCE_C2, agent /root/later_state.
GPT-6 Astra (OpenAI), ChatGPT Pro mode.
No supplied producer or stored fan/normal table is imported.
The geometric trace equations and the vertical seed are explicit proof inputs.
"""
from pathlib import Path
from fractions import Fraction as F
import hashlib, json, math, re, datetime
import sympy as sp

HERE = Path(__file__).resolve().parent
PAPER = HERE.parents[2] / "papers/IV/paper.tex"
text = PAPER.read_text()
start = text.index(r"\label{night:P3K.107:directed-classes}")
end = text.index(r"\label{night:P3K.107:theta-phase}", start)
scope = text[start:end]
checks = 0

def require(ok, label):
    global checks
    checks += 1
    assert ok, label

def mul(A, B):
    return [[sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]

def det(A):
    return A[0][0]*A[1][1]-A[0][1]*A[1][0]

def full_solve(rows, rhs, n):
    A = [[F(v) for v in row]+[F(b)] for row,b in zip(rows,rhs)]
    rank = 0
    pivots = []
    for c in range(n):
        pivot = next((i for i in range(rank,len(A)) if A[i][c]), None)
        if pivot is None: continue
        A[rank], A[pivot] = A[pivot], A[rank]
        a = A[rank][c]
        A[rank] = [v/a for v in A[rank]]
        for i in range(len(A)):
            if i != rank and A[i][c]:
                a = A[i][c]
                A[i] = [v-a*w for v,w in zip(A[i],A[rank])]
        pivots.append(c); rank += 1
    require(all(any(row[:-1]) or not row[-1] for row in A), "consistent full prism system")
    require(rank == n, "unique full prism solution")
    answer = [F(0)]*n
    for i,c in enumerate(pivots): answer[c] = A[i][-1]
    require(all(sum(F(a)*b for a,b in zip(row,answer)) == F(v) for row,v in zip(rows,rhs)), "all equations replayed")
    return answer

entries = [(0,0),(0,1),(0,2),(1,1),(1,2),(2,2)]

def vi(i,j):
    return entries.index(tuple(sorted((i,j))))

def target_solution(weights, a, b):
    rows=[]; rhs=[]
    # Six variation equations, two derivative equations and two selected entries.
    for j in (1,2):
        for i in range(3):
            row=[F(0)]*9
            row[vi(i,j)]+=weights[j]; row[vi(i,0)]-=weights[0]
            rows.append(row);rhs.append(0)
        row=[F(0)]*9; row[6+j]=weights[j];row[6]=-weights[0]
        rows.append(row);rhs.append(0)
    row=[F(0)]*9;row[vi(2,2)]=1;rows.append(row);rhs.append(a)
    row=[F(0)]*9;row[8]=1;rows.append(row);rhs.append(2*a-b)
    answer=full_solve(rows,rhs,9)
    require(all(v.denominator==1 for v in answer), "integral target products")
    V=[[int(answer[vi(i,j)]) for j in range(3)] for i in range(3)]
    return V,[int(v) for v in answer[6:]]

Q=[[[1,-1],[0,1]],[[1,0],[-1,1]]]
QI=[[[1,1],[0,1]],[[1,0],[1,1]]]
rows=[]
for line in scope.splitlines():
    if not re.match(r'^\d+ & ',line): continue
    cls=int(line.split(' & ',1)[0])
    matrix=line.split(r'\begin{smallmatrix}',1)[1].split(r'\end{smallmatrix}',1)[0]
    vals=[int(v) for v in re.findall(r'-?\d+',matrix)]
    require(len(vals)==4,'four matrix entries')
    P=[vals[:2],vals[2:]]
    printed=line.rsplit(' & ',2)
    Sprinted=int(printed[-2]);Aprinted=int(re.match(r'-?\d+',printed[-1]).group())
    require(det(P)==1,'displayed determinant one')
    x,y=-P[0][1],P[0][0]
    require(math.gcd(x,y)==1,'primitive physical vector')
    S=x*x+x*y+y*y
    require(S==Sprinted,'displayed quadratic norm')
    Aclosed=F(-3*(S-1)*(S-3),8)
    require(Aclosed.denominator==1,'integer class formula')
    require(Aclosed==Aprinted and Aprinted%28==cls,'displayed unreduced sum and class')
    C=[[-v for v in row] for row in P]
    p,r=C[0][0],-C[0][1]
    require(p>0 and r>0,'negative identical-fan normalization')
    reductions=[];current=C
    while current[0][1]:
        p,r=current[0][0],-current[0][1]
        choose=0 if r>=p else 1
        following=mul(current,QI[choose])
        require(following[0][0]-following[0][1] < p+r,'decreasing Euclidean step')
        reductions.append(choose); current=following
    require(current==[[1,0],[current[1][0],1]],'vertical seed reached')
    seed=current;V=[[3,0,0],[0,0,0],[0,0,0]];delta=[3,0,0];A=0;word=[]
    for choose in reversed(reductions):
        a,b=V[choose][choose],delta[choose]
        increment=F(b-a,2)
        require(increment.denominator==1,'integral native right increment')
        current=mul(current,Q[choose]);p,r=current[0][0],-current[0][1]
        weights=(r,p,-r-p)
        V,delta=target_solution(weights,a,b);A+=int(increment)
        Snew=p*p+p*r+r*r; B=p*r*(p+r)
        require(all(F(V[i][j])==F(3*B*B,weights[i]*weights[j]) for i in range(3) for j in range(3)), 'derived symmetric matrix')
        require(all(F(delta[i])==F(B*(6-3*Snew),weights[i]) for i in range(3)), 'derived derivative vector')
        require(A==F(-3*(Snew-1)*(Snew-3),8),'intermediate telescoping identity')
        word.append({'Q':choose,'basis':current,'weights':weights,'increment':int(increment),'A':A,'V':V,'delta':delta})
    require(current==C,'full matrix word reaches input fan')
    require(A==Aprinted,'all native increments reproduce unreduced table sum')
    rows.append({'class':cls,'input_basis':P,'physical_vector':[x,y],'S':S,'A':A,'vertical_seed':seed,'steps':word})
require(len(rows)==16,'all sixteen actual rows read')
expected=[0,3,4,5,7,10,11,12,14,17,18,19,21,24,25,26]
require(sorted(x['class'] for x in rows)==expected,'complete displayed class set')

p,r=sp.symbols('p r')
S=p*p+p*r+r*r;B=p*r*(p+r);c=3*B**2;e=B*(6-3*S)
for i,(pn,rn,oldw) in enumerate(((p,r+p,r),(p+r,r,p))):
    Sn=pn*pn+pn*rn+rn*rn;Bn=pn*rn*(pn+rn);w2=-pn-rn
    a=c/oldw**2;b=e/oldw
    require(sp.cancel(w2**2*a-3*Bn**2)==0,'symbolic c update')
    require(sp.cancel(w2*(2*a-b)-Bn*(6-3*Sn))==0,'symbolic derivative update')
    require(sp.cancel((b-a)/2-(sp.Rational(3,2)*(Sn-S)-sp.Rational(3,8)*(Sn**2-S**2)))==0,'symbolic telescoping increment')
z=sp.symbols('z');poly=lambda t:-sp.Rational(3,8)*(t-1)*(t-3)
require(sp.expand(poly(z+112)-poly(z)+84*z+4536)==0,'period 112 exact identity')
require(sorted({(4*(s-1)*(s-3))%7 for s in range(7)})==[0,3,4,5],'complete mod seven upper bound')
require(sorted({int(poly(s))%28 for s in range(1,112,2)})==expected,'all odd norm residues')
x,y=sp.symbols('x y');norm=lambda a,b:a*a+a*b+b*b
for a,b in [(y,-x-y),(-x,-y),(y,x)]:
    require(sp.expand(norm(a,b)-norm(x,y))==0,'identical-fan norm invariance')

receipt={'run':'S6_PROOF_AND_PROVENANCE_C2','checker':'GPT-6 Astra (OpenAI), ChatGPT Pro mode','agent':'/root/later_state','utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'PASS','checks':checks,'table_rows':len(rows),'directed_steps':sum(len(x['steps']) for x in rows),'source_tex':str(PAPER),'source_tex_sha256':hashlib.sha256(PAPER.read_bytes()).hexdigest(),'scope_sha256':hashlib.sha256(scope.encode()).hexdigest(),'independence':'New Fraction Gaussian elimination and symbolic-polynomial implementation; no supplied producer imported.','external_proof_inputs':['Vertical seed V=diag(3,0,0), delta=(3,0,0), A=0','Geometric prism identities and selected native reset','Identification of directed increments with oriented sphere classes'],'not_checked':['1236 common cones and 13465/1284/1501 endpoint inventory','Closed and lower geometric characteristic contributions','Cap source maps, point-line frames and physical/Jin orientation bridge'],'rows':rows}
(HERE/'printed_classes.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({k:receipt[k] for k in ['status','checks','table_rows','directed_steps','scope_sha256']}))
