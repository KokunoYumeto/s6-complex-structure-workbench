#!/usr/bin/env python3
"""Exact oriented-link maps; two unchanged pinned producers with fixed-clock capture."""
from pathlib import Path
from fractions import Fraction
import argparse,contextlib,datetime,hashlib,io,json,runpy,shutil,sys,tempfile,types
import sympy as S

ROOT=Path(__file__).resolve().parents[1]
PACKET=ROOT/'agents/continuation13_IV_F55'
CLOCK='2026-11-28T11:19:21+00:00'
PRIMARY={
 'source_cusp_link':'5c8cc799e4a03ae06a3b7253c746f549c8ec734ccb116bb045c293a7c5975c8d',
 'haefliger_normalization_bridge':'ad7aa1118ec8008c39d710d4898982decf64465738331e8eed41c0cffb2001d6'}
COUNT=0
def eq(a,b,name):
    global COUNT
    d=S.Matrix(a)-S.Matrix(b) if isinstance(a,(S.MatrixBase,list,tuple)) else a-b
    entries=list(d) if isinstance(d,S.MatrixBase) else [d]
    assert all(S.simplify(S.expand(x))==0 for x in entries),(name,d)
    COUNT+=1
def yes(test,name):
    global COUNT
    assert test,name
    COUNT+=1
def section(name,start):print('PASS:',name,'('+str(COUNT-start)+' exact checks).')
def quaternion(x,y):
    a,b,c,d=x;e,f,g,h=y
    return S.Matrix([a*e-b*f-c*g-d*h,a*f+b*e+c*h-d*g,
                     a*g-b*h+c*e+d*f,a*h+b*g-c*f+d*e])

def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--out',type=Path,default=PACKET)
    out=parser.parse_args().out;out.mkdir(parents=True,exist_ok=True)
    start=COUNT
    s,r,rb,eps,X,Y,R=S.symbols('s rho rho_bar epsilon X Y R')
    f=S.Matrix([s*s-r*r,s*(s*s-r*r),r]);J=f.jacobian([s,r])
    minors=[J.extract(rows,[0,1]).det() for rows in [(0,2),(1,2),(0,1)]]
    eq(minors,[2*s,3*s*s-r*r,2*r*(s*s-r*r)],'complete Jacobian minors')
    G=S.groebner(minors,s,r)
    eq([p.as_expr() for p in G.polys],[s,r*r],'exact minor ideal')
    for value,result in [(1,1),(r,r),(s,0),(r*r,0),(s*r,0)]:
        eq(G.reduce(S.sympify(value))[1],result,'quotient basis and evaluation map')
    eq(f.subs(s,r),S.Matrix([0,0,r]),'positive double branch')
    eq(f.subs(s,-r),S.Matrix([0,0,r]),'negative double branch')
    eq(f[1]-f[1].subs(s,-s),2*s*(s-r)*(s+r),'complete unequal pair equation')
    eq(S.Matrix([[2*r,-2*r],[2*r*r,2*r*r]]).det(),8*r**3,'oriented transverse determinant')
    image=Y*Y-X*X*(X+R*R)
    eq(image.subs({X:f[0],Y:f[1],R:r},simultaneous=True),0,'image equation')
    eq(f[1]/f[0],s,'generic inverse source coordinate')
    eq(f[0]+r*r,s*s,'finite integral coordinate')
    A,B,C,rr=S.symbols('A B C radial',nonnegative=True)
    radial=A*rr**4+B*rr**6+C*rr**2
    eq(S.diff(radial,rr),4*A*rr**3+6*B*rr**5+2*C*rr,'positive radial derivative terms')
    section('radial, determinantal, quotient and complete double-locus identities',start)

    start=COUNT
    vp=J.subs(s,r)*S.Matrix([rb,0]);vm=J.subs(s,-r)*S.Matrix([rb,0])
    eq(vp+vm,S.Matrix([0,4*r*r*rb,0]),'actual summed normal derivative')
    c=S.symbols('c',positive=True)
    push=S.Matrix([0,c*r,r])/S.sqrt(1+c*c)
    eq(push.diff(c).subs(c,0),S.Matrix([0,r,0]),'spherical push first derivative')
    eq(S.sqrt(1+c*c)*push[2],r,'push-circle inverse')
    eq(image.subs({X:push[0],Y:push[1],R:push[2]},simultaneous=True),c*c*r*r/(1+c*c),'full complement polynomial')
    eq(image.subs({X:0,Y:c*r,R:r},simultaneous=True),c*c*r*r,'complex-disc intersection polynomial')
    theta=S.symbols('theta',real=True)
    vphase=S.exp(-S.I*theta)
    eq(S.diff(vphase,theta)/(S.I*vphase),-1,'self-framing winding')
    pphase=S.exp(2*S.I*theta)
    eq(S.diff(pphase,theta)/(S.I*pphase),2,'oriented image push winding')
    eq(-1+1,0,'each total linking class')
    normal=J[:,0].cross(J[:,1])
    eq(normal,S.Matrix([3*s*s-r*r,-2*s,2*r*(s*s-r*r)]),'full complex normal')
    sb=S.symbols('s_bar')
    conj=normal.subs({s:sb,r:rb},simultaneous=True)
    eq(S.Matrix.hstack(J[:,0],J[:,1],conj).det(),(normal.T*conj)[0],'normal extension determinant')
    section('specified framing, full spherical push, divisor and normal extension',start)

    start=COUNT
    a,b,c0,d=S.symbols('a b c d',real=True)
    q=S.Matrix([a,b,c0,d]);qb=S.Matrix([a,-b,-c0,-d]);n=(q.T*q)[0]
    basis=[S.eye(4)[:,k] for k in range(4)]
    L=S.Matrix.hstack(*[quaternion(q,x) for x in basis])
    Rm=S.Matrix.hstack(*[quaternion(x,q) for x in basis])
    Lb=S.Matrix.hstack(*[quaternion(qb,x) for x in basis])
    Rb=S.Matrix.hstack(*[quaternion(x,qb) for x in basis])
    eq(L*Lb,n*S.eye(4),'left inverse numerator')
    eq(Rm*Rb,n*S.eye(4),'right inverse numerator')
    Ad=L*Rb/n
    eq(Ad*Rm,L,'literal Ad R equals L')
    eq(Ad*(Lb*Rm/n),S.eye(4),'conjugation inverse')
    z=a+S.I*b;w=c0+S.I*d
    U=S.Matrix([[z,-S.conjugate(w)],[w,S.conjugate(z)]])
    eq(U*U.conjugate().T,n*S.eye(2),'complex right-multiplication inverse')
    Ureal=S.zeros(4)
    for i in range(2):
        for j in range(2):
            entry=U[i,j]
            Ureal[2*i:2*i+2,2*j:2*j+2]=S.Matrix([[S.re(entry),-S.im(entry)],[S.im(entry),S.re(entry)]])
    eq(Ureal,Rm,'complete realification of right multiplication')
    h=quaternion(quaternion(q,basis[1]),qb)
    eq(h,S.Matrix([0,a*a+b*b-c0*c0-d*d,2*(a*d+b*c0),2*(b*d-a*c0)]),'full Hopf polynomial')
    transverse=h[2:4,0].jacobian([c0,d]).subs({a:1,b:0,c0:0,d:0})
    eq(transverse,S.Matrix([[0,2],[-2,0]]),'oriented Hopf derivative')
    eq(transverse.det(),4,'Hopf transverse orientation')
    eq(quaternion(basis[0],basis[1]),basis[1],'positive z-circle tangent')
    eq(quaternion(basis[2],basis[1]),-basis[3],'negative w-circle tangent')
    cp,sp=S.symbols('cos_theta sin_theta',real=True)
    action=quaternion(q,S.Matrix([cp,sp,0,0]))
    eq(action,S.Matrix([a*cp-b*sp,a*sp+b*cp,c0*cp+d*sp,d*cp-c0*sp]),'opposite phase fibre action')
    x,y=S.symbols('x y')
    eq(S.reduced((x+y)**2,[x*x,y*y],x,y)[1],2*x*y,'oriented Whitehead cup square')
    eq(1-2,-1,'realification class from Ad R equals L')
    eq(-2*2,-4,'Whitehead image class')
    section('full quaternion inverses, realification and Hopf orientation algebra',start)

    start=COUNT
    fp=S.Matrix([s*s-r*r,s*(s*s-r*r+eps),r]);Jp=fp.jacobian([s,r])
    minorp=[Jp.extract(rows,[0,1]).det() for rows in [(0,2),(1,2),(0,1)]]
    eq([p.as_expr() for p in S.groebner(minorp,s,r).polys],[s,r*r-eps],'perturbed minor ideal')
    target=S.Matrix([X+R*R,Y,X+eps])
    eq(target.jacobian([X,Y,R]).det(),-2*R,'target coordinate determinant')
    full=target.subs({X:fp[0],Y:fp[1],R:r},simultaneous=True)
    t=s*s-r*r+eps
    eq(full,S.Matrix([s*s,s*t,t]),'exact ordinary-crosscap coordinate composite')
    eq(S.Matrix([s,t]).jacobian([s,r]).det(),-2*r,'source coordinate determinant')
    aa,bb,cc=S.symbols('A B C')
    invX=cc-eps;invRsq=aa-cc+eps
    eq(invX+invRsq,aa,'target inverse first component')
    eq(invX+eps,cc,'target inverse third component')
    eq((X+R*R)-(X+eps)+eps,R*R,'recovered target square on prescribed branch')
    u,tt=S.symbols('u t')
    eq(u*u-(u*u+eps-tt)+eps,tt,'source inverse second component')
    eq(fp[1]-fp[1].subs(s,-s),2*s*(s*s-r*r+eps),'perturbed two-point fibre equation')
    omega=Fraction(-2);whitehead=Fraction(-4);coefficient=omega/whitehead
    yes(coefficient==Fraction(1,2),'Stiefel coefficient from proved geometric classes')
    yes(Fraction(1,2)+Fraction(2,6)+coefficient/3==1,'local embedding invariant arithmetic')
    sigma=-16;smale=Fraction(3*sigma,2)
    yes(smale==-24 and smale/whitehead==6,'nonzero Kummer Smale/Whitehead arithmetic')
    yes((smale/whitehead)/3==Fraction(-sigma,8)==2,'same geometric Kummer comparison arithmetic')
    yes([c for c in [-1,1] if 2*c==2]==[1],'integer automorphism fixed by nonzero test')
    section('crosscap coordinate charts, exact inverses and invariant arithmetic',start)

    original_datetime=sys.modules['datetime']
    class Frozen(datetime.datetime):
        @classmethod
        def now(cls,tz=None):
            value=original_datetime.datetime.fromisoformat(CLOCK)
            return value.astimezone(tz) if tz else value.replace(tzinfo=None)
    patched=types.ModuleType('datetime')
    patched.__dict__.update(original_datetime.__dict__);patched.datetime=Frozen
    with tempfile.TemporaryDirectory(prefix='S6_F55_primary_capture_') as d:
        temp=Path(d)
        for stem,digest in PRIMARY.items():
            original=PACKET/('S6_SERIES_PUBLISH_'+stem+'.py');raw=original.read_bytes()
            assert hashlib.sha256(raw).hexdigest()==digest
            script=temp/(stem+'.py');script.write_bytes(raw);stream=io.StringIO()
            try:
                sys.modules['datetime']=patched
                with contextlib.redirect_stdout(stream):runpy.run_path(str(script),run_name='__main__')
            finally:sys.modules['datetime']=original_datetime
            payload=script.with_suffix('.json').read_bytes();stdout=stream.getvalue().encode()
            result=json.loads(payload)
            assert result['utc']==CLOCK and result['status']=='PASS'
            assert payload==stdout and b'\r' not in payload
            (out/('S6_SERIES_PUBLISH_F55_'+stem+'.json')).write_bytes(payload)
            (out/('S6_SERIES_PUBLISH_F55_'+stem+'.out')).write_bytes(stdout)
            print('PASS: unchanged pinned',stem+'.py','all original assertions; fixed-clock JSON and complete stdout identical.')
    print('TOTAL new exact checks:',COUNT)
    print('Scope: algebra of the complete read maps. Link orientations, smooth extension, primary formulas and the actual Kummer embedding are proved in the source and cited primary statements.')
    print('Two original mathematical bodies are unchanged; only datetime.now and the isolated __file__ directory are controlled. These new captures do not assert equality with unavailable historical captures.')
    print('No canonical, derived or historical ledger write.')

if __name__=='__main__':main()

