"""Retrieve cited original works for local reading; external bytes stay outside returns."""
from pathlib import Path
from datetime import datetime, timezone
import csv
import hashlib
import urllib.request
from concurrent.futures import ThreadPoolExecutor

HERE = Path(__file__).resolve().parent
TMP = Path('/workspace/scratch/cec78598765b/tmp/c17_iii_primary')
TMP.mkdir(parents=True, exist_ok=True)
sources = [
    ('mapsToda52', 'https://www.i-repository.net/contents/osakacu/sugaku/DB-M-002-02-01.pdf', '76-77'),
    ('mapsAPS2', 'https://webhomes.maths.ed.ac.uk/~v1ranick/papers/aps002.pdf', '423'),
    ('mapsWaldhausen68', 'https://www.maths.gla.ac.uk/~mpowell/Waldhausen-Irreducible3ManifoldsSufficiently-1968.pdf', '77'),
    ('Hatcher2002', 'https://pi.math.cornell.edu/~hatcher/AT/ATch1.pdf', '67-68'),
    ('manZhubr75', 'https://www.mathnet.ru/php/getFT.phtml?jrnid=im&option_lang=eng&paperid=2054&what=fullteng', '795-796,809'),
    ('BHS19', 'https://arxiv.org/pdf/1910.14116v3', '7-8'),
    ('manOguisoShioda91', 'https://rikkyo.repo.nii.ac.jp/record/10006/files/AA00610867_40-01_08.pdf', '85'),
]
def get(item):
    key, url, pages = item
    result = dict(key=key, requested_url=url, pages_used=pages, utc=datetime.now(timezone.utc).isoformat())
    try:
        request = urllib.request.Request(url, headers={'User-Agent':'Mozilla/5.0'})
        with urllib.request.urlopen(request, timeout=40) as response:
            data = response.read(30_000_000)
            result['resolved_url'] = response.geturl()
        assert data.startswith(b'%PDF'), 'Response is not PDF'
        (TMP / (key + '.pdf')).write_bytes(data)
        result.update(status='retrieved; actual reading recorded separately', size=len(data), sha256=hashlib.sha256(data).hexdigest())
    except Exception as exc:
        result.update(status='failed: ' + str(exc), size='', sha256='', resolved_url='')
    return result
with ThreadPoolExecutor(max_workers=4) as executor:
    rows = list(executor.map(get, sources))
fields=['key','requested_url','resolved_url','pages_used','utc','status','size','sha256']
with (HERE/'primary_retrievals.tsv').open('w',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,delimiter='\t');writer.writeheader();writer.writerows(rows)
for row in rows:
    print(row['key'],row['status'],row['size'],row['sha256'])
