"""Compare complete rendered III pages to the recovered CP225 artifact.

Recovered page observations remain unchanged. Exact image equality can retain
those observations only; it creates no reading for a page without a record.
"""
from pathlib import Path
from datetime import datetime, timezone
import csv
import hashlib
import io
import json
import zipfile
import fitz

W = Path(__file__).resolve().parents[2]
ROOT = W.parents[1]
OUT = Path(__file__).resolve().parent
OLD_SHA = '35fee5ea5271fb9f4f042465c191ea0b65e84d2bf9eceacfc78b134d26db5f0e'
NEW_SHA = 'cddf210cba8ab811f7234a60c2ce009b54e66c20fccc888cc7668e3659d5797f'
SOURCE_SHA = '11aebbb7bb05c1ceb5de6e9896b508052bf411d65f4a2564e34c6ebe0b2369c1'
READS = W / 'code/c17_paper_iii/final_image_read/page_reads.tsv'
NEW_PDF = ROOT / 'scratch_checks/iii_recovery_current/paper.pdf'
digest = lambda data: hashlib.sha256(data).hexdigest()

with zipfile.ZipFile(ROOT / 'recovered/S6_SERIES_PUBLISH_checkpoint_225.zip') as archive:
    old_bytes = archive.read('S6_SERIES_PUBLISH_III.pdf')
new_bytes = NEW_PDF.read_bytes()
assert digest(old_bytes) == OLD_SHA
assert digest(new_bytes) == NEW_SHA
assert digest((W / 'S6_SERIES_PUBLISH_III.tex').read_bytes()) == SOURCE_SHA
read_bytes = READS.read_bytes()
recovered = list(csv.DictReader(io.StringIO(read_bytes.decode()), delimiter='\t'))
by_page = {int(row['page']): row for row in recovered}
assert len(by_page) == len(recovered) == 165
assert set(by_page) == set(range(1, 157)) | set(range(692, 701))
assert {row['pdf_sha256'] for row in recovered} == {OLD_SHA}

rows = []
with fitz.open(stream=old_bytes, filetype='pdf') as old, fitz.open(stream=new_bytes, filetype='pdf') as new:
    assert len(old) == len(new) == 705
    for index in range(705):
        a = old[index].get_pixmap(dpi=110, colorspace=fitz.csRGB, alpha=False)
        b = new[index].get_pixmap(dpi=110, colorspace=fitz.csRGB, alpha=False)
        ah, bh = digest(a.samples), digest(b.samples)
        same = (a.width, a.height) == (b.width, b.height) and a.samples == b.samples
        record = by_page.get(index + 1)
        record_match = bool(record and record['raster_sha256'] == ah)
        rows.append(dict(page=index + 1, baseline_pdf_sha256=OLD_SHA,
                         current_pdf_sha256=NEW_SHA, source_sha256=SOURCE_SHA,
                         dpi=110, baseline_width=a.width, baseline_height=a.height,
                         current_width=b.width, current_height=b.height,
                         baseline_rgb_sha256=ah, current_rgb_sha256=bh,
                         exact_pixels_equal=str(same).lower(),
                         recovered_actual_record=str(bool(record)).lower(),
                         recovered_record_raster_matches=str(record_match).lower(),
                         actual_reading_retained=str(bool(record and record_match and same)).lower()))
        if (index + 1) % 100 == 0:
            print('Compared complete pages', index + 1, flush=True)

assert READS.read_bytes() == read_bytes
with (OUT / 'page_comparison.tsv').open('w', newline='') as handle:
    writer = csv.DictWriter(handle, fieldnames=list(rows[0]), delimiter='\t', lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
retained = [row['page'] for row in rows if row['actual_reading_retained'] == 'true']
summary = dict(utc=datetime.now(timezone.utc).isoformat(), source_sha256=SOURCE_SHA,
               baseline_pdf_sha256=OLD_SHA, current_pdf_sha256=NEW_SHA,
               renderer='PyMuPDF ' + fitz.VersionBind, dpi=110, pages=705,
               changed_pages=[row['page'] for row in rows if row['exact_pixels_equal'] == 'false'],
               recovered_record_count=len(recovered), retained_actual_pages=retained,
               required_actual_pages=[page for page in range(1, 706) if page not in retained],
               recovered_reading_log_sha256=digest(read_bytes),
               recovered_reading_log_unchanged=True, new_image_readings=0,
               new_mathematical_events=0)
(OUT / 'comparison.json').write_text(json.dumps(summary, indent=2) + '\n')
print(json.dumps({key: value for key, value in summary.items()
                  if key not in {'retained_actual_pages', 'required_actual_pages', 'changed_pages'}}, indent=2))
print('Changed pages:', summary['changed_pages'])
print('Retained actual readings:', len(retained), '; required actual readings:', len(summary['required_actual_pages']))
