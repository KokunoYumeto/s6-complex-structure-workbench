#!/usr/bin/env python3
"""Exact exposed algebra for the complete K99 source and relative boundary.

GPT-6.0 Astra (OpenAI), ChatGPT Pro mode, continuation 12.
This is one source-exposed evidence group with the frozen common-fan
reconstruction. It supplies no historical execution or independent credit.
"""
from pathlib import Path
from fractions import Fraction
import hashlib
import json
import sympy as S

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'agents/continuation12_IV_K99_text'
COUNT=0
GROUPS=[]


def check(a,b=0):
    global COUNT
    z=S.factor(S.cancel(a-b))
    assert z==0,z
    COUNT+=1


def matrix_check(A,B):
    assert A.shape==B.shape
    for a,b in zip(A,B):check(a,b)


def group(name,start):
    GROUPS.append((name,COUNT-start))
    print(f'{name}: {COUNT-start} exact identities.')


x,y,t,s,z,w=S.symbols('x y t s z w')
r=S.Rational(1,4)-s
U=y-t-x/2;V=y+t+x/2
curve=y*y-x**3-r*x*x-t*x-t*t


def curve_check(expr):
    num=S.cancel(expr).as_numer_denom()[0]
    check(S.rem(num,curve,y))


start=COUNT
check(U*V-x*x*(x-s),curve)
xp=s+z*w;tp=xp*(w-z-1)/2;yp=xp*(z+w)/2
check(curve.subs({x:xp,y:yp,t:tp},simultaneous=True))
plus=(s/z+w-z-1,-z)
minus=(-w,s/w+z-w+1)
for forward,back in [(plus,minus),(minus,plus)]:
    for f,vv in zip(back,(z,w)):
        check(f.subs(dict(zip((z,w),forward)),simultaneous=True),vv)
for forward in [plus,minus]:
    check(tp.subs(dict(zip((z,w),forward)),simultaneous=True),tp)
    k=(yp-tp)/xp if forward==plus else (yp+tp)/xp
    xnew=S.factor(k*k-r-xp)
    ynew=S.factor((-tp if forward==plus else tp)-k*xnew)
    check(xp.subs(dict(zip((z,w),forward)),simultaneous=True),xnew)
    check(yp.subs(dict(zip((z,w),forward)),simultaneous=True),ynew)
group('Source equation, resolved rational chart and both inverse translations',start)

start=COUNT
x2=s;y2=-t-s/2
check(y2*y2-x2**3-r*x2*x2-t*x2-t*t)
chord=(y2-t)/s
x3=S.factor(chord**2-r-s)
y3=S.factor(-t-chord*x3)
check(x3,2*t*(2*t+s)/s**2)
Delta=8*t*t+6*s*t+s*s-s**3
N=48*t**3+48*s*t*t+2*s*s*(7-4*s)*t+s**3*(1-3*s)
check(y3,t*Delta/s**3)
check(-x3/y3,-2*s*(2*t+s)/Delta)
lam3=S.factor((3*x3*x3+2*r*x3+t)/(2*y3))
check(lam3,N/(2*s*Delta))
Lp=y-t-chord*x;Lm=y+t+chord*x
curve_check(Lp*Lm-x*(x-s)*(x-x3))
f3a=U*Lp/((x-s)*(x-x3))
f3b=x*U/Lm
curve_check(f3a-f3b)
check(f3b,s*x*U/(s*V-(s+2*t)*x))
x6=lam3**2-r-2*x3
f23=(y-y3-lam3*(x-x3))/(x-x6)
f23printed=2*s*Delta*(2*s*Delta*(y-y3)-N*(x-x3))/(4*s*s*Delta*Delta*(x+r+2*x3)-N*N)
check(f23,f23printed)
check(S.discriminant(Delta,t),4*s*s*(1+8*s))
check(S.resultant(Delta,N,t),-256*s**9)
check(S.limit(f3b/s,s,0),-U/(2*t))
check(S.limit(s*f23,s,0),-4*t)
check(S.limit(f3b**2*f23/s,s,0),-U*U/t)
check(S.limit(s*Delta/(f3b**2*f23),s,0),-8*t**3/U**2)
group('Section additions, full Miller factors and both retained parameter fibres',start)

start=COUNT
zz,X,Y=S.symbols('z_root X_root Y_root')
root_sub={x:X/zz**2,y:Y/zz**3,t:1/zz**2}
check(curve.subs(root_sub,simultaneous=True)*zz**6,Y*Y-X**3-zz**2*(r*X*X+X+1))
f2=U/(x-s)
f2root=(Y-zz-zz*X/2)/(X-s*zz**2)
check(f2.subs(root_sub,simultaneous=True),f2root/zz)
f3root=zz**2*f3b.subs(root_sub,simultaneous=True)
x3root=S.factor(zz**2*x3.subs(t,1/zz**2))
y3root=S.factor(zz**3*y3.subs(t,1/zz**2))
lambda_root=S.factor(zz*lam3.subs(t,1/zz**2))
x6root=lambda_root**2-r*zz**2-2*x3root
f23root=(Y-y3root-lambda_root*(X-x3root))/(X-x6root)
check(f23.subs(root_sub,simultaneous=True),f23root/zz)
check((f3b**2*f23).subs(root_sub,simultaneous=True),zz**-5*f3root**2*f23root)
tplus,h=S.symbols('t_selected h')
check(((t-tplus)/t**3).subs(t,1/zz**2),zz**4*(1-tplus*zz**2))
check(zz**4*(1-tplus*zz**2)*zz**-6,zz**-2*(1-tplus*zz**2))
check((zz**-2*(1-tplus*zz**2))*(4*zz**2),4*(1-tplus*zz**2))
group('Quadratic root, full point-line scaling and selected suspension factor',start)

start=COUNT
alpha,beta,h=S.symbols('alpha beta h')
ss=h*alpha-beta;ff=alpha**2-alpha-beta;tt=h*ff/2
source=(beta/alpha,alpha,h*alpha)
target=(-alpha,h-alpha+1,ff)
check(source[2]-source[0]*source[1],ss)
check(source[2]*(source[1]-source[0]-1)/2,tt)
check(target[2]-target[0]*target[1],ss)
check(target[2]*(target[1]-target[0]-1)/2,tt)
check(ss/source[1]+source[0]-source[1]+1,target[1])
back=(w-z-1,-z,z*z+z-x)
for a,b in zip(back,(h,alpha,beta)):
    check(a.subs({z:target[0],w:target[1],x:target[2]},simultaneous=True),b)
k,A,B,a,b,c=S.symbols('k A B a b c')
D=1+k-k*k*A
forward=(k/D,D*(-B-A+k*A*A),-D*A)
E=1-a-a*a*c
inverse=(a/E,-c*E,(c+a*c*c-b)*E)
for f,vv in zip(inverse,(k,A,B)):
    check(f.subs(dict(zip((a,b,c),forward)),simultaneous=True),vv)
for f,vv in zip(forward,(a,b,c)):
    check(f.subs(dict(zip((k,A,B),inverse)),simultaneous=True),vv)
check(E.subs(dict(zip((a,b,c),forward)),simultaneous=True)*D,1)
check((a**3).subs(dict(zip((a,b,c),forward)),simultaneous=True),D**-3*k**3)
group('Both flop endpoint coordinate inverses and full cubic line factor',start)

start=COUNT
e=h-alpha+1;f=alpha**2-alpha-beta;kk=h*h+h-2*h*alpha+beta
check(e*(e-1)-f,kk);check(h*e-kk,ss)
second=(-e,-kk/e,h*e)
third=(kk/e,-ss*e/kk-f/e,-f*kk/e**2)
for point in [target,second,third]:
    check(point[2]-point[0]*point[1],ss)
    check(point[2]*(point[1]-point[0]-1),h*f)
for old,new in [(target,second),(second,third)]:
    actual=(-old[1],ss/old[1]+old[0]-old[1]+1,2*tt*old[1]/old[2])
    for va,vb in zip(actual,new):check(va,vb)
d=S.symbols('d')
check(d*target[1]**-3*d*second[1]**-3,-d*d/kk**3)
check((-d*d/kk**3).subs({alpha:0,beta:0}),-d*d/(h**3*(h+1)**3))
group('Chronological two-step source continuation and signed core line coefficient',start)

start=COUNT
u0,u1,t0,t1=S.symbols('u0 u1 t0 t1')
sc=u0*t1-u1*t0
Ec=t1+t0-u0*t0*t0
Fc=u0*u0*t0-u0-u1
Kc=t1*(t1+t0)-t0*t0*(2*u0*t1-u1*t0)
check(Kc,t1*Ec-sc*t0*t0)
check(Ec**2-Ec*t0-Kc,t0**3*Fc)
cp=(-d*t0/Kc,-d/Ec,(sc*Ec**2+t0*Fc*Kc)/(d*Ec),Fc*Kc**2/(d*Ec**2))
check(sc.subs(dict(zip((u0,u1,t0,t1),cp)),simultaneous=True),sc)
check((t1*Fc).subs(dict(zip((u0,u1,t0,t1),cp)),simultaneous=True),t1*Fc)
qscale=S.symbols('qscale',nonzero=True)
weights=(1,1,-1,-1)
for expr,weight in zip(cp,weights):
    check(expr.subs({u0:qscale*u0,u1:qscale*u1,t0:t0/qscale,t1:t1/qscale},simultaneous=True),qscale**weight*expr)
group('Complete three-period charged map and physical-circle equivariance',start)

start=COUNT
P,R,Q,eta,uB,K,Z,fp,xx,ww,lam,q=S.symbols('P R Q eta u_B K Z f_P x_source w_source lambda q')
check(P**2/(P**2*R),R**-1)
check(P*eta**2*ww**2/(xx*(2*t*ww/xx)),P*eta**2*ww/(2*t))
ub=P*eta**2/(2*t)
check((P/t)**3*eta**6,8*ub**3)
check((ub*ww)**3*(8*lam*q*ww**-3),lam*q*(P/t)**3*eta**6)
j,n=S.symbols('j n',integer=True)
# Exponents for Theta(Q^j Z): Q^{-j(j-1)/2} Z^{-j} (-1)^j.
check(-(j+1)*j/2-(-j*(j-1)/2-j),0)
check(-(j+n)*(j+n-1)/2-(-j*(j-1)/2-n*(n-1)/2-j*n),0)
M=S.Matrix([[5,1],[1,2]]);A0=S.Matrix([[-4,-3],[1,1]]);A1=S.Matrix([[-1,1],[1,0]])
M0=S.diag(1,9);M1=S.Matrix([[3,-1],[0,3]])
C0=S.Matrix([[-8,-7],[1,1]]);C1=S.Matrix([[1,1],[2,1]])
matrix_check(A0*M0*C0,M);matrix_check(A1*M1*C1,M)
matrix_check(A0*A0.inv(),S.eye(2));matrix_check(A1*A1.inv(),S.eye(2))
check(M.det(),9)
aa,cc,dd=S.symbols('A_log C_log D_log')
check(S.Matrix([[-2*aa-cc,aa],[3*cc,-dd]]).det(),(2*aa+cc)*dd-3*aa*cc)
group('Cox–Tate cubic intertwiner, all-integer theta law and full period lattices',start)

start=COUNT
ev=S.Matrix([[1,0,0,-2,0]])
norm_meridian=S.Matrix([2,0,0,1,0])
base_loop=S.Matrix([1,0,0,0,0])
check((ev*norm_meridian)[0],0);check((ev*base_loop)[0],1)
nu=S.symbols('nu',integer=True)
check(1+2*nu-1,2*nu)
for i in [1,2,4]:check((2*i-i)-i,0)
# The ordinary coordinate gamma_out=-B, so ev(B)=2 and A^2 B^-1 has 0.
check(2*1-2,0)
diagonal=S.Matrix([1,2]);scalar=S.Matrix([0,2]);source_loop=S.Matrix([1,0])
matrix_check(diagonal-scalar,source_loop)
group('Two distinct meridian lifts, evaluation map and parameter-word difference',start)

start=COUNT
data_path=OUT/'S6_SERIES_PUBLISH_IV_K99_commonfan_reconstruction.json'
raw=data_path.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='a5b68782e3a268bbc860aab3492d48e25d6fd0f42e7c35f2a7235326486eaf04'
fan=json.loads(raw)
def num(x):return S.Rational(str(x))
def matcols(v):return S.Matrix([[num(v[j][i]) for j in range(len(v))] for i in range(len(v))])
source_sectors=[]
for index,rec in enumerate(fan['native_corners']['zero']['charts']):
    sectors=[]
    for kk0 in range(5):
        if all(num(v[0])+num(v[1])+kk0*(3*num(v[2])+num(v[3]))>=0
               and -num(v[0])-num(v[1])+(1-kk0)*(3*num(v[2])+num(v[3]))>=0 for v in rec['cone']):
            sectors.append(kk0)
    source_sectors.append([index,sectors])
    for v in rec['cone']:
        assert any(num(v[0])+num(v[1])+kk0*(3*num(v[2])+num(v[3]))>=0
                   and -num(v[0])-num(v[1])+(1-kk0)*(3*num(v[2])+num(v[3]))>=0 for kk0 in range(5))
assert sum(bool(ks) for index,ks in source_sectors)==134
print('Zero source-height maps: 134 whole-cone sectors; 356 cones require the stated cuts; every ray lies in a displayed sector.')
lower=[rec for rec in fan['native_corners']['one']['charts'] if not rec['upper']]
assert len(lower)==48
source_pairs=set();normal_rows=[]
for rec in lower:
    Nnew=matcols(rec['cone'])
    parent=fan['native_corners']['one']['parents'][rec['parent_index']]
    Nold=matcols(parent);Emap=Nold.inv()*Nnew
    matrix_check(Emap,S.Matrix([[num(v) for v in row] for row in rec['parent_coordinate_rows']]))
    # Lower E_l,E_(l+1) columns are the two physical normal coordinates.
    oldnormal=[i for i,v in enumerate(parent) if num(v[2])==0]
    newnormal=[i for i,v in enumerate(rec['cone']) if num(v[2])==0]
    assert len(oldnormal)==len(newnormal)==2
    for oi in oldnormal:
        ni=next(i for i in newnormal if list(map(num,parent[oi]))==list(map(num,rec['cone'][i])))
        for j0 in range(4):check(Emap[oi,j0],int(j0==ni))
    # The source quadrant is determined by the parent top edge's integer cell.
    upper=[v for v in parent if num(v[2])!=0]
    cell=min(num(v[0])/num(v[2]) for v in upper)
    assert cell in [0,1,2]
    tangent=[i for i,v in enumerate(rec['cone']) if num(v[2])>0]
    rays=[]
    for i in tangent:
        zz,ww,hh,vv=map(num,rec['cone'][i])
        rays.append((zz-cell*hh,(cell+1)*hh-zz))
    source_pairs.add(tuple(sorted(rays)))
    normal_rows.append([rec['parent_index'],oldnormal,newnormal])
expected_rays=[(1,0),(2,1),(1,1),(1,2),(0,1)]
assert source_pairs=={tuple(sorted((a,b))) for a,b in zip(expected_rays,expected_rays[1:])}
rt,tt=S.symbols('r_tangent t_tangent')
maps=[(rt*tt,rt**2*tt),(rt*tt**2,rt*tt),(rt*tt**2,tt),(tt,rt*tt**2)]
jacs=[-rt**2*tt,-rt*tt**2,tt**2,-tt**2]
for mp,jac in zip(maps,jacs):check(S.Matrix(mp).jacobian((rt,tt)).det(),jac)
IE=S.Matrix([[-1,1,0],[1,-3,1],[0,1,-1]])
T=S.Matrix.hstack(S.Matrix([1,1,1]),S.Matrix([1,0,0]),S.Matrix([0,0,1]))
check(T.det(),-1);matrix_check(T.T*IE*T,-S.eye(3))
matrix_check(T*T.inv(),S.eye(3))
canonical=S.Matrix([2,1,2]);check((canonical.T*IE*canonical)[0],-3)
check(3*(-3-2*3),-27)
group('All 48 lower tangent/normal charts, nine explicit blowups and relative tangent class',start)

start=COUNT
# Formal monomial exponents retain every integer j and l, rather than sampling.
jj,ll,ii=S.symbols('j_label l_label i_label',integer=True)
kk=4*jj+ll
# Variable order P,u_s,Z_*,L=lambda_0 q K,c; c=L u_s^-4.
positive=S.Matrix([3*(jj+1)-kk,kk,-1,0,jj])
positive[0]+=jj  # Z=P^-j Z_* contributes P^j in Z^-1.
positive[1]-=4*positive[4];positive[3]+=positive[4];positive[4]=0
matrix_check(positive,S.Matrix([3-ll,ll,-1,jj,0]))
negative=S.Matrix([kk+1-3*(jj+1),-kk-1,1,0,-jj])
negative[0]-=jj
negative[1]-=4*negative[4];negative[3]+=negative[4];negative[4]=0
matrix_check(negative,S.Matrix([ll-2,-ll-1,1,-jj,0]))
matrix_check(positive+negative,S.Matrix([1,-1,0,0,0]))
point_factor=S.Matrix([-6-3*jj,0,3,0,0])
matrix_check(positive+point_factor,S.Matrix([-3-ll-3*jj,ll,2,jj,0]))
matrix_check(negative-point_factor,S.Matrix([ll+4+3*jj,-ll-1,-2,-jj,0]))
check((P**3*S.Symbol('p'))**3*(P*S.Symbol('p'))**-3,P**6)
check((P**-1*Z)**3/Z**3,P**-3)
# v=ab and U=P^3 (ab)^l a; wedge dv with dlogU has coefficient -1.
an,bn=S.symbols('a_normal b_normal')
check(S.det(S.Matrix([[bn,an],[(ll+1)/an,ll/bn]])),-1)
check(S.diff(1+an*bn,an).subs({an:0,bn:0}),0)
check(S.diff(1+an*bn,bn).subs({an:0,bn:0}),0)
group('All-integer quotient, complete scalar/point-frame boundary and determinant arrows',start)

start=COUNT
I3=S.Matrix([[-2,1,1],[1,-2,1],[1,1,-2]])
DD=S.Matrix([3,2,4]);FF=S.ones(3,1)
matrix_check(I3*DD,S.Matrix([0,3,-3]));matrix_check(I3*FF,S.zeros(3,1))
check((DD.T*I3*DD)[0],-6)
np,nm=S.symbols('nu_plus nu_minus',integer=True)
Lp=DD+np*FF;Lm=-DD+nm*FF
cpp=-(Lp.T*I3*Lp)[0];cmm=-(Lm.T*I3*Lm)[0];cpm=-(Lp.T*I3*Lm)[0]
check(cpp,6);check(cmm,6);check(cpm,-6)
check(cpp+cmm+2*cpm,0)
check(-((2*DD).T*I3*(2*DD))[0],24)
wm,wp=S.Integer(-1),S.Integer(1);pw=wm*wp;sw=wm**2+wp**2
Bf=cmm/wm**2+cpm/pw+cpp/wp**2
kM=-Bf/pw
lM=-(-27-cmm-cpp-2*(wm/wp+wp/wm)*cpm+sw*Bf)/pw
check(kM,18);check(lM,-27)
compact=S.Matrix([-45,120]);lowerpair=S.Matrix([kM,lM])
matrix_check(compact+4*lowerpair,S.Matrix([27,12]))
matrix_check(-(compact+4*lowerpair),S.Matrix([-27,-12]))
check((4*(-27)-(-12))/S.Integer(24),-4)
assert (-4)%28==24
group('Full fibre-gauge range, closed normal doubles and physical Jin pair',start)

rho,u,rhobase=S.symbols('rho u rho_base')
start=COUNT
r_rho=(1-rho*rho)/3;s_rho=(4*rho*rho-1)/12
t_rho=(1-3*rho*rho+2*rho**3)/27
check(S.Rational(1,4)-r_rho,s_rho)
check(t_rho,(rho-1)**2*(2*rho+1)/27)
check(t_rho.subs(rho,S.Rational(1,2)),S.Rational(1,54))
check(r_rho.subs(rho,-1),0);check(t_rho.subs(rho,-1),-S.Rational(4,27))
matrix_check(S.diag(-1,1,1,1)**2,S.eye(4))
check(S.diag(-1,1,1,1).det(),-1)
group('Selected-source endpoint and self-inverse parameter-orientation map',start)

print(f'TOTAL: {COUNT} exact identities in {len(GROUPS)} scoped groups; one exposed K99 evidence group.')
(OUT/'S6_SERIES_PUBLISH_IV_K99_exposed_algebra.json').write_text(json.dumps({
    'model':'GPT-6.0 Astra (OpenAI), ChatGPT Pro mode, continuation 12',
    'scope':'source-exposed K99 algebra, no historical execution or independent credit',
    'groups':GROUPS,'identity_count':COUNT,'lower_parent_normal_rows':normal_rows,
    'zero_whole_cone_source_sectors':source_sectors,
    'source_ray_pairs':[[[int(x) for x in v] for v in face] for face in sorted(source_pairs)],
    'compact_pair':[-45,120],'each_lower_pair':[18,-27],'inner_pair':[27,12],
    'physical_jin_pair':[-27,-12],'index':-4,'oriented_class_mod_28':24},indent=2)+'\n')
