"""Read-only per-paper selection using recovered selectors; no event credit."""
from pathlib import Path
import importlib.util,sys,csv,json,hashlib,collections,datetime
sys.dont_write_bytecode=True
W=Path(__file__).resolve().parents[2];O=Path(__file__).parent
csv.field_size_limit(100_000_000)
def rows(p):
 with Path(p).open() as f:return list(csv.DictReader(f,delimiter='\t'))
def module(name,path):
 sp=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(sp);sys.modules[name]=m;sp.loader.exec_module(m);return m
T=('targeted proof check','independent re-proof','computation or formal certificate','used and rechecked in this run','carried as background without fault found',"refuted, with the refined statement's id")
excluded=set(json.loads((W/'code/c17_recovery_232/event_classification.json').read_text())['excluded_documentary_event_ids']);raw=rows(W/'CHECK_EVENTS.tsv');assert len(raw)==len({r['event_id'] for r in raw})
def canonical(r):
 z=dict(r)
 if z['type']=='used and rechecked':z['type']='used and rechecked in this run'
 return z
events=[canonical(r) for r in raw if r['event_id'] not in excluded]
def tally(es):
 c=collections.Counter(r['type'] for r in es);assert set(c)<=set(T),c
 return dict(total=len(es),counts={k:c[k] for k in T},groups_with_event_fallback=len({r['evidence_group'] or r['event_id'] for r in es}),named_groups=len({r['evidence_group'] for r in es if r['evidence_group']}),ungrouped_associations=sum(not r['evidence_group'] for r in es))
result=dict(utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),ledger_rows=len(raw),ledger_sha256=hashlib.sha256((W/'CHECK_EVENTS.tsv').read_bytes()).hexdigest(),type_count_map={'used and rechecked':'used and rechecked in this run'},excluded_documentary_event_ids=sorted(excluded),retained_attribution_only_event='ce:ffec8cb5bcc94245b592',papers={})
p=module('recovery_provenance_parser',W/'agents/provenance/code/S6_SERIES_PUBLISH_recompute_records.py');ht=rows(W.parent/'S6_SERIES_GRIND_tags.tsv');bylabel={r['label']:r for r in ht};aliases={'tag:'+r['tag']:r['label'] for r in ht}
for paper in ('I','IV','V'):
 st=p.statements(W/f'S6_SERIES_PUBLISH_{paper}.tex');active={r['statement_id'] for r in st};owners={label:r['statement_id'] for r in st for label in r['owned_labels']};subjects=active|{label for label in owners if bylabel.get(label,{}).get('kind')=='statement'}
 sel=[r for r in events if aliases.get(r['statement_id'],r['statement_id']) in subjects];mains={r['statement_id'] for r in st if r['kind']=='maintheorem'};outline=[r for r in events if any(r['statement_id'].startswith(sid+' step ') for sid in mains)]
 result['papers'][paper]=dict(selector='Recovered provenance parser: current printed owners plus explicitly retained historical statement labels; exact tag resolution; no outcome substring exclusion',current_owners=len(active),subject_identifiers=len(subjects),**tally(sel),outlines=tally(outline),selected_event_ids=[r['event_id'] for r in sel])
m=module('recovery_ii_selector',W/'code/S6_SERIES_PUBLISH_c4_derive_II.py');old=m.read_rows
def r2(path,delimiter='\t'):
 fields,rs=old(path,delimiter)
 if Path(path).name=='CHECK_EVENTS.tsv':rs=[canonical(r) for r in rs if r['event_id'] not in excluded]
 return fields,rs
m.read_rows=r2;d=m.current_data();result['papers']['II']=dict(selector='Unchanged c4 current_data subject/alias rule, explicit documentary exclusions and exact derived type-spelling map',current_owners=len(d['active']),subject_identifiers=len(d['subjects']),**tally(d['selected']),selected_event_ids=[r['event_id'] for r in d['selected']])
m=module('recovery_iii_selector',W/'code/S6_SERIES_PUBLISH_c9_III_check_counts.py');old3=m.C8.read_rows
def r3(path):
 rs=old3(path)
 if Path(path).name=='CHECK_EVENTS.tsv':rs=[canonical(r) for r in rs if r['event_id'] not in excluded]
 return rs
m.C8.read_rows=r3;d=m.current_data()
basis=json.loads((W/'code/c17_iii_counts_final_basis.json').read_text());byevent={r['event_id']:r for r in events};primary={r.statement_id:r for r in d['statements']};extra={}
for a in basis['literal_intake_associations']:
 r=byevent[a['event_id']];assert r['statement_id']==a.get('literal_recorded_subject',a.get('statement_id')),a['event_id'];sid=a['current_primary_subject'];assert sid in primary and primary[sid].tag==a.get('verified_primary_tag',a.get('tag')),a;extra[a['event_id']]=sid
ids={r['event_id'] for r in d['selected']}|set(extra);sel=[r for r in events if r['event_id'] in ids];assert m.C8.WITHDRAWN_EVENT not in ids
result['papers']['III']=dict(selector='Recovered c9/c8 selection plus all101 exact literal mappings from recovered c17_iii_counts_final_basis (8 already in c9,93 additional); exact withdrawn Euler exclusion and documentary exclusions',current_owners=len(d['active']),subject_identifiers=len(d['subjects']),**tally(sel),whole_withdrawal=m.C8.WITHDRAWN_EVENT,literal_intake_mappings=len(extra),selected_event_ids=[r['event_id'] for r in sel])
for paper,r in result['papers'].items():r['source_sha256']=hashlib.sha256((W/f'S6_SERIES_PUBLISH_{paper}.tex').read_bytes()).hexdigest()
(O/'counts.json').write_text(json.dumps(result,indent=2)+'\n')
for paper in ('I','II','III','IV','V'):print(paper,json.dumps({k:v for k,v in result['papers'][paper].items() if k not in ('selected_event_ids','selector')}))
print('ledger',result['ledger_rows'],result['ledger_sha256']);print('excluded',sorted(excluded))
