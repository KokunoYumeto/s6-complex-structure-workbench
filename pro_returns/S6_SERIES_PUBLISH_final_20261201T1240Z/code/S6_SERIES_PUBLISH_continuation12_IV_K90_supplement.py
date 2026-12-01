"""Exposed K90 coefficient and finite-evidence dictionary supplement.

Every displayed target and preceding proof is exposed. No independent or
historical replay credit. Read the main program by AST, execute only its
definitions and imports, and leave its generated files unchanged.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
import ast
import hashlib
import json
import sympy as sy

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"agents/continuation12_IV_K90_text"
STEM="S6_SERIES_PUBLISH_IV_K90"
main=ROOT/"code/S6_SERIES_PUBLISH_continuation12_IV_K90_exposed_maps.py"
tree=ast.parse(main.read_text())
allowed=[]
for node in tree.body:
    if isinstance(node,(ast.Import,ast.ImportFrom,ast.FunctionDef)):
        allowed.append(node)
env={"__file__":str(main)}
exec(compile(ast.Module(body=allowed,type_ignores=[]),str(main), "exec"),env)
env.update(I=(1,0,0,1),E=(0,1,1,0),R=(-1,-1,1,0),
           Q=((1,-1,0,1),(1,0,-1,1)),cache={})
env["pairs"]=[(0,0),(0,1),(0,2),(1,1),(1,2),(2,2)]
rows=[]
def check(name,left,right):
    if isinstance(left,sy.MatrixBase):
        ok=all(sy.simplify(x)==0 for x in left-right)
    else:ok=sy.simplify(left-right)==0
    assert ok,(name,left,right)
    rows.append(dict(name=name,left=str(left),right=str(right)))
    print("PASS",name)

vx,vy,wx,wy,rx,ry=sy.symbols("vx vy wx wy rx ry")
v=sy.Matrix([vx,vy]);w=sy.Matrix([wx,wy]);r=sy.Matrix([rx,ry])
def triangle(v,w,r,minus=False):
    return [r+v,r+w,r+v+w] if minus else [r,r+v,r+w]
def unordered(points):return sorted([tuple(map(sy.expand,p)) for p in points],key=str)
for name,left,right in [
 ("R plus",triangle(w-v,-v,r),triangle(v,w,r-v)),
 ("R minus",triangle(w-v,-v,r,True),triangle(v,w,r-2*v,True)),
 ("negative plus",triangle(-v,-w,r),triangle(v,w,r-v-w,True)),
 ("negative minus",triangle(-v,-w,r,True),triangle(v,w,r-v-w)),
 ("swap plus",triangle(w,v,r),triangle(v,w,r)),
 ("swap minus",triangle(w,v,r,True),triangle(v,w,r,True))]:
    assert unordered(left)==unordered(right),name
    rows.append(dict(name=name,left=str(unordered(left)),right=str(unordered(right))))
    print("PASS",name)

Z,X,q,A,D=sy.symbols("Z X q A D",nonzero=True)
X0=lambda z,x:(z,q/(z*x),x)
X1=lambda z,x:(x,q/(z*x),z)
Y0=lambda z,x:(q/(z*x),z,x)
Y1=lambda z,x:(z*x/q,q/z,q/x)
R0=lambda x:(x[1]/x[2],x[0]*x[2],x[2])
R1=lambda x:(x[2]/x[1],x[0]*x[1],x[1])
for i,(native,target,ruling,char) in enumerate([
 (X0,Y0,R0,lambda z,x:(z*x,x)),(X1,Y1,R1,lambda z,x:(z,z*x))]):
    left=ruling(native(Z,X));right=target(*char(Z,X))
    for j in range(3):check(f"character ruling {i} component{j}",left[j],right[j])
    native_inv=(native(Z,X)[0],native(Z,X)[2]) if i==0 else (native(Z,X)[2],native(Z,X)[0])
    for j in range(2):check(f"native torus inverse {i} component{j}",native_inv[j],(Z,X)[j])
    y=target(Z,X);target_inv=(y[1],y[2]) if i==0 else(q/y[1],q/y[2])
    for j in range(2):check(f"target torus inverse {i} component{j}",target_inv[j],(Z,X)[j])
eps,m,sigma=sy.symbols("eps m sigma")
check("full quadratic collar exponent",
      sy.pi*sy.I*eps*m*((sigma+1)*sigma-sigma*(sigma-1))-2*sy.pi*sy.I*eps*m*sigma,0)
ell=sy.symbols("ell",integer=True)
check("integer lap exponent with exact constant",
      ((ell+sigma)*(ell+sigma-1)-sigma*(sigma-1))-2*ell*sigma,ell*(ell-1))

# Quaternion multiplication in the exact ordered basis (1,i,j,k).
def qm(x,y):
    a,b,c,d=x;e,f,g,h=y
    return sy.Matrix([a*e-b*f-c*g-d*h,a*f+b*e+c*h-d*g,
                      a*g-b*h+c*e+d*f,a*h+b*g-c*f+d*e])
def reflect(x):return sy.diag(1,1,1,-1)*sy.Matrix(x)
x=sy.symbols("x0:4");y=sy.symbols("y0:4")
check("complex-meridian anti-homomorphism",reflect(qm(x,y)),qm(reflect(y),reflect(x)))
check("complex-meridian involution",reflect(reflect(x)),sy.Matrix(x))
check("product orientation",sy.det(sy.diag(1,1,-1))*sy.det(sy.diag(1,1,1,-1)),1)

# Every identical-fan operation carries the full winding, orbit and derivative
# arrays. This is a symbolic conjugation, without a fixed numerical seed.
aa,bb,cc,dd,xx,yy=sy.symbols("aa bb cc dd xx yy")
BP=sy.Matrix([[aa,bb],[cc,dd]]);t=(aa+dd)/2
def three(BP,co):
    x,y=co;ww=sy.Matrix([x,y,-x-y])
    ll=sy.Matrix([BP[1,1]-BP[1,0],BP[0,0]-BP[0,1],BP[1,1]])
    dv=sy.Matrix([-x-2*y,-2*x-y,x-y])
    L=ll-sy.ones(3,1)*t
    ii=ww*t+sy.matrix_multiply_elementwise(dv,L)
    jj=ww*t-sy.matrix_multiply_elementwise(dv,L)
    return ww,L,dv,ii,jj
old=three(BP,sy.Matrix([xx,yy]))
perms=[sy.Matrix([[0,1,0],[0,0,1],[1,0,0]]),
       sy.Matrix([[0,1,0],[1,0,0],[0,0,1]])]
for name,Q,perm,normal in [
 ("R",sy.Matrix([[-1,-1],[1,0]]),perms[0],sy.diag(-1,1,-1)),
 ("E",sy.Matrix([[0,1],[1,0]]),perms[1],sy.diag(1,1,-1))]:
    new=three(Q.inv()*BP*Q,Q.inv()*sy.Matrix([xx,yy]))
    expected=[perm*old[0],normal*perm*old[1],normal*perm*old[2],perm*old[3],perm*old[4]]
    for fld,left,right in zip(("w","L","d","I","J"),new,expected):
        check(f"identical fan {name} {fld}",left,right)
new=three(BP,sy.Matrix([-xx,-yy]))
for fld,left,right in zip(("w","L","d","I","J"),new,[-old[0],old[1],-old[2],-old[3],-old[4]]):
    check(f"identical fan negative {fld}",left,right)

# A declared new finite scalar-linearity domain: no assertion that its 224
# endpoints are the historical program's unlocated 224 identities.
words=[(0,)+tail for n in(1,2,3) for tail in product((0,1),repeat=n-1)]
linear=[]
for a,p,j,word in product((1,2),range(1,5),range(-2,2),words):
    ends=[]
    for k in(0,1,2):
        st=env["seed"](a,p,k,j)
        for letter in word:st=env["step"](a,p,k,st,letter)
        ends.append([st["V"][r][s] for r,s in env["pairs"]]+list(st["Delta"])+[st["S"]])
    assert all(z-2*y+x==0 for x,y,z in zip(*ends))
    linear.append(dict(a=a,p=p,j=j,word="".join(map(str,word)),
                       at_zero=ends[0],slope=[y-x for x,y in zip(ends[0],ends[1])]))
assert len(linear)==224
print("NEW_SCALAR_LINEARITY_ENDPOINTS",len(linear))

# Complete lossless reading dictionary for the main 608k output. Derivable
# arrays are explicitly reconstructed and compared field by field.
mainpath=OUT/(STEM+"_exposed_maps.json")
raw=mainpath.read_bytes();data=json.loads(raw)
compact=[]
for key,state in data["audited_states"].items():
    a,p,k,j,word=key.split(":");a,p,k,j=map(int,(a,p,k,j))
    st=env["seed"](a,p,k,j)
    if word!="seed":
        for letter in map(int,word):st=env["step"](a,p,k,st,letter)
    assert json.loads(json.dumps(st))==state
    compact.append(dict(key=key,V=[state["V"][r][s] for r,s in env["pairs"]],
                        Delta=state["Delta"],S=state["S"]))
fullpaths=[]
for a,p,k,j in product((1,2),(1,2),(0,1,3),range(-2,3)):
    stem=f"{a}:{p}:{k}:{j}"
    for word in words:
        text="".join(map(str,word))
        fullpaths.append(dict(a=a,p=p,k=k,j=j,word=text,
            state_ids=[stem+":seed"]+[stem+":"+text[:n] for n in range(1,len(text)+1)]))
assert fullpaths==data["audit_paths"]
assert sum(len(p["word"]) for p in fullpaths)==1020
(OUT/(STEM+"_state_reading.jsonl")).write_text(
    "".join(json.dumps(x,separators=(",",":"))+"\n" for x in compact))
(OUT/(STEM+"_range_reading.jsonl")).write_text(
    "".join(json.dumps(x,separators=(",",":"))+"\n" for x in data["range_witnesses"]))
(OUT/(STEM+"_fixed_reading.jsonl")).write_text(
    "".join(json.dumps(x,separators=(",",":"))+"\n" for x in data["fixed_witnesses"]))
(OUT/(STEM+"_linearity_reading.jsonl")).write_text(
    "".join(json.dumps(x,separators=(",",":"))+"\n" for x in linear))
result=dict(evidence_group="C12-IV-K90-exposed-source",independent_credit=0,
    identities=rows,new_scalar_linearity=linear,
    main_json_sha256=hashlib.sha256(raw).hexdigest(),
    lossless_state_dictionary=dict(states=480,fields_printed=["key","six symmetric V entries","Delta","S"],
        pair_order=env["pairs"],inverse="Parse a:p:k:j:word. Seed at T_j, then apply each prefix using the complete main program definitions. B,w,ell,d,I,J,t,selected and P are restored, then every original state field is compared for exact equality.",
        path_inverse="For each (a,p,k,j) in (1,2)x(1,2)x(0,1,3)x[-2,2], iterate the seven words 0,00,01,000,001,010,011. State IDs are seed then every nonempty prefix. This reconstructs all 420 actual path arrays and all 1020 selected step occurrences exactly.",
        paths=420,step_occurrences=1020),
    historical_limit="The old 210 three-edge states, four fixed-seed transitions, 224 identities and 98996-code-unit/FNV output are preserved as historical claims, not replayed or identified with this declared new finite domain.")
(OUT/(STEM+"_supplement.json")).write_text(json.dumps(result,indent=2)+"\n")
print("LOSSLESS_FULL_STATES",len(compact),"PATHS",len(fullpaths),"STEP_OCCURRENCES",1020)
print("MAIN_JSON_UNCHANGED_SHA256",hashlib.sha256(raw).hexdigest())
print("GEOMETRIC_COEFFICIENT_IDENTITIES",len(rows))
print("SCOPE exposed comparison only; no historical or independent credit")
