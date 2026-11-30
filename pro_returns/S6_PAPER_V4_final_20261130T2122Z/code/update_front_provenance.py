"""Update version-four front matter with the current explicitly scoped counts."""
from pathlib import Path
import csv,json,re
from datetime import datetime,timezone
csv.field_size_limit(10**9)
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'S6_PAPER_V4'
p=OUT/'S6_SERIES_PUBLISH_V.tex';old=p.read_text();new=old
counts=json.loads((OUT/'code/current_v_counts.json').read_text())['counts']
patches=[]
def replace(a,b,reason):
    global new
    if a==b:return
    assert new.count(a)==1,a[:80]
    patches.append({'old':a,'new':b,'reason':reason,'v3_line':old[:old.find(a)].count('\n')+1 if a in old else 0})
    new=new.replace(a,b,1)
if '\\date{21 November 2026}' in new:
    replace(r'\date{21 November 2026}',r'\date{30 November 2026}','Date the version-four revision.')
anchor='the interface exposed no separate numerical setting.'
addition='''
Claude Opus 5.5 (Anthropic), at effort max, prepared version~3 on
22 November 2026. GPT-6 Astra (OpenAI), in ChatGPT Pro mode with
the inherited reasoning setting and no separately exposed numerical
setting, revised version~4 on 30 November 2026. This revision compared
the uses of the other four papers with their current statements,
examined the recorded refutations and proof refinements, and reviewed
the complete text and its cited inputs. The records identify the
scope and method of each additional check.'''
if 'revised version~4 on 30 November 2026' not in new:
    replace(anchor,anchor+addition,'Add the required version-three and version-four model, effort, date and actual review scopes in methodology.')
m=re.search(r'\d+ examinations of proof steps, \d+ independent re-derivations, and\n\d+ computations or formal certificates\.',new);assert m
replace(m[0],f"{counts['targeted proof check']} examinations of proof steps, {counts['independent re-proof']} independent re-derivations, and\n{counts['computation or formal certificate']} computations or formal certificates.",'Recompute retained statement-check associations from cp219 plus this run; do not promote exposed reviews.')
m=re.search(r'The \d+ readings associated with the current statements are\nrecorded separately\.',new);assert m
replace(m[0],f"The {counts['used and rechecked in this run']} readings associated with the current statements are\nrecorded separately.",'Update the ordinary-reading association total from the exact combined ledger.')
a=r'''The sources, programs and check records are available on the
\href{\SsixRecordsPage}{records page for this paper}.'''
b=r'''The historical sources, programs and check records are indexed on the
\href{\SsixRecordsPage}{records page for this paper}.'''
if a in new:replace(a,b,'Distinguish the verified historical repository pin from this revision’s accompanying records, which have not been published to that commit.')
if not patches:
    print('Front-matter counts already current.');raise SystemExit
f=OUT/'S6_SERIES_PUBLISH_defects_V.tsv'
with f.open(newline='') as stream:reader=csv.DictReader(stream,delimiter='\t');fields=reader.fieldnames;rows=list(reader)
last=max(int(r['change_id'].split('-')[-1]) for r in rows if re.match(r'V-\d+$',r['change_id']))
for i,r in enumerate(patches,1):
    row={k:'' for k in fields};row.update(change_id=f'V-{last+i:05d}',type='D15',statement_id='',old_location='published v3 methodology / title date',old_page='pending baseline mapping',new_location='version4 methodology / title date',new_page='pending final PDF',old_text=r['old'],new_text=r['new'],reason=r['reason'],review_status='scoped record update; exact event recount completed; final page check pending',page_mapping_method='final label/source mapping pending');rows.append(row)
p.write_text(new,newline='\n')
with f.open('w',newline='') as stream:w=csv.DictWriter(stream,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
print(json.dumps({'time':datetime.now(timezone.utc).isoformat(),'edits':len(patches),'counts':counts},indent=2))
