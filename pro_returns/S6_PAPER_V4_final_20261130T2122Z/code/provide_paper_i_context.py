"""Provide identified supplier data without exposing any target's printed proof.

Usage: --target TAG --name NAME [--statements LABEL ...] [--lines A:B ...]
Line ranges must be inspected by root. The default blocks all62 target proofs;
an explicit cited-supplier whitelist may expose a proof never assigned to the
recipient, after checking both original and replacement assignments (D-V4-012).
Only temporary source extracts are written, plus a metadata receipt.
"""
from pathlib import Path
from datetime import datetime,timezone
import argparse,hashlib,json
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'S6_PAPER_V4'
parser=argparse.ArgumentParser();parser.add_argument('--target',required=True);parser.add_argument('--name',required=True)
parser.add_argument('--statements',nargs='*',default=[]);parser.add_argument('--lines',nargs='*',default=[])
parser.add_argument('--recipient');parser.add_argument('--supplier-proof',nargs='*',default=[])
args=parser.parse_args()
source=(ROOT/'sources/S6_series_I_public_v1.tex').read_text();lines=source.splitlines()
cat=json.loads((ROOT/'scratch_checks/paper_i_catalog.json').read_text())
bylabel={l:r for r in cat for l in r['owned_labels']}
manifest=json.loads((OUT/'code/paper_i_packet_manifest.json').read_text())
blocked={r['current_owner'] for r in manifest['targets']}
recipient_owners=set()
if args.supplier_proof:
    assert args.recipient in ('paper_i_a','paper_i_b','paper_i_c','paper_i_d','paper_i_e')
    letter=args.recipient.rsplit('_',1)[1].upper()
    checks=manifest['queues'].get(letter, ['PI-01SD-D'] if letter=='D' else [])
    assignment_path=OUT/'code/paper_i_reassignments.json'
    assignments=json.loads(assignment_path.read_text()) if assignment_path.exists() else {}
    checks=list(checks)+[r['replacement'] for r in assignments.values() if r['agent']==args.recipient]
    recipient_tags={check.removeprefix('PI-').rsplit('-',1)[0] for check in checks}
    recipient_owners={r['current_owner'] for r in manifest['targets'] if r['tag'] in recipient_tags}
    assert all(label in bylabel for label in args.supplier_proof)
    assert not ({bylabel[label]['sid'] for label in args.supplier_proof}&recipient_owners)
authorized_suppliers={bylabel[label]['sid'] for label in args.supplier_proof}
parts=[];receipt=[]
for label in args.statements:
    r=bylabel[label]
    parts.append('## Supplier statement '+label+'\n\n```tex\n'+r['statement']+'\n```\n')
    receipt.append({'label':label,'lines':[r['line'],r['line']+r['statement'].count('\n')],'sha256':hashlib.sha256(r['statement'].encode()).hexdigest()})
for spec in args.lines:
    a,b=map(int,spec.split(':'));assert 1<=a<=b<=len(lines)
    for r in cat:
        if r['sid'] in blocked and r['proof']:
            ps=r['line']+source[r['start']:r['end']].count('\n')+1
            pe=r['endline']
            assert b<ps or a>pe or r['sid'] in authorized_suppliers,('Target proof overlap',r['sid'],spec,ps,pe)
    fragment='\n'.join(lines[a-1:b])+'\n'
    parts.append(f'## Root-screened source data, lines {a}–{b}\n\n```tex\n'+fragment+'```\n')
    receipt.append({'lines':[a,b],'sha256':hashlib.sha256(fragment.encode()).hexdigest()})
scope=('No proof of any target assigned to '+args.recipient+' is included. The expressly identified cited-supplier construction is recorded under decision D-V4-012.' if args.supplier_proof else 'No target proof is included.')
content='# Additional supplier data for '+args.target+'\n\n'+scope+' These are exact supplied-source statements or root-screened data from other locations; they are not another checker\'s derivation.\n\n'+'\n'.join(parts)
dest=ROOT/'scratch_checks/paper_i_packets'/f'{args.target}_{args.name}.md';assert not dest.exists(),dest
dest.write_text(content)
record={'provided_utc':datetime.now(timezone.utc).isoformat(),'target':args.target,'name':args.name,'path':str(dest.relative_to(ROOT)),
    'sha256':hashlib.sha256(content.encode()).hexdigest(),'items':receipt,'forbidden_target_proof_overlap':False,
    'recipient':args.recipient,'authorized_cited_supplier_proofs':args.supplier_proof}
rp=OUT/'code/paper_i_context_receipts.json';records=json.loads(rp.read_text()) if rp.exists() else [];records.append(record);rp.write_text(json.dumps(records,indent=2)+'\n')
print(json.dumps(record,indent=2))
