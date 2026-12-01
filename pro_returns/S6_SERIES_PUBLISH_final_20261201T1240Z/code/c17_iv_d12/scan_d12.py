"""Whole-source literal repetition census; candidates require mathematical reading.
Only TeX whitespace and label/target annotations are ignored for candidate matching.
No mathematical expressions or variable names are changed, and no closure is inferred.
"""
from pathlib import Path
import re,csv,json,collections
W=Path('/workspace/scratch/cec78598765b/restored/S6_SERIES_PUBLISH_checkpoint_117');D=Path(__file__).resolve().parent
s=(W/'S6_SERIES_PUBLISH_IV.tex').read_text()
records=[(m.start(),m.group(1),m.group(2)) for m in re.finditer(r'\\StatementRecord\{([^}]+)\}\{([^}]+)\}',s)]
def owner(pos):
 return next((lab for i,lab,status in reversed(records) if i<pos),'front')
def signature(text):
 text=re.sub(r'\\label\{[^}]+\}|\\hypertarget\{[^}]+\}\{\}','',text)
 return ' '.join(text.split())
stack=[];proofs=[]
for m in re.finditer(r'\\(begin|end)\{proof\}',s):
 if m.group(1)=='begin':stack.append(m.start())
 else:
  assert stack,m.start();a=stack.pop();proofs.append((a,m.end(),s[a:m.end()]))
assert not stack
by=collections.defaultdict(list)
for a,b,t in proofs:
 sig=signature(t)
 if len(sig)>=250:by[sig].append((a,b,t))
full=[v for v in by.values() if len(v)>1]
# Actual blank-line paragraph bodies, preserving every mathematical token.
bypara=collections.defaultdict(list)
for m in re.finditer(r'(?s)(?:\A|\n\s*\n)(.*?)(?=\n\s*\n|\Z)',s):
 t=m.group(1);sig=signature(t)
 if len(sig)>=450 and not sig.startswith('%'):bypara[sig].append((m.start(1),m.end(1),t))
paras=[v for v in bypara.values() if len(v)>1]
rows=[]
for kind,groups in [('full-proof',full),('long-paragraph',paras)]:
 for n,group in enumerate(groups,1):
  for a,b,t in group:
   rows.append(dict(kind=kind,group=n,owner=owner(a),source_line=s[:a].count('\n')+1,source_end_line=s[:b].count('\n')+1,characters=len(t),opening=' '.join(t.split())[:180]))
with (D/'literal_candidates.tsv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=['kind','group','owner','source_line','source_end_line','characters','opening'],delimiter='\t');w.writeheader();w.writerows(rows)
opened=[r for r in csv.DictReader((W/'S6_SERIES_PUBLISH_unit_progress.tsv').open(),delimiter='\t') if r['paper']=='IV' and r['defect_type']=='D12' and r['status']!='done']
summary=dict(source_lines=s.count('\n'),complete_proof_environments=len(proofs),full_proof_candidate_groups=len(full),long_paragraph_candidate_groups=len(paras),candidate_occurrences=len(rows),open_D12_rows=len(opened),note='Candidate search only. Current-source/historical ownership readings determine each disposition; no proof or page credit from matching.')
(D/'scan_summary.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary,indent=2))
for r in rows:print(r)
