"""Regenerate each current V statement's actual events and reference backlinks.

Attached parser and cp219 events remain unchanged inputs.  Reference edges and
shared historical events never acquire proof-check credit from this program.
"""
from pathlib import Path
import argparse,collections,csv,hashlib,importlib.util,json,re
csv.field_size_limit(10**9)
p=argparse.ArgumentParser();p.add_argument('--build',default='v4_candidate_current');a=p.parse_args()
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'S6_PAPER_V4';SERIES=ROOT/'sources/S6_SERIES_PUBLISH_checkpoint_117'
parser_path=SERIES/'agents/provenance/code/S6_SERIES_PUBLISH_recompute_records.py'
spec=importlib.util.spec_from_file_location('attached_parser',parser_path);parser=importlib.util.module_from_spec(spec);spec.loader.exec_module(parser)
def rows(p):
    with p.open() as f:return list(csv.DictReader(f,delimiter='\t'))
def esc(s):return str(s).replace('|','\\|').replace('\n','<br>')
source=OUT/'S6_SERIES_PUBLISH_V.tex';text=source.read_text();sts=parser.statements(source)
aux=(ROOT/'scratch_checks'/a.build/'paper.aux').read_text()
labels={m[1]:(m[2],m[3]) for m in re.finditer(r'\\newlabel\{([^}]+)\}\{\{([^{}]*)\}\{([^{}]*)\}',aux) if not m[1].endswith('@cref')}
tags=rows(SERIES/'S6_SERIES_PUBLISH_tags.tsv');by_label={r['label']:r for r in tags};tag_alias={'tag:'+r['tag']:r['label'] for r in tags}
owners={label:s['statement_id'] for s in sts for label in s['owned_labels']};by_id={s['statement_id']:s for s in sts}
subjects=set(by_id)|{l for l in owners if l in by_label and by_label[l]['kind']=='statement'}
by_owner=collections.defaultdict(list)
for sid in subjects:by_owner[owners.get(sid,sid)].append(sid)
events=rows(SERIES/'CHECK_EVENTS.tsv')+rows(OUT/'CHECK_EVENTS.tsv');seen=set();active=[]
for e in events:
    assert e['event_id'] not in seen,e['event_id'];seen.add(e['event_id'])
    if 'withdrawn' not in e['outcome'].lower():active.append(e)
event_groups=collections.defaultdict(list);outline_groups=collections.defaultdict(list)
for e in active:
    sid=tag_alias.get(e['statement_id'],e['statement_id'])
    if sid in subjects:event_groups[owners.get(sid,sid)].append(e)
    for s in sts:
        if s['kind']=='maintheorem' and e['statement_id'].startswith(s['statement_id']+' step '):outline_groups[s['statement_id']].append(e)
graph={s['statement_id']:sorted({owners.get(r,r) for r in s['refs']} - {s['statement_id']}) for s in sts}
reverse=collections.defaultdict(set)
for caller,refs in graph.items():
    for target in refs:reverse[target].add(caller)
dep=rows(OUT/'S6_PAPER_V4_dependencies.tsv');foreign={r['cited_label']:r for r in dep if r['cited_label']}
def link(sid):
    if sid in by_id:
        s=by_id[sid];num=labels.get(sid,('', ''))[0]
        return f'[V.{num or sid}](#tag-{s["tag"]})'
    if sid in foreign:
        r=foreign[sid]
        return f'[{r["cited_current_number"]}](S6_SERIES_PUBLISH_checks_{r["cited_paper"]}.md#tag-{r["cited_tag"]})'
    if sid in labels:return f'V equation/section {labels[sid][0]} (`{sid}`)'
    return f'`{sid}`'
sha=hashlib.sha256(source.read_bytes()).hexdigest();pdf=ROOT/'scratch_checks'/a.build/'paper.pdf'
lines=['# Paper V: current statement checks and reference backlinks','',f'Source SHA-256: `{sha}`. PDF build: `{a.build}`; PDF SHA-256: `{hashlib.sha256(pdf.read_bytes()).hexdigest()}`.','',
'The event inputs are checkpoint219 CHECK_EVENTS.tsv and this run’s CHECK_EVENTS.tsv. Each event_id appears once, with its original author, effort, date, type, outcome and evidence group. Explicitly retained statement aliases are attached to their current owner without duplicating an event. Withdrawn events are excluded. Outline-step checks remain separate from whole-statement events. Reference lists describe the current printed statement, immediate proof and own main-theorem outline; hidden historical metadata is excluded. A reference edge supplies no mathematical-check credit. The detailed cross-paper census, including historical metadata uses, is in S6_PAPER_V4_dependencies.tsv.','']
for s in sts:
    sid=s['statement_id'];num,page=labels.get(sid,('unresolved','unresolved'))
    line=int(s['line']);first=text.splitlines()[line-1]
    title=re.search(r'\\begin\{[^}]+\}\[([^\n]*)\]',first)
    title=title[1] if title else sid
    lines += [f'<a id="tag-{s["tag"]}"></a>','',f'## V.{num} — {title}','',f'Kind: {s["kind"]}. Page: {page}. Source line: {line}. Primary identifier: `{sid}`.','',
              'Retained statement identities: '+', '.join('`'+i+'`' for i in sorted(by_owner[sid]))+'.','',
              '### Uses and used by','',
              'Uses (current explicit references): '+(', '.join(link(i) for i in graph[sid]) or 'none')+'.','',
              'Used by (reverse current V reference edges): '+(', '.join(link(i) for i in sorted(reverse[sid])) or 'none')+'.','']
    if s['kind']=='maintheorem':
        lines += ['Introductory outline back-link: the manuscript’s `outline-V-'+sid.rsplit(':',1)[-1]+'` target.','']
    else:
        mains=[i for i in reverse[sid] if i in by_id and by_id[i]['kind']=='maintheorem']
        lines += ['Main-theorem back-links: '+(', '.join(link(i) for i in sorted(mains)) or 'none')+'.','']
    ev=event_groups[sid];count=collections.Counter(e['type'] for e in ev)
    lines += ['### Check events','', 'Recorded statement-event associations: '+('; '.join(f'{v} {k}' for k,v in sorted(count.items())) or 'none')+'.','']
    if ev:
        lines+=['| Event | Subject | Date | Who and effort | Type | Outcome | Evidence |','|---|---|---|---|---|---|---|']
        for e in ev:
            evidence='; '.join(filter(None,[e.get('where',''),e.get('evidence_group',''),e.get('source_file','')]))
            lines.append('| '+' | '.join(esc(x) for x in [e['event_id'],e['statement_id'],e['date'],e['who'],e['type'],e['outcome'],evidence])+' |')
        lines.append('')
    if outline_groups[sid]:
        lines += ['### Separately scoped outline-step events','', '| Event | Step | Date | Who and effort | Type | Outcome |','|---|---|---|---|---|---|']
        for e in outline_groups[sid]:lines.append('| '+' | '.join(esc(e[k]) for k in ['event_id','statement_id','date','who','type','outcome'])+' |')
        lines.append('')
(OUT/'S6_SERIES_PUBLISH_checks_V.md').write_text('\n'.join(lines)+'\n')
summary={'source_sha256':sha,'build':a.build,'statements':len(sts),'subjects':len(subjects),'events':sum(len(v) for v in event_groups.values()),'outline_events':sum(len(v) for v in outline_groups.values()),'unresolved_statement_pages':[s['statement_id'] for s in sts if s['statement_id'] not in labels],'reference_edges':sum(map(len,graph.values())),'parser_sha256':hashlib.sha256(parser_path.read_bytes()).hexdigest()}
(OUT/'code/v_checks_regeneration.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary,indent=2))
