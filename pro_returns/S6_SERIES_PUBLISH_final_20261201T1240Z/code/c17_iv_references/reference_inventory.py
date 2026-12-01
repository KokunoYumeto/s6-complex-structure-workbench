"""Inventory visible citation uses with exact source spans; no review credit.

Four-argument StatementRecord metadata and TeX comments are excluded. Citations
are parsed across line breaks, preserving exact old text for review proposals.
"""
from pathlib import Path
import bisect,csv,hashlib,json,re

W=Path(__file__).resolve().parents[2]
O=Path(__file__).parent
S=(W/'S6_SERIES_PUBLISH_IV.tex').read_text()
O.mkdir(exist_ok=True)
(O/'source_review_snapshot.tex').write_text(S)
starts=[0]+[m.end() for m in re.finditer('\n',S)]

def group(i,left='{',right='}'):
    while S[i].isspace():i+=1
    assert S[i]==left,(i,S[i:i+100])
    start=i;depth=1;i+=1
    while depth:
        if S[i]=='\\':i+=2;continue
        if S[i]==left:depth+=1
        elif S[i]==right:depth-=1
        i+=1
    return S[start+1:i-1],i

hidden=[]
for m in re.finditer(r'\\StatementRecord\s*\{',S):
    i=m.end()-1
    for _ in range(4):_,i=group(i)
    hidden.append((m.start(),i))
comments=[]
for m in re.finditer(r'(?<!\\)%[^\n]*',S):comments.append(m.span())
lo=S.index(r'\begin{document}');hi=S.index(r'\begin{thebibliography}')
record_starts=[]
for m in re.finditer(r'\\StatementRecord\{([^}]+)\}',S):record_starts.append((m.start(),m[1]))
record_positions=[x[0] for x in record_starts]
rows=[]
for m in re.finditer(r'\\cite(?:t|p)?\b',S):
    if not lo<m.start()<hi or any(a<=m.start()<b for a,b in hidden+comments):continue
    i=m.end();locators=[]
    while S[i].isspace():i+=1
    while S[i]=='[':
        x,i=group(i,'[',']');locators.append(x)
        while S[i].isspace():i+=1
    if S[i]!='{':continue
    keys,end=group(i)
    j=bisect.bisect_right(record_positions,m.start())-1
    sid=record_starts[j][1] if j>=0 else 'frontmatter'
    for key in keys.split(','):
        rows.append({'key':key.strip(),'line':bisect.bisect_right(starts,m.start()),'start':m.start(),'end':end,'preceding_record':sid,'locator':' | '.join(locators),'exact_citation':S[m.start():end],'review_status':'awaiting actual primary-passage comparison'})
with (O/'visible_citation_occurrences.tsv').open('w',newline='') as f:
    out=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n');out.writeheader();out.writerows(rows)
bm=list(re.finditer(r'\\bibitem(?:\[[^\n]*?\])?\{([^}]+)\}',S))
bs=[]
for n,m in enumerate(bm):
    end=bm[n+1].start() if n+1<len(bm) else S.index(r'\end{thebibliography}',m.end())
    text=S[m.start():end].rstrip()
    citations=[r for r in rows if r['key']==m[1]]
    bs.append({'key':m[1],'visible_uses':len(citations),'visible_locators':sorted({r['locator'] for r in citations}),'entry':text,'urls':re.findall(r'\\url\{([^}]+)\}',text),'doi':re.findall(r'\\doi\{([^}]+)\}',text)})
(O/'bibliography_inventory.json').write_text(json.dumps(bs,indent=2)+'\n')
with (O/'visible_citation_census.tsv').open('w',newline='') as f:
    out=csv.writer(f,delimiter='\t',lineterminator='\n');out.writerow(['key','visible_uses','locators'])
    for r in bs:out.writerow([r['key'],r['visible_uses'],' || '.join(x.replace('\n',' ') for x in r['visible_locators'])])
summary={'source_sha256':hashlib.sha256(S.encode()).hexdigest(),'bibliography_entries':len(bs),'visible_citation_occurrences':len(rows),'visible_keys':len({r['key'] for r in rows}),'unused_visible_keys':[r['key'] for r in bs if not r['visible_uses']],'method':'balanced argument parse, metadata/comments excluded; inventory only, no mathematical or source-reading credit'}
(O/'inventory_summary.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary,indent=2))
