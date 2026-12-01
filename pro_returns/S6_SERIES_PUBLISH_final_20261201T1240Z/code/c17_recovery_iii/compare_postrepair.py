"""Retain actual III page readings only through identical complete rasters."""
from pathlib import Path
from datetime import datetime, timezone
import csv
import hashlib
import json
import fitz

W = Path(__file__).resolve().parents[2]
ROOT = W.parents[1]
OUT = Path(__file__).resolve().parent
OLD = ROOT / 'scratch_checks/iii_recovery_current/paper.pdf'
NEW = ROOT / 'scratch_checks/iii_recovery_final_current/paper.pdf'
OLD_SHA = 'cddf210cba8ab811f7234a60c2ce009b54e66c20fccc888cc7668e3659d5797f'
SOURCE_SHA = 'ad2cfd7aedf741a7c2ffcf974d309398778f2ae679a8d94d8fe4bf18e2eb5ec9'
digest = lambda data: hashlib.sha256(data).hexdigest()

def read_tsv(path):
    with path.open() as handle:
        return list(csv.DictReader(handle, delimiter='\t'))

assert digest(OLD.read_bytes()) == OLD_SHA
assert digest((W / 'S6_SERIES_PUBLISH_III.tex').read_bytes()) == SOURCE_SHA
builds = [json.loads((W / f'code/c17_build/iii_recovery_final_{mode}_summary.json').read_text())
          for mode in ['current', 'legacy']]
for build in builds:
    assert build['source_sha256'] == SOURCE_SHA
    assert build['source_unchanged_during_build']
    assert build['exit_codes'] == [0, 0, 0]
    assert not build['issues'] and not build['overfull_over_2pt']
    assert build['pages'] == 705
new_sha = digest(NEW.read_bytes())
assert new_sha == builds[0]['pdf_sha256']

recovered = read_tsv(W / 'code/c17_paper_iii/final_image_read/page_reads.tsv')
fresh = read_tsv(OUT / 'page_reads.tsv')
assert len(recovered) == 165 and len(fresh) == 540
actual = {int(row['page']): (row, 110, 'recovered actual record') for row in recovered}
assert not set(actual).intersection(int(row['page']) for row in fresh)
actual.update({int(row['page']): (row, 140, 'actual recovery reading') for row in fresh})
assert set(actual) == set(range(1, 706))

rows = []
with fitz.open(OLD) as old, fitz.open(NEW) as new:
    assert len(old) == len(new) == 705
    for n in range(1, 706):
        record, dpi, origin = actual[n]
        a = old[n - 1].get_pixmap(dpi=dpi, colorspace=fitz.csRGB, alpha=False)
        b = new[n - 1].get_pixmap(dpi=dpi, colorspace=fitz.csRGB, alpha=False)
        ah, bh = digest(a.samples), digest(b.samples)
        assert ah == record['raster_sha256'], (n, 'actual record raster mismatch')
        same = (a.width, a.height) == (b.width, b.height) and a.samples == b.samples
        rows.append(dict(page=n, baseline_pdf_sha256=OLD_SHA,
                         current_pdf_sha256=new_sha, source_sha256=SOURCE_SHA,
                         dpi=dpi, baseline_rgb_sha256=ah, current_rgb_sha256=bh,
                         actual_record_origin=origin,
                         actual_record_timestamp_utc=record['timestamp_utc'],
                         status='exact actual-reading retention' if same else 'changed; actual image reading required'))
        if n % 100 == 0:
            print('Compared complete pages', n, flush=True)
with (OUT / 'postrepair_page_comparison.tsv').open('w', newline='') as handle:
    writer = csv.DictWriter(handle, fieldnames=list(rows[0]), delimiter='\t', lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
changed = [row['page'] for row in rows if row['status'].startswith('changed')]
summary = dict(utc=datetime.now(timezone.utc).isoformat(), source_sha256=SOURCE_SHA,
               baseline_pdf_sha256=OLD_SHA, current_pdf_sha256=new_sha,
               legacy_pdf_sha256=builds[1]['pdf_sha256'], pages=705,
               renderer='PyMuPDF ' + fitz.VersionBind,
               dpi='110 for the 165 recovered actual records; 140 for the 540 actual recovery readings',
               changed_pages=changed, exact_actual_reading_retentions=705-len(changed),
               new_image_readings=0, new_mathematical_events=0)
(OUT / 'postrepair_comparison.json').write_text(json.dumps(summary, indent=2) + '\n')
print(json.dumps(summary, indent=2))
