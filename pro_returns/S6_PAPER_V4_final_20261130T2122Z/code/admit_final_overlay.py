"""Admit the completed overlay after root reads the final fields and ledger.

This validates existing proof admissions. It adds no mathematical check event,
does not edit a paper, and preserves the earlier Paper V phase receipt.
"""
from pathlib import Path
from datetime import datetime, timezone
import argparse
import collections
import csv
import hashlib
import json
import re

OUT = Path(__file__).resolve().parents[1]
ROOT = OUT.parent
parser = argparse.ArgumentParser()
parser.add_argument('--root-reviewed-final-fields', action='store_true')
args = parser.parse_args()
assert args.root_reviewed_final_fields, 'Root must actually read the final fields and all provenance rows first.'
receipt_path = OUT/'code/final_overlay_admission.json'
assert not receipt_path.exists(), 'Preserve an existing final admission.'

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def js(name):
    return json.loads((OUT/name).read_text())

def rows(name):
    with (OUT/name).open() as handle:
        return list(csv.DictReader(handle, delimiter='\t'))

admissions = js('code/paper_i_admissions.json')
releases = {r['check_id']: r for r in js('code/paper_i_releases.json')}
assert len(admissions) == 84
assert len({a['check_id'] for a in admissions}) == 84
admission_event_ids = {a['event_id'] for a in admissions}
assert len(admission_event_ids) == len(admissions), 'Duplicate admission event_id.'
counts = rows('S6_PAPER_V4_paper_I_counts.tsv')
assert len(counts) == 239
assert all(int(r['needed']) == 0 and int(r['recomputed_after']) >= 3 for r in counts)
recount = js('code/recomputed_counts.json')
assert not recount['supplied_count_disagreements']
assert recount['paper_I_below_three_before'] == 62
assert recount['paper_I_below_three_after'] == recount['paper_I_missing_checks'] == 0
queue = rows('S6_PAPER_V4_paper_I_check_queue.tsv')
assert len(queue) == 84 and all(r['status'] == 'admitted' for r in queue)
assert {r['check_id'] for r in queue} == {a['check_id'] for a in admissions}
verified_files = 0
for admission in admissions:
    release = releases[admission['check_id']]
    folder = OUT/'agents'/admission['agent']/admission['check_id']
    assert not (folder/'workflow_exclusion.json').exists()
    assert not (folder/'exposure_receipt.json').exists()
    assert sha(folder/'freeze_manifest.json') == admission['frozen_manifest_sha256'] == release['frozen_manifest_sha256']
    assert datetime.fromisoformat(release['released_utc']) < datetime.fromisoformat(admission['admitted_utc'])
    for item in release['files_read'] + admission['post_release_files_read']:
        assert sha(ROOT/item['path']) == item['sha256'], item['path']
        verified_files += 1

events = rows('CHECK_EVENTS.tsv')
assert len(events) == len({e['event_id'] for e in events})
event_by_id = {e['event_id']: e for e in events}
strong = {'targeted proof check', 'independent re-proof', 'computation or formal certificate'}
i_events = [e for e in events if e['phase'].startswith('S6_PAPER_V4 Paper I')]
v_events = [e for e in events if not e['phase'].startswith('S6_PAPER_V4 Paper I')]
assert len(v_events) == 39
assert len([e for e in i_events if e['type'] in strong]) == 84
i_strong_event_ids = {e['event_id'] for e in i_events if e['type'] in strong}
assert admission_event_ids == i_strong_event_ids, {
    'admissions_without_strong_event': sorted(admission_event_ids - i_strong_event_ids),
    'strong_events_without_admission': sorted(i_strong_event_ids - admission_event_ids),
}
for admission in admissions:
    event = event_by_id[admission['event_id']]
    assert event['statement_id'] == admission['statement_id'] and event['type'] == admission['type']
reassignments = js('code/paper_i_reassignments.json')
for original, replacement in reassignments.items():
    assert 'S6_PAPER_V4:'+original not in event_by_id
    assert 'S6_PAPER_V4:'+replacement['replacement'] in event_by_id
refutations = [e for e in i_events if e['type'] == "refuted, with the refined statement's id"]
assert 'S6_PAPER_V4:PI-030M-refutation' in {e['event_id'] for e in refutations}

v_phase = js('code/v_phase_admission.json')
source_hash = sha(OUT/'S6_SERIES_PUBLISH_V.tex')
pdf_hash = sha(OUT/'S6_SERIES_PUBLISH_V.pdf')
assert source_hash == v_phase['source_sha256']
assert pdf_hash == v_phase['pdf_sha256']
assert sha(OUT/'S6_SERIES_PUBLISH_defects_V.tsv') == v_phase['defects_after_sha256']
pages = js('code/v_page_admission.json')
assert pages['source_sha256'] == source_hash and pages['pdf_sha256'] == pdf_hash
assert pages['required_count'] == 67 and not pages['missing_readings']
for build in ('v4_admitted_current', 'v4_admitted_legacy'):
    summary = js('code/'+build+'_summary.json')
    assert summary['source_sha256'] == source_hash
    assert summary['exit_codes'] == [0, 0, 0]
    assert summary['overfull_count'] == 0 and not summary['issues']
    assert summary['pages'] == 177
for item in js('code/readonly_source_verification.json'):
    assert item['unchanged_from_attachment_manifest']
    assert sha(ROOT/item['source']) == item['sha256']

meta = js('agents/v_text_review/deposit_provenance_validation.json')
snapshot = meta['counts_snapshot']
assert meta['source_sha256'] == source_hash and meta['final_pdf_gate_admitted']
assert snapshot['source_sha256'] == source_hash
assert meta['unresolved_final_gates'] == ['root final fields admission']
assert snapshot['current_events_sha256'] == sha(OUT/'CHECK_EVENTS.tsv')
assert snapshot['current_run_rows'] == len(v_events)
assert snapshot['current_event_file_rows'] == len(events)
assert snapshot['paper_i_phase_rows'] == len(i_events)
assert snapshot['current_associations'] == 1003
assert snapshot['root_snapshot_counts_match'] and snapshot['root_snapshot_source_hash_matches']
provenance = rows('S6_PAPER_V4_provenance_checks.tsv')
assert len(provenance) == 82 and all(r['status'].startswith(('verified', 'CLOSED')) for r in provenance)
assert meta['version_note_characters'] <= 2000 and meta['version_note_plain_text']
assert meta['exact_required_opening']
for path, expected in meta['deliverable_sha256'].items():
    assert sha(ROOT/path) == expected
progress = rows('S6_PAPER_V4_progress.tsv')
assert all(r['status'] == 'done' for r in progress)
assert sum(r['category'] == 'Paper-I-result' for r in progress) == 62
findings = rows('S6_PAPER_V4_findings_I_IV.tsv')
assert all(r['proposed_correction'] and r['effect_on_V'] for r in findings)

now = datetime.now(timezone.utc).isoformat()
fields_path = OUT/'S6_PAPER_V4_deposit_fields_V.md'
fields_before = sha(fields_path)
fields = fields_path.read_text()
fields, substitutions = re.subn(
    r'^\*\*Preparation status:\*\*.*?\n\n',
    '**Admission status:** Root read and admitted the complete refreshed fields and all 82 three-way provenance rows at '+now+'. The current event snapshot includes the completed Paper I checks. This paragraph is not a deposit field.\n\n',
    fields, count=1, flags=re.M)
assert substitutions == 1
fields, removed = re.subn(r'\n## Admission work remaining\n.*\Z', '\n', fields, flags=re.S)
assert removed == 1
fields_path.write_text(fields, newline='\n')

receipt = {
    'completed_utc': now,
    'source_sha256': source_hash, 'pdf_sha256': pdf_hash,
    'earlier_V_phase_receipt_sha256': sha(OUT/'code/v_phase_admission.json'),
    'event_file_sha256': sha(OUT/'CHECK_EVENTS.tsv'),
    'current_event_rows': len(events), 'V_phase_rows': len(v_events),
    'Paper_I_phase_rows': len(i_events), 'Paper_I_strong_checks': 84,
    'Paper_I_refutation_events': len(refutations),
    'Paper_I_phase_types': dict(collections.Counter(e['type'] for e in i_events)),
    'Paper_I_result_identities': 239, 'formerly_underchecked_results': 62,
    'remaining_missing_checks': 0, 'remaining_open_rows': 0,
    'verified_frozen_and_comparison_file_hashes': verified_files,
    'excluded_attempts_replaced_without_credit': list(reassignments),
    'findings_for_series_owner': [r['finding_id'] for r in findings],
    'root_final_fields_read_scope': 'Complete actual reading of the refreshed deposit fields, all 82 provenance rows, final count snapshot and validation before this admission. The preparation-stage final-fields gate is closed by this receipt.',
    'preparation_validation_sha256': sha(OUT/'agents/v_text_review/deposit_provenance_validation.json'),
    'fields_before_status_admission_sha256': fields_before,
    'fields_after_status_admission_sha256': sha(fields_path),
    'provenance_ledger_sha256': sha(OUT/'S6_PAPER_V4_provenance_checks.tsv'),
    'count_table_sha256': sha(OUT/'S6_PAPER_V4_paper_I_counts.tsv'),
    'progress_table_sha256': sha(OUT/'S6_PAPER_V4_progress.tsv'),
    'paper_I_admissions_sha256': sha(OUT/'code/paper_i_admissions.json'),
    'paper_I_releases_sha256': sha(OUT/'code/paper_i_releases.json'),
    'findings_table_sha256': sha(OUT/'S6_PAPER_V4_findings_I_IV.tsv'),
    'defects_table_sha256': sha(OUT/'S6_SERIES_PUBLISH_defects_V.tsv'),
    'mathematical_events_added_by_this_admission': 0,
    'unchanged_papers': ['I', 'II', 'III', 'IV'],
}
receipt_path.write_text(json.dumps(receipt, indent=2)+'\n')
with (OUT/'PROGRESS_LEDGER.md').open('a') as handle:
    handle.write('\n## Complete overlay admitted — '+now+'\n\nEvery required row is closed. All 84 additional Paper I checks have separate admitted frozen derivations and completed comparisons; every one of the 239 supplied identities has at least three strong checks. The three excluded attempts have fresh admitted replacements and receive no event. Findings and literal refutations retain their exact corrections and receiving-use dispositions. Root read the complete final fields and all 82 provenance rows after the final event recount. The earlier Paper V source/PDF admission remains unchanged. This final administrative admission creates no mathematical check credit. Exact validation and hashes: code/final_overlay_admission.json.\n')
print(json.dumps(receipt, indent=2))
