"""Recompute statement-linked check counts from the supplied checkpoint and this run."""
from pathlib import Path
import csv, json, collections

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'S6_PAPER_V4'
SERIES=ROOT/'sources/S6_SERIES_PUBLISH_checkpoint_117'
STRONG={'targeted proof check','independent re-proof','computation or formal certificate'}

def read(path,delimiter='\t'):
    with path.open(newline='',encoding='utf-8-sig') as f: return list(csv.DictReader(f,delimiter=delimiter))

def aliases(row): return {row.get(k,'').strip() for k in ['label','s6_09_label','source_id']} - {''}

inventory=read(SERIES/'S6_SERIES_PUBLISH_inventory.csv',',')
base_events=read(SERIES/'CHECK_EVENTS.tsv')
new_events=read(OUT/'CHECK_EVENTS.tsv')
index=collections.defaultdict(list)
for e in base_events: index[e['statement_id']].append(e)
new_index=collections.defaultdict(list)
for e in new_events: new_index[e['statement_id']].append(e)
active=lambda e: 'withdrawn' not in e.get('outcome','').lower()
lookup={r['label']:r for r in inventory if r['paper']=='I' and r.get('completion_state')=='Paper I gate complete'}
supplied=read(ROOT/'inputs/PAPER_I_CHECK_COUNTS.tsv')
checks=[]; disagreements=[]
for row in supplied:
    inv=lookup[row['label']]
    old=[e for a in aliases(inv) for e in index[a] if active(e)]
    new=[e for a in aliases(inv) for e in new_index[a] if active(e)]
    before=sum(e['type'] in STRONG for e in old)
    after=before+sum(e['type'] in STRONG for e in new)
    result={'label':row['label'],'tag':row['tag'],'kind':row['kind'],'supplied_count':row['strong_events'],'recomputed_before':before,'recomputed_after':after,'needed':max(0,3-after),'aliases':' | '.join(sorted(aliases(inv)))}
    checks.append(result)
    if before!=int(row['strong_events']): disagreements.append(result)
with (OUT/'S6_PAPER_V4_paper_I_counts.tsv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(checks[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(checks)

v=[r for r in inventory if r['paper']=='V']
vcounts=collections.Counter(); vcounts_new=collections.Counter()
for row in v:
    for a in aliases(row):
        for e in index[a]:
            if active(e): vcounts[e['type']]+=1
        for e in new_index[a]:
            if active(e): vcounts_new[e['type']]+=1
summary={'base_events':len(base_events),'new_events':len(new_events),'paper_I_statements':len(checks),'paper_I_below_three_before':sum(x['recomputed_before']<3 for x in checks),'paper_I_below_three_after':sum(x['recomputed_after']<3 for x in checks),'paper_I_missing_checks':sum(x['needed'] for x in checks),'before_histogram':dict(collections.Counter(x['recomputed_before'] for x in checks)),'supplied_count_disagreements':disagreements,'V_inventory_rows':len(v),'V_all_inventory_alias_link_counts':dict(vcounts),'V_new_inventory_alias_link_counts':dict(vcounts_new)}
(OUT/'code/recomputed_counts.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary,indent=2))
assert not disagreements, 'Supplied counts disagree with recomputation'
