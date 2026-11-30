"""Record the exact prescribed-atlas scope verified by PI-0305-B."""
from pathlib import Path
from datetime import datetime, timezone
import csv
import hashlib
import json

out=Path(__file__).resolve().parents[1]
source=out/'S6_SERIES_PUBLISH_V.tex'
text=source.read_text();body=text[text.index('\\begin{document}'):]
terms=['push:src:B.3.1','push:B31','tag-0305','peripheral component']
hits={term:body.count(term) for term in terms}
with (out/'S6_PAPER_V4_dependencies.tsv').open() as handle:
    deps=list(csv.DictReader(handle,delimiter='\t'))
receiving=[r for r in deps if any('0305' in str(v) or 'push:src:B.3.1' in str(v) for v in r.values())]
assert not any(hits.values()) and not receiving
path=out/'S6_PAPER_V4_findings_I_IV.tsv'
with path.open() as handle:
    rows=list(csv.DictReader(handle,delimiter='\t'))
fields=list(rows[0]);fid='V4-I-0305-SCOPE'
assert all(r['finding_id']!=fid for r in rows)
rows.append(dict(
    finding_id=fid,paper='I',statement='push:src:B.3.1',tag='0305',
    finding='The theorem describes gluing the prescribed finite and plain cusp models; printed proof step2 also retains the prescribed ordinary twelve-cycle plumbing atlas throughout B°. That exact gluing scope should be explicit in the statement.',
    evidence='PI-0305-B independently constructs all ordinary xy=r^12 resolution charts, their overlaps and the twelve-element component local system before proof access. Its comparison checks the printed atlas scope and all four rotation sums. Event S6_PAPER_V4:PI-0305-B.',
    proposed_correction='State explicitly that the ordinary twelve-cycle plumbing charts over B° are retained in the gluing. The three peripheral permutations then satisfy the punctured-sphere relation, and their orders3,4,1 give the proved contradiction.',
    effect_on_V='No receiving use occurs in the current V body or its complete dependency inventory. The source-scope scan and source hash are recorded in code/paper_i_gluing_scope_receipt.json.',
    status='Prescribed-model gluing assertion verified; explicit scope wording delivered to the series owner. No assertion about arbitrary additional interior degenerations is credited.'))
with path.open('w',newline='') as handle:
    writer=csv.DictWriter(handle,fieldnames=fields,delimiter='\t',lineterminator='\n')
    writer.writeheader();writer.writerows(rows)
receipt={'utc':datetime.now(timezone.utc).isoformat(),'finding_id':fid,
         'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
         'body_search_terms_and_hits':hits,'matching_dependency_rows':receiving,
         'event':'S6_PAPER_V4:PI-0305-B','meaning':'Clarifies the proved prescribed-atlas scope; no new mathematical refutation or additional check event is inferred.'}
(out/'code/paper_i_gluing_scope_receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
