"""Record an actual scheduled movement review; never infer one from packaging."""
from pathlib import Path
from datetime import datetime, timezone, timedelta
import csv
import hashlib
import json

out = Path(__file__).resolve().parents[1]
now = datetime.now(timezone.utc)
start = datetime.fromisoformat(json.loads((out/'code/restore_inputs_receipt.json').read_text())['start_utc'])
history_path = out/'code/progress_reviews.json'
history = json.loads(history_path.read_text()) if history_path.exists() else []
due = (datetime.fromisoformat(history[-1]['reviewed_utc']) + timedelta(hours=1)
       if history else start + timedelta(hours=3))
if now < due:
    raise SystemExit('Review is not yet due: '+due.isoformat())

def table(name):
    with (out/name).open() as handle:
        return list(csv.DictReader(handle, delimiter='\t'))

rows = table('S6_PAPER_V4_progress.tsv')
counts = table('S6_PAPER_V4_paper_I_counts.tsv')
status = {r['category']+'::'+r['id']:r['status'] for r in rows}
needs = {r['label']:int(r['needed']) for r in counts}
open_rows = [r for r in rows if r['status'] != 'done']
changes = []
smaller = False
previous = history[-1] if history else None
if previous:
    for key, old in previous['row_statuses'].items():
        if old != 'done' and key in status and status[key] != old:
            changes.append({'row':key, 'previous':old, 'current':status[key]})
    old_needs = previous['paper_i_needed']
    smaller = (set(old_needs) == set(needs)
               and all(needs[k] <= old_needs[k] for k in needs)
               and sum(needs.values()) < sum(old_needs.values()))
movement = bool(changes or smaller) if previous else None
streak = (previous['consecutive_reviews_without_movement'] + 1
          if previous and not movement else 0)
v_complete = (out/'code/v_phase_admission.json').exists()
record = {
    'review_number':len(history)+1, 'reviewed_utc':now.isoformat(),
    'due_utc':due.isoformat(), 'row_statuses':status,
    'paper_i_needed':needs, 'open_rows':open_rows,
    'previously_open_row_status_changes':changes,
    'strictly_smaller_paper_i_gate':smaller,
    'movement_since_previous_actual_review':movement,
    'first_review_scope':('Establishes the first actual-review baseline; no preceding actual review exists.'
                          if previous is None else ''),
    'consecutive_reviews_without_movement':streak,
    'stop_required_by_user_rule':streak >= 2,
    'main_gates':{
        'Paper V':'admitted at the exact source/PDF in code/v_phase_admission.json' if v_complete else 'open; see per-obligation rows',
        'Paper I':str(sum(needs.values()))+' missing required strong checks; every result must reach three and every disagreement must be settled'
    },
    'progress_table_sha256':hashlib.sha256((out/'S6_PAPER_V4_progress.tsv').read_bytes()).hexdigest(),
    'count_table_sha256':hashlib.sha256((out/'S6_PAPER_V4_paper_I_counts.tsv').read_bytes()).hexdigest()
}
history.append(record)
history_path.write_text(json.dumps(history, indent=2)+'\n')
lines = ['\n## Actual scheduled progress review '+str(record['review_number'])+' — '+now.isoformat(),
         '', 'Paper V gate: '+record['main_gates']['Paper V']+'.',
         'Paper I gate: '+record['main_gates']['Paper I']+'.', '']
if previous:
    lines += ['Previously open rows changing status: '+str(len(changes))+'.',
              'Strictly smaller Paper I gate: '+str(smaller)+'. This uses coordinatewise decrease of the exact per-result missing-check vector, with a strictly smaller sum.',
              'Consecutive actual reviews without movement: '+str(streak)+'.', '']
else:
    lines += [record['first_review_scope']+' Earlier actual closures remain dated in this ledger; they are not invented review events.', '']
lines += ['Every currently open row:', '']
for row in open_rows:
    lines.append('- '+row['category']+' / '+row['id']+': '+row['status']+'. '+row['evidence'])
lines += ['', 'User stopping rule requires stop: '+str(record['stop_required_by_user_rule'])+'.', '']
with (out/'PROGRESS_LEDGER.md').open('a') as handle:
    handle.write('\n'.join(lines))
print(json.dumps({k:v for k,v in record.items() if k not in ('row_statuses','paper_i_needed','open_rows')}, indent=2))
print('\n'.join(lines))
