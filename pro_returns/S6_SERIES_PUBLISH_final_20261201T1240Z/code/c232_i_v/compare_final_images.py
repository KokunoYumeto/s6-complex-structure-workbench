"""Compare complete current page rasters with recovered actual-reading evidence.

This program discovers fresh reading requirements and retains exact earlier
observations; it grants no new reading or mathematical credit.
"""
from pathlib import Path
import csv
import datetime
import hashlib
import json
import fitz

HERE = Path(__file__).resolve().parent
WORK = HERE.parents[1]
SCRATCH = WORK.parents[1] / 'scratch_checks'
IMAGES = SCRATCH / 'c232_i_v'

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def table(path):
    with path.open(newline='') as handle:
        return list(csv.DictReader(handle, delimiter='\t'))

for paper in ('I', 'V'):
    pdf = SCRATCH / f'c232_{paper.lower()}_source_current/paper.pdf'
    doc = fitz.open(pdf)
    coverage_path = WORK / f'records/S6_SERIES_PUBLISH_{paper}_page_coverage.json'
    coverage = json.loads(coverage_path.read_text())
    previous = {r['page']: r for r in coverage['pages']}
    missing_receipts = sorted({r['reading_record'] for r in previous.values()
                               if not (WORK / r['reading_record']).exists()})
    altered_receipts = sorted({r['reading_record'] for r in previous.values()
                               if (WORK / r['reading_record']).exists()
                               and sha(WORK / r['reading_record']) != r['reading_record_sha256']})
    assert not altered_receipts, altered_receipts
    extras = {}
    if paper == 'I':
        core = json.loads((WORK / 'code/c17_paper_i/core_image_reading.json').read_text())
        for r in core['pages']:
            extras[(r['page'], r['png_sha256'])] = {
                'method': 'exact complete image matches recovered 30 November core reading',
                'prior_record': 'code/c17_paper_i/core_image_reading.json',
                'prior_pdf_sha256': core['pdf_sha256'], 'prior_reading_page': r['page'],
                'finding': r['note']}
    else:
        for rel in ['S6_PAPER_V4_page_readings.tsv', 'agents/v_text_review/page_reading.tsv',
                    'agents/v_gate_framing/page_reading.tsv', 'agents/v_gate_parity_phase/page_reading.tsv']:
            for r in table(WORK / rel):
                page = int(r.get('page') or r['pdf_page'])
                h = r.get('image_sha256') or r['sha256']
                if r.get('admitted_sha256'):
                    assert r['admitted_sha256'] == h, (rel, page)
                observation = r.get('finding') or r.get('findings') or r.get('notes')
                assert observation, (rel, page, 'missing actual observation')
                extras[(page, h)] = {
                    'method': 'exact complete 110dpi image matches recovered actual version4 reading',
                    'prior_record': rel, 'prior_pdf_sha256': r.get('pdf_sha256', ''),
                    'prior_reading_page': page, 'finding': observation}
    data = []
    for i, page in enumerate(doc):
        number = i + 1
        h = hashlib.sha256(page.get_pixmap(matrix=fitz.Matrix(1.6, 1.6), alpha=False).tobytes('png')).hexdigest()
        r = {'page': number, 'fitz_1_6_image_sha256': h}
        inherited = previous.get(number, {})
        if inherited.get('image_sha256') == h:
            r.update(method='exact complete image matches recovered consolidated historical actual-reading record',
                     prior_record=str(coverage_path.relative_to(WORK)),
                     prior_reading_record=inherited['reading_record'],
                     prior_pdf_sha256=inherited['reading_pdf_sha256'],
                     prior_reading_page=inherited['reading_page'], finding=inherited['finding'])
        elif paper == 'I' and (number, h) in extras:
            r.update(extras[(number, h)])
        elif paper == 'V':
            h110 = sha(IMAGES / f'final_V110-{number:03}.png')
            r['poppler_110dpi_image_sha256'] = h110
            r.update(extras.get((number, h110), {'method': 'fresh complete image required'}))
        else:
            r['method'] = 'fresh complete image required'
        data.append(r)
    result = {
        'date_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'source_sha256': sha(WORK / f'S6_SERIES_PUBLISH_{paper}.tex'),
        'pdf_sha256': sha(pdf), 'page_count': len(doc),
        'comparison_scope': 'Entire page PNG including footer; no text extraction or cropped-image equivalence. Retained observations refer only to actual recovered records.',
        'consolidated_historical_record': str(coverage_path.relative_to(WORK)),
        'consolidated_historical_record_sha256': sha(coverage_path),
        'historical_subreceipt_paths_absent_from_recovered_tree': missing_receipts,
        'historical_evidence_limit': 'The recovered consolidated coverage record includes each complete-image hash, actual prior reading page and observation. Some older subordinate receipts were already absent from the recovered tree; they are not recreated or claimed newly read.',
        'retained_pages': [r['page'] for r in data if r['method'] != 'fresh complete image required'],
        'required_pages': [r['page'] for r in data if r['method'] == 'fresh complete image required'],
        'page_data': data,
    }
    (HERE / f'{paper}_image_comparison.json').write_text(json.dumps(result, indent=2) + '\n')
    print(paper, 'retained', len(result['retained_pages']), 'required', result['required_pages'])
