"""Selected-node coordinates, Tate and Cartier transitions and full first jets.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from pathlib import Path
import json
import sympy as S
root = Path(__file__).resolve().parents[1] / 'results'
root.mkdir(exist_ok=True)

def main():
    node = json.loads((root / 'source_moduli_nodes.json').read_text())
    assert node['status']=='PASS' and node['mod2_unimodular_edge_cases']==6
    checks=[]
    def zero(name,value):
        assert S.simplify(S.cancel(value))==0,(name,value)
        checks.append(name)
    def equal(name,left,right):
        assert left.shape==right.shape
        assert all(S.simplify(S.cancel(a-b))==0 for a,b in zip(left,right)),name
        checks.append(name)
    u,q,X,y,Z,V,lam=S.symbols('u q X y Z V lam',nonzero=True)
    r=(1-2*u**3)/(3*u**2);t0=u**2-2/u;a=u+u**-2
    zero('selected-node rational inverse',(r*t0-3)/(2*(t0-3*r**2))-u)
    assert str(r)==node['r'] and str(t0)==node['selected_node_value']
    zero('inverse denominator exact nodal coefficient',t0-3*r**2+a**2/3)
    zero('nodal inverse factorization at selected double root',
         X**3+3*r*X**2+t0*X+1-(X-u)**2*(X+u**-2))
    s=S.symbols('s',nonzero=True)
    for name,value in [
      ('source parameter cube-unit transport',r.subs(u,u/s**2)-r/s**2),
      ('selected value cube-unit transport',t0.subs(u,u/s**2)-t0/s**4)]:
        numerator=S.together(value).as_numer_denom()[0]
        zero(name,S.rem(numerator,s**3-1,s))
    xx,yy,tt=S.symbols('x y t')
    forward=S.Matrix([xx/s**2,yy,tt/s**4])
    inverse=S.Matrix([s**2*xx,yy,s**4*tt])
    coordinates=S.Matrix([xx,yy,tt])
    equal('cube-unit coordinate inverse left',forward.subs(dict(zip(coordinates,inverse)),simultaneous=True),coordinates)
    equal('cube-unit coordinate inverse right',inverse.subs(dict(zip(coordinates,forward)),simultaneous=True),coordinates)
    xi=(y-X*S.sqrt(X+a))/S.sqrt(X+u)
    eta=(y+X*S.sqrt(X+a))/S.sqrt(X+u)
    zero('complete node difference defining inverse',eta-xi-2*X*S.sqrt(X+a)/S.sqrt(X+u))
    zero('complete node inverse recovers y',(xi+eta)*S.sqrt(X+u)/2-y)
    zero('complete node inverse recovers base',xi*eta-(y*y-X*X*(X+a))/(X+u))
    zero('inverse-function derivative',
         S.diff(2*X*S.sqrt(X+a)/S.sqrt(X+u),X).subs(X,0)-2*S.sqrt(a)/S.sqrt(u))
    def compose(left,right,coords):
        return left.subs(dict(zip(coords,right)),simultaneous=True)
    # Q,g,C and their derivatives remain arbitrary functions of both parameters.
    Q=S.Function('Q')(u,q);g=S.Function('g')(u,q);C=S.Function('C')(u,q)
    coords=S.Matrix([Z,V,u,q])
    T=S.Matrix([Q/Z,V,u,q])
    B=S.Matrix([Z/g,lam*q*C*V,u,q])
    Bi=S.Matrix([g*Z,V/(lam*q*C),u,q])
    Bp=S.Matrix([g*Z,lam*q*C*V,u,q])
    Bpi=S.Matrix([Z/g,V/(lam*q*C),u,q])
    equal('full Tate involution inverse',compose(T,T,coords),coords)
    equal('old suspension inverse left',compose(B,Bi,coords),coords)
    equal('old suspension inverse right',compose(Bi,B,coords),coords)
    equal('continued suspension inverse left',compose(Bp,Bpi,coords),coords)
    equal('continued suspension inverse right',compose(Bpi,Bp,coords),coords)
    equal('complete Tate suspension square',compose(T,B,coords),compose(Bp,T,coords))
    JT=T.jacobian(coords);JB=B.jacobian(coords);JBi=Bi.jacobian(coords)
    equal('full Tate inverse first jets',compose(JT,T,coords)*JT,S.eye(4))
    equal('old suspension inverse first jets',compose(JBi,B,coords)*JB,S.eye(4))
    equal('full intertwining first jets',compose(JT,B,coords)*JB,
          compose(Bp.jacobian(coords),T,coords)*JT)
    P=S.symbols('P',nonzero=True)
    JP=S.Matrix([1/Z,P*V]);JPinv=S.Matrix([1/Z,V/P]);zv=S.Matrix([Z,V])
    equal('Cartier inversion coefficient inverse left',compose(JP,JPinv,zv),zv)
    equal('Cartier inversion coefficient inverse right',compose(JPinv,JP,zv),zv)
    newdeck=S.Matrix([Q*Z,V/P]);newdecki=S.Matrix([Z/Q,P*V])
    equal('continued deck inverse',compose(newdeck,newdecki,zv),zv)
    equal('full Cartier reindexing yields node involution',compose(newdeck,JP,zv),T[:2,:])
    equal('Tate deck square',compose(T[:2,:],S.Matrix([Q*Z,P*V]),zv),
          compose(newdecki,T[:2,:],zv))
    thetaZ,thetaZP=S.symbols('Theta_Z Theta_Z_over_P',nonzero=True)
    zero('theta Cartier inversion full ratio',
         (-P*thetaZP/Z)/(-thetaZ/Z)-P*thetaZP/thetaZ)
    # Both coefficients of the short-coordinate map retain their complete units.
    h=S.Function('h')(u,q);b=S.Function('b')(u,q)
    xy=S.Matrix([xx,yy,u,q])
    W=S.Matrix([(xx-b)/h**2,yy/h**3,u,q])
    Wi=S.Matrix([h**2*xx+b,h**3*yy,u,q])
    equal('full Weierstrass inverse left',compose(W,Wi,xy),xy)
    equal('full Weierstrass inverse right',compose(Wi,W,xy),xy)
    equal('full Weierstrass inverse first jets',compose(Wi.jacobian(xy),W,xy)*W.jacobian(xy),S.eye(4))
    height=S.Matrix([[-1,0,1],[0,1,0],[0,0,1]])
    equal('height map exact inverse',height**2,S.eye(3))
    equal('physical line direction fixed',height*S.Matrix([0,1,0]),S.Matrix([0,1,0]))
    ex,ey=S.symbols('ex ey',real=True)
    zero('all real invariant edge lines',S.Matrix.hstack(S.Matrix([-ex,ey]),S.Matrix([ex,ey])).det()+2*ex*ey)
    assert height == S.Matrix(node['height_matrix'])
    output=dict(status='PASS',checks=checks,
      scope='Exact inverse and first-jet identities with complete variable coefficients for the local maps of 02SX.',
      domains='u and a(u) nonzero on the selected nodal domain; chosen local square-root and cube-root sheets; nonzero Tate Z and Q, punctured q, nonzero scalar/line units and h for inverse maps. The edge-line identity is polynomial for every real ex,ey.',
      selected_node_inverse='u=(r*t0-3)/(2*(t0-3*r**2))',
      full_Tate_map=[str(v) for v in T],height_matrix=[list(map(int,row)) for row in height.tolist()])
    (root / 'tag02SX_inverse_maps.json').write_text(json.dumps(output,indent=2,ensure_ascii=False,default=str)+'\n', encoding='utf-8')
    print('PASS:',len(checks),'full source/line inverse, parameter, complete-unit and first-jet identities.')

if __name__=='__main__':main()
