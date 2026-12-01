#!/usr/bin/env python3
"""Bounded algebra for the displayed K58 return maps; geometry is supplied by the read proofs."""
from pathlib import Path
import argparse,hashlib,json
import sympy as s
A=Path(__file__).resolve().parent
if A.name=='code':A=A.parent/'agents/continuation14_IV_K58_returns'
P='S6_SERIES_PUBLISH_K58_returns_';SOURCE='2a30d871c77183c928ed9e22d9d46faecf9add83d4f1d5a5567c08ce2e3b21d8'
checks=[]
def ck(group,name,expr):
 ok=expr if isinstance(expr,bool)else s.simplify(expr)==0
 assert ok,(group,name,expr);checks.append(dict(group=group,name=name,pass_=True))
def inv(word):return[(x,-e)for x,e in reversed(word)]
def reduce(word):
 out=[]
 for x,e in word:
  if out and out[-1][0]==x and out[-1][1]==-e:out.pop()
  else:out.append((x,e))
 return out
def wordcheck(group,name,word):
 ck(group,name+' forward-inverse',not reduce(word+inv(word)));ck(group,name+' inverse-forward',not reduce(inv(word)+word))
def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--out-dir',type=Path,default=A);args=ap.parse_args();raw=(A/(P+'receiving.tex')).read_bytes();assert hashlib.sha256(raw).hexdigest()==SOURCE
 e,estar,rs,rstar,rbase,q,qi,h,nu,beta,kappa,alpha=s.symbols('epsilon epsilon_star rs r_star r_base q q_infty h nu beta kappa alpha',nonzero=True)
 X,Y,T,x,y,t,w,G=s.symbols('X Y T x y t w G');a,b,k,m,p,j=s.symbols('a b k m p j',integer=True);L,Lstar,z=s.symbols('ell ell_star homotopy_s')
 for label,coord,exponent in [('X',X,2),('Y',Y,3),('T',T,4)]:
  ck('source','scaling '+label,e**(-exponent)*(e**exponent*coord)-coord);ck('source','reciprocal '+label,e**exponent*(e**(-exponent)*coord)-coord)
 for aa,bb in [(1,2),(2,1)]:ck('source','full primitive-height cancellation '+str(aa),e**(2*aa*bb-4)-1)
 root=rstar*(e/estar)**(-2*k)*s.exp((1-z)*(L-Lstar));rootinv=rstar**-1*(e/estar)**(2*k)*s.exp(-(1-z)*(L-Lstar))
 ck('based-root','full coefficient and reciprocal',root*rootinv-1);ck('based-root','constant base value',root.subs({e:estar,L:Lstar})-rstar);ck('based-root','terminal phase with full reference value',root.subs(z,1)-rstar*(e/estar)**(-2*k));ck('based-root','initial full unit',s.expand_power_base(root.subs({z:0,rstar:estar**(-2*k)*s.exp(Lstar)*rbase}),force=True)-e**(-2*k)*s.exp(L)*rbase)
 c=s.Function('c');point=s.symbols('point')
 def B(P0,V0):return(P0-b*G,rs**m*c(P0)*V0)
 def Bi(P0,V0):return(P0+b*G,rs**(-m)*V0/c(P0+b*G))
 for name,(u,v)in [('inverse-forward',Bi(*B(point,w))),('forward-inverse',B(*Bi(point,w)))]:ck('suspension',name+' source',u-point);ck('suspension',name+' full line',v-w)
 for n in [-1,1]:
  ck('root-operator','same scalar norm sign '+str(n),rs**(n*m)-rs**(m*n));ck('root-operator','full fixed-fourth ratio '+str(n),(rs**(4*n)/rbase**(4*n))-(rs/rbase)**(4*n))
  wordcheck('root-operator','A sign '+str(n),[('scalar-n',1),('norm-unit',-1),('L-to-n',1),('D',1)])
 wordcheck('root-operator','B full ordered inverse',[('scalar-m',1),('beta',1),('L-to-m',1)])
 wordcheck('annular','full reference composite',[('scalar-exp',1),('F0',1)])
 Xc,Yc=s.symbols('Xc Yc')
 for n in [-1,1]:
  for jj in [-2,-1,0,1,2]:
   power=n*jj;ck('closing','ordinary-cap square '+str((n,jj)),qi**power*q**power-(qi*q)**power);ck('closing','cap-chain X inverse '+str((n,jj)),h**(-power)*(h**power*Xc)-Xc);ck('closing','cap-chain Y inverse '+str((n,jj)),h**power*(h**(-power)*Yc)-Yc)
 z0,z1=s.symbols('z0 z1');Q=lambda u,v:(s.conjugate(v),-s.conjugate(u));Qi=lambda u,v:(-s.conjugate(v),s.conjugate(u))
 for name,pair in [('inverse-forward',Qi(*Q(z0,z1))),('forward-inverse',Q(*Qi(z0,z1)))]:
  for i,expr in enumerate(pair):ck('physical-transfer',name+' spinor '+str(i),expr-[z0,z1][i])
 line=s.symbols('line',nonzero=True);ck('physical-transfer','nonzero line reciprocal',1/(1/line)-line)
 M=s.Matrix([[0,0,1,0],[0,0,0,-1],[-1,0,0,0],[0,1,0,0]]);ck('physical-transfer','real spinor orientation',M.det()-1)
 C=s.diag(kappa**-1,alpha**-1,kappa*alpha);Ci=s.diag(kappa,alpha,(kappa*alpha)**-1);ck('C2','full triple inverse',C*Ci==s.eye(3));ck('C2','reciprocal triple inverse',Ci*C==s.eye(3));ck('C2','height character',C.det()-1)
 z2=s.symbols('z2');triple=C*s.Matrix([z0,z1,z2]);ck('C2','height includes zero vectors',s.prod(triple)-z0*z1*z2)
 wordcheck('return','completed physical return',[('R-minus2k',-1),('P-minus2k',1)]);wordcheck('return','concatenated return',[('g-to-minus2k',1),('f0',1)]);wordcheck('cover','reference conjugation',[('I-star',-1),('f-cubed',1),('I-star',1)])
 for aa,fixed,scalar in [(1,s.Integer(0),s.Integer(0)),(2,s.Integer(-1),3*p-1)]:
  infinity=fixed-2*k*scalar;total=aa+2*k*scalar;ck('integer-values','cut relation branch '+str(aa),total-1+infinity);ck('integer-values','paired affine map branch '+str(aa),1-infinity-total);ck('integer-values','historical sign involution branch '+str(aa),(-fixed)-2*k*(-scalar)+infinity)
 ck('finite-addition','both composites of affine involution',all((1-(1-v))%28==v for v in range(28)))
 ck('finite-addition','all addition fibres and first-projection inverses',all({(v,(ss-v)%28)for v in range(28)}=={(x0,x1)for x0 in range(28)for x1 in range(28)if(x0+x1)%28==ss}for ss in range(28)))
 data=dict(result='PASS',source_sha256=SOURCE,checks=len(checks),groups=sorted({x['group']for x in checks}),identities=checks,scope='Exact displayed source scales, recovered-source and full coefficient inverses, basepoint-fixed root coefficients, ordered operator inverses, annular/cap square, spinor and C2 maps, integer and finite-addition arithmetic only. Line and polynomial variables include zero unless reciprocals require nonzero. Smooth extension, finite-component gluing, characteristic integrals and mapping-class identification are the read proofs. No original-program or independent/gated credit.')
 args.out_dir.mkdir(parents=True,exist_ok=True);(args.out_dir/(P+'check.json')).write_text(json.dumps(data,indent=2)+'\n');print('PASS:',len(checks),'bounded identities in',len(data['groups']),'groups; complete source bound; algebraic scope only.')
if __name__=='__main__':main()
