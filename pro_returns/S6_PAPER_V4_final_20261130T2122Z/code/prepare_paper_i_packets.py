"""Prepare exact statement-only Paper I packets; keep printed proofs private.

All copied source extracts are temporary under scratch_checks and excluded from
archives. This program emits no mathematical check and reads no checker work.
"""
from pathlib import Path
from datetime import datetime,timezone
import csv,hashlib,json,re,sys
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'S6_PAPER_V4'
assert (OUT/'code/v_phase_admission.json').exists()
SOURCE=ROOT/'sources/S6_series_I_public_v1.tex'
text=SOURCE.read_text();source_hash=hashlib.sha256(text.encode()).hexdigest()
assert source_hash=='e9674156fcfb86ef391040a7fb9e6db91fdcd11b9139eee788ee0e53325e5612'
body=text.index(r'\begin{document}')
ENV=re.compile(r'\\begin\{(maintheorem|theorem|lemma|proposition|corollary|definition|remark|cited|counterexample|example|claim|computed)\}')
REF=re.compile(r'\\(?:SeriesRef|SRef|cref|Cref|ref|eqref)\*?\{([^}]+)\}')
def clean(s):
    # Strip nonprinting record metadata, which may contain old audit narration.
    pattern=r'\StatementRecord'
    while pattern in s:
        start=s.index(pattern);pos=start+len(pattern)
        for _ in range(4):
            while s[pos].isspace():pos+=1
            assert s[pos]=='{';depth=1;pos+=1
            while depth:
                if s[pos]=='\\':pos+=2;continue
                depth+=(s[pos]=='{')-(s[pos]=='}');pos+=1
        s=s[:start]+s[pos:]
    return s
items=[]
for m in ENV.finditer(text,body):
    e=text.index('\\end{'+m[1]+'}',m.end())+len('\\end{'+m[1]+'}')
    statement=text[m.start():e];labels=re.findall(r'\\label\{([^}]+)\}',statement)
    if not labels:continue
    pm=re.search(r'\\StatementRecord\{([^}]+)\}',statement)
    sid=pm[1] if pm else labels[0]
    # The printed proof must be the immediately following proof environment.
    after=text[e:];p=re.match(r'(?:\s|%[^\n]*\n)*\\begin\{proof\}',after)
    proof='';end=e
    if p:
        start=e+p.end()-len(r'\begin{proof}');depth=0
        for token in re.finditer(r'\\(begin|end)\{proof\}',text[start:]):
            depth+=1 if token[1]=='begin' else -1
            if depth==0:end=start+token.end();proof=text[start:end];break
    row=dict(sid=sid,kind=m[1],labels=labels,owned_labels=re.findall(r'\\label\{([^}]+)\}',text[m.start():end]),
        tags=re.findall(r'\\hypertarget\{tag-([^}]+)\}',statement),
        start=m.start(),end=e,proof_end=end,statement=statement,proof=proof,
        line=text.count('\n',0,m.start())+1,endline=text.count('\n',0,end)+1)
    items.append(row)
bylabel={l:r for r in items for l in r['owned_labels']}
with (OUT/'S6_PAPER_V4_paper_I_counts.tsv').open() as f: counts=list(csv.DictReader(f,delimiter='\t'))
targets=[dict(r,needed=str(3-int(r['recomputed_before']))) for r in counts if int(r['recomputed_before'])<3]
assert len(targets)==62 and sum(int(r['needed']) for r in targets)==84
private=ROOT/'scratch_checks/paper_i_private';private.mkdir(parents=True,exist_ok=True)
packdir=ROOT/'scratch_checks/paper_i_packets';packdir.mkdir(parents=True,exist_ok=True)
meta=[];missing=[]
for c in targets:
    target=bylabel[c['label']]
    if not target['proof'] and target['kind']!='remark':missing.append(c['label'])
    refs={l.strip() for group in REF.findall(target['statement']+'\n'+target['proof']) for l in group.split(',')}
    selected={bylabel[l]['sid']:bylabel[l] for l in refs if l in bylabel and bylabel[l]['sid']!=target['sid']}
    # Supply the most recent definition in the section for otherwise implicit
    # notation, and the common convention datum, as statements only.
    prev=[r for r in items if r['kind']=='definition' and r['start']<target['start']]
    for r in prev[-2:]:selected.setdefault(r['sid'],r)
    common=bylabel.get('def:common-conventions')
    if common and target['sid']!=common['sid']:selected.setdefault(common['sid'],common)
    content=f'# Paper I target {c["tag"]}: {c["label"]}\n\nDerive the complete statement from its hypotheses and supplied/cited results before target-proof access. Keep the exact marked maps and signs. Save all new programs and output. Request missing datum from root; do not open the whole source or historical checks.\n\n## Target statement\n\n```tex\n'+clean(target['statement'])+'\n```\n'
    for sid,s in sorted(selected.items(),key=lambda pair:pair[1]['line']):
        content+='\n## Supplier statement '+sid+'\n\n```tex\n'+clean(s['statement'])+'\n```\n'
    cites={k.strip() for g in re.findall(r'\\cite\w*\*?(?:\[[^\]]*\])*\{([^}]+)\}',target['statement']+'\n'+target['proof']) for k in g.split(',')}
    bib=[]
    for key in sorted(cites):
        bm=re.search(r'\\bibitem(?:\[[^\]]*\])?\{'+re.escape(key)+r'\}',text)
        if bm:
            be=re.search(r'\\(?:bibitem|end\{thebibliography\})',text[bm.end():])
            bib.append(text[bm.start():bm.end()+be.start() if be else len(text)])
    if bib:content+='\n## Cited bibliography entries\n\n```tex\n'+'\n'.join(bib)+'\n```\n'
    packet=packdir/(c['tag']+'.md');packet.write_text(content)
    proof=private/(c['tag']+'_printed.tex');proof.write_text(target['statement']+'\n'+target['proof'])
    meta.append(dict(label=c['label'],tag=c['tag'],kind=c['kind'],current_kind=target['kind'],current_owner=target['sid'],has_immediate_proof=bool(target['proof']),before=int(c['recomputed_before']),needed=int(c['needed']),
        lines=[target['line'],target['endline']],statement_lines=target['statement'].count('\n')+1,proof_lines=target['proof'].count('\n')+1,
        statement_sha256=hashlib.sha256(target['statement'].encode()).hexdigest(),proof_sha256=hashlib.sha256(target['proof'].encode()).hexdigest(),
        packet_sha256=hashlib.sha256(content.encode()).hexdigest(),packet_path=str(packet.relative_to(ROOT)),supplier_ids=list(selected),
        cited_keys=sorted(cites),unresolved_reference_labels=sorted(l for l in refs if l not in bylabel)))
metadata={k:r for r in meta for k in [r['label']]}
target_ids=set(metadata)
def priority(r):
    # Source dependency order is the primary ordering. Foundational early results
    # feed the headline construction before the later arithmetic appendices.
    return r['lines'][0]
ordered=sorted(meta,key=priority)
zeros=[r for r in ordered if r['needed']==3];singles=[r for r in ordered if r['needed']==1]
assert len(zeros)==11 and len(singles)==51
queues={letter:sorted(zeros+singles[index::3],key=priority) for index,letter in enumerate('ABC')}
for letter,q in queues.items():
    qpath=packdir/('QUEUE_'+letter+'.json')
    qpath.write_text(json.dumps([dict(check_id=f'PI-{r["tag"]}-{letter}',**r) for r in q],indent=2)+'\n')
manifest={'prepared_utc':datetime.now(timezone.utc).isoformat(),'source_sha256':source_hash,'results':62,'checks_required':84,
    'missing_immediate_proofs':missing,'targets':meta,'queues':{k:[f'PI-{r["tag"]}-{k}' for r in q] for k,q in queues.items()},
    'scope':'Statement and supplier-statement packets only; exact target proofs withheld until explicit root release after full frozen artifact reading.'}
(OUT/'code/paper_i_packet_manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
# Source extracts never enter the deliverable tree.
(ROOT/'scratch_checks/paper_i_catalog.json').write_text(json.dumps(items,indent=2)+'\n')
print(json.dumps({'source_sha256':source_hash,'targets':len(meta),'checks':84,'missing_proofs':missing,
    'queues':{k:[(r['tag'],r['proof_lines'],r['lines'][0]) for r in q] for k,q in queues.items()}},indent=2))
assert not missing,'Resolve proof ownership before release.'
