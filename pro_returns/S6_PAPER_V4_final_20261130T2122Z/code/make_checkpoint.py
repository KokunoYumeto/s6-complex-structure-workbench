"""Package this run's overlay at the prescribed 45-minute cadence."""
from pathlib import Path
from datetime import datetime, timezone, timedelta
import csv, hashlib, io, json, zipfile, sys, importlib.util, subprocess
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'S6_PAPER_V4'
now=datetime.now(timezone.utc)
start=datetime.fromisoformat(json.loads((OUT/'code/restore_inputs_receipt.json').read_text())['start_utc'])
history_path=OUT/'code/checkpoint_history.json'
history=json.loads(history_path.read_text()) if history_path.exists() else []
number=len(history)+1
previous=datetime.fromisoformat(history[-1]['created_utc']) if history else start
due=previous+timedelta(minutes=45)
if now<due:
    raise SystemExit(f'Not due: {due.isoformat()}')
name=f'S6_PAPER_V4_checkpoint_{number:02d}'
target=ROOT/(name+'.zip')
assert not target.exists(),target
with (OUT/'S6_PAPER_V4_progress.tsv').open() as f: progress=list(csv.DictReader(f,delimiter='\t'))
open_rows=[r for r in progress if r['status']!='done']
note=f'\n## Checkpoint {number:02d} — {now.isoformat()}\n\nScheduled 45-minute snapshot. Work remains in progress; the granular TSV records {len(open_rows)} rows not yet done. Current proof, build and image-reading admissions are recorded separately at their actual scopes; this archive adds no check or reading credit. Paper I is complete only when each of its62 underchecked results reaches three admitted checks. Continue work after saving.\n'
with (OUT/'PROGRESS_LEDGER.md').open('a') as f:f.write(note)
history.append({'number':number,'name':target.name,'created_utc':now.isoformat(),'previous_utc':previous.isoformat(),'cadence_minutes':45})
history_path.write_text(json.dumps(history,indent=2)+'\n')
selector_path=OUT/'agents/v_gate_parity_phase/packaging_rules.py'
spec=importlib.util.spec_from_file_location('s6_v4_packaging_rules',selector_path)
selector=importlib.util.module_from_spec(spec);spec.loader.exec_module(selector)
subprocess.run([sys.executable,str(OUT/'agents/v_gate_parity_phase/generate_merge_instructions.py'),'--manifest-name',name+'_FILELIST.tsv'],check=True,capture_output=True,text=True)
files=list(selector.iter_package_files(OUT))
buf=io.StringIO();w=csv.writer(buf,delimiter='\t',lineterminator='\n');w.writerow(['path','size','sha256'])
payload=[]
for p,r in files:
    b=p.read_bytes();payload.append((r,b));w.writerow([r,len(b),hashlib.sha256(b).hexdigest()])
manifest=buf.getvalue().encode();(OUT/(name+'_FILELIST.tsv')).write_bytes(manifest)
with zipfile.ZipFile(target,'x',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for r,b in payload:z.writestr(r,b)
    z.writestr(name+'_FILELIST.tsv',manifest)
assert target.stat().st_size<500_000_000
with zipfile.ZipFile(target) as z:
    assert z.testzip() is None
    for row in csv.DictReader(io.StringIO(z.read(name+'_FILELIST.tsv').decode()),delimiter='\t'):
        b=z.read(row['path']);assert len(b)==int(row['size']) and hashlib.sha256(b).hexdigest()==row['sha256']
print(json.dumps({'path':str(target),'files':len(payload),'bytes':target.stat().st_size,'sha256':hashlib.sha256(target.read_bytes()).hexdigest(),'created_utc':now.isoformat()},indent=2))
