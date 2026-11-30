"""Restore the supplied archive bytes and verify both input manifests.

This script changes only the restored source mirror during initial restoration;
all later authoring takes place in S6_PAPER_V4.
"""
from pathlib import Path
from zipfile import ZipFile
import csv, hashlib, json, subprocess, sys
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / 'sources'
OUT = ROOT / 'S6_PAPER_V4'

def extract(archive, destination):
    destination.mkdir(parents=True, exist_ok=True)
    with ZipFile(archive) as z:
        for info in z.infolist():
            target = (destination / info.filename).resolve()
            if not target.is_relative_to(destination.resolve()):
                raise ValueError(f'Unsafe archive path: {info.filename}')
        z.extractall(destination)
        return len(z.infolist())

receipt = {'start_utc': datetime.now(timezone.utc).isoformat(), 'archives': {}}
for filename in ['S6_SERIES_PUBLISH_continue_cp117(4).zip', 'S6_SERIES_PUBLISH_checkpoint_219(1).zip', 'S6_PAPER_V4_inputs.zip']:
    path = ROOT / 'upload' / filename
    receipt['archives'][filename] = {'size':path.stat().st_size, 'sha256':hashlib.file_digest(path.open('rb'), 'sha256').hexdigest()}

receipt['base_members'] = extract(ROOT / 'upload/S6_SERIES_PUBLISH_continue_cp117(4).zip', BASE)
run = subprocess.run([sys.executable, 'restore_cp117.py'], cwd=BASE, capture_output=True, text=True)
receipt['base_verification_before_overlay'] = {'returncode':run.returncode,'stdout':run.stdout,'stderr':run.stderr}
print(run.stdout, flush=True)
if run.returncode: raise RuntimeError('Base manifest verification failed')
series = BASE / 'S6_SERIES_PUBLISH_checkpoint_117'
receipt['overlay_members'] = extract(ROOT / 'upload/S6_SERIES_PUBLISH_checkpoint_219(1).zip', series)
manifest = series / 'S6_SERIES_PUBLISH_checkpoint_219_FILELIST.tsv'
with manifest.open(newline='', encoding='utf-8') as f:
    reader = csv.DictReader(f, delimiter='\t')
    receipt['overlay_manifest_columns'] = reader.fieldnames
    rows = list(reader)
bad = []
for row in rows:
    p = series / row['path']
    if not p.is_file():
        bad.append({'path':row['path'],'error':'missing'})
    elif p.stat().st_size != int(row['size']) or hashlib.file_digest(p.open('rb'),'sha256').hexdigest() != row['sha256']:
        bad.append({'path':row['path'],'error':'size or SHA-256 mismatch'})
receipt['overlay_verification'] = {'rows':len(rows),'mismatches':bad}
print('Checkpoint 219 verified:',len(rows),'rows;',len(bad),'mismatches', flush=True)
if bad: raise RuntimeError(str(bad[:10]))
receipt['input_members'] = extract(ROOT / 'upload/S6_PAPER_V4_inputs.zip', ROOT / 'inputs')
receipt['finish_utc'] = datetime.now(timezone.utc).isoformat()
(OUT / 'code/restore_inputs_receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
print('Restoration complete', flush=True)
