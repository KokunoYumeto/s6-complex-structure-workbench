"""Recount recovered I/V statement associations without outcome-word filtering.

The printed-owner and retained-statement-label rule is the rule in the
recovered provenance parser. The scoped attribution correction identified
below remains a documentary association; it does not withdraw its own event.
This count operation creates no mathematical check event.
"""
from pathlib import Path
import collections
import csv
import datetime
import hashlib
import importlib.util
import json
import sys

sys.dont_write_bytecode = True
csv.field_size_limit(100_000_000)
HERE = Path(__file__).resolve().parent
WORK = HERE.parents[1]
PARSER = WORK / 'agents/provenance/code/S6_SERIES_PUBLISH_recompute_records.py'
TAGS = WORK.parent / 'S6_SERIES_GRIND_tags.tsv'
LEDGER = WORK / 'CHECK_EVENTS.tsv'
ATTRIBUTION_CORRECTIONS = {'ce:ffec8cb5bcc94245b592'}
WITHDRAWN = set()
TYPES = (
    'targeted proof check', 'independent re-proof',
    'computation or formal certificate', 'used and rechecked in this run',
    'carried as background without fault found',
    "refuted, with the refined statement's id",
)

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def rows(path):
    with path.open(newline='') as handle:
        return list(csv.DictReader(handle, delimiter='\t'))

spec = importlib.util.spec_from_file_location('recovered_provenance_parser', PARSER)
parser = importlib.util.module_from_spec(spec)
spec.loader.exec_module(parser)
tags = rows(TAGS)
tag_by_label = {r['label']: r for r in tags}
aliases = {r['label']: r['label'] for r in tags}
aliases.update({'tag:' + r['tag']: r['label'] for r in tags})
events = rows(LEDGER)
assert len({r['event_id'] for r in events}) == len(events)
corrections = [r for r in events if r['event_id'] in ATTRIBUTION_CORRECTIONS]
assert len(corrections) == len(ATTRIBUTION_CORRECTIONS)

def tally(selected):
    types = collections.Counter(r['type'] for r in selected)
    assert set(types) <= set(TYPES), types
    named = {r['evidence_group'] for r in selected if r['evidence_group']}
    fallback = {r['evidence_group'] or r['event_id'] for r in selected}
    return {
        'event_associations': len(selected),
        'named_evidence_groups': len(named),
        'ungrouped_associations': sum(not r['evidence_group'] for r in selected),
        'groups_with_event_id_fallback': len(fallback),
        **{kind: types[kind] for kind in TYPES},
    }

result = {
    'date_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'scope': 'Recovered canonical ledger; current printed owners and explicitly retained historical statement labels; exact subject lookup; no outcome-word exclusions.',
    'ledger_rows': len(events), 'ledger_sha256': sha(LEDGER),
    'parser_path': str(PARSER.relative_to(WORK)), 'parser_sha256': sha(PARSER),
    'historical_tags_path': str(TAGS), 'historical_tags_sha256': sha(TAGS),
    'excluded_exact_event_ids': sorted(WITHDRAWN),
    'scoped_attribution_corrections_retained': corrections,
    'attribution_decision': 'ce:ffec8cb5bcc94245b592 withdraws two named mpmath executions from the Arb theorem and keeps them under fam:src:C.2.3. It does not withdraw its own documentary used/rechecked association. The recovered complete-gate selector has no whole-event exclusions. Retention reproduces every historical category at the 7944-row cutoff; no computation or proof credit is added.',
    'new_mathematical_events': 0, 'papers': {},
}
for paper in ('I', 'V'):
    source = WORK / f'S6_SERIES_PUBLISH_{paper}.tex'
    statements = parser.statements(source)
    active = {r['statement_id'] for r in statements if r['statement_id']}
    owners = {label: r['statement_id'] for r in statements for label in r['owned_labels']}
    retained = {label for label in owners
                if label in tag_by_label and tag_by_label[label]['kind'] == 'statement'}
    subjects = active | retained
    select = lambda es: [r for r in es if r['event_id'] not in WITHDRAWN
                         and aliases.get(r['statement_id'], r['statement_id']) in subjects]
    selected = select(events)
    mains = {r['statement_id'] for r in statements if r['kind'] == 'maintheorem'}
    outlines = [r for r in events if r['event_id'] not in WITHDRAWN
                and any(r['statement_id'].startswith(sid + ' step ') for sid in mains)]
    entry = {
        'source_sha256': sha(source), 'printed_owners': len(active),
        'subject_identifiers': len(subjects),
        'retained_statement_aliases': sorted(subjects - active),
        'subjects': sorted(subjects), 'counts': tally(selected),
        'separate_outline_counts': tally(outlines),
    }
    if paper == 'I':
        gate = json.loads((WORK / 'records/S6_SERIES_PUBLISH_I_complete_gate.json').read_text())
        cutoff = gate['ledger_rows']
        historical = tally(select(events[:cutoff]))
        entry['historical_cutoff_rows'] = cutoff
        entry['historical_cutoff_counts'] = historical
        entry['recovered_complete_gate_counts'] = gate['counts']
        entry['historical_category_differences'] = {
            kind: historical[kind] - gate['counts'][kind] for kind in TYPES
        }
        assert all(v == 0 for v in entry['historical_category_differences'].values())
        entry['rejected_whole_event_exclusion_diagnostic'] = {
            'event_id': 'ce:ffec8cb5bcc94245b592',
            'historical_used_count': historical['used and rechecked in this run'] - 1,
            'historical_gate_used_count': gate['counts']['used and rechecked in this run'],
            'reason': 'Excluding the documentary correction deletes a surviving typed association, instead of enforcing its scoped withdrawal of the named computation attributions.'
        }
    result['papers'][paper] = entry

(HERE / 'counts.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps({
    'ledger_rows': result['ledger_rows'],
    'ledger_sha256': result['ledger_sha256'],
    'papers': {p: {k: v for k, v in data.items() if k not in {'subjects', 'recovered_complete_gate_counts'}}
               for p, data in result['papers'].items()},
    'new_mathematical_events': 0,
}, indent=2))
