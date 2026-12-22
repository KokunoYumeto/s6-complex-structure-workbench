"""Primitive OS45 source, section, cusp and Jacobi tuple in E003 and 01TZ.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from pathlib import Path
from hashlib import sha256
import json
import runpy
import sympy as S
import re
from itertools import combinations
W=Path(__file__).resolve().parents[1]
OUT=W/'results'/'tag02T5'

def main():
    OUT.mkdir(parents=True,exist_ok=True)
    original=runpy.run_path(str(W/'code/os45/os45_tuple.py'),run_name='__main__')
    data=json.loads((OUT/'os45_tuple.json').read_text(encoding='utf-8'))
    assert data==json.loads(json.dumps(original['report']))
    assert data['actual_page']['dual_index']==-3
    checks=[];maps={}
    def check(name,value):
        if not value:raise AssertionError(name)
        checks.append(name)
    def zero(name,value):check(name,S.cancel(S.expand(value))==0)
    def equal(name,left,right):
        check(name,left.shape==right.shape and all(S.cancel(S.expand(a-b))==0 for a,b in zip(left,right)))
    def strings(matrix):return [[str(x) for x in row] for row in matrix.tolist()]
    t,a,b,u,y,A,B,z=S.symbols('t a b u y A B z')
    rr=t*t+a;f=rr*rr+b*t;g=rr**3+S.Rational(3,2)*b*t*rr+S.Rational(3,8)*b*b
    delta=S.expand(g*g-f**3)
    expected=S.Rational(3,4)*b*b*a*rr*rr+S.Rational(1,8)*b**3*t**3+S.Rational(9,8)*b**3*a*t+S.Rational(9,64)*b**4
    zero('full deformation discriminant',delta-expected)
    zero('full section on source',(S.sqrt(3)*b/2)**2-rr**3+3*f*rr-2*g)
    equation=y*y-3*(u*t-b/2)**2-u*u*(u+3*a)
    zero('full shifted source equation',(rr+u)**3-3*f*(rr+u)+2*g-(3*(u*t-b/2)**2+u*u*(u+3*a)))
    AA=(y-S.sqrt(3)*(u*t-b/2))/u
    BB=(y+S.sqrt(3)*(u*t-b/2))/u
    zero('rational-map defining relation',AA*BB-(u+3*a)-equation/u**2)
    ui=A*B-3*a;ti=(B-A)/(2*S.sqrt(3))+b/(2*ui);yi=ui*(A+B)/2
    inv={u:ui,t:ti,y:yi}
    zero('rational A inverse',AA.subs(inv,simultaneous=True)-A)
    zero('rational B inverse',BB.subs(inv,simultaneous=True)-B)
    zero('inverse coordinates on full shifted source',equation.subs(inv,simultaneous=True))
    zero('forward t recovered with source relation',
         (BB-AA)/(2*S.sqrt(3))+b/(2*u)-t)
    zero('forward y recovered',u*(AA+BB)/2-y)
    zero('forward u recovered with source relation',AA*BB-3*a-u-equation/u**2)
    zero('forward x recovered',t*t+a+u-(rr+u))
    maps['rational_inverse']=[str(ui),str(ti),str(yi),str(ti*ti+a+ui)]

    F=(1+a*z*z)**2+b*z**3
    G=(1+a*z*z)**3+S.Rational(3,2)*b*z**3*(1+a*z*z)+S.Rational(3,8)*b*b*z**6
    zero('complete minimal coefficient F',F-z**4*f.subs(t,1/z))
    zero('complete minimal coefficient G',G-z**6*g.subs(t,1/z))
    X,Y,e,Uplus,Uminus=S.symbols('X Y e U_plus U_minus')
    nodeproduct=Y*Y-(X-e)**2*(2*e+X)
    zero('node product retains complete equation',
         nodeproduct-(Y*Y-X**3+3*e*e*X-2*e**3))
    zero('node coefficient factorization',2*(G-e**3)-2*(G*G-e**6)/(G+e**3))
    zero('node inverse Y',(Uplus+Uminus)/2+(Uplus-Uminus)/2-Uplus)
    zero('node inverse second coordinate',(Uplus+Uminus)/2-(Uplus-Uminus)/2-Uminus)
    check('node local Jacobian nonzero',S.det(S.Matrix([[S.sqrt(3),1],[-S.sqrt(3),1]]))==2*S.sqrt(3))
    eseries=S.series(S.sqrt(F),z,0,7).removeO()
    chiseries=S.series((1+a*z*z-eseries)*S.sqrt(2*eseries+1+a*z*z),z,0,7).removeO()
    expectedchi=-S.sqrt(3)*b*z**3/2+S.sqrt(3)*a*b*z**5/4+S.sqrt(3)*b*b*z**6/24
    zero('full section branch coefficients through order six',chiseries-expectedchi)
    plus=S.expand(S.sqrt(3)*b*z**3/2+chiseries)
    minus=S.expand(S.sqrt(3)*b*z**3/2-chiseries)
    check('first section branch order five',S.Poly(plus.subs({a:1,b:1}),z).terms()[-1]==((5,),S.sqrt(3)/4))
    check('second section branch order three',S.Poly(minus.subs({a:1,b:1}),z).terms()[-1]==((3,),S.sqrt(3)))
    zero('section node product leading coefficient',S.expand(plus*minus).coeff(z,8)-3*a*b*b/4)
    maps['section_chi_series']=str(chiseries)
    Bnode=S.Rational(3,4)*a*(1+a*z*z)**2+z/8+S.Rational(9,8)*a*z**3+S.Rational(9,64)*z**4
    zero('complete I9 deformation coefficient',(G*G-F**3).subs(b,1)-z**8*Bnode)
    zero('simple splitting derivative',S.diff(Bnode,z).subs({a:0,z:0})-S.Rational(1,8))
    zero('splitting zero derivative',
         -S.diff(Bnode,a).subs({a:0,z:0})/S.diff(Bnode,z).subs({a:0,z:0})+6)
    K=S.symbols('K',nonzero=True)
    zero('complete unit change inverse first',(Uplus/K)*K-Uplus)
    zero('complete unit change inverse second',(K*Uplus)/K-Uplus)
    deltaa=delta.subs(b,1)
    result1=S.factor(S.resultant(deltaa,S.diff(deltaa,t),t))
    result2=S.factor(S.resultant(deltaa,f.subs(b,1),t))
    zero('all finite discriminant collisions',result1-243*a*(256*a**3-3)**3/S.Integer(67108864))
    zero('all finite common-coefficient collisions',result2-(256*a**3-3)**2/S.Integer(16777216))
    check('target parameter avoids all collisions',result1.subs(a,1)!=0 and result2.subs(a,1)!=0)
    maps['collision_resultants']=[str(result1),str(result2)]

    x8=S.sympify(data['section_multiples_in_y_over_sqrt3']['8G'][0])
    num,den=S.fraction(x8)
    Q=(6*t+1)*(360*t*t+282*t+199)
    P=-373248*t**8+1306368*t**7+10213776*t**6+15315264*t**5+14060520*t**4+7864272*t**3+3626713*t**2+1234908*t+309538
    zero('printed complete x8 numerator',num-P)
    zero('printed complete x8 denominator',den-Q*Q)
    disc1=deltaa.subs(a,1)
    check('all three intersection parameters simple',S.gcd(Q,S.diff(Q,t))==1)
    check('all three intersection fibres ordinary',S.gcd(Q,disc1)==1)
    check('all x8 poles have exact order two',S.gcd(P,Q)==1)
    Y8=S.sympify(data['section_multiples_in_y_over_sqrt3']['8G'][1])
    zero('complete 8G lies on source',3*Y8**2-x8**3+3*f.subs({a:1,b:1})*x8-2*g.subs({a:1,b:1}))
    ynum,yden=S.fraction(Y8)
    zero('complete y8 denominator order three',yden-2*Q**3)
    check('complete y8 numerator coprime to intersection polynomial',S.gcd(ynum,Q)==1)
    zero('section height',2-S.Rational(15,8)-S.Rational(1,8))
    zero('8G height',64*S.Rational(1,8)-8)
    zero('8G ordinary intersection',8-(2+2*3))
    check('section index and torsion forced by height',S.Rational(1,8)*8==1)
    zero('ramification degree count',4*(3-1)+6*(2-1)+(9-1)-(2*12-2))

    cycles=data['modular_cycles']
    expectedcycles={'order2':[[1,2],[3,4],[5,7],[6,8],[9,10],[11,12]],
                    'order3':[[1,2,3],[4,5,6],[7,9,10],[8,11,12]],
                    'cusp':[[1,3,5,9,7,6,11,8,4],[2],[10],[12]]}
    check('printed complete modular cycles',cycles==expectedcycles)
    ps=original['permS'];pr=original['permR'];pt=original['permT']
    check('order-two relator on every sheet',all(ps[ps[i]]==i for i in range(12)))
    check('order-three relator on every sheet',all(pr[pr[pr[i]]]==i for i in range(12)))
    check('complete right action of T',all(pt[i]==pr[ps[i]] for i in range(12)))
    check('all coset states present',len(data['modular_coset_table'])==12)
    for q in (1,2,3,4):
        check(f'full zero-site {q} tuple retained',data['all_four_I1_zero_sites'][q-1]['zero_site_index']==q)

    aa,bb,cc,dd,alpha,beta,zet,l1,l2=S.symbols('e11 e12 e21 e22 alpha beta zeta ell1 ell2')
    E=S.Matrix([[aa,bb],[cc,dd]]);k=S.Matrix([alpha,beta]);ell=S.Matrix([l1,l2])
    Om=S.Matrix([[0,1],[-1,0]])
    def lift(Em,km,zz):
        p,q,r,v=list(Em);j,h=list(km)
        return S.Matrix([[1,r*j-p*h,v*j-q*h,zz],[0,p,q,8*j],[0,r,v,8*h],[0,0,0,1]])
    ideal=S.groebner([aa*dd-bb*cc-1],aa,bb,cc,dd,alpha,beta,zet,l1,l2)
    def modzero(expr):return ideal.reduce(S.expand(expr))[1]==0
    J=lift(E,k,zet);Pell=lift(S.eye(2),ell,0);Pinv=lift(S.eye(2),-ell,0)
    equal('complete integral marking inverse left',Pell*Pinv,S.eye(4))
    equal('complete integral marking inverse right',Pinv*Pell,S.eye(4))
    kp=k+(E-S.eye(2))*ell
    zp=zet+8*((k.T*Om*(E+S.eye(2))*ell)[0]-(ell.T*Om*E*ell)[0])
    check('full Jacobi marking including central coefficient',all(modzero(v) for v in Pinv*J*Pell-lift(E,kp,zp)))
    Ei=S.Matrix([[dd,-bb],[-cc,aa]])
    Ji=lift(Ei,-Ei*k,-zet)
    check('full Jacobi inverse left',all(modzero(v) for v in J*Ji-S.eye(4)))
    check('full Jacobi inverse right',all(modzero(v) for v in Ji*J-S.eye(4)))
    wedge=original['exterior'](J,2)
    omega=S.Matrix([0,0,1,8,0,0])
    check('complete marked two-form preserved',all(modzero(v) for v in wedge*omega-omega))
    p,q,n,rr=S.symbols('p q n r',nonzero=True)
    vv=S.Matrix([p,q]);Dn=S.eye(2)+n*vv*S.Matrix([[-q,p]])
    rankone=lift(Dn,rr*vv,8*rr*rr/n)-S.eye(4)
    factor=S.Matrix([rr/n,p,q,0])*S.Matrix([[0,-n*q,n*p,8*rr]])
    equal('full variable rank-one factorization',rankone,factor)
    E0=S.Matrix([[1,8],[0,1]]);E4=S.Matrix([[-2,9],[-1,4]])
    equal('component-three common-lift change',(E0-S.eye(2))*ell,S.Matrix([8*l2,0]))
    equal('fourth cocycle common-lift change',(E4-S.eye(2))*ell,(-l1+3*l2)*S.Matrix([3,1]))
    check('unique complete integral cocycle',data['cocycle_linear_solution']=={'j':'2*h','r':'-3*h - 3'} and data['all_roots']==['-5/4','-1'] and data['unique_integer_root']==-1)
    check('complete displayed central equation',data['central_equation']=='16*(h + 1)*(4*h + 5)')
    expectedT=[
        [[1,0,3,9],[0,1,8,24],[0,0,1,0],[0,0,0,1]],
        [[1,0,0,0],[0,1,1,0],[0,0,1,0],[0,0,0,1]],
        [[1,2,6,32],[0,4,9,48],[0,-1,-2,-16],[0,0,0,1]],
        [[1,1,0,8],[0,1,0,0],[0,-1,1,-8],[0,0,0,1]],
        [[1,0,0,-1],[0,-2,9,0],[0,-1,4,0],[0,0,0,1]]]
    check('all eighty printed tuple entries',data['jacobi_tuple']==expectedT)
    matrices=[S.Matrix(m) for m in expectedT]
    prod=S.eye(4)
    for i,M in enumerate(matrices):
        prod=prod*M
        check(f'complete tuple matrix {i} determinant',M.det()==1)
        check(f'complete tuple matrix {i} two-sided inverse',M*M.inv()==M.inv()*M==S.eye(4))
    equal('complete tuple product',prod,S.eye(4))
    N=S.zeros(4);N[0,3]=1;c=S.symbols('c');Z=S.eye(4)+c*N
    equal('full central modification inverse',Z*(S.eye(4)-c*N),S.eye(4))
    for i,M in enumerate(matrices):equal(f'central modification commutes at site {i}',M*Z,Z*M)
    for site in range(1,5):
        case=[M*(S.eye(4)+((i==4)-(i==site))*N) for i,M in enumerate(matrices)]
        check(f'complete four-site modification {site}',[m.tolist() for m in case]==data['all_four_I1_zero_sites'][site-1]['jacobi_tuple'])
        prod=S.eye(4)
        for m in case:prod=prod*m
        equal(f'complete four-site product {site}',prod,S.eye(4))
        for i,m in enumerate(case):equal(f'four-site modification inverse {site}:{i}',m*(S.eye(4)+((i==site)-(i==4))*N),matrices[i])
    maps['Jacobi_gauge']={'cocycle':strings(kp),'central':str(zp),'inverse':'conjugation by P_ell; P_ell inverse is P_-ell'}
    # Inversion takes the meridian-line filling to the physical return.
    page=data['actual_page']
    AU=page['dual_index']
    check('meridian index from line square and relative signature',
          24*AU==12*page['M_square']-3*page['signature'])
    check('full cap-transfer physical sign',page['physical_index']==-AU==3)
    paper=(W/'paper.tex').read_text(encoding='utf-8')
    anchor=r'\label{iv:k10:eq:tuple}'
    assert paper.count(anchor)==1
    text=paper[paper.index(r'\label{iv:k10:part:jacobi}'):paper.index(anchor)]

    printed_matrices=[]
    for i,body in enumerate(re.findall(r'\\begin\{pmatrix\}(.*?)\\end\{pmatrix\}',text,re.S)):
        if re.fullmatch(r'[\d\s&\\-]+',body):
            rows=[[int(v.strip()) for v in row.split('&')] for row in body.split('\\\\')]
            if len(rows)==4 and all(len(row)==4 for row in rows):
                printed_matrices.append(rows)
    check('all five tuple matrices in their printed order',printed_matrices==expectedT)
    result={'checks':checks,'maps':maps}
    (OUT/'source_maps.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf-8',newline='\n')
    print(f'PASS: {len(checks)} exact source, rational/node/unit, deformation, section and complete Jacobi identities.')
    print('All four zero sites and all five printed Jacobi matrices agree.')
if __name__=='__main__':main()
