"""Report the actual artifact/admission pipeline without granting check credit."""
from pathlib import Path
from datetime import datetime, timezone
import csv, json

out = Path(__file__).resolve().parents[1]
admissions = json.loads((out / 'code/paper_i_admissions.json').read_text())
releases = json.loads((out / 'code/paper_i_releases.json').read_text())
admitted = {r['check_id'] for r in admissions}
released = {r['check_id'] for r in releases}
rows = []
for agent in sorted((out / 'agents').glob('paper_i_*')):
    for check in sorted(agent.glob('PI-*')):
        cid = check.name
        frozen = (check / 'freeze_manifest.json').exists()
        compared = (check / 'comparison_manifest.json').exists()
        stage = ('admitted' if cid in admitted else
                 'comparison ready for full root reading' if compared else
                 'released; comparison pending' if cid in released else
                 'frozen; full root reading pending' if frozen else 'work in progress')
        if (check / 'exposure_receipt.json').exists():
            stage = 'excluded attempt; replacement assignment is recorded separately'
        if (check / 'workflow_exclusion.json').exists():
            stage = 'excluded incomplete frozen derivation; replacement assignment is recorded separately'
        rows.append({'check_id': cid, 'agent': agent.name, 'stage': stage})
with (out / 'S6_PAPER_V4_paper_I_counts.tsv').open() as handle:
    counts = list(csv.DictReader(handle, delimiter='\t'))
record = {'utc': datetime.now(timezone.utc).isoformat(),
          'admitted_checks': len(admitted), 'required_additional_checks': 84,
          'remaining_checks': 84-len(admitted), 'pipeline': rows,
          'scope': 'File presence reports readiness only; admission comes exclusively from the recorded root-read gate.'}
(out / 'code/paper_i_pipeline.json').write_text(json.dumps(record, indent=2) + '\n')
print(json.dumps({k:v for k,v in record.items() if k != 'pipeline'}, indent=2))
for row in rows:
    if row['stage'] != 'admitted':
        print(row['check_id'], row['stage'], sep='\t')
