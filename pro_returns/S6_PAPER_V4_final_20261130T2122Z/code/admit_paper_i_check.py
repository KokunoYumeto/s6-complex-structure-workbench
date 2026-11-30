"""Admit one actually read, released and compared Paper I check; update counts."""
from pathlib import Path
from datetime import datetime,timezone
import argparse,csv,hashlib,json,subprocess,sys,collections
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'S6_PAPER_V4'
parser=argparse.ArgumentParser();parser.add_argument('--check',required=True);parser.add_argument('--agent',required=True)
parser.add_argument('--type',default='targeted proof check',choices=['targeted proof check','independent re-proof','computation or formal certificate'])
parser.add_argument('--outcome',required=True);parser.add_argument('--read-files',nargs='+',required=True)
args=parser.parse_args();folder=OUT/'agents'/args.agent/args.check
assert not (folder/'workflow_exclusion.json').exists(), 'Excluded attempt cannot receive required-check credit'
assert not (folder/'exposure_receipt.json').exists(), 'Pre-freeze target-proof exposure excludes this attempt'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
    with p.open() as f:return list(csv.DictReader(f,delimiter='\t'))
def write(p,rows,fields=None):
    with p.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields or list(rows[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
releases=json.loads((OUT/'code/paper_i_releases.json').read_text());rel=next(r for r in releases if r['check_id']==args.check)
assert rel['agent']==args.agent
for r in rel['files_read']:assert sha(ROOT/r['path'])==r['sha256'],r['path']
assert sha(folder/'freeze_manifest.json')==rel['frozen_manifest_sha256']
assert 'comparison.md' in args.read_files and 'comparison_manifest.json' in args.read_files
read_records=[]
for name in args.read_files:
    p=folder/name;b=p.read_bytes();read_records.append({'path':str(p.relative_to(ROOT)),'sha256':sha(p),'lines':len(b.splitlines())})
manifest=json.loads((OUT/'code/paper_i_packet_manifest.json').read_text())
tag=args.check.removeprefix('PI-').rsplit('-',1)[0];target=next(r for r in manifest['targets'] if r['tag']==tag)
events=read(OUT/'CHECK_EVENTS.tsv');fields=list(events[0]);eid='S6_PAPER_V4:'+args.check
assert all(e['event_id']!=eid for e in events)
now=datetime.now(timezone.utc).isoformat();who='GPT-6 Astra (OpenAI), ChatGPT Pro mode, inherited reasoning setting; no separate numerical setting exposed; S6_PAPER_V4 fresh '+args.agent+' instance'
outcome=args.outcome+' The independent derivation and any pre-access computation files were frozen before target-proof access; root read every frozen line before explicit release, then every comparison/new-program/output line before admission. Separate instance has not read another checker\'s derivation. Exact source '+manifest['source_sha256']+'.'
event={k:'' for k in fields};event.update(statement_id=target['label'],date=now[:10],who=who,type=args.type,outcome=outcome,event_id=eid,phase='S6_PAPER_V4 Paper I checks',source_file=str((folder/'comparison.md').relative_to(ROOT)),source_row=args.check,source_event_type=args.type,evidence_group=args.check,publish_input_file='S6_series_I_public_v1.tex',publish_input_row=str(target['lines'][0]),date_utc=now,where='; '.join(r['path'] for r in read_records))
events.append(event);write(OUT/'CHECK_EVENTS.tsv',events,fields)
receipt={'check_id':args.check,'agent':args.agent,'statement_id':target['label'],'tag':tag,'current_owner':target['current_owner'],'current_kind':target['current_kind'],'event_id':eid,'type':args.type,'outcome':args.outcome,'admitted_utc':now,'release_utc':rel['released_utc'],'frozen_manifest_sha256':rel['frozen_manifest_sha256'],'post_release_files_read':read_records,'root_read_scope':'Complete actual reading of every listed post-release comparison, program, output and manifest; no unread result admitted.'}
rp=OUT/'code/paper_i_admissions.json';receipts=json.loads(rp.read_text()) if rp.exists() else [];receipts.append(receipt);rp.write_text(json.dumps(receipts,indent=2)+'\n')
with (OUT/'code'/('recount_'+args.check+'.out')).open('w') as f:subprocess.run([sys.executable,str(OUT/'code/recompute_counts.py')],check=True,stdout=f)
counts=read(OUT/'S6_PAPER_V4_paper_I_counts.tsv');by={r['label']:r for r in counts}
progress=read(OUT/'S6_PAPER_V4_progress.tsv');closed=[]
for r in progress:
    if r['category']=='Paper-I-result':
        c=by[r['id']];status='done' if int(c['needed'])==0 else 'open'
        if r['status']!='done' and status=='done':closed.append(r['id'])
        r.update(status=status,evidence=f"tag {c['tag']}; {c['recomputed_before']} baseline + {int(c['recomputed_after'])-int(c['recomputed_before'])} admitted new = {c['recomputed_after']}; {c['needed']} additional checks remain; code/paper_i_admissions.json",updated_utc=now)
    if r['category']=='gate' and r['id']=='Paper-I-three-checks':
        missing=sum(int(c['needed']) for c in counts)
        r.update(status='done' if missing==0 else 'open',evidence=f'{len(receipts)}/84 required checks admitted; {missing} remain; exact inventory-alias recount',updated_utc=now)
write(OUT/'S6_PAPER_V4_progress.tsv',progress)
qrows=[]
assignment_path=OUT/'code/paper_i_reassignments.json'
reassignments=json.loads(assignment_path.read_text()) if assignment_path.exists() else {}
for letter,ids in manifest['queues'].items():
    for original_check in ids:
        t=next(r for r in manifest['targets'] if 'PI-'+r['tag']+'-'+letter==original_check)
        assignment=reassignments.get(original_check,{})
        check=assignment.get('replacement',original_check)
        checker=assignment.get('agent','paper_i_'+letter.lower())
        a=next((a for a in receipts if a['check_id']==check),None);release=next((r for r in releases if r['check_id']==check),None)
        qrows.append({'check_id':check,'original_assignment':original_check,'statement_id':t['label'],'tag':t['tag'],'checker_instance':checker,'status':'admitted' if a else 'proof released; comparison/admission pending' if release else 'not admitted','event_id':a['event_id'] if a else '', 'admitted_utc':a['admitted_utc'] if a else ''})
write(OUT/'S6_PAPER_V4_paper_I_check_queue.tsv',qrows)
parts=['# Additional checks of Paper I\n',
 '## Verified checkpoint 219 baseline\n\nAll239 supplied result identities agree with the exact inventory-alias event recount. Initially62 identities had fewer than three strong checks:11 had zero and51 had two, requiring84 additional checks. The published source remains unchanged.\n',
 f'## Current admitted state — {now}\n\n{len(receipts)}/84 additional checks admitted; {sum(int(c["recomputed_after"])<3 for c in counts)} identities still below three; {sum(int(c["needed"]) for c in counts)} checks remain. The counts include only root-admitted check events, never compilation, extraction or unreviewed derivations.\n',
 'Each new check derives the exact target from supplied statements and identified construction data, freezes its derivation and new computation files, and receives explicit root release only after complete reading. The printed comparison and every new computation are then read before admission. The11 zero-count identities are assigned to three isolated fresh instances. Current remark owners and merged aliases remain disclosed under decision D-V4-009.\n']
for t in sorted(manifest['targets'],key=lambda r:r['lines'][0]):
    c=by[t['label']];checks=[a for a in receipts if a['statement_id']==t['label']]
    parts.append(f"## {t['tag']} — {t['label']}\n\nCurrent owner: `{t['current_owner']}` ({t['current_kind']}); source lines {t['lines'][0]}–{t['lines'][1]}. Baseline {c['recomputed_before']}; current {c['recomputed_after']}; remaining {c['needed']}.\n")
    for a in checks:
        parts.append(f"### {a['check_id']} — {a['type']}\n\n{a['outcome']}\n\nChecker: `{a['agent']}`, GPT-6 Astra (OpenAI), ChatGPT Pro mode, inherited setting with no separate numerical value exposed. Explicit proof release {a['release_utc']}; root admission {a['admitted_utc']}. Frozen manifest SHA256 `{a['frozen_manifest_sha256']}`. Complete method, derivation, outputs and stepwise comparison are in `agents/{a['agent']}/{a['check_id']}/`; the root read scope and exact artifact hashes are in `code/paper_i_admissions.json`.\n")
    if not checks:parts.append('No new check admitted yet.\n')
(OUT/'S6_PAPER_V4_paper_I_checks.md').write_text('\n'.join(parts),newline='\n')
with (OUT/'PROGRESS_LEDGER.md').open('a') as f:
    f.write(f'\n### Paper I check admission — {now}\n\n{args.check}: {target["label"]}, {args.type}. {args.outcome} Current new-check total {len(receipts)}/84. Previously open result rows closed by this admission: {", ".join(closed) if closed else "none; the exact per-result count increased"}. This records an actual check/status change, not a scheduled movement review.\n')
print(json.dumps({'receipt':receipt,'admitted_checks':len(receipts),'closed_results':closed,'remaining_checks':sum(int(c['needed']) for c in counts)},indent=2))
