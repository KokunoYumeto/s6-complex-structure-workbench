"""Package the completely admitted overlay under the requested final name."""
from pathlib import Path
from datetime import datetime, timezone
import csv
import hashlib
import importlib.util
import io
import json
import subprocess
import sys
import zipfile

OUT = Path(__file__).resolve().parents[1]
ROOT = OUT.parent
admission = json.loads((OUT/'code/final_overlay_admission.json').read_text())
assert admission['remaining_open_rows'] == admission['remaining_missing_checks'] == 0
assert hashlib.sha256((OUT/'CHECK_EVENTS.tsv').read_bytes()).hexdigest() == admission['event_file_sha256']
for name, key in (
    ('S6_SERIES_PUBLISH_V.tex', 'source_sha256'),
    ('S6_SERIES_PUBLISH_V.pdf', 'pdf_sha256'),
    ('S6_PAPER_V4_deposit_fields_V.md', 'fields_after_status_admission_sha256'),
    ('S6_PAPER_V4_provenance_checks.tsv', 'provenance_ledger_sha256'),
    ('S6_PAPER_V4_paper_I_counts.tsv', 'count_table_sha256'),
    ('S6_PAPER_V4_progress.tsv', 'progress_table_sha256'),
    ('code/paper_i_admissions.json', 'paper_I_admissions_sha256'),
    ('code/paper_i_releases.json', 'paper_I_releases_sha256'),
    ('S6_PAPER_V4_findings_I_IV.tsv', 'findings_table_sha256'),
    ('S6_SERIES_PUBLISH_defects_V.tsv', 'defects_table_sha256'),
):
    assert hashlib.sha256((OUT/name).read_bytes()).hexdigest() == admission[key], name
assert (OUT/'S6_PAPER_V4_report.md').read_text().startswith('COMPLETE')
name = 'S6_PAPER_V4_final'
manifest_name = name+'_FILELIST.tsv'
target = ROOT/(name+'.zip')
assert not target.exists(), 'Never overwrite an existing final archive.'
program_output = json.dumps({
    'target': str(target),
    'admitted_utc': admission['completed_utc'],
    'event_file_sha256': admission['event_file_sha256'],
    'source_sha256': admission['source_sha256'],
    'pdf_sha256': admission['pdf_sha256'],
    'remaining_open_rows': 0,
    'output_scope': 'All input admission gates have passed. This complete stdout is saved before archive construction. Successful process exit additionally requires every archive size, CRC and payload-hash assertion below. The archive digest is reported beside the delivered file.'
}, indent=2)+'\n'
(OUT/'code/make_final.out').write_text(program_output)
print(program_output, end='', flush=True)
subprocess.run([sys.executable, str(OUT/'agents/v_gate_parity_phase/generate_merge_instructions.py'),
                '--manifest-name', manifest_name], check=True, capture_output=True, text=True)
selector_path = OUT/'agents/v_gate_parity_phase/packaging_rules.py'
spec = importlib.util.spec_from_file_location('s6_final_packaging', selector_path)
selector = importlib.util.module_from_spec(spec)
spec.loader.exec_module(selector)
buffer = io.StringIO()
writer = csv.writer(buffer, delimiter='\t', lineterminator='\n')
writer.writerow(['path', 'size', 'sha256'])
payload = []
for path, relative in selector.iter_package_files(OUT):
    data = path.read_bytes()
    payload.append((relative, data))
    writer.writerow([relative, len(data), hashlib.sha256(data).hexdigest()])
payload_names = [relative for relative, data in payload]
assert len(payload_names) == len(set(payload_names)), 'Duplicate payload path.'
assert manifest_name not in payload_names, 'Fresh manifest must be written separately.'
expected_archive_names = set(payload_names) | {manifest_name}
with (OUT/'agents/v_gate_parity_phase/merge_actions.tsv').open(newline='') as handle:
    merge_paths = [row['archive_path'] for row in csv.DictReader(handle, delimiter='\t')]
assert len(merge_paths) == len(set(merge_paths)), 'Duplicate MERGE action path.'
assert set(merge_paths) == expected_archive_names, {
    'missing_merge_actions': sorted(expected_archive_names - set(merge_paths)),
    'extra_merge_actions': sorted(set(merge_paths) - expected_archive_names),
}
manifest = buffer.getvalue().encode()
(OUT/manifest_name).write_bytes(manifest)
with zipfile.ZipFile(target, 'x', zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
    for relative, data in payload:
        archive.writestr(relative, data)
    archive.writestr(manifest_name, manifest)
assert target.stat().st_size < 500_000_000
with zipfile.ZipFile(target) as archive:
    assert archive.testzip() is None
    archive_names = archive.namelist()
    assert len(archive_names) == len(set(archive_names)), 'Duplicate ZIP entry name.'
    assert set(archive_names) == expected_archive_names, {
        'missing_zip_entries': sorted(expected_archive_names - set(archive_names)),
        'extra_zip_entries': sorted(set(archive_names) - expected_archive_names),
    }
    for row in csv.DictReader(io.StringIO(archive.read(manifest_name).decode()), delimiter='\t'):
        data = archive.read(row['path'])
        assert len(data) == int(row['size'])
        assert hashlib.sha256(data).hexdigest() == row['sha256']
