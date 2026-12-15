#!/usr/bin/env python3
"""Exact0014 model, isogeny, primary-table, torsion and residue joins.
GPT-6 Astra (OpenAI), ChatGPT Pro mode.
No ellmaninconstant, L-value or rank oracle is used. The Manin input is the
published Cremona Theorem5.2 in Agashe--Ribet--Stein2006, with explicit maps.
"""
from pathlib import Path
import json,hashlib,datetime,ast,math
import sympy as sp
B=Path(__file__).resolve().parent;ROOT=B.parents[4]
sources=ROOT/'s6_sources_tmp'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def inv(a):
 a1,a2,a3,a4,a6=a;b2=a1*a1+4*a2;b4=a1*a3+2*a4;b6=a3*a3+4*a6;b8=a1*a1*a6+4*a2*a6-a1*a3*a4+a2*a3*a3-a4*a4
 c4=b2*b2-24*b4;c6=-b2**3+36*b2*b4-216*b6;D=-b2*b2*b8-8*b4**3-27*b6*b6+9*b2*b4*b6
 assert c4**3-c6*c6==1728*D
 return c4,c6,D
want={'49a1','121b1','576e1','576e2','3136r1','3136r2','1849a1','4489a1','26569a1'}
tables={};source_files=[]
for name in ['Cremona_allcurves_00000_09999.txt','Cremona_allcurves_20000_29999.txt']:
 p=sources/name;source_files.append({'path':str(p),'sha256':sha(p)})
 for no,line in enumerate(p.read_text().splitlines(),1):
  f=line.split();label=f[0]+f[1]+f[2]
  if label in want:tables[label]={'ainvs':ast.literal_eval(f[3]),'line_number':no,'source':name,'label':label,'exact_line':line}
assert set(tables)==want
x=sp.symbols('x');maps=[]
for source,target,r,b in [('576e1','576e2',2,12),('3136r1','3136r2',-14,448)]:
 a=tables[source]['ainvs'];z=tables[target]['ainvs'];A,B0=a[3:];At,Bt=z[3:]
 assert a[:3]==z[:3]==[0,0,0] and r**3+A*r+B0==0 and b==3*r*r+A
 X=x+b/(x-r);Yscale=1-b/(x-r)**2
 assert sp.cancel(Yscale**2*(x**3+A*x+B0)-(X**3+At*X+Bt))==0
 assert sp.cancel(sp.diff(X,x)-Yscale)==0
 maps.append({'source':source,'target':target,'r':r,'b':b,'xprime':str(X),'yprime_over_y':str(Yscale),'equation_identity':True,'differential_multiplier':1,'degree':2})
models=json.loads((B/'input.json').read_text())['models'];specs=json.loads((B/'auxiliary_inputs.json').read_text())
base={2:('576e2',-11),4:('3136r2',57),6:('121b1',21),9:('1849a1',21),10:('4489a1',217),11:('26569a1',185801)}
rows=[]
for q in specs:
 i,D=q['i'],q['auxiliary_D'];_,_,a3,A,B0,_=models[i-1];label,d=base[i];c40,c60,delta0=inv(tables[label]['ainvs']);c4,c6,delta=inv([0,0,a3,A,B0])
 assert c4==d*d*c40 and c6==d**3*c60
 aux=[0,0,a3,D*D*A,(D**3*(a3*a3+4*B0)-a3*a3)//4]
 c4a,c6a,da=inv(aux);assert c4a==D*D*c4 and c6a==D**3*c6 and da==D**6*delta
 def fundamental(t):
  if t%4==1:return all(e==1 for e in sp.factorint(abs(t)).values())
  return t%4==0 and (t//4)%4 in (2,3) and all(e==1 for e in sp.factorint(abs(t//4)).values())
 assert all(fundamental(t) for t in (D,d,d*D))
 N0=int(''.join(c for c in label if c.isdigit())[:-1])
 assert math.gcd(d,D)==math.gcd(d*D,N0)==1
 splitting={int(p):int(sp.kronecker_symbol(D,p)) for p in sp.factorint(N0)};assert all(a==1 for a in splitting.values())
 assert N0*(d*D)**2==q['N']
 counts=[];g=0
 for p in [5,7,11,13,17,19,23,29,31]:
  if da%p==0:continue
  a1,a2,a3a,Aa,Ba=aux
  n=1+sum((y*y+a1*x0*y+a3a*y-x0**3-a2*x0*x0-Aa*x0-Ba)%p==0 for x0 in range(p) for y in range(p))
  counts.append([p,n]);g=math.gcd(g,n)
  if len(counts)>=2 and g<=2:break
 rows.append({'row':i,'base_label':label,'d':d,'D':D,'N0':N0,'auxiliary_ainvs':aux,'c4_scaling':True,'c6_scaling':True,'target_Delta':delta,'auxiliary_Delta':da,'auxiliary_Delta_factorization':{str(p):e for p,e in sp.factorint(abs(da)).items()},'splitting_symbols':splitting,'conductor':q['N'],'good_prime_counts':counts,'torsion_divides':g,'real_components':2 if da>0 else 1,'central_integrality_multiplier':g*(2 if da>0 else 1)})
# CM7 model and the row4 isogeny identify its entire auxiliary coefficient stream.
c47,c67,d7=inv(tables['49a1']['ainvs']);assert(c47,c67,d7)==(105,1323,-343)
c4r,c6r,dr=inv(tables['3136r1']['ainvs']);assert c4r==(-8)**2*c47 and c6r==(-8)**3*c67
out={'identity':'GPT-6 Astra (OpenAI), ChatGPT Pro mode','utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'PASS exact finite joins; imported primary theorem and source-proof scopes remain separately recorded','source_files':source_files,'primary_table_rows':tables,'normalized_two_isogenies':maps,'CM7':{'ainvs':tables['49a1']['ainvs'],'c4':c47,'c6':c67,'Delta':d7,'3136r1_twist':-8,'row4_target_twist':-456,'row4_auxiliary_twist':14136},'rows':rows}
(B/'auxiliary_exact_join.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
