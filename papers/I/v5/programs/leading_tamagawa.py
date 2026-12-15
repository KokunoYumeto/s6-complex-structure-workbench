#!/usr/bin/env python3
"""Finite component-index witnesses completing 0014's analytic BSD quotient.
Uses the exact local models/traces already printed for 0011. Tate's
component-index rules are the human theorem input (Cremona1997 pp65--68).
"""
from pathlib import Path
import json,datetime,hashlib,math
B=Path(__file__).resolve().parent
rows=json.loads((B/'local_conductors.json').read_text())['rows']
selected=[2,4,6,9,10,11];q={2:8,4:32,6:8,9:16,10:16,11:576};tors={2:2,4:2,6:1,9:1,10:1,11:1}
results=[]
for row in rows:
 i=row['row']
 if i not in selected:continue
 witnesses=[]
 for loc in row['local_small']:
  p=loc['p'];kind=loc['type']
  if kind=='III':w={'p':p,'type':kind,'c':2}
  elif kind=='I0*':
   z=[a for a in loc['trace'] if 'cubic'in a][-1]
   coeff=[a%p for a in z['cubic']]
   roots=[x for x in range(p) if sum(a*x**(3-k) for k,a in enumerate(coeff))%p==0]
   w={'p':p,'type':kind,'c':1+len(roots),'cubic_descending':coeff,'roots':roots}
  else:
   assert p==2 and kind in ['I4*','I8*']
   z=[a for a in loc['trace'] if a['stage']=='52--53'][-1]
   a2,a3,a4,a6=z['scaled'];coeff=[a2%p,a4%p,a6%p]
   roots=[x for x in range(p) if sum(a*x**(2-k) for k,a in enumerate(coeff))%p==0]
   w={'p':p,'type':kind,'c':4 if roots else 2,'quadratic_descending':coeff,'roots':roots,'final_model':loc['final_a'],'scaled':z['scaled']}
  witnesses.append(w)
 for loc in row['local_large']:
  p=loc['p'];v=loc['v_delta']
  if v==3:w={'p':p,'type':'III','c':2}
  else:
   assert v==6
   a1,a2,a3,A,B0=row['a'];assert a1==a2==0 and A%(p*p)==0 and (4*B0+a3*a3)%(p**3)==0
   aa=(A//(p*p))%p;bb=((4*B0+a3*a3)//(p**3)*pow(4,-1,p))%p
   coeff=[1,0,aa,bb];roots=[x for x in range(p) if (x*x*x+aa*x+bb)%p==0]
   assert (4*aa**3+27*bb**2)%p!=0
   w={'p':p,'type':'I0*','c':1+len(roots),'cubic_descending':coeff,'roots':roots}
  witnesses.append(w)
 product=math.prod(x['c'] for x in witnesses);numerator=q[i]*tors[i]**2;assert numerator%(2*product)==0
 quotient=numerator//(2*product);assert quotient==(9 if i==11 else 1)
 out={'row':i,'witnesses':witnesses,'tamagawa_product':product,'torsion_order':tors[i],'q':q[i],'analytic_BSD_quotient':quotient};results.append(out)
 print(json.dumps(out))
p=Path(__file__)
(B/'leading_tamagawa.json').write_text(json.dumps({'identity':'GPT-6 Astra (OpenAI), ChatGPT Pro mode','utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'PASS finite local residue/index arithmetic; Tate component rules separately cited','script_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'input_sha256':hashlib.sha256((B/'local_conductors.json').read_bytes()).hexdigest(),'results':results},indent=2)+'\n')
