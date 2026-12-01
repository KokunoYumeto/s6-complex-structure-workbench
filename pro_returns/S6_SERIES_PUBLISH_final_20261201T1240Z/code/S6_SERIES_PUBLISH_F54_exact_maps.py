#!/usr/bin/env python3
"""Run the pinned node producer and check the full receiving inverse maps."""
from pathlib import Path
from contextlib import redirect_stdout
from datetime import datetime as OriginalDateTime
from unittest.mock import patch
import argparse
import hashlib
import io
import json
import runpy
import sympy as S

ROOT=Path(__file__).resolve().parents[1]
STAMP='2026-11-28T10:36:27+00:00'
SOURCE_SHA='b58e6e226692bff253c76072498445e92ed5dfb9499cf78d9b1fa3a6b530db94'
SOURCE_BLOB='01434db190736ebab18cc09de84ddc95b9fc0cb1'
SOURCE_PATH='pro_returns/S6_10_PAPERS_checkpoint_15_20261119T1045Z/S6_10_PAPERS/code/IV/replay_order_three/code/part3/source_moduli_nodes.py'
COMMIT='a02f2eacf5a8c3db7cf8cdfcdba50c0002ee91c7'

class FrozenDateTime(OriginalDateTime):
    @classmethod
    def now(cls,tz=None):
        value=OriginalDateTime.fromisoformat(STAMP)
        return value.replace(tzinfo=None) if tz is None else value.astimezone(tz)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source-root',type=Path,default=ROOT.parent.parent/'IV_program_primary/code')
    parser.add_argument('--out',type=Path,default=ROOT/'code/outputs')
    args=parser.parse_args();source=args.source_root.resolve()/'part3/source_moduli_nodes.py'
    raw=source.read_bytes()
    assert hashlib.sha256(raw).hexdigest()==SOURCE_SHA
    assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==SOURCE_BLOB
    writes=[];stdout=io.StringIO()
    def capture(path,text,encoding=None,errors=None,newline=None):
        assert path.resolve()==source.with_suffix('.json')
        assert '\r' not in text
        writes.append(text);return len(text)
    with patch('datetime.datetime',FrozenDateTime),patch.object(Path,'write_text',capture),redirect_stdout(stdout):
        original=runpy.run_path(str(source),run_name='__main__')
    assert len(writes)==1 and json.loads(writes[0])==original['out']
    assert original['out']['status']=='PASS' and original['out']['mod2_unimodular_edge_cases']==6
    assert source.read_bytes()==raw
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
    output=dict(status='PASS',checks=checks,
      source=dict(commit=COMMIT,path=SOURCE_PATH,git_blob=SOURCE_BLOB,sha256=SOURCE_SHA),
      original_scope='The unchanged original source executes with only datetime.now fixed to the recorded replay time; its complete JSON/stdout, six mod-two edge cases, zoom and historical unresolved field are retained.',
      current_scope='Exact all-coefficient inverse and first-jet identities. Q(u,q), g(u,q), C(u,q), h(u,q) and b(u,q) retain their complete functions and derivatives. The inverse-function and proper-family arguments remain in the full geometric proof; no independent or historical execution credit.',
      domains='u and a(u) nonzero on the selected nodal domain; chosen local square-root and cube-root sheets; nonzero Tate Z and Q, punctured q, nonzero scalar/line units and h for inverse maps. The edge-line identity is polynomial for every real ex,ey.',
      selected_node_inverse='u=(r*t0-3)/(2*(t0-3*r**2))',
      full_Tate_map=[str(v) for v in T],height_matrix=[list(map(int,row)) for row in height.tolist()])
    args.out.mkdir(parents=True,exist_ok=True)
    (args.out/'S6_SERIES_PUBLISH_F54_original_nodes.json').write_text(writes[0],newline='\n')
    (args.out/'S6_SERIES_PUBLISH_F54_original_nodes.out').write_text(stdout.getvalue(),newline='\n')
    (args.out/'S6_SERIES_PUBLISH_F54_exact_maps.json').write_text(json.dumps(output,indent=2)+'\n',newline='\n')
    print(stdout.getvalue(),end='')
    print('PASS:',len(checks),'full source/line inverse, parameter, complete-unit and first-jet identities.')
    print('PASS: unchanged pinned source with fixed clock metadata; complete original JSON/stdout retained, including historical unresolved scope.')

if __name__=='__main__':main()
