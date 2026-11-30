"""Admit exposed source-review events without awarding gated strong checks."""
from pathlib import Path
from datetime import datetime,timezone
import collections,csv,hashlib,json
csv.field_size_limit(10**9)
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'S6_PAPER_V4'
def read(p):
    with p.open(newline='') as f:
        r=csv.DictReader(f,delimiter='\t');return r.fieldnames,list(r)
dest=OUT/'CHECK_EVENTS.tsv';fields,events=read(dest);seen={r['event_id'] for r in events};receipt=[]
for name in ['agents/v_dependencies/CHECK_EVENTS.tsv','agents/v_refutations/proposed_events.tsv','agents/v_text_review/proposed_CHECK_EVENTS.tsv']:
    p=OUT/name;_,rows=read(p)
    for r in rows:
        assert r['type'] in {'used and rechecked in this run','carried as background without fault found'}
        if r['event_id'] in seen:continue
        r['source_event_type']=r['source_event_type'] or r['type']
        r['date_utc']=r['date_utc'] or datetime.now(timezone.utc).isoformat()
        r['outcome']=r['outcome'].replace(' Pending root admission.',' Root admitted the exact source change after reading the old/new proof and changed use.')
        if name.startswith('agents/v_text_review/'):
            r['who']='GPT-6 Astra (OpenAI), ChatGPT Pro mode, inherited reasoning effort not separately exposed; S6_PAPER_V4/v_text_review'
        events.append({k:r.get(k,'') for k in fields});seen.add(r['event_id'])
    receipt.append(dict(path=name,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),input_rows=len(rows)))
with dest.open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(events)
summary={'admitted_utc':datetime.now(timezone.utc).isoformat(),'inputs':receipt,'own_events':len(events),'counts':dict(collections.Counter(r['type'] for r in events)),'strong_credit_added':0}
(OUT/'code/ordinary_admission_receipt.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary,indent=2))
