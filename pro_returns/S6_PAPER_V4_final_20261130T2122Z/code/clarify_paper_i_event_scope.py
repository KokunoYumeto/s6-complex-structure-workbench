"""Clarify timing of post-release programs without changing any check credit."""
from pathlib import Path
from datetime import datetime, timezone
import csv, json

out = Path(__file__).resolve().parents[1]
path = out / 'CHECK_EVENTS.tsv'
with path.open() as handle:
    reader = csv.DictReader(handle, delimiter='\t')
    fields = reader.fieldnames
    rows = list(reader)
before = 'Independent derivation and new computations were frozen before target-proof access;'
after = 'The independent derivation and any pre-access computation files were frozen before target-proof access;'
changed = []
for row in rows:
    if before in row['outcome']:
        assert row['event_id'].startswith('S6_PAPER_V4:PI-')
        row['outcome'] = row['outcome'].replace(before, after)
        changed.append(row['event_id'])
with path.open('w', newline='') as handle:
    writer = csv.DictWriter(handle, fieldnames=fields, delimiter='\t', lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
receipt = {'utc': datetime.now(timezone.utc).isoformat(), 'event_ids': changed,
           'event_count_unchanged': len(rows), 'old_text': before, 'new_text': after,
           'reason': 'Programs written to recompute newly inspected printed steps belong to the post-release comparison stage; every such program and output was read before admission. Frozen pre-access artifacts remain unchanged.'}
(out / 'code/paper_i_event_scope_clarification.json').write_text(json.dumps(receipt, indent=2) + '\n')
print(json.dumps(receipt, indent=2))
