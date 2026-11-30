"""Recompute current Paper V statement scopes from cp219 plus this run.

The attached parser is reused as supplied and its SHA-256 is recorded. Counts
select each event once; consolidated identities are retained without multiplying
an event by the number of aliases. This script does not award mathematical checks.
"""
from pathlib import Path
import collections,csv,hashlib,importlib.util,json,re
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'S6_PAPER_V4';SERIES=ROOT/'sources/S6_SERIES_PUBLISH_checkpoint_117'
parser_path=SERIES/'agents/provenance/code/S6_SERIES_PUBLISH_recompute_records.py'
spec=importlib.util.spec_from_file_location('supplied_record_parser',parser_path)
parser=importlib.util.module_from_spec(spec);spec.loader.exec_module(parser)

def rows(path):
    with path.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))

sts=parser.statements(OUT/'S6_SERIES_PUBLISH_V.tex')
tags=rows(SERIES/'S6_SERIES_PUBLISH_tags.tsv')
by_label={r['label']:r for r in tags}
tag_alias={'tag:'+r['tag']:r['label'] for r in tags}
owners={label:s['statement_id'] for s in sts for label in s['owned_labels']}
active={s['statement_id'] for s in sts}
subjects=active | {s for s in owners if s in by_label and by_label[s]['kind']=='statement'}
events=rows(SERIES/'CHECK_EVENTS.tsv')+rows(OUT/'CHECK_EVENTS.tsv')
seen=set();active_events=[];withdrawn=[]
for e in events:
    identity=e['event_id']
    assert identity not in seen,identity
    seen.add(identity)
    if 'withdrawn' in e['outcome'].lower():withdrawn.append(e);continue
    active_events.append(e)
selected=[e for e in active_events if tag_alias.get(e['statement_id'],e['statement_id']) in subjects]
main={s['statement_id'] for s in sts if s['kind']=='maintheorem'}
outline=[e for e in active_events if any(e['statement_id'].startswith(m+' step ') for m in main)]
counts=collections.Counter(e['type'] for e in selected)
summary={'parser_input':str(parser_path.relative_to(ROOT)),'parser_sha256':hashlib.sha256(parser_path.read_bytes()).hexdigest(),'source_sha256':hashlib.sha256((OUT/'S6_SERIES_PUBLISH_V.tex').read_bytes()).hexdigest(),'statements':len(sts),'subject_identifiers':len(subjects),'current_associations':len(selected),'counts':dict(counts),'outline_associations':len(outline),'outline_counts':dict(collections.Counter(e['type'] for e in outline)),'withdrawn_selected':sum(tag_alias.get(e['statement_id'],e['statement_id']) in subjects for e in withdrawn)}
(OUT/'code/current_v_counts.json').write_text(json.dumps(summary,indent=2)+'\n')
with (OUT/'S6_PAPER_V4_current_statement_aliases.tsv').open('w',newline='') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['current_statement_id','retained_statement_id'])
    for sid in sorted(subjects):w.writerow([owners.get(sid,sid),sid])
print(json.dumps(summary,indent=2))
