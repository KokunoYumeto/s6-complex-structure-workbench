"""Verify four exact curve definitions against Cremona's primary data files."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen
import ast
import json

ROOT=Path(__file__).resolve().parents[2]
RAW=ROOT/'scratch_checks/cm_curve_primary'
RAW.mkdir(exist_ok=True)
labels={'121b1':[0,-1,1,-7,10], '1849a1':[0,0,1,-860,9707],
        '4489a1':[0,0,1,-7370,243528], '26569a1':[0,0,1,-2174420,1234136692]}

def fetch(interval):
    url='https://raw.githubusercontent.com/JohnCremona/ecdata/master/allcurves/allcurves.'+interval
    with urlopen(url,timeout=40) as response:
        body=response.read()
        resolved=response.geturl()
    (RAW/('allcurves.'+interval)).write_bytes(body)
    matches=[]
    for line_number,line in enumerate(body.decode().splitlines(),1):
        columns=line.split()
        if len(columns)<4:
            continue
        label=''.join(columns[:3])
        if label in labels:
            coefficients=ast.literal_eval(columns[3])
            assert coefficients==labels[label], (label,coefficients)
            matches.append({'label':label,'a_invariants':coefficients,'line':line_number,'record':line})
    return {'url':url,'resolved_url':resolved,'bytes':len(body),
            'sha256':sha256(body).hexdigest(),'matched_primary_records':matches}

with ThreadPoolExecutor(max_workers=2) as pool:
    sources=list(pool.map(fetch,['00000-09999','20000-29999']))
assert {r['label'] for source in sources for r in source['matched_primary_records']}==set(labels)
receipt={'retrieved_utc':datetime.now(timezone.utc).isoformat(),'sources':sources,
         'scope':'Exact primary curve definitions only, independently located through Cremona labels. Raw data files remain outside returned ZIPs.'}
Path(__file__).with_name('cm_curve_primary_receipts.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
