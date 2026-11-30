"""Record an explicit root proof release after actual full artifact reading."""
from pathlib import Path
from datetime import datetime,timezone
import argparse,hashlib,json
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'S6_PAPER_V4'
parser=argparse.ArgumentParser();parser.add_argument('--check',required=True);parser.add_argument('--agent',required=True);parser.add_argument('--extra-read',nargs='*',default=[])
args=parser.parse_args();folder=OUT/'agents'/args.agent/args.check
manifest_path=folder/'freeze_manifest.json';m=json.loads(manifest_path.read_text())
assert m.get('target_proof_accessed',m.get('proof_access',m.get('target_proof_access',m.get('target_printed_proof_access')))) is False
files=[]
records=m.get('files',m.get('artifacts'))
if isinstance(records,dict):records=[dict(path=str((folder/name).relative_to(ROOT)),**r) for name,r in records.items()]
for r in records:
    p=ROOT/r['path'];assert p.is_file()
    b=p.read_bytes();digest=hashlib.sha256(b).hexdigest();assert digest==r['sha256'],p
    count=len(b.splitlines());assert count==r.get('line_count',r.get('lines',count)),(p,count,r)
    files.append(dict(path=str(p.relative_to(ROOT)),sha256=digest,line_count=count))
for name in args.extra_read:
    p=folder/name;b=p.read_bytes();files.append(dict(path=str(p.relative_to(ROOT)),sha256=hashlib.sha256(b).hexdigest(),line_count=len(b.splitlines())))
tag=args.check.removeprefix('PI-').rsplit('-',1)[0]
proof=ROOT/'scratch_checks/paper_i_private'/(tag+'_printed.tex')
assert proof.is_file()
entry={'check_id':args.check,'agent':args.agent,'released_utc':datetime.now(timezone.utc).isoformat(),
    'root_read_scope':'Every line of the listed frozen derivation, new programs, complete outputs, and manifest was actually read by root before this explicit release.',
    'frozen_manifest_sha256':hashlib.sha256(manifest_path.read_bytes()).hexdigest(),'files_read':files,
    'proof_path':str(proof.relative_to(ROOT)),'proof_sha256':hashlib.sha256(proof.read_bytes()).hexdigest(),
    'status':'released for comparison; no check event admitted yet'}
path=OUT/'code/paper_i_releases.json';releases=json.loads(path.read_text()) if path.exists() else []
assert all(r['check_id']!=args.check for r in releases)
releases.append(entry);path.write_text(json.dumps(releases,indent=2)+'\n')
print(json.dumps(entry,indent=2))
