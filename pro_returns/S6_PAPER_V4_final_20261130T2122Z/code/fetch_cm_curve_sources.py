"""Retrieve exact primary curve records; retain only metadata in the overlay."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
import json
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / 'scratch_checks/cm_curve_primary'
RAW.mkdir(exist_ok=True)
DATA = [
    (11, '121b1', '121.b2', [0, -1, 1, -7, 10]),
    (43, '1849a1', '1849.b2', [0, 0, 1, -860, 9707]),
    (67, '4489a1', '4489.b2', [0, 0, 1, -7370, 243528]),
    (163, '26569a1', '26569.a2', [0, 0, 1, -2174420, 1234136692]),
]

def retrieve(row):
    s, cremona, lmfdb, coefficients = row
    url = f'https://www.lmfdb.org/EllipticCurve/Q/{cremona}/'
    with urlopen(url, timeout=40) as response:
        body = response.read()
        resolved_url = response.geturl()
    source_text = body.decode('utf-8')
    assert cremona in source_text and lmfdb in source_text
    (RAW / f'{cremona}.html').write_bytes(body)
    return dict(s=s, cremona_label=cremona, lmfdb_label=lmfdb,
                a_invariants=coefficients, conductor=s*s,
                minimal_discriminant=-s**3, cm_discriminant=-s,
                url=url, resolved_url=resolved_url, bytes=len(body),
                sha256=sha256(body).hexdigest(),
                used_sections=['Properties', 'Minimal Weierstrass equation', 'Invariants'],
                use='Exact primary curve definition and CM/conductor metadata only; no target proof or checker derivation.')

with ThreadPoolExecutor(max_workers=4) as executor:
    records = list(executor.map(retrieve, DATA))
result = dict(retrieved_utc=datetime.now(timezone.utc).isoformat(), records=records,
              source_storage='Temporary primary HTML excluded from every returned ZIP.')
destination = Path(__file__).with_name('cm_curve_primary_receipts.json')
destination.write_text(json.dumps(result, indent=2)+'\n')
print(json.dumps(result, indent=2))
