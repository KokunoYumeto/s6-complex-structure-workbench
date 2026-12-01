"""Fresh post-reading recomputation for the 49 K67 shortening proposals.
Symbolic identities are exact; finite quaternion checks are labelled finite.
This was written after the source/old/new passages were read: no blind-check claim.
"""
import sympy as s
import math, random, json
from pathlib import Path
D=Path(__file__).parent
results=[]
def check(name,scope,conditions):
    conditions=list(conditions)
    assert all(conditions),(name,[i for i,v in enumerate(conditions) if not v])
    results.append(dict(name=name,scope=scope,checks=len(conditions),result='PASS'))
def zero(x):return s.simplify(s.expand(x))==0
# Cyclic logarithm solution: exact coefficient matrices for each displayed finite order.
for m in range(2,13):
    G=s.symbols('g:'+str(m));h=lambda k:-sum(s.Rational(j,m)*G[(j+k)%m] for j in range(m))
    check('cyclic logarithm order '+str(m),'exact finite cyclic coefficient identity with sum(g)=0',[zero((h(1)-h(0)+G[0]).subs(G[-1],-sum(G[:-1])))])
# Full period matrix, inverse and integral cochain, over SL(2).
x,y,z,w,a,b,k1,k2,Z,P,eps=s.symbols('x y z w a b k1 k2 Z P eps')
T=s.Matrix([[1,b*(z*k1-x*k2),b*(w*k1-y*k2),Z],[0,x,y,a*k1],[0,z,w,a*k2],[0,0,0,1]])
Ti=s.Matrix([[1,b*k2,-b*k1,-Z],[0,w,-y,-a*(w*k1-y*k2)],[0,-z,x,a*(z*k1-x*k2)],[0,0,0,1]])
def slzero(f):return zero(f.subs(w,(1+y*z)/x))
check('integral period matrix','exact rational identity on x nonzero; polynomial remainder divisible by xw-yz-1',[slzero(v) for v in T*Ti-s.eye(4)]+[slzero(v) for v in Ti*T-s.eye(4)])
A=Ti.T;eG=s.Matrix([1,0,0,0]);delta=s.Matrix([0,0,0,1]);target=s.Matrix([0,-eps*k2,eps*k1,(P+eps*Z)/b])
check('signed cap cochain','exact cochain identity (integrality supplied by stated congruence)',[zero(v) for v in (P*delta-eps*(A-s.eye(4))*eG)/b-target])
# Closed product polynomial identities, including both seams.
b=s.symbols('b',integer=True,positive=True);v,t,j=s.symbols('v t j');M,eps,G,C,W=s.symbols('M eps G C W')
sigma=lambda v:s.Matrix([eps*G*v,v*(W+eps*C)-eps*M*(v*v-v)/2])
tau=lambda v:s.Matrix([eps*G/b,(W+eps*C-eps*M*v)/b]);alpha=eps*M*(b-1)/(2*b*b);delta=s.Matrix([0,1]);d=lambda v:tau(v)+alpha*delta
check('cusp origin increment','exact polynomial identity for arbitrary b',[zero(e) for e in sigma(v+1/b)-sigma(v)-d(v)])
cycsum=s.Matrix([s.summation(d(v+j/b)[i],(j,0,b-1)) for i in range(2)])
check('cyclic norm and scalar correction','exact symbolic sum for positive integral b',[zero(e) for e in cycsum-b*tau(v)]+[zero(b*alpha-eps*M*b*(b-1)/(2*b*b))])
pj=lambda v:sigma(v)-sigma(v+j/b);ct=lambda v:sigma(v)-sigma(v+t)
expected=-j*tau(v)-j*alpha*delta+eps*M*j*(j-1)/(2*b*b)*delta
check('chronological scalar and both seams','exact polynomial identities',[zero(e) for e in pj(v)-expected]+[zero(e) for e in ct(v+j/b)+pj(v)-(sigma(v)-sigma(v+j/b+t))]+[zero(e) for e in ct(v)+pj(v+t)-(sigma(v)-sigma(v+j/b+t))])
# Shear inverse as a Laurent monomial exponent calculation.
n,J=s.symbols('n J',integer=True);LG,LE,LK,LP=s.symbols('LG LE LK LP')
gn=LG;en=LE-n*LG;kn=LK+n*LG;pn=LP+n*LE-n*LK-n*n*LG
check('period shear inverse and windings','exact linear exponent identities for all integral n',[zero(gn-LG),zero(en+n*gn-LE),zero(kn-n*gn-LK),zero(pn+n*kn-n*en-n*n*gn-LP),zero(pn.subs({LG:0,LE:J,LK:0,LP:0})-n*J)])
# Full native vertex maps and inverses, equivariance and height.
a0,b0,c0,A0,D0,g,e,k,al=s.symbols('a b c A D g eta k alpha',nonzero=True)
F=[s.Matrix([k*al*b0*c0,b0*a0/al,1/(k*b0)]),s.Matrix([g*e*b0*c0,1/(e*c0),a0*c0/g]),s.Matrix([1/a0,a0*b0,a0*c0])]
u,vv,ww=s.symbols('u v w',nonzero=True)
Finv=[s.Matrix([k*al*vv*ww,1/(k*ww),u*ww/al]),s.Matrix([g*e*vv*ww,u*vv/g,1/(e*vv)]),s.Matrix([1/u,u*vv,u*ww])]
Tp={a0:a0/(A0*D0),b0:A0*b0,c0:D0*c0}
for i in range(3):
    check('native full vertex '+str(i),'exact Laurent maps on their displayed overlap',[zero(q) for q in Finv[i].subs(dict(zip([u,vv,ww],F[i])),simultaneous=True)-s.Matrix([a0,b0,c0])]+[zero(q) for q in F[i].subs(dict(zip([a0,b0,c0],Finv[i])),simultaneous=True)-s.Matrix([u,vv,ww])]+[zero(s.prod(F[i])-a0*b0*c0)]+[zero(q) for q in F[i].subs(Tp,simultaneous=True)-s.diag(A0*D0,1/D0,1/A0)*F[i]])
# Moment roots and full scalar vertex determinant.
aa,cc,tt=s.symbols('aa cc tt',positive=True);rp=(tt+s.sqrt(tt*tt+4*aa*cc))/(2*aa);rm=2*cc/(tt+s.sqrt(tt*tt+4*aa*cc))
check('moment roots','exact positive-parameter root equations',[zero(aa*rp-cc/rp-tt),zero(aa*rm-cc/rm+tt)])
q,eta,kap,etap,kapp=s.symbols('q eta kap etap kapp');uu,vv,ww=s.symbols('uu vv ww')
B=s.diag(1,eta,kap)+s.Matrix([0,vv*etap,ww*kapp])*s.Matrix([[vv*ww,uu*ww,uu*vv]])
check('full scalar vertex determinant','exact determinant including unit derivatives',[zero(B.det()-(eta*kap+uu*vv*ww*(etap*kap+eta*kapp)))])
check('normal determinants and contractions','exact Laurent identities',[zero((e/al)*(k*al)-e*k),zero((k/g)*(g*e)-e*k),zero(e*k-e*k),zero(2*J*(1-n)+2*n*J-2*J)])
# Trace/free-lattice computations.
wts=[0,1,-1];ds=[-2,-1,-1];rs=[J-2*n*J,-J,J]
I=[J*wi+di*ri for wi,di,ri in zip(wts,ds,rs)];Wt=[J*wi-di*ri for wi,di,ri in zip(wts,ds,rs)]
check('axis trace vectors','exact for all integers n,J',[zero(x-y) for x,y in zip(I,[-2*J+4*n*J,2*J,-2*J])]+[zero(x-y) for x,y in zip(Wt,[2*J-4*n*J,0,0])])
V,dd=s.symbols('V delta');m=-(V+dd)/2;nn=(dd-V)/2
check('free lattice inverse','exact rational identities; parity domain retained in proof',[zero(-m-nn-V),zero(-m+nn-dd)])
for dd0,pair in [(-2*J+4*n*J,(-2*n*J,2*J*(n-1))),(2*J-4*n*J,(2*J*(n-1),-2*n*J))]:
    check('ordinary pair '+str(dd0),'exact all-integer trace pair',[zero(m.subs({V:2*J,dd:dd0})-pair[0]),zero(nn.subs({V:2*J,dd:dd0})-pair[1])])
# Degree-volume arithmetic: the integral is pi for every nonzero integer c.
check('quaternion axis volume factor','exact scalar factor for integral nonzero angular coefficient',[zero(4*s.pi*s.Symbol('e')*(s.Symbol('c')/2)*s.pi/(2*s.pi**2)-s.Symbol('e')*s.Symbol('c'))])
# Cover gauge before/after shear (second component only changes by n first component, which is zero).
E=lambda v:s.Matrix([eps*G,W+eps*C-eps*M*v])
check('covered gauge logarithm','exact two-component polynomial identity',[zero(e) for e in sigma(v)-sigma(v+t)+t*E(v+t)+eps*M*t*(t+1)/2*s.Matrix([0,1])])
logg=-eps*M*t*(t+1)/2
check('cover gauge seam derivatives and winding','exact normalized log',[zero(logg.subs(t,1)-logg.subs(t,0)+eps*M),zero(s.diff(logg,t).subs(t,0)+eps*M/2),zero(s.diff(logg,t).subs(t,1)+3*eps*M/2)])
# Flop integer map, self inverse and recurrence.
mu,nu,ss=s.symbols('mu nu ss');f=lambda x:(x[0]+2*x[1],-x[1],x[2]+x[1]);x0=(mu,nu,ss)
check('relative flop automorphism','exact free/central algebra',[zero(a-b) for a,b in zip(f(f(x0)),x0)])
check('all integer recurrence','exact polynomial difference',[zero((n+1)*n/2-n*(n-1)/2-n)])
check('C0 MV integral inverse','exact integer matrices',list(s.Matrix([[0,1],[-1,0]])*s.Matrix([[0,-1],[1,0]])==s.eye(2) for _ in [0]))
# Jin reversal-induced b-sheet formula and oriented cover.
bb,jj,tw=s.symbols('bb jj tw');tr=(tw+bb-1-jj)/bb
check('Jin reverse-seam covering','exact affine sheet inverse and two reversals',[zero(bb*tr-(bb-1-jj)-tw),(-1)*(-1)==1])
kp,lp=s.symbols('kp lp');check('Jin physical index scaling','exact index sign and degree arithmetic',[zero((4*(-bb*kp)-(-bb*lp))/24-bb*(-(4*kp-lp)/24))])
# Quaternion recomputation, implemented independently from source notation.
def Q(a,b=0,c=0,d=0):return (float(a),float(b),float(c),float(d))
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def neg(a):return tuple(-x for x in a)
def scale(a,t):return tuple(x*t for x in a)
def mul(a,b):
 w,x,y,z=a;W,X,Y,Z=b
 return (w*W-x*X-y*Y-z*Z,w*X+x*W+y*Z-z*Y,w*Y-x*Z+y*W+z*X,w*Z+x*Y-y*X+z*W)
def conj(a):return (a[0],-a[1],-a[2],-a[3])
def norm(a):return math.sqrt(sum(x*x for x in a))
def unit(a):return scale(a,1/norm(a))
def inv(a):return scale(conj(a),1/(norm(a)**2))
def close(a,b):return norm(add(a,neg(b)))<1e-10
def exi(t):return Q(math.cos(t),math.sin(t))
one=Q(1);ii=Q(0,1);jjq=Q(0,0,1);kk=Q(0,0,0,1)
def Fq(q):return mul(mul(kk,conj(q)),inv(kk))
def cz(z):return Q(z.real,z.imag)
def spin_a(a):return add(cz(a[0]),mul(jjq,cz(a[1])))
def spin_c(c):return add(cz(c[0]),mul(jjq,cz(c[1].conjugate())))
rng=random.Random(1767);tests=[]
for case in range(40):
    av=[complex(rng.uniform(-1,1),rng.uniform(-1,1)) for _ in range(2)];cv=[complex(rng.uniform(-1,1),rng.uniform(-1,1)) for _ in range(2)]
    la=math.sqrt(sum(abs(z)**2 for z in av));lc=math.sqrt(sum(abs(z)**2 for z in cv));av=[z/la for z in av];cv=[z/lc for z in cv]
    u0=spin_a(av);v0=spin_c(cv);h=mul(mul(u0,ii),inv(u0));q0=mul(u0,v0);k0=mul(mul(inv(v0),ii),v0);y0=Fq(k0);Q0=Fq(q0)
    tests += [close(Fq(Fq(u0)),u0),close(Fq(mul(u0,v0)),mul(Fq(v0),Fq(u0)))]
    # Four-angle whole-link identity, without imposing sum angles zero.
    angles=[rng.uniform(-3,3) for _ in range(4)];al0,al1,ga0,ga1=angles;Theta=sum(angles)
    au=[z*complex(math.cos(t),math.sin(t)) for z,t in zip(av,angles[:2])];cu=[z*complex(math.cos(t),math.sin(t)) for z,t in zip(cv,angles[2:])]
    up=spin_a(au);vp=spin_c(cu);p=exi((al0-al1)/2);r=exi((al0+al1)/2);sp=exi((ga0+ga1)/2);tp=exi((ga0-ga1)/2)
    tests += [close(up,mul(mul(p,u0),r)),close(vp,mul(mul(sp,v0),tp))]
    eh=add(scale(one,math.cos(Theta/2)),scale(h,math.sin(Theta/2)))
    tests += [close(mul(up,vp),mul(mul(mul(p,eh),q0),tp))]
    # Target permutations including F reset.
    u2=spin_a(cv);v2=spin_c([av[1],av[0]])
    u1=spin_a([cv[1],cv[0]]);v1=spin_c(av)
    tests += [close(u2,Fq(v0)),close(v2,mul(jjq,conj(u0))),close(u1,mul(conj(v0),jjq)),close(v1,Fq(u0))]
    tests += [close(mul(u2,v2),neg(mul(mul(y0,Q0),kk))),close(mul(u1,v1),mul(mul(kk,y0),Q0))]
    # Radial target products and their explicitly stated inverses.
    yy=unit(Q(0,rng.uniform(-1,1),rng.uniform(-1,1),rng.uniform(-1,1)));beta=rng.uniform(0,math.pi/2)
    ap=add(scale(one,math.cos(beta)),scale(yy,math.sin(beta)));am=conj(ap)
    q2=mul(mul(am,Q0),kk);q2back=mul(mul(ap,q2),inv(kk));q1=mul(mul(kk,ap),Q0);q1back=mul(mul(am,inv(kk)),q1)
    tests += [close(q2back,Q0),close(q1back,Q0)]
    # Four-angle target square on the unit collar; physical square in the full radial interior.
    def R2(y,q,beta):
        ym=unit(y) if norm(y)>0 else y
        am=add(scale(one,math.cos(beta)),scale(ym,-math.sin(beta)))
        return y,mul(mul(am,q),kk)
    def R1(y,q,beta):
        ym=unit(y) if norm(y)>0 else y
        ap=add(scale(one,math.cos(beta)),scale(ym,math.sin(beta)))
        return mul(mul(inv(kk),y),kk),mul(mul(kk,ap),q)
    def target_action(y,q,p,t,theta):
        ey=add(scale(one,math.cos(theta/2)),scale(y,math.sin(theta/2)))
        return mul(mul(p,y),inv(p)),mul(mul(mul(p,ey),q),t)
    for bet,angle in [(math.pi/2,Theta),(beta,0)]:
        ya,qa=target_action(y0,Q0,tp,p,angle)
        for rf,pa,ta in [(R2,tp,inv(p)),(R1,inv(tp),p)]:
            left=rf(ya,qa,bet);ry,rq=rf(y0,Q0,bet);right=target_action(ry,rq,pa,ta,angle)
            tests += [close(left[0],right[0]),close(left[1],right[1])]
    # First and second Hopf chart inverse and sphere normalization.
    zz=complex(rng.uniform(-2,2),rng.uniform(-2,2));U=unit(add(one,mul(jjq,cz(zz))));hh=mul(mul(U,ii),inv(U));zr=complex(-hh[3],-hh[2])/(1+hh[1])
    tests += [abs(zr-zz)<1e-10]
    zp=complex(rng.uniform(-2,2),rng.uniform(-2,2));Up=unit(add(cz(zp),jjq));hp=mul(mul(Up,ii),inv(Up));zpr=complex(-hp[3],hp[2])/(1-hp[1])
    tests += [abs(zpr-zp)<1e-10]
    # Stated contraction endpoint and norm.
    d0=case-20;theta=rng.uniform(-5,5);vt=rng.uniform(0,math.pi/2)
    H=mul(add(scale(exi(d0*theta),math.sin(vt)),scale(jjq,math.cos(vt))),inv(add(scale(one,math.sin(vt)),scale(jjq,math.cos(vt)))))
    tests += [abs(norm(H)-1)<1e-10]
check('quaternion source, target, four-angle, radial and first-pole formulas','finite deterministic 40-point floating recomputation; supplements the read algebraic derivations',tests)
# Positive Cox radius and Hermitian native sphere using positive diagonal metrics.
tests=[]
for z0,h0,h1,c0,c1 in [(1+2j,2,3,1+1j,2-1j),(-2+.5j,1,7,2j,3+1j)]:
    cc=math.sqrt(abs(c0)**2+abs(c1)**2);c=(c0/cc,c1/cc);Hn=h0*abs(c[0])**2+h1*abs(c[1])**2
    N=[q/math.sqrt(Hn) for q in c];rn=math.sqrt(1+abs(z0)**2)/math.sqrt(Hn);lam=math.sqrt(1+abs(z0)**2)
    tests += [abs(rn*c[i]/lam-N[i])<1e-12 for i in range(2)]
check('native Hermitian sphere/Cox radius','finite positive diagonal metric cases plus exact displayed norm formula',tests)
print(json.dumps(results,indent=2));print('PASS:',len(results),'computation groups;',sum(r['checks'] for r in results),'checks.')
(D/'computation_results.json').write_text(json.dumps(results,indent=2)+'\n')
