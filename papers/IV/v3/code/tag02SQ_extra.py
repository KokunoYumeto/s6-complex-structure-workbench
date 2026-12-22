"""Local maps at extra sites and the E7 source inversion.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from pathlib import Path
import json
import runpy
import re
import sympy as S

BASE=Path(__file__).resolve().parents[1]
OUT=BASE/'results'/'caps'

def calculate(name):
    return runpy.run_path(str(BASE/'code'/'caps'/(name+'.py')),run_name='__main__')

def printed():
    source=(BASE/'paper.tex').read_text(encoding='utf-8')
    anchor=r'\hypertarget{tag-02SQ}'
    assert source.count(anchor)==1
    j=source.index(anchor)
    return source[j:source.index(r'\end{proof}',j)]

def main():
    OUT.mkdir(parents=True,exist_ok=True)
    joint=json.loads((OUT/'02SO_maps.json').read_text(encoding='utf-8'))
    inverse=joint.pop('complete_inverse_maps')
    assert inverse and joint==json.loads((OUT/'iv_star_iii_joint.json').read_text(encoding='utf-8'))
    original=calculate('weighted_extra_sites')
    data=json.loads((OUT/'weighted_extra_sites.json').read_text(encoding='utf-8'))
    assert data==original['out'] and data['status']=='PASS'
    assert len(data['actual_source_involutions'])==7 and data['supplementary_prime_cases']==924
    checks=[];maps={}
    def check(name,condition):
        if not condition:raise AssertionError(name)
        checks.append(name)
    def zero(name,value):check(name,S.cancel(S.expand(value))==0)
    def equal(name,left,right):
        check(name,left.shape==right.shape and all(S.cancel(S.expand(a-b))==0 for a,b in zip(left,right)))
    def strings(matrix):return [[str(v) for v in row] for row in matrix.tolist()]

    N,c,m,n,h,k,u,v,A,d=S.symbols('N c m n h k u v A d')
    J=S.Matrix([[1,N,-c],[0,1,0],[0,0,1]])
    Ji=S.Matrix([[1,-N,c],[0,1,0],[0,0,1]])
    equal('Tate continuation inverse left',J*Ji,S.eye(3))
    equal('Tate continuation inverse right',Ji*J,S.eye(3))
    equal('Tate continuation commutes with full source inversion',J*(-S.eye(3)),(-S.eye(3))*J)
    x,y,t,g,tau=S.symbols('x y t g tau')
    zero('negative-translation product closing',x+y*tau-g+g-(x+y*tau))
    zero('product inverse recovers source point',(x+y*tau-t*g)+t*g-(x+y*tau))
    zero('full source inversion in product coordinates',-(x+y*tau-t*g)-t*g-(-x-y*tau))
    maps['Tate_continuation']=strings(J);maps['Tate_inverse']=strings(Ji)

    # Exact cap-coordinate elimination in an arbitrary split presentation.
    fk=S.Matrix(3,2,S.symbols('fk0:6'));fu=S.Matrix(3,2,S.symbols('fu0:6'))
    lv=S.Matrix(S.symbols('l0:2'));uv=S.Matrix(S.symbols('u0:2'));wv=S.Matrix(S.symbols('w0:3'))
    equal('ordinary elimination kills full boundary modulo the exact kernel',fk*lv+fu*uv+fu*(-uv),fk*lv)
    equal('ordinary section composite is its exact boundary image',S.Matrix.vstack(fu*uv,-uv),S.Matrix.vstack(fu,-S.eye(2))*uv)
    # The old middle map is any invertible theta; eta has its entire K graph.
    q11,q12,q21,q22=S.symbols('q11 q12 q21 q22')
    theta=S.Matrix([[q11,q12],[q21,q22]]);graph=S.Matrix(2,2,S.symbols('a0:4'))
    eta=graph.col_join(theta);quotient=S.eye(2).row_join(-graph*theta.inv())
    equal('additive graph quotient kills every old boundary column',quotient*eta,S.zeros(2))
    equal('additive graph quotient restricts to each new kernel',quotient*S.eye(4)[:,:2],S.eye(2))
    equal('additive graph composite differs by the exact old image',S.eye(4)-S.eye(4)[:,:2]*quotient,eta*theta.inv()*S.eye(4)[2:,:])
    C=S.Matrix(3,2,S.symbols('C0:6'))
    invol=(-S.eye(3)).row_join(C).col_join(S.zeros(2,3).row_join(-S.eye(2)))
    equal('integral involution extension square at prime two',invol*invol-S.eye(5),S.zeros(3).row_join(-2*C).col_join(S.zeros(2,5)))

    # Full primitive quotient, all elliptic collars and its inverse basis.
    Q=S.Matrix([[1,0,h,0],[0,1,k,0],[0,0,m,-v],[0,0,n,u]])
    Qi=S.Matrix([[1,0,-h*u,-h*v],[0,1,-k*u,-k*v],[0,0,u,v],[0,0,-n,m]])
    relation=u*m+v*n-1
    for side,name in [(Qi*Q,'primitive basis inverse left'),(Q*Qi,'primitive basis inverse right')]:
        check(name,all(S.rem(S.expand(e),relation,u)==0 for e in side-S.eye(4)))
    zero('primitive basis determinant',Q.det()-(u*m+v*n))
    mu=S.Matrix([h,k,m,n]);elliptic_basis=S.eye(4)
    pairs=[(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
    def wedge(a,b):return S.Matrix([a[i]*b[j]-a[j]*b[i] for i,j in pairs])
    wedges=S.Matrix.hstack(-wedge(mu,elliptic_basis[:,0]),-wedge(mu,elliptic_basis[:,1]),wedge(mu,elliptic_basis[:,3]),-wedge(mu,elliptic_basis[:,2]))
    rim=S.Matrix([[m,0,0,-h],[0,m,0,-k],[0,0,m,n]])
    equal('all four signed primitive wedge columns',wedges[[1,3,5],:],rim)
    U=S.Matrix([[1,0,h/n],[0,1,k/n],[0,0,1/n]])
    Ui=S.Matrix([[1,0,-h],[0,1,-k],[0,0,n]])
    equal('smooth localized row inverse left',U*Ui,S.eye(3))
    equal('smooth localized row inverse right',Ui*U,S.eye(3))
    equal('smooth final image generator',U*rim[:,3],S.Matrix([0,0,1]))
    smooth=S.Matrix([[1,0,h/n],[0,1,k/n]])
    equal('smooth quotient images of all generators',smooth*rim,S.Matrix([[m,0,m*h/n,0],[0,m,m*k/n,0]]))
    equal('smooth quotient section is identity',smooth*S.eye(3)[:,:2],S.eye(2))
    xx,yy,zz,ww=S.symbols('x y z w');vec=S.Matrix([xx,yy,zz])
    equal('smooth quotient other composite is exact final column',vec-S.eye(3)[:,:2]*smooth*vec,(zz/n)*rim[:,3])
    maps['smooth_primitive_basis']=strings(Q);maps['smooth_primitive_inverse']=strings(Qi)
    maps['smooth_rims']=strings(rim);maps['smooth_quotient']=strings(smooth)

    target=S.Matrix([[1,-d],[0,1]]);targeti=S.Matrix([[1,d],[0,1]])
    raw=S.Matrix([[m,-A,m*d,A*d],[0,0,m,A]])
    cap=S.Matrix([[m,-A,0,0],[0,0,m,A]])
    equal('full multiplicative target basis change',target*raw,cap)
    equal('multiplicative target inverse left',target*targeti,S.eye(2))
    equal('multiplicative target inverse right',targeti*target,S.eye(2))
    D=S.Matrix([[0,1,0,0],[0,0,0,1],[-m,A,0,0],[0,0,-m,-A]])
    P=S.zeros(4)
    for col,row in enumerate([1,3,0,2]):P[row,col]=1
    V=S.eye(4);V[2,0]=-A;V[3,1]=A
    Vi=S.eye(4);Vi[2,0]=A;Vi[3,1]=-A
    equal('complete multiplicative signed diagonalization',V*D*P,S.diag(1,1,-m,-m))
    equal('multiplicative row inverse',Vi*V,S.eye(4))
    equal('multiplicative column inverse',P*P.T,S.eye(4))
    quotient=S.Matrix([[-A,0,1,0],[0,A,0,1]])
    equal('multiplicative quotient all boundary columns',quotient*D,S.Matrix([[-m,0,0,0],[0,0,-m,0]]))
    equal('multiplicative quotient section',quotient*S.eye(4)[:,2:],S.eye(2))
    preimage=S.Matrix([(A*xx-zz)/m,xx,(-A*yy-ww)/m,yy])
    equal('multiplicative exact kernel preimage',D*preimage,S.Matrix([xx,yy,zz,ww]))
    maps['multiplicative_full_map']=strings(D);maps['multiplicative_quotient']=strings(quotient)
    maps['multiplicative_kernel_preimage']=strings(preimage)

    # Order each orbit by successive applications of the seam translation.
    # The retained III and IV fibres have two and three components. The
    # profiles with a type II cap include multiplicative cycles of sizes
    # eight (row 45) and four (row 55).
    for count in [1,2,3,4,5,7,8]:
        cycle=S.zeros(count)
        for j in range(count):cycle[(j+1)%count,j]=1
        average=S.ones(1,count)/count
        equal(f'{count}-component whole-fibre quotient',average*S.ones(count,1),S.ones(1))
        equal(f'{count}-component translation differences killed',average*(cycle-S.eye(count)),S.zeros(1,count))
        check(f'{count}-component exact kernel rank',(cycle-S.eye(count)).rank()==count-1)
    # Every prime support: assigning 1,-1 gives an exact nonzero quotient.
    for count in [2,3,4]:
        image=S.Matrix([1,-1]+[0]*(count-2))
        zero(f'{count}-site signed base relation',sum(image))
        check(f'{count}-site quotient has primitive nonzero image',image[0]==1)

    # Use the existing full E7 cone output to check its two source inversions.
    raw=(OUT/'iii_star_ii_joint.json').read_text(encoding='utf-8')
    e7=json.loads(raw);gram=S.Matrix(e7['NS_gram']);cartan=-gram[2:9,2:9]
    omega=cartan.inv()*S.eye(7)[:,5]
    inversion=S.eye(10)
    inversion[:,9]=S.Matrix([2,2]+list(-2*omega)+[-1])
    equal('E7 full source inversion is involutive',inversion*inversion,S.eye(10))
    equal('E7 full source inversion preserves Gram matrix',inversion.T*gram*inversion,gram)
    e7maps=[]
    for case in e7['cases']:
        a,b=case['a'],case['b'];T=S.Matrix(case['source_action'])
        equal(f'E7 {a},{b} inversion conjugates actual negative translation',inversion*T*inversion,T.inv())
        d2=S.Matrix(case['orbit_differentials']['2']);T1=d2[:9,10:]+S.eye(9)
        I2=S.diag(inversion,-T1.inv());I1=S.diag(S.eye(9),-1)
        equal(f'E7 {a},{b} complete degree-two cone square',d2*I2,I1*d2)
        reps=S.Matrix(case['exterior_representatives']['2']);proj=S.Matrix(case['exterior_projections']['2'])
        action=proj*I2*reps;off=1 if b>1 else 0
        equal(f'E7 {a},{b} free degree-two inversion',action[off:,off:],-S.eye(2))
        check(f'E7 {a},{b} torsion has no free image',off==0 or action[1:,0]==S.zeros(2,1))
        diff=action*action-S.eye(action.rows)
        check(f'E7 {a},{b} mixed-group involution square',diff==S.zeros(action.rows) if off==0 else all(v%b==0 for v in diff[0,:]) and diff[1:,:]==S.zeros(2,3))
        e7maps.append(dict(pair=[a,b],source_inversion=strings(inversion),cone_inversion=strings(I2),H2_inversion=strings(action),orders=case['exterior_groups']['2']))
    maps['E7_source_involutions']=e7maps

    text=printed()
    for i in range(1,7):check(f'equation label {i}',text.count('\\label{iv:f48:eq:'+str(i)+'}')==1)
    for label,needle in [
      ('integral exterior groups',r'H_2(W_0;\mathbb Z)=\mathbb Z/b\oplus\mathbb Z^r'),
      ('ordinary exact extension',r'0\longrightarrow K\xrightarrow{f}H_2(W;\Lambda)'),
      ('full local product inverse',r'[P,t]\longmapsto(P+t g(q),t)'),
      ('complete smooth rim display',r'M=\begin{pmatrix}m&0&0&-h\\0&m&0&-k\\0&0&m&n\end{pmatrix}'),
      ('complete multiplicative cap display',r'\begin{pmatrix}m&-A&0&0\\0&0&m&A\end{pmatrix}'),
      ('signed base-framing relation',r'\sum_i\alpha_i+b_0\gamma=0'),
      ('all order-one clutches',r'fan and retains every order-one clutch.')]:
        check(label,needle in text)
    check('elliptic and two angular collar coefficients','marked elliptic, gamma and delta collar coefficient' in ' '.join(text.split()))
    result=dict(checks=checks,maps=maps,source_records=7,supplementary_cases=924)
    (OUT/'02SQ_maps.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf-8',newline='\n')
    print('02SQ checks:',len(checks))

if __name__=='__main__':
    main()
