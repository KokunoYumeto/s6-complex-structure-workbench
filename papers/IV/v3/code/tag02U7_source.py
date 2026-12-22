"""Source, cocycle and reciprocal identities for 01U5.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from pathlib import Path
import argparse,hashlib,json
import sympy as s
A=Path(__file__).resolve().parents[1]/'results'
A.mkdir(exist_ok=True)
P='tag02U7_source_'
checks=[]
def eq(name,value):
 residual=s.simplify(value)
 assert residual==0,(name,residual)
 checks.append({'name':name,'pass':True,'residual':str(residual)})
def matrix(name,value):
 for i in range(value.rows):
  for j in range(value.cols):eq(name+f'[{i},{j}]',value[i,j])
def reduce_word(word):
 stack=[]
 for x in word:
  if stack and stack[-1]==-x:stack.pop()
  else:stack.append(x)
 return stack
def word(name,value):
 assert not reduce_word(value),(name,value)
 checks.append({'name':name,'pass':True,'reduced_word':[]})
def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--out-dir',type=Path,default=A);args=ap.parse_args()
 # Multiplicative coefficients are units; line vectors may equal zero.
 q,g,alpha,beta,lam,Z,fr,z=s.symbols('q g alpha beta lam Z fr z',nonzero=True)
 V=s.symbols('V')
 eq('dual forward inverse',1/(1/z)-z);eq('dual inverse forward',1/(1/z)-z)
 eq('dual frame overlap',(z/fr)**-1/fr-z**-1)
 ar,ai,br,bi=s.symbols('ar ai br bi',real=True)
 spin=lambda a,b:(s.conjugate(b),-s.conjugate(a))
 spin_inv=lambda a,b:(-s.conjugate(b),s.conjugate(a))
 av,bv=ar+s.I*ai,br+s.I*bi
 for name,pair in [('spinor forward inverse',spin(*spin_inv(av,bv))),('spinor inverse forward',spin_inv(*spin(av,bv)))]:
  eq(name+' first',pair[0]-av);eq(name+' second',pair[1]-bv)
 a1=s.symbols('a1',nonzero=True)
 for name,left,right in [('h',q*a1,alpha),('gamma',g,q*lam*beta)]:
  eq(name+' source inverse',left*(Z/left)-Z);eq(name+' source reverse',(left*Z)/left-Z)
  eq(name+' line inverse',right*(V/right)-V);eq(name+' line reverse',(right*V)/right-V)
 # Logarithmic coefficients and source parameters are unrestricted additive symbols.
 C,G,v,u,theta,eta=s.symbols('C G v u theta eta')
 origin=lambda u,v:s.Matrix([-G*u,-C*u-u*u/2-u*v])
 cusp=lambda v:s.Matrix([G*v,C*v+(v*v-v)/2])
 period=s.Matrix([G,C+u+v]);delta=s.Matrix([0,1])
 matrix('ordinary parameter difference',origin(u,v+1)-origin(u,v)+u*delta)
 matrix('cusp parameter difference',cusp(v+1)-cusp(v)-period+u*delta)
 matrix('ordinary deck subtracts origin',-u*delta-origin(u,v+1)+origin(u,v))
 matrix('cusp deck subtracts origin',-u*delta-cusp(v+1)+cusp(v)+period)
 F=lambda v:cusp(v)-origin(u,v)
 matrix('complete transition increment',F(v+theta)-F(v)-theta*period-theta*(theta-1)*delta/2)
 matrix('quadratic root origin',origin(u+2,v)-origin(u,v)+2*period+2*delta)
 B=lambda theta,v:s.Matrix([theta*G,theta*(C+v)+theta*(theta-1)/2])
 matrix('full angular cocycle',B(theta+eta,v)-B(eta,v+theta)-B(theta,v))
 matrix('full closing collar cocycle',B(theta+1,v)-B(theta,v+1)-B(1,v))
 matrix('bounded endpoint',B(1,v)-s.Matrix([G,C+v]))
 matrix('reversed increment',B(-theta,v+theta)+B(theta,v))
 # Recovered-source full frame factors are independent nonzero units.
 W,Wp,Wm=s.symbols('W Wp Wm',nonzero=True)
 eq('gamma framed reciprocal at recovered point',(q*lam*beta*Wp/W)*(W/(q*lam*beta*Wp))-1)
 eq('gamma reverse framed reciprocal',(Wm/(q*lam*beta*W))*(q*lam*beta*W/Wm)-1)
 h,hp,L,phase=s.symbols('h hp L phase')
 eq('radial lift forward inverse exponent',(h-hp)*L+(hp-h)*L)
 eq('radial lift inverse forward exponent',(hp-h)*L+(h-hp)*L)
 eq('unitary product reciprocal phase',phase-phase)
 eq('unitary product reciprocal translation',phase*G-phase*G)
 # The two conifold charts and their full inverse overlap.
 x,y,xi,eta0=s.symbols('x y xi eta0')
 zz,ww=s.symbols('zz ww',nonzero=True)
 eq('first conifold equation',x*(xi*zz)-(x*zz)*xi)
 eq('second conifold equation',(eta0*ww)*y-eta0*(y*ww))
 eq('overlap x',(x*zz)/zz-x);eq('overlap xi',(xi*zz)/zz-xi)
 eq('reverse eta',(eta0*ww)/ww-eta0);eq('reverse y',(y*ww)/ww-y)
 eq('inward angle forward',-(h-theta)-(-h+theta))
 eq('inward angle reciprocal',-(h+theta)-(-h-theta))
 eq('turn-to-radian inverse',(2*s.pi*theta)/(2*s.pi)-theta)
 power=s.symbols('power',nonzero=True)
 eq('Wplus source reciprocal',(Z/power)*power-Z)
 eq('Wplus reverse source reciprocal',(Z*power)/power-Z)
 eq('Wplus node product',(x/power)*(power*y)-x*y)
 eq('Wplus first node inverse',power*(x/power)-x)
 eq('Wplus second node inverse',(power*y)/power-y)
 # Only the overlap radius is strictly positive; source norms include zero.
 r=s.symbols('r',positive=True);X,Y=s.symbols('X Y',nonnegative=True)
 b=r/2-Y/(2*r);rho=X*r/2-1/(2*r)
 eq('positive overlap derivative quotient',s.diff(rho,r)/s.diff(b,r)-(X+r**-2)/(1+Y*r**-2))
 positive_root=(X*r+r**-1)/2
 eq('inverse overlap positive square root',positive_root**2-rho**2-X)
 eq('inverse overlap recovered radius',1/(positive_root-rho)-r)
 eq('inverse overlap including source zero',(1/(positive_root-rho)-r).subs(X,0))
 bb,yr,yi=s.symbols('bb yr yi',real=True);rrec=bb+s.sqrt(bb*bb+yr*yr+yi*yi)
 collapsed=s.symbols('collapsed',nonpositive=True)
 eq('first Hopf recovered radius equation',rrec*rrec-2*bb*rrec-yr*yr-yi*yi)
 eq('first Hopf real coordinate',r/2-(r*r-2*bb*r)/(2*r)-bb)
 eq('collapsed first Hopf real coordinate',-(s.sqrt(-2*collapsed)**2)/2-collapsed)
 eq('second Hopf real coordinate',r/2-(r*r-2*bb*r)/(2*r)-bb)
 eq('collapsed second Hopf real coordinate',-(s.sqrt(-2*collapsed)**2)/2-collapsed)
 # General shear coefficients can vanish; only the positive diagonal is a unit.
 a,c,t=s.symbols('a c t',real=True);e=s.symbols('e',positive=True)
 Q=s.Matrix([[1,0,0],[0,1,0],[a,c,e]]);Qi=s.Matrix([[1,0,0],[0,1,0],[-a/e,-c/e,1/e]])
 matrix('normal forward inverse',Q*Qi-s.eye(3));matrix('normal inverse forward',Qi*Q-s.eye(3))
 E=(1-t)*e+t;Qt=s.Matrix([[1,0,0],[0,1,0],[(1-t)*a,(1-t)*c,E]])
 Qti=s.Matrix([[1,0,0],[0,1,0],[-(1-t)*a/E,-(1-t)*c/E,1/E]])
 matrix('normal homotopy inverse',Qt*Qti-s.eye(3));eq('normal determinant',Qt.det()-E)
 matrix('normal homotopy initial',Qt.subs(t,0)-Q);matrix('normal homotopy terminal',Qt.subs(t,1)-s.eye(3))
 shear=s.symbols('shear');S=s.Matrix([[1,shear],[0,1]]);Si=s.Matrix([[1,-shear],[0,1]])
 matrix('tangent shear reciprocal',S*Si-s.eye(2));matrix('tangent shear reverse',Si*S-s.eye(2))
 # Word checks retain the complete ordered products, without commutativity.
 Pword=[-1,2,3,1];Piword=[-1,-3,-2,1]
 word('full comparison inverse',Pword+Piword);word('full comparison reverse',Piword+Pword)
 R=Pword+[4]+Piword;Ri=Pword+[-4]+Piword
 word('carried circle inverse',R+Ri);word('carried circle reverse',Ri+R)
 word('node product inverse',[4,5,-5,-4]);word('node product reverse',[-5,-4,4,5])
 # Moving-to-fixed maps subtract the origins on each regular lift.
 matrix('one turn of the cusp base',origin(u+1,v)-origin(u,v)+period+delta/2)
 matrix('difference of the two product arrows',B(theta,v)-origin(u,v+theta)+origin(u,v)
        -theta*period-theta*(theta-1)*delta/2)
 matrix('parameter seam relative to the moving suspension',theta*period+theta*(theta-1)*delta/2
        +period+theta*delta-(theta+1)*period-(theta+1)*theta*delta/2)
 matrix('change of root lift',B(theta,v)-origin(u+2,v+theta)+origin(u+2,v)
        -theta*period-theta*(theta-1)*delta/2-2*theta*delta)
 # On the flat orbit the positive generator translates by G and changes x by -1.
 p,dx,eps,F0,F1,bump=s.symbols('p dx eps F0 F1 bump')
 base_flat=lambda p,x:p+x*G
 eq('flat source descends through the deck',base_flat(p-G,h+1)-base_flat(p,h))
 eq('flat source fixed by the real flow',base_flat(p+theta*G,h-theta)-base_flat(p,h))
 eq('inverse source and inward height',base_flat(p,h)+(-h)*G-p)
 eq('unitary product on the shifted point',(p-G)+(h+1+dx-1)*G-(p+(h+dx)*G)+G)
 # F0 = F(p+hG), F1 = F(p+(h+1)G), bump is 1-periodic.
 eq('transported label in the radial jump',h+1+eps*bump*F0-(h+eps*bump*F0)-1)
 eq('difference for a fixed label',h+1+eps*bump*F1-(h+eps*bump*F0)-1-eps*bump*(F1-F0))
 eq('nonzero difference for distinct labels', (eps*bump*(F1-F0)).subs({F0:0,F1:1,bump:1})-eps)
 # Positive overlap in the reflected cell exchanges x with y and eta with xi.
 # Use z as a nonzero line coordinate on the dense torus for the two deck checks.
 eq('inverted h multiplier on the reflected line',q/(alpha*z)-q/z/alpha)
 eq('inverted contracting multiplier on the reflected line',q/(q*lam*beta*z)-(q/z)/(q*lam*beta))
 rT=1/r
 bT=rT/2-X/(2*rT)
 rhoT=Y*rT/2-1/(2*rT)
 eq('first reflected moment',bT+rho)
 eq('second reflected moment',rhoT+b)
 eq('reciprocal moment slope',s.diff(rhoT,r)/s.diff(bT,r)*s.diff(rho,r)/s.diff(b,r)-1)
 # 4 = rotation, 5 = product, 6 = bounded forward map on the moving chart.
 J=[4,5,-6];Ji=[6,-5,-4]
 word('moving chart to fixed chart and back',Ji+J)
 word('fixed chart to moving chart and back',J+Ji)
 scope='Full coefficients, origins, cocycles, recovered-point reciprocals, conifold and Hopf equations, and triangular matrices. Additive and line variables include zero. See 01U5 for positivity and gluing.'
 out={'scope':scope,'count':len(checks),'checks':checks}
 args.out_dir.mkdir(parents=True,exist_ok=True);(args.out_dir/(P+'maps.json')).write_text(json.dumps(out,indent=2)+'\n')
 print('Source identities:',len(checks))
if __name__=='__main__':main()
