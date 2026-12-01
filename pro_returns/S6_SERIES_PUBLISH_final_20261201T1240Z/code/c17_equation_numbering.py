"""Whole-IV equation order and alternate-label audit on both actual builds."""
from pathlib import Path
import re,json,collections,argparse,hashlib
from datetime import datetime,timezone
W=Path(__file__).resolve().parents[1]
R=W.parents[1]
parser=argparse.ArgumentParser()
parser.add_argument('--current-aux',default=str(R/'scratch_checks/iv_repair_b_current/paper.aux'))
parser.add_argument('--legacy-aux',default=str(R/'scratch_checks/iv_baseline_legacy/paper.aux'))
parser.add_argument('--batch',default='')
args=parser.parse_args()
def group(s,pos):
    assert s[pos]=='{';start=pos+1;depth=1;pos+=1
    while depth:
        if s[pos]=='{' and (pos==0 or s[pos-1]!='\\'):depth+=1
        elif s[pos]=='}' and (pos==0 or s[pos-1]!='\\'):depth-=1
        pos+=1
    return s[start:pos-1],pos
def aux_records(p):
    records={};order=[]
    for l in p.read_text().splitlines():
        if not l.startswith('\\newlabel{'):continue
        key,k=group(l,len('\\newlabel'));raw,k=group(l,k);parts=[];j=0
        while j<len(raw):
            if raw[j]=='{':v,j=group(raw,j);parts.append(v)
            else:j+=1
        if key in records:assert records[key]==parts,(key,records[key],parts)
        records[key]=parts;order.append(key)
    return records,order
s=(W/'S6_SERIES_PUBLISH_IV.tex').read_text()
assert r'\numberwithin{equation}{section}' in s
assert not re.search(r'\\tag\*?\{|\\(?:setcounter|addtocounter)\{equation\}',s)
eqs=[]
for m in re.finditer(r'\\begin\{equation\}(.*?)\\end\{equation\}',s,re.S):
    labels=re.findall(r'\\label\{([^}]+)\}',m[1]);eqs.append((s[:m.start()].count('\n')+1,labels))
summaries=[];maps=[]
for mode,b in [('legacy',args.legacy_aux),('current',args.current_aux)]:
    p=Path(b);a,order=aux_records(p)
    unique=[];seen=set()
    for key in order:
        parts=a[key]
        if len(parts)>3 and parts[3].startswith('equation.') and parts[3] not in seen:
            seen.add(parts[3]);unique.append((key,parts[0],parts[1],parts[3]))
    last={};numeric=[]
    for key,num,page,anchor in unique:
        assert re.fullmatch(r'\d+\.\d+',num),(key,num)
        section,index=map(int,num.split('.'));prior=last.get(section,0)
        assert index==prior+1,(mode,key,section,index,prior)
        last[section]=index;numeric.append([num,page,anchor])
    aliases=0
    for line,labels in eqs:
        if not labels:continue
        parts=[a[k]for k in labels]
        assert all(p[0]==parts[0][0] and p[1]==parts[0][1] and p[3]==parts[0][3]for p in parts),(line,labels,parts)
        aliases+=max(0,len(labels)-1)
    maps.append(numeric)
    summaries.append(dict(kernel=mode,actual_aux=str(p),aux_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),numbered_equation_destinations=len(unique),
                          section_last_equation=last,alternate_labels=aliases,sequence='consecutive from1 in every section',
                          equation_alias_number_page_anchor_agreement=True))
assert [(number,anchor) for number,page,anchor in maps[0]] == [(number,anchor) for number,page,anchor in maps[1]], 'Both kernels must give the same equation numbers and destinations.'
page_differences=[dict(number=legacy[0],anchor=legacy[2],legacy_page=legacy[1],current_page=current[1])
                  for legacy,current in zip(maps[0],maps[1]) if legacy[1]!=current[1]]
out=dict(status='PASS',utc=datetime.now(timezone.utc).isoformat(),source_sha256=hashlib.sha256(s.encode()).hexdigest(),scope='Whole current IV source and both final aux files; formula truth and page-image reading are separate.',
         explicit_equation_environments=len(eqs),kernel_number_anchor_agreement=True,
         kernel_page_agreement=not page_differences,kernel_equation_page_differences=page_differences,builds=summaries)
(W/('code/c17_equation_numbering'+('_'+args.batch if args.batch else '')+'.out')).write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
