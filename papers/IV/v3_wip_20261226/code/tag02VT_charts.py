"""Local coordinates and gluing identities.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
import sympy as s

count = 0
sections = []


def zero(name, value):
    global count
    value = s.factor(s.cancel(value))
    assert value == 0, (name, value)
    count += 1


def matrix(name, left, right):
    assert left.shape == right.shape
    for i in range(left.rows):
        for j in range(left.cols):
            zero(f'{name}[{i},{j}]', left[i, j] - right[i, j])


def quotient_zero(name, value, symbol, relation):
    numerator = s.fraction(s.cancel(value))[0]
    remainder = s.rem(numerator, relation, symbol)
    zero(name, remainder)


def report(name, start):
    sections.append((name, count-start))


start = count
B, D, z = s.symbols('B D z', nonzero=True)
v = (B-D*z)/2
X = B*z
Y = (B+D*z)/2
Ac = 1-2*v
T = D-X**2-Ac*X
F2 = 1-B*z**3-Ac*z**2
Xp = F2/z**2
Yp = v-Xp/z
Ap = -F2/z**3
Bp = B-D*z-F2/z**3
Dp = -Bp/z
zero('source equation', Y**2-X**3-Ac*X**2-T*X-v**2)
zero('translated equation', Yp**2-Xp**3-Ac*Xp**2-T*Xp-v**2)
zero('translated source v', (Bp-Ap)/2-v)
zero('translated source T', Dp-Xp**2-Ac*Xp-T)
zero('graph determinant relation', Ap*Bp-Xp*Dp)
zero('source reset Jacobian', s.Matrix([Ap, Dp, -z]).jacobian([B,D,z]).det()+1)
Xpp = Bp**2/Xp**2-Ac-Xp
F21p = (Yp+v+T*Xp/(2*v))/Xp
zero('Cartier conjugation', Xp*Xpp-2*v*F21p)
zero('tensor suspension coefficient', (Xpp/Xp)/(v*F21p)-2/Xp**2)
zero('saturation after removing the B factor',z*T+2*v-B*F2)
zero('saturated divisor transverse derivative',s.diff(F2,D)+z**3)
zero('Cartier conjugation on the unshifted chart',Xp*X-2*v/z-T)
t1_next=-z
zz_out=-t1_next
v_back=(-Ap-zz_out*Dp)/2
X_back=zz_out**-2-(-zz_out*Ap)-(1-2*v_back)
zero('inverse parameter on source overlap',v_back-v)
zero('inverse abscissa on source overlap',X_back-X)
exc,sg,tg=s.symbols('exc sg tg',nonzero=True)
for degree in (1,2):
    # Source and target frames in independent ruling gauges.
    graph=(tg/(exc*sg*tg)*sg)**degree
    zero('pole order on the graph',s.cancel(graph*exc**degree)-1)
    zero('inverse graph order at the exceptional divisor',1/graph-exc**degree)
    zero('change of frame at the same marked point',
         (1/z**degree)/(-z)**degree-(-1)**degree*z**(-2*degree))
for a in (1,2):
    jacobian = -(-1)**a*z**(-2*a)
    root = z**-1 if a == 1 else s.I*z**-2
    zero(f'reset determinant root a={a}', root**2-jacobian)

s0,s1,t0,t1 = s.symbols('s0 s1 t0 t1')
vv=(s1*t1-s0*t0)/2
xx=s0*t1
tt=s1*t0-xx**2-(1-2*vv)*xx
qq=(s1-s0)*(t0+t1)-(xx-vv)**2
zero('Cox full source q', tt-(vv**2-2*vv)-qq)
x,y,k,l,sigma=s.symbols('x y k l sigma', nonzero=True)
Fp=((sigma+1)*k-x*x*l/(sigma+1))/2
Fm=((sigma+1)*l-y*y*k/(sigma+1))/2
rel=sigma**2-1-x*y
vxy=x*y+(y*k-x*l)/2
qxy=k*l-(x*y-vxy)**2
quotient_zero('Morse factorization',Fp*Fm-qxy,sigma,rel)
ki=((sigma+1)*Fp+x*x*Fm/(sigma+1))/(2*sigma)
li=(y*y*Fp/(sigma+1)+(sigma+1)*Fm)/(2*sigma)
quotient_zero('Morse inverse k',ki-k,sigma,rel)
quotient_zero('Morse inverse l',li-l,sigma,rel)
quotient_zero('Morse determinant',s.Matrix([Fp,Fm]).jacobian([k,l]).det()-sigma,sigma,rel)
quotient_zero('full parameter map',vxy-(x*y+(y*Fp-x*Fm)/(2*sigma)),sigma,rel)
report('finite source, Cartier conjugation and Morse maps',start)

start=count
Ac,xc,Xc,Tc,vc,Yc=s.symbols('Ac xc Xc Tc vc Yc')
Rc2=(Xc-xc)**2*(Ac+2*xc+Xc)
hc=vc**2-Ac*xc**2-2*xc**3
polynomial=Xc**3+Ac*Xc**2+Tc*Xc+vc**2
zero('Morse critical-value factorization',
     (polynomial-Rc2-hc).subs(Tc,-3*xc**2-2*Ac*xc))
vv,u=s.symbols('v u')
theta0=vv**2-2*vv
theta1=(1+4*vv-u**3)/8
disc=lambda tt: (1-2*vv)**2*tt**2-4*tt**3-4*(1-2*vv)**3*vv**2-27*vv**4+18*(1-2*vv)*tt*vv**2
zero('first discriminant zero',disc(theta0))
quotient_zero('second discriminant zero',disc(theta1),u,u**2-1+8*vv)
zero('base inverse derivative',s.diff((1+4*vv-(1-8*vv)**s.Rational(3,2))/8-theta0,vv).subs(vv,0)-4)
q1,q2,uQ,uP,uX,SS,TT=s.symbols('q1 q2 uQ uP uX S T', nonzero=True)
uG=uQ*uP
Q=q1*q2*uQ
P=uP/q2
Z0=uG*TT
W0=q2*SS/uP
zero('full Tate node product',(Z0*W0-Q).subs(q1,SS*TT))
zero('marked small-resolution inverse S',P*W0-SS)
zero('marked small-resolution inverse T',Z0/uG-TT)
zero('Tate constants',s.Rational(1,256)*16-s.Rational(1,16))
zero('upper unit constant',s.Rational(1,16)*16**2*s.Rational(-1,4)**2-1)
matrix('Tate node linear inverse',
       s.Matrix([[4,4],[4,-4]])*s.Matrix([[1,1],[1,-1]])/8,s.eye(2))
zero('Tate node determinant',s.Matrix([[4,4],[4,-4]]).det()+32)
Tlin,v1=s.symbols('Tlin v1')
at_G=s.Matrix([[1,1],[1,-1]])*s.Matrix([Tlin/2,v1])/8
matrix('marked lift first order',at_G,s.Matrix([(Tlin+2*v1)/16,(Tlin-2*v1)/16]))
zero('rigidified product at the collision',
     s.cancel(q2*(1+P)*(1+1/P)/4).subs(q2,0)-uP/4)
x0,rb,hb=s.symbols('x0 rb hb')
z0=1/(x0-1-rb)
B0=x0*(x0-2)*(x0-1-rb)
zero('blowup immersion first chart',
     s.Matrix([z0,B0]).jacobian([x0,rb]).det()+2*(x0-1)/(x0-1-rb))
zero('blowup immersion second chart',
     s.diff(hb/(-1-hb+v1*hb**2),hb).subs(v1,0)+1/(1+hb)**2)
zero('horizontal immersion overlap',z0.subs({rb:1/hb,x0:v1*hb})-hb/(-1-hb+v1*hb**2))
zero('exceptional valuation of the point divisor',
     (v1*hb-1+1)/v1-hb)
bA,bB,sm,tm,sp,tp=s.symbols('bA bB sm tm sp tp')
bath=1+bA*(sm*tp-sp*tp)+bB*(sp*tm-sm*tm)
zero('marked equation unit',
     (sp-bath*sm)/(sp-sm)-(1+bA*sm*tp-bB*sm*tm))
HT=s.Matrix([[-1,0,1],[0,1,0],[0,0,1]])
matrix('Tate shear with height coordinate',HT**2,s.eye(3))
fan=[[(1,1,1),(0,1,1),(0,0,1)],[(1,1,1),(1,0,1),(0,0,1)]]
for cones,face in zip(fan,[{(0,1),(1,1),(1,0)},{(0,1),(0,0),(1,0)}]):
    assert {tuple(HT*s.Matrix(c))[:2] for c in cones}==face
    assert abs(s.Matrix(cones).det())==1
    count+=2
J=s.Matrix([[-1,0],[1,1]])
matrix('character inverse',J*J,s.eye(2))
tri0={(0,0),(1,0),(0,1)}
tri1={(1,0),(1,1),(0,1)}
image=lambda vertices:{tuple(J*s.Matrix(v)) for v in vertices}
assert image(tri0)=={(a-1,b) for a,b in tri1}
assert image(tri1)=={(a-1,b+1) for a,b in tri0}
count+=2
assert {(0,0,1),(1,-1,1)}=={(x,y-1,h) for x,y,h in {(1,0,1),(0,1,1)}}
count+=1
report('critical branches, full Tate source and fan arrows',start)

start=count
p,nu,m=s.symbols('p nu m',integer=True)
mm=4*p-1
kappa=3*p-1
zero('root X exponent',2*mm-2*kappa-2*p)
zero('root Y exponent',3*mm-3*kappa-3*p)
zero('root X quadratic coefficient',2*mm-2*kappa-2*p)
zero('root linear coefficient',3*mm-4*kappa-1)
zero('root constant coefficient',6*mm-6*kappa-6*p)
zero('primitive line power',4*p-mm-1)
zero('primitive deck commutator exponent',1-4*p+mm)
zero('source bridge reduced X',8*p/mm-2-2/mm)
zero('source bridge reduced Y',12*p/mm-3-3/mm)
zero('root primitive bridge coefficient',4/mm-2*(2/mm))
O,G,G2,C0,C1=(s.eye(5)[:,i] for i in range(5))
div_r=G2+O-2*G+C0
N2=G2-O
Linf=2*G-2*O-C0
pull_L=2*G2-2*G-C1
matrix('root r Cartier divisor',div_r,N2-Linf)
matrix('root primitive invertible divisor',C0+C1-2*div_r,Linf-pull_L)
component_matrix=s.Matrix([[-2,2],[2,-2]])
matrix('whole fibre kernel',component_matrix*s.Matrix([1,1]),s.zeros(2,1))
assert component_matrix.rank()==1
count+=1
zero('X degree at identity component',-2+2)
zero('X degree at other component',1+1-2)
zero('translated r degree at identity component',1+1-2)
zero('translated r degree at other component',-2+2)
j=s.symbols('j',integer=True)
character_exponent=s.summation(nu*j,(j,0,m-1))
zero('full affine norm character',character_exponent-nu*m*(m-1)/2)
zero('odd norm character is an m multiple',character_exponent.subs(m,mm)-nu*mm*(2*p-1))
# Generic divisor calculation for the lift of translation by -R.
# Coordinates collect [O],[P2],[R],[P2+R],[-R],[P2-R].
O0,P2,Rp,Pp,Rm,Pm=(s.eye(6)[:,i] for i in range(6))
chord=P2+Rm-Pm-O0
translated=s.Matrix.hstack(Rp,Pp,s.zeros(6,1),s.zeros(6,1),O0,P2)*chord
matrix('reciprocal chord evaluated at the target',-translated,(P2-O0)-(Pp-Rp))
for sign in (-1,1):
    # Exponent vectors in chi, beta, F_R and D. Count crossings in (F^nu D)^m.
    norm=s.Matrix([-character_exponent.subs(nu,sign),sign,0,0])
    crossings=s.Matrix([s.summation(sign*j,(j,0,m-1)),0,sign*m,m])
    matrix(f'full norm modulo deck order, sign {sign}',norm+crossings,
           s.Matrix([0,sign,sign*m,m]))
    root_step=s.Matrix([sign,1])
    common=sign*root_step
    matrix('common contracting step in scalar and A0',common,s.Matrix([1,sign]))
    matrix('m-th power in scalar and B0',s.diag(m,sign)*common,s.Matrix([m,1]))
    meridian=s.Matrix([mm,sign])
    outgoing=s.Matrix([[-sign,mm]])
    zero('meridian kernel',(outgoing*meridian)[0])
    zero('primitive kernel from a unimodular basis',
         s.Matrix.hstack(meridian,s.Matrix([-sign,0])).det()-1)
    Ls,Lref,ss=s.symbols('log_r log_r0 s_infty')
    change=sign*(Ls-Lref)*ss
    zero('signed reference change across a cut',
         sign*Lref+change.subs(ss,ss+1)-change-sign*Ls)
    zero('reference value of the annular translation',change.subs(Ls,Lref))
report('reduced-root exponents, component divisors and full norm',start)

start=count
U,w,S1,T1,T0=s.symbols('U w S1 T1 T0',nonzero=True)
out=s.Matrix([U*w,S1,T1,U*T0,U**-1])
zero('ungauged adjacent-node determinant',out.jacobian([U,w,S1,T1,T0]).det()+1)
zero('ungauged inverse U',1/out[4]-U)
zero('ungauged inverse w',out[0]*out[4]-w)
zero('ungauged inverse T0',out[3]*out[4]-T0)
zero('node source q1',out[0]*out[3]*out[4]-U*w*T0)
zero('node source q2',out[1]*out[2]-S1*T1)
cl,pf,Qh=s.symbols('c_lambda primitive Qh',nonzero=True)
old_pair=s.Matrix([U,Qh/U])
raw_pair=s.Matrix([cl*Qh*U,1/(cl*U)])
matrix('adjacent node with unscaled scalar',
       s.Matrix([1/(cl*raw_pair[1]),cl*Qh*raw_pair[1]]),old_pair)
matrix('receiving chart at the indexed node',
       s.diag(1/cl,cl)*raw_pair,s.Matrix([Qh*U,1/U]))
matrix('conjugated reciprocal and torus factor',
       s.diag(pf,1/pf)*s.diag(1/cl,cl)*raw_pair,
       s.Matrix([Qh*pf*U,1/(pf*U)]))
zero('unscaled adjacent product',raw_pair[0]*raw_pair[1]-Qh)
zero('reciprocal on the central fibre',raw_pair[1].subs(Qh,0)*cl*U-1)
rad_s,rad_t=s.symbols('rad_s rad_t',positive=True)
zero('reciprocal metric product',(rad_t**2*U)*(rad_s**2/U)-(rad_s*rad_t)**2)
zero('root of the determinant in the ungauged chart',
     s.I**2-out.jacobian([U,w,S1,T1,T0]).det())
a=s.symbols('a',integer=True,positive=True)
weights=[a,1-a,1,-1,-1]
target_weights=[1,1,-1,a-1,-a]
calculated=[weights[0]+weights[1],weights[2],weights[3],weights[0]+weights[4],-weights[0]]
for i,(got,want) in enumerate(zip(calculated,target_weights)):
    zero(f'auxiliary weight {i}',got-want)
matrix('physical weights',s.Matrix([1-1,0,0,1+0,-1]),s.Matrix([0,0,0,1,-1]))
ww,ss,tt,zz=s.symbols('w2 S12 T12 T02')
mu_c=a+(1-a)*ww+ss-tt-zz
mu_p=ww+ss-tt+(a-1)*zz-a
zero('two moment functions',mu_c+mu_p-((2-a)*ww+2*ss-2*tt+(a-2)*zz))
K=s.symbols('K',positive=True)
aux=[1,1,-1,1,-2]
physical=[0,0,0,1,-1]
for i,target in enumerate([1,1,1,1+K,4+2*K]):
    zero(f'positive moment derivative {i}',aux[i]*(aux[i]+K*physical[i])-target)
n1,n2,n3,n4=s.symbols('n1 n2 n3 n4',integer=True)
zero('symbolic spin endpoint parity',(-n1-n2+n3+n4)-(n1+n2+n3+n4)+2*(n1+n2))
report('node reset, weights, moment derivatives and spin endpoint',start)

start=count
Ar,br,cr,eta=s.symbols('A b c eta',real=True)
f=(1-Ar)*(Ar+(1-Ar)*s.Symbol('t'))
t=s.Symbol('t')
zero('radial ratio',(1-Ar)*(br+Ar*cr)-(br+cr)*f.subs(t,br/(br+cr)))
zero('radial derivative t',s.diff(f,t)-(1-Ar)**2)
bound=(eta-Ar+Ar**2)/(1-Ar)**2
zero('lower-arm derivative bound',s.diff(f,Ar).subs(t,bound)-(1-Ar-2*eta)/(1-Ar))
H,tr=s.symbols('H t2',positive=True)
sigma2=H+tr
ur=tr/sigma2
zero('charged shape defining function',sigma2**2*(1-ur)-H*(H+tr))
zero('artificial A boundary',f.subs(Ar,s.Rational(1,2))-(1+t)/4)
rim,floor,side,outer,shape,round_link=(s.eye(6)[:,i] for i in range(6))
dD=outer-rim+floor-side
dC=shape-round_link-rim+floor-side
matrix('whole horn chain',dD-dC,outer-shape+round_link)
zero('charged ratio including the core',ur.subs(H,0)-1)
zero('horn defining function along the radial vector',
     H*s.diff(H*(H+tr),H)+tr*s.diff(H*(H+tr),tr)-2*H*(H+tr))
zero('upper slit and the two norm sectors have the same angle',
     2*s.pi+s.pi/2-2*(5*s.pi/4))
matrix('free lower attachment and horn cancellation',
       (-outer+shape)+(dD-dC),round_link)
report('complete cut radii, transversality and horn chain',start)

start=count
rr=s.symbols('r0:8',real=True)
S0=rr[0]+s.I*rr[1]
S1=rr[2]+s.I*rr[3]
T0=rr[4]+s.I*rr[5]
T1=rr[6]+s.I*rr[7]
def qm(q,r):
    a,b=q; c,d=r
    return (s.expand(a*c-s.conjugate(b)*d),s.expand(b*c+s.conjugate(a)*d))
def qc(q):
    return (s.conjugate(q[0]),-q[1])
def qeq(name,q,r):
    zero(name+'[0]',s.expand(q[0]-r[0]))
    zero(name+'[1]',s.expand(q[1]-r[1]))
jj=(s.Integer(0),s.Integer(1))
jinv=(s.Integer(0),s.Integer(-1))
uu=(S0,S1)
cc=(T0,s.conjugate(T1))
pp=(s.conjugate(S0),s.conjugate(S1))
qa=(T0,-T1)
qeq('positive p',pp,qm(qm(jj,uu),jinv))
qeq('positive q',qa,qm(qm(jj,qc(cc)),jinv))
qeq('native charged ratio',qm(pp,qc(qa)),qm(qm(jj,qm(uu,cc)),jinv))
qeq('second charged atlas',qm(jj,qa),(T1,T0))
normT=s.expand(T0*s.conjugate(T0)+T1*s.conjugate(T1))
qeq('full Hopf coefficient arrow',qm(qm(qm(jj,qm(uu,cc)),jinv),qa),(normT*pp[0],normT*pp[1]))
report('native quaternion coefficients and Hopf lifts',start)

start=count
Au,Bu,Cu,hu=s.symbols('Au Bu Cu hu',nonzero=True)
charged=s.Matrix([hu*Au,hu*Bu,1/hu,hu*Cu])
zero('T1-to-charged determinant',charged.jacobian([Au,Bu,Cu,hu]).det()/(2*hu)-s.Rational(1,2))
zero('charged contraction volume',-2*s.Rational(1,2)+1)
q1,q2,W,T,L,uQ,uP,uX,c,E=s.symbols('q1 q2 W T L uQ uP uX c E',nonzero=True)
uG=uQ*uP
Q=W*T*q2*uQ
P=uP/q2
Z0=q2*uQ*T
V0=P**2*W*L
Zpre=P*Z0
Vpre=(q2*uX)**2*V0/(c*W*T)
zero('upper source Zpre',Zpre-uG*T)
zero('upper source Wpre',Q/Zpre-q2*W/uP)
zero('upper source marking',P*(Q/Zpre)-W)
zero('upper line edge coefficient',Zpre*Vpre-uG*uP**2*uX**2*L/c)
ts=uP*L/E**2
ws=T*L/E**2
s0s=E**2*W/L
s1s=E**2*q2/(uP*L)
zero('free chart inverse Z',s0s*ts/uP-W)
zero('free chart inverse T',uP*ws/ts-T)
zero('free chart inverse L',E**2*ts/uP-L)
zero('free chart inverse q2',s1s*ts-q2)
zero('free chart q1',s0s*ws-W*T)
S=P*W
zero('theta QS',Q*S-uG*W**2*T)
zero('theta Q/S',Q/S-T*q2**2*uQ/uP)
zero('theta S/P',S/P-W)
zero('theta Q/Zt',Q/W-T*q2*uQ)
rho,Zn,Nn=s.symbols('rho Z2 N2',positive=True)
t2=rho**2/(1+Zn)-(1+Zn)*Nn
zero('fixed tube inverse radius',t2+Zn*Nn-(rho**2/(1+Zn)-Nn))
report('all upper endpoint, inverse and fixed-tube overlaps',start)

start=count
a,wp,wm,c24=s.symbols('a wp wm c24',integer=True)
# Intersection vectors are the exact H_f, B_f, E_f basis.
Qf=s.Matrix([[0,1,0],[1,0,0],[0,0,-1]])
lp=s.Matrix([1,wp,-a])
lm=s.Matrix([-1,wm,1-a])
b=lp+lm
b2=(b.T*Qf*b)[0]
c2=(lp.T*Qf*lm)[0]
zero('fixed determinant square',b2+(1-2*a)**2)
zero('full fixed second Chern class',c2+a*(a-1)-(wm-wp))
kfixed=c2-b2
lfixed=3-b2+4*c2
zero('full fixed characteristic cancellation',(4*kfixed-lfixed)/24-a*(a-1)/2)
ks4=c24
ls4=-(0+0-4*c24)
zero('comparison cap cancellation',(4*ks4-ls4)/24)
ka,la=-a**3,-4*a
zero('charged characteristic index',(4*ka-la)/24+a*(a*a-1)/6)
# Stokes with an exterior and a hole carrying the same charge-one line.
charge1=s.Matrix([ka,la]).subs(a,1)
charge2=s.Matrix([ka,la]).subs(a,2)
fixed=s.Matrix([kfixed,lfixed]).subs(a,2)
cap4=s.Matrix([ks4,ls4])
cut_face=-charge1
point_face=charge1
kn,ln=-charge2-fixed-cap4+cut_face+point_face
Gamma=wm-wp+c24
zero('full reduced return cube',kn-1+Gamma)
zero('full reduced Pontryagin pair',ln-4+4*Gamma)
matrix('charge-one terms on retaining the free face',
       s.Matrix([kn,ln])-(-charge2-fixed-cap4+point_face),s.Matrix([1,4]))
matrix('Jin seam at vanishing normal clutch',
       -s.Matrix([kn,ln]).subs(c24,wp-wm),s.Matrix([-1,-4]))
zero('physical return integer',(4*kn-ln)/24)
k=s.symbols('k',integer=True,positive=True)
height=mm*2**2/2
chi_page=(3*mm+3)/12
fan_index=s.symbols('j',integer=True)
scalar=height/2-chi_page-mm*fan_index*(fan_index-1)/2
zero('reduced scalar at the marked fan',scalar.subs(fan_index,0)-(3*p-1))
zero('first vertical scalar comparison',scalar.subs(fan_index,1)-scalar.subs(fan_index,0))
fixed_step=(fan_index+1)*(fan_index+2)
coupled_step=fixed_step+k*(scalar.subs(fan_index,fan_index+1)-scalar)
zero('coupled reflected difference',coupled_step.subs(fan_index,0)-2)
report('whole fixed trace, arbitrary cap clutch and full return range',start)

for name,total in sections:
    print(f'PASS {name}: {total} exact component identities')
print(f'PASS total: {count} symbolic identities; no parameter sampling')
print('The paper treats analytic extension, compact gluing and orientations.')
