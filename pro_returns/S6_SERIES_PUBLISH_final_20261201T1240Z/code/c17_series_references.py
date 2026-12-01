"""Regenerate actually used series references from the five compiled aux files.
Unused generated SRef definitions are removed; permanent labels/tags remain.
Run without --write to inspect the exact resolution map and unresolved cases.
"""
from pathlib import Path
import argparse,csv,re,json,hashlib,collections
from datetime import datetime,timezone
W=Path(__file__).resolve().parents[1];ROOT=W.parents[1]
PAPERS=['I','II','III','IV','V'];csv.field_size_limit(2**30)
default_aux={'I':'c17_i_scope_current','II':'ii_scope_batch3','III':'iii_series_a_current','IV':'iv_repair_b_current','V':'v_series_current'}
parser=argparse.ArgumentParser();parser.add_argument('--write',action='store_true');parser.add_argument('--batch',default='a')
for paper in PAPERS:parser.add_argument('--'+paper.lower()+'-aux',default=str(ROOT/'scratch_checks'/default_aux[paper]/'paper.aux'))
args=parser.parse_args()
paths={p:Path(getattr(args,p.lower()+'_aux'))for p in PAPERS}
def group(s,pos):
    assert s[pos]=='{';start=pos+1;depth=1;pos+=1
    while depth:
        if s[pos]=='{' and s[pos-1]!='\\':depth+=1
        elif s[pos]=='}' and s[pos-1]!='\\':depth-=1
        pos+=1
    return s[start:pos-1],pos
def aux_records(p):
    records={}
    for l in p.read_text().splitlines():
        if not l.startswith('\\newlabel{'):continue
        key,k=group(l,len('\\newlabel'));raw,k=group(l,k);parts=[];j=0
        while j<len(raw):
            if raw[j]=='{':v,j=group(raw,j);parts.append(v)
            else:j+=1
        if not key.endswith('@cref'):records[key]=parts
    return records
sources={p:(W/f'S6_SERIES_PUBLISH_{p}.tex').read_text()for p in PAPERS}
bodies={p:sources[p].split('\\begin{document}',1)[1]for p in PAPERS}
aux={p:aux_records(paths[p])for p in PAPERS}
source_labels={p:set(re.findall(r'\\label\{([^}]+)\}',bodies[p]))for p in PAPERS}
tag_rows=list(csv.DictReader((W/'S6_SERIES_PUBLISH_tags.tsv').open(),delimiter='\t'))
tag_hint=collections.defaultdict(list)
for r in tag_rows:tag_hint[r['label']].append(r)
def without_uses(text):
    out=[];pos=0
    while True:
        m=re.search(r'\\Uses\s*\{',text[pos:])
        if not m:out.append(text[pos:]);return ''.join(out)
        begin=pos+m.start();brace=pos+m.end()-1
        _,end=group(text,brace);out.append(text[pos:begin]);pos=end
reference_bodies={p:(without_uses(bodies[p])if re.search(r'\\(?:newcommand|renewcommand)\{\\Uses\}\[1\]\{\}',sources[p])else bodies[p])for p in PAPERS}
used={p:set(re.findall(r'\\SeriesRef(?:Text)?\{([^}]+)\}',reference_bodies[p]))for p in PAPERS}
for p in PAPERS:
    used[p].update(re.findall(r'\\CompendiumRef\{[^}]+\}\{([^}]+)\}',reference_bodies[p]));used[p]={x for x in used[p]if not x.startswith('#')}
records=[];unresolved=[]
for caller in PAPERS:
    for key in sorted(used[caller]):
        candidates=[p for p in PAPERS if key in source_labels[p]and key in aux[p]]
        if caller in candidates:owner=caller
        elif len(candidates)==1:owner=candidates[0]
        else:
            hints={r['paper']for r in tag_hint[key]if r['paper']in candidates}
            if len(hints)==1:owner=hints.pop()
            else:unresolved.append(dict(caller=caller,key=key,candidates=candidates));continue
        a=aux[owner][key]
        if len(a)<4 or not a[0]or not a[1]or not a[3]:unresolved.append(dict(caller=caller,key=key,aux=a));continue
        tags=[r['tag']for r in tag_hint[key]if r['paper']==owner and ('\\hypertarget{tag-'+r['tag']+'}')in sources[owner]]
        target='tag-'+tags[0]if tags else a[3]
        if owner==caller:
            value='\\hyperref['+key+']{'+owner+'.\\ref*{'+key+'}}'
        else:
            value='\\href{S6_SERIES_PUBLISH_'+owner+'.pdf\\#nameddest='+target+'}{'+owner+'.'+a[0]+'}'
        records.append(dict(caller=caller,key=key,paper=owner,number=a[0],page=a[1],destination=target,definition=value))
differences=[]
for p in PAPERS:
    actual=dict(re.findall(r'^\\expandafter\\def\\csname SRef@([^\n]*?)\\endcsname\{(.*)\}$',sources[p],re.M))
    for r in records:
        if r['caller']==p and actual.get(r['key'])!=r['definition']:
            differences.append(dict(caller=p,key=r['key'],old=actual.get(r['key']),new=r['definition']))
report={'utc':datetime.now(timezone.utc).isoformat(),'source_hashes':{p:hashlib.sha256(sources[p].encode()).hexdigest()for p in PAPERS},
        'aux_files':{p:str(paths[p])for p in PAPERS},'aux_sha256':{p:hashlib.sha256(paths[p].read_bytes()).hexdigest()for p in PAPERS},'used_counts':{p:len(used[p])for p in PAPERS},'resolved':len(records),'unresolved':unresolved}
report['definition_differences']=differences
(W/f'code/c17_series_references_{args.batch}.out').write_text(json.dumps(report,indent=2)+'\n')
with (W/f'code/c17_series_reference_map_{args.batch}.tsv').open('w',newline='')as f:
    wr=csv.DictWriter(f,fieldnames=['caller','key','paper','number','page','destination','definition'],delimiter='\t',lineterminator='\n');wr.writeheader();wr.writerows(records)
print(json.dumps(report))
if not args.write:raise SystemExit
assert not unresolved,'Resolve each actual missing target before writing any paper.'
pattern=re.compile(r'^\\expandafter\\def\\csname SRef@[^\n]*\n?',re.M)
for paper in PAPERS:
    s=sources[paper];matches=list(pattern.finditer(s));assert matches
    new=''.join('\\expandafter\\def\\csname SRef@'+r['key']+'\\endcsname{'+r['definition']+'}\n'for r in records if r['caller']==paper)
    first=matches[0].start();old=''.join(m[0]for m in matches)
    if old==new:continue
    tail=pattern.sub('',s[first:]);updated=s[:first]+new+tail
    assert re.findall(r'\\hypertarget\{tag-[^}]+\}',s)==re.findall(r'\\hypertarget\{tag-[^}]+\}',updated)
    p=W/f'S6_SERIES_PUBLISH_{paper}.tex';assert p.read_text()==s,'Concurrent source mutation; re-read and rerun.'
    df=W/f'S6_SERIES_PUBLISH_defects_{paper}.tsv'
    with df.open(newline='')as f:rd=csv.DictReader(f,delimiter='\t');fields=rd.fieldnames;prior=list(rd)
    cid=f'C17-{paper}-SERIES-REFS-{args.batch}'
    assert cid not in {r['change_id']for r in prior}
    row={k:''for k in fields};row.update(change_id=cid,type='D04/D06',statement_id=f'series:{paper}:cross-references',
        old_location='Preamble, all generated SRef definitions',new_location='Preamble, regenerated actually used SRef definitions',
        old_page='Preamble change affects each receiving reference; current mapping in the map TSV',new_page='pending new build',
        old_text=old,new_text=new,reason='Resolve every actual series key from current labelled compiled targets. Preserve local dynamic numbering, use final companion PDF filenames for cross-paper links, remove unused generated macros, and retain every permanent label/tag. The shared map records exact paper/number/page/destination.',
        review_status='All actual keys resolve against the five source/aux pairs; new build and changed-page image reading pending.')
    p.write_text(updated)
    with df.open('a',newline='')as f:csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n').writerow(row)
