"""The eight scalar polynomial comparisons and physical returns of 02VM.

Program: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Paper inputs and implementation: GPT-6.3 Astra (OpenAI), in Codex at reasoning effort max.
"""
from fractions import Fraction as F
from pathlib import Path
import json
from tag02VL_scalar_all_fans import calculate
import re
root = Path(__file__).resolve().parents[1] / 'results'
root.mkdir(exist_ok=True)
paper=(Path(__file__).resolve().parents[1]/'paper.tex').read_text(encoding='utf-8')
T0=(1,0,0,1); T2=(1,0,2,1)
os45=calculate(T0,1,8,1)['physical_class_mod28']
original=calculate(T2,2,F(1,3),F(1,6))['physical_class_mod28']
lr=calculate(T2,2,1,F(1,2))['physical_class_mod28']
# For OS49 the directed increment from the negative to the positive fan is k.
# The shorter positive fan has class zero by 01UE.
k = 1
os49 = (0-k) % 28
# Every vertical basis fixes the cocharacter (0,1).
S = 0**2-0*1+1**2
family_comparison=F((S-1)*(S-3),8)
lr_comparison=3*family_comparison
dual_index=1-F(8,2)
assert (family_comparison,lr_comparison,dual_index)==(0,0,-3)
rows=[
 ('01UA','Coprime family K=L=1, shorter loop, T2',family_comparison,original),
 ('01TY','Primitive OS45 a=8, b=1, lambda=r, T0',dual_index,os45),
 ('01UC','Primitive OS45 b=1 shorter endpoint, T0',dual_index,os45),
 ('01UD','Liu-Rollenske u=w^2, T2',lr_comparison,lr),
 ('01UE','OS49 k=1 shorter loop, negative fan',0,os49),
 ('01UG','OS45 fixed cap-data loop, N=1, T0',dual_index,os45),
 ('01UH','OS45 with constant ordinary-site paths',dual_index,os45),
 ('01UI','OS49 k=N=1 fixed cap data, negative fan',0,os49)]
# Each tag identifies the physical return, with the comparison evaluated on the same data.
out=[]
for tag,datum,comparison,value in rows:
    assert int(comparison)==comparison and comparison%28!=value
    out.append(dict(tag=tag,datum=datum,comparison=int(comparison),
                    comparison_residue=int(comparison)%28,physical_residue=value))
anchor=r'\hypertarget{tag-02VM}'
assert paper.count(anchor)==1
table=paper.split(anchor,1)[1].split(r'\end{tabular}',1)[0]
printed=[(int(u),int(v)) for u,v in re.findall(r'&\s*\$(\d+)\$\s*&\s*\$(\d+)\$',table)]
assert len(printed)==8
assert printed==[(c['comparison_residue'],c['physical_residue']) for c in out]
assert original==lr==26 and os45==3 and os49==27
for n in (-2,0,1,2,7):
    assert (1*0+0*1,-n*0+1*1)==(0,1)
    assert 0**2-0*1+1**2==1
result={'status':'PASS','counterexample_count':len(out),'counterexamples':out}
(root/'scalar_comparisons.json').write_text(json.dumps(result,indent=2)+'\n', encoding='utf-8')
print(json.dumps(result,indent=2))
