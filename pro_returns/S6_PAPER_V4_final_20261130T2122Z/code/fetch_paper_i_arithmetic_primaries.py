"""Fetch exact primary references; retain only byte receipts in the overlay."""
from pathlib import Path
from datetime import datetime, timezone
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
import urllib.request
from pypdf import PdfReader

root = Path(__file__).resolve().parents[2]
raw = root / 'scratch_checks/paper_i_arithmetic_primaries'
raw.mkdir(parents=True, exist_ok=True)
sources = [
    ('Schuett_CM_newforms.pdf', 'https://arxiv.org/pdf/math/0511228v5',
     'Matthias Schuett, CM newforms with rational coefficients, arXiv math/0511228v5, 2 October 2008'),
    ('Bertolini_Darmon_Prasanna_2012.pdf', 'https://www.math.mcgill.ca/darmon/pub/Articles/Research/52.BDP2/bdp-pjm.pdf',
     'Bertolini, Darmon and Prasanna, p-adic Rankin L-series and rational points on CM elliptic curves, Pacific J. Math. 260 (2012), 261-303'),
    ('Duke_Imamoglu_zeros.pdf', 'https://www.math.ucla.edu/~wdduke/preprints/zeros.pdf',
     'Duke and Imamoglu, The zeros of the Weierstrass wp-function and hypergeometric series, Math. Ann. 340 (2008), 897-905; author preprint'),
    ('Eichler_Zagier_zeros.pdf', 'https://people.mpim-bonn.mpg.de/zagier/files/doi/10.1007/BF01453974/fulltext.pdf',
     'Eichler and Zagier, On the zeros of the Weierstrass wp-function, Math. Ann. 258 (1982), 399-407'),
]

def fetch(item):
    name, url, citation = item
    request = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(request, timeout=45) as response:
        content = response.read()
        final_url = response.url
    assert content.startswith(b'%PDF'), (name, content[:80])
    path = raw / name
    path.write_bytes(content)
    reader = PdfReader(path)
    texts = [page.extract_text() or '' for page in reader.pages]
    path.with_suffix('.txt').write_text('\n\n'.join(
        f'PDF PAGE {i+1}\n' + text for i, text in enumerate(texts)))
    return {'citation': citation, 'requested_url': url, 'resolved_url': final_url,
            'raw_path': str(path.relative_to(root)),
            'sha256': hashlib.sha256(content).hexdigest(), 'bytes': len(content),
            'pdf_pages': len(reader.pages), 'downloaded_utc': datetime.now(timezone.utc).isoformat(),
            'scope': 'Raw primary input only; the checker must record exact theorem and page readings before use.'}

with ThreadPoolExecutor(max_workers=4) as executor:
    receipts = list(executor.map(fetch, sources))
dest = root / 'S6_PAPER_V4/code/paper_i_arithmetic_primary_receipts.json'
assert not dest.exists()
dest.write_text(json.dumps(receipts, indent=2) + '\n')
print(json.dumps(receipts, indent=2))
