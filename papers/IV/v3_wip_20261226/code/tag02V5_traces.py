"""Laurent exponents, source traces, inverse coordinates and both recurrence domains.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
import json
import sympy as S

checks = []
j = S.symbols('j', integer=True, nonnegative=True)
h = S.symbols('h', integer=True, positive=True)
a, b, m, r, z = S.symbols('a b m r z', integer=True)
P = S.Matrix([[1, -j], [0, 1]])
R = S.Matrix([[j+1, -j], [-1, 1]])
Q0 = S.Matrix([[1, -1], [0, 1]])
Q1 = S.Matrix([[1, 0], [-1, 1]])
Q2 = S.Matrix([[1, 1], [0, 1]])


def serial(value):
    if isinstance(value, S.MatrixBase):
        return [[str(S.factor(x)) for x in row] for row in value.tolist()]
    if isinstance(value, (list, tuple)):
        return [serial(x) for x in value]
    return str(value)


def eq(group, name, lhs, rhs):
    if isinstance(lhs, S.MatrixBase) or isinstance(rhs, S.MatrixBase):
        difference = S.Matrix(lhs)-S.Matrix(rhs)
        assert all(S.cancel(x) == 0 for x in difference), (group, name, difference)
    else:
        assert S.cancel(lhs-rhs) == 0, (group, name, lhs, rhs)
    checks.append(dict(group=group, name=name, result='PASS', left=serial(lhs), right=serial(rhs)))


def truth(group, name, value, detail):
    assert value, (group, name, detail)
    checks.append(dict(group=group, name=name, result='PASS', detail=detail))


def local(matrix):
    e1 = S.Matrix([1, 0]); e2 = S.Matrix([0, 1])
    winding = -6*matrix.inv()*e1*e1.T*matrix
    ell = S.Matrix([winding[1,1]-winding[1,0], winding[0,0]-winding[0,1], winding[1,1]])
    x,y = matrix.inv()*e2
    w = S.Matrix([x,y,-x-y]); d = S.Matrix([-x-2*y,-2*x-y,x-y])
    I = S.Matrix([-3*w[k]+d[k]*(ell[k]+3) for k in range(3)])
    W = S.Matrix([-3*w[k]-d[k]*(ell[k]+3) for k in range(3)])
    return winding,ell,w,d,I,W


def trace(group, matrix, delta, w, I, W):
    eq(group, 'symmetric variation', matrix, matrix.T)
    for k in (1,2):
        u=S.zeros(3,1);u[k]=w[k];u[0]-=w[0]
        v=S.zeros(3,1);v[k]=I[k];v[0]-=I[0]
        eq(group, f'action prism {k}', matrix*u, v)
        eq(group, f'derivative prism {k}', w[k]*delta[k]-w[0]*delta[0], W[k]-W[0])


# Integral exponent maps prove the character and full-unit composites on
# (C^*)^2 and (C^*)^4, respectively, for every indicated integer j.
for name, matrix in [('P',P),('R',R),('Q0',Q0),('Q1',Q1),('Q2',Q2)]:
    eq('characters-periods', name+' inverse left', matrix.inv()*matrix,S.eye(2))
    eq('characters-periods', name+' inverse right', matrix*matrix.inv(),S.eye(2))
eq('characters-periods','horizontal target',P*Q0,P.subs(j,j+1))
eq('characters-periods','adjacent target',P*Q1,R)
eq('characters-periods','horizontal physical weights',P.inv()*S.Matrix([0,1]),S.Matrix([j,1]))
eq('characters-periods','adjacent physical weights',R.inv()*S.Matrix([0,1]),S.Matrix([j,j+1]))
eq('characters-periods','horizontal period label',Q0.inv()*S.Matrix([a,b]),S.Matrix([a+b,b]))
eq('characters-periods','adjacent period label',Q1.inv()*S.Matrix([a,b]),S.Matrix([a,a+b]))

E=S.Matrix([[1,0,j,0],[-j,1,-j*j,j],[0,0,1,0],[0,0,-j,1]])
Einv=S.Matrix([[1,0,-j,0],[j,1,-j*j,-j],[0,0,1,0],[0,0,j,1]])
F0=S.Matrix([[1,0,1,0],[-1,1,-1,1],[0,0,1,0],[0,0,-1,1]])
F2=S.Matrix([[1,0,-1,0],[1,1,-1,-1],[0,0,1,0],[0,0,1,1]])
F1=S.Matrix([[1,-1,0,0],[0,1,0,0],[1,-1,1,-1],[0,1,0,1]])
F1inv=S.Matrix([[1,1,0,0],[0,1,0,0],[-1,-1,1,1],[0,-1,0,1]])
eq('complete-units','P coefficient inverse left',Einv*E,S.eye(4))
eq('complete-units','P coefficient inverse right',E*Einv,S.eye(4))
eq('complete-units','horizontal coefficient inverse left',F2*F0,S.eye(4))
eq('complete-units','horizontal coefficient inverse right',F0*F2,S.eye(4))
eq('complete-units','adjacent coefficient inverse left',F1inv*F1,S.eye(4))
eq('complete-units','adjacent coefficient inverse right',F1*F1inv,S.eye(4))
eq('complete-units','full horizontal coefficient step',F0*E,E.subs(j,j+1))
eq('complete-units','horizontal winding from original units',E*S.Matrix([-6,0,0,0]),S.Matrix([-6,6*j,0,0]))
eq('complete-units','adjacent winding from original units',F1*E*S.Matrix([-6,0,0,0]),S.Matrix([-6*(j+1),6*j,-6*(j+1),6*j]))

V=S.Matrix([[0,6*(j+1),-6],[6*(j+1),18*j*(j+1),-6*j],[-6,-6*j,0]])
delta=S.Matrix([-12*(j+1),-24*j*(j+1)-12,12*j])
BP,ell,w,d,I,W=local(P)
for name,lhs,rhs in [
 ('winding',BP,S.Matrix([[-6,6*j],[0,0]])),
 ('normal exponents',ell,S.Matrix([0,-6*(j+1),0])),
 ('weights',w,S.Matrix([j,1,-j-1])),
 ('normal weight differences',d,S.Matrix([-j-2,-2*j-1,j-1])),
 ('orbit degrees',I,S.Matrix([-6*(j+1),12*j*(j+1),6*j])),
 ('derivative degrees',W,S.Matrix([6,-12*j*(j+1)-6,6]))]:eq('horizontal-traces',name,lhs,rhs)
trace('horizontal-traces',V,delta,w,I,W)
eq('horizontal-traces','initial full variation',V.subs(j,0),S.Matrix([[0,6,-6],[6,0,0],[-6,0,0]]))
eq('horizontal-traces','initial full derivative',delta.subs(j,0),S.Matrix([-12,-12,0]))
wp=w.subs(j,j+1);Ip=I.subs(j,j+1);Wp=W.subs(j,j+1)
cp=6*(j+1)*(j+2);ep=-12*(j+1)*(j+2)-6
rp=S.Matrix([1/x for x in wp])
eq('horizontal-traces','selected c inverse',wp[2]**2*0-wp[2]*Ip[2],cp)
eq('horizontal-traces','selected e inverse',wp[2]*12*(j+1)-Wp[2],ep)
eq('horizontal-traces','complete target matrix',S.diag(*[Ip[k]/wp[k] for k in range(3)])+cp*rp*rp.T,V.subs(j,j+1))
eq('horizontal-traces','complete target derivative',S.Matrix([(Wp[k]+ep)/wp[k] for k in range(3)]),delta.subs(j,j+1))

native=[(6*j,-6*(j+1)),(3*j*(j+1),-21*j*(j+1)-6),(-6*j-6,6*j)]
for k,(mu,right) in enumerate(native):
    eq('native-reset',f'P C{k} native left',-(delta[k]+V[k,k])/2-6,mu)
    eq('native-reset',f'P C{k} native right',(delta[k]-V[k,k])/2,right)
    eq('native-reset',f'P C{k} inverse variation',-mu-right-6,V[k,k])
    eq('native-reset',f'P C{k} inverse derivative',-mu+right-6,delta[k])
reset=lambda triple:S.Matrix([triple[0]+2*triple[1],-triple[1],triple[2]+triple[1]])
eq('native-reset','reset full inverse',reset(reset(S.Matrix([m,r,z]))),S.Matrix([m,r,z]))
eq('native-reset','horizontal selected target free pair',reset(S.Matrix([*native[0],z]))[:2,0],S.Matrix(native[2]).subs(j,j+1))
eq('native-reset','adjacent selected target free pair',reset(S.Matrix([*native[1],z]))[:2,0],S.Matrix([-39*j*(j+1)-12,21*j*(j+1)+6]))
eq('native-reset','physical initial index',S.Rational(4*(-6),24),-1)

BR,lr,wr,dr,Ir,Wr=local(R)
for name,lhs,rhs in [
 ('winding',BR,S.Matrix([[-6*(j+1),6*j],[-6*(j+1),6*j]])),
 ('normal exponents',lr,S.Matrix([12*j+6,-12*j-6,6*j])),
 ('weights',wr,S.Matrix([j,j+1,-2*j-1])),
 ('normal weight differences',dr,S.Matrix([-3*j-2,-3*j-1,-1])),
 ('orbit degrees',Ir,S.Matrix([-18*(j+1)*(2*j+1),18*j*(2*j+1),0])),
 ('derivative degrees',Wr,S.Matrix([36*j*j+48*j+18,-36*j*j-24*j-6,12*j+6]))]:eq('adjacent-traces',name,lhs,rhs)
X=S.Matrix([[36*(j+1)*(2*j+1),18*(2*j+1)**2,-18*(j+1)*(2*j+1)],
 [18*(2*j+1)**2,36*j*(2*j+1),-18*j*(2*j+1)],
 [-18*(j+1)*(2*j+1),-18*j*(2*j+1),18*j*(j+1)]])
eps=S.Matrix([-24*(5*j*j+6*j+2),-24*(5*j*j+4*j+1),12*(5*j*j+5*j+1)])
cr=18*j*(j+1)*(2*j+1)**2;er=-6*(2*j+1)*(10*j*j+10*j+3)
rr=S.Matrix([1/x for x in wr])
eq('adjacent-traces','selected c inverse',wr[2]**2*18*j*(j+1)-wr[2]*Ir[2],cr)
eq('adjacent-traces','selected e inverse',wr[2]*(60*j*(j+1)+12)-Wr[2],er)
eq('adjacent-traces','full matrix for j>=1',S.diag(*[Ir[k]/wr[k] for k in range(3)])+cr*rr*rr.T,X)
eq('adjacent-traces','full derivative for j>=1',S.Matrix([(Wr[k]+er)/wr[k] for k in range(3)]),eps)
trace('adjacent-traces',X,eps,wr,Ir,Wr)
rn=[(24*j*j+18*j,-96*j*j-126*j-42),
    (24*j*j+30*j+6,-96*j*j-66*j-12),(-39*j*(j+1)-12,21*j*(j+1)+6)]
for k,(mu,right) in enumerate(rn):
    eq('adjacent-traces',f'R C{k} native left j>=1',-(eps[k]+X[k,k])/2-6,mu)
    eq('adjacent-traces',f'R C{k} native right j>=1',(eps[k]-X[k,k])/2,right)
X0=S.Matrix([[a,18,-18],[18,0,0],[-18,0,0]])
eps0=S.Matrix([b,-24,12])
trace('retained-fixed-endpoint',X0,eps0,wr.subs(j,0),Ir.subs(j,0),Wr.subs(j,0))
eq('retained-fixed-endpoint','C1 native pair',S.Matrix([-(eps0[1]+X0[1,1])/2-6,(eps0[1]-X0[1,1])/2]),S.Matrix([6,-12]))
eq('retained-fixed-endpoint','C2 native pair',S.Matrix([-(eps0[2]+X0[2,2])/2-6,(eps0[2]-X0[2,2])/2]),S.Matrix([-12,6]))
truth('retained-fixed-endpoint','two retained coordinates remain free',X0.diff(a)==S.diag(1,0,0) and eps0.diff(b)==S.Matrix([1,0,0]),'Exact two-dimensional trace kernel; no limiting a,b are assigned.')

p=-1-3*j*(j+1);t=-7-24*j*(j+1)
eq('returns-ranges','P initial',p.subs(j,0),-1)
eq('returns-ranges','P recurrence',p.subs(j,j+1)-p,-6*(j+1))
eq('returns-ranges','R selected increment',t-p,-21*j*(j+1)-6)
eq('returns-ranges','P period28',p.subs(j,j+28)-p,-28*(6*j+87))
eq('returns-ranges','P reflection',p.subs(j,-1-j),p)
eq('returns-ranges','P arbitrary-period difference',(p.subs(j,j+h)-p).subs(j,1)-(p.subs(j,j+h)-p).subs(j,0),-6*h)
k=S.symbols('k',integer=True)
eq('returns-ranges','P period14k increment',p.subs(j,14*k)-p.subs(j,0),-42*k*(14*k+1))
eq('returns-ranges','R period7',t.subs(j,j+7)-t,-28*(12*j+48))
eq('returns-ranges','R arbitrary-period difference',(t.subs(j,j+h)-t).subs(j,1)-(t.subs(j,j+h)-t).subs(j,0),-48*h)
valuesP=[int(p.subs(j,k))%28 for k in range(28)]
valuesR=[int(t.subs(j,k))%28 for k in range(7)]
truth('returns-ranges','complete P image',sorted(set(valuesP))==[5,7,9,13,19,21,23,27],valuesP)
truth('returns-ranges','complete R image',valuesR==[21,1,17,13,17,1,21],valuesR)
truth('returns-ranges','P fourteen representatives cover period',all(valuesP[k]==valuesP[27-k] for k in range(14,28)),valuesP[:14])
truth('returns-ranges','least-period integer divisibilities',S.gcd(6,28)==2 and S.gcd(48,28)==4 and all(((-42*k*(14*k+1))%28==0)==(k%2==0) for k in range(2)), '28|6h implies14|h; the remaining14k increment forces evenk. 28|48h implies7|h.')

print(json.dumps(dict(result='PASS',count=len(checks),groups=sorted({x['group'] for x in checks}),
 scope='Exact Laurent exponent morphisms, displayed source-specific trace and inverse-coordinate identities, full integer polynomial recurrences and complete finite residue domains. R_j full trace inversion has domain j>=1; j=0 keeps the retained fixed-star kernel. The physical initial -1 is an independently proved input from the cited source/line/cap maps; this program checks its stated characteristic arithmetic only.',
 checks=checks),indent=2,sort_keys=True))
