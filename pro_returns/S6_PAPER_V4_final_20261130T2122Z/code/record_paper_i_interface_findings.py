"""Record two exact interface conventions established by admitted checks."""
from pathlib import Path
from datetime import datetime, timezone
import csv
import hashlib
import json

out = Path(__file__).resolve().parents[1]
source = out / 'S6_SERIES_PUBLISH_V.tex'
body = source.read_text().split('\\begin{document}', 1)[1]
with (out / 'S6_PAPER_V4_dependencies.tsv').open() as handle:
    dependencies = list(csv.DictReader(handle, delimiter='\t'))
admissions = json.loads((out / 'code/paper_i_admissions.json').read_text())
cases = [
    {
        'finding_id': 'V4-I-0318-TENSOR-SCOPE',
        'paper': 'I', 'statement': 'push:src:B.4.8', 'tag': '0318',
        'finding': 'The tensor clause uses a line extending on the same candidate interface under the same punctured identification. The adjacent PT13 statement specifies that scope; retaining it explicitly in the proposition avoids a broader reading that the proof does not establish.',
        'evidence': 'Admitted PI-0318-B derives the nonzero mixed Chern covector before access and checks the exact action of arbitrary fibre translations afterwards. Its frozen counterexample uses E=C*/a^Z, L_q=O([q]-[1]) and M=O([1]). Multiplication phi_s(z)=qz pulls L_q tensor M=O([q]) back to O([1]), while phi_s^*M=O([q^-1]) does not extend on that candidate. Event S6_PAPER_V4:PI-0318-B.',
        'proposed_correction': 'Write: tensoring by a line bundle whose restriction extends on the same candidate semistable interface, through the same punctured identification, preserves the obstruction. On that candidate the two bounding-torus pairings of the extending line vanish, so adding its Chern class leaves the established nonzero mixed covector unchanged.',
        'effect_on_V': 'No receiving use occurs in the current V body or complete dependency inventory; exact term searches and source hash are in code/paper_i_interface_findings_receipt.json.',
        'status': 'Same-candidate tensor assertion established; exact scope and counterexample to the broader interpretation delivered to the series owner.',
        'check_id': 'PI-0318-B',
        'search_terms': ['push:src:B.4.8', 'tag-0318', 'constant elliptic interface'],
    },
    {
        'finding_id': 'V4-I-030P-NODAL-NORMAL',
        'paper': 'I', 'statement': 'push:src:B.4.20', 'tag': '030P',
        'finding': 'At n=1 the printed self-intersection explanation must distinguish the immersed normalization normal degree from the Cartier self-intersection by their exact line-bundle relation. The primary local Cartier-frame argument already proves degree zero.',
        'evidence': 'Admitted PI-030P-B constructs h=w-s and its transition h-prime=a(s)h before access. For the nodal rational component C with normalization nu:P1 to C and node preimages p,q, its comparison proves nu^*O(C)=N_nu(p+q), deg N_nu=-2 and C^2=0. For n>=2 the smooth components have square -2 and two conductor incidences. Event S6_PAPER_V4:PI-030P-B.',
        'proposed_correction': 'For n=1 replace the self-intersection parenthesis by the explicit formula nu^*O(C)=N_nu(p+q), with deg N_nu=-2 and deg nu^*O(C)=0. Retain the actual h-frame transition, which gives the claimed degree-zero normal line for every n.',
        'effect_on_V': 'No receiving use occurs in the current V body or complete dependency inventory; exact term searches and source hash are in code/paper_i_interface_findings_receipt.json.',
        'status': 'Target normal-line assertion established; branch-normal convention and exact correction delivered to the series owner.',
        'check_id': 'PI-030P-B',
        'search_terms': ['push:src:B.4.20', 'tag-030P', 'Kato axis'],
    },
]
path = out / 'S6_PAPER_V4_findings_I_IV.tsv'
with path.open() as handle:
    rows = list(csv.DictReader(handle, delimiter='\t'))
fields = list(rows[0])
receipts = []
for case in cases:
    assert any(a['check_id'] == case['check_id'] for a in admissions)
    assert all(row['finding_id'] != case['finding_id'] for row in rows)
    hits = {term: body.count(term) for term in case['search_terms']}
    receiving = [row for row in dependencies if any(
        case['statement'] in str(v) or case['tag'] in str(v)
        for v in row.values())]
    assert not any(hits.values()) and not receiving, (hits, receiving)
    rows.append({field: case[field] for field in fields})
    receipts.append({'finding_id': case['finding_id'], 'check_id': case['check_id'],
                     'body_terms_and_hits': hits, 'receiving_dependencies': receiving})
with path.open('w', newline='') as handle:
    writer = csv.DictWriter(handle, fieldnames=fields, delimiter='\t', lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
receipt = {'utc': datetime.now(timezone.utc).isoformat(),
           'V_source_sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
           'findings': receipts,
           'scope': 'Exact scope and convention clarifications of proved targets; no extra mathematical check event or refutation of the proved target is inferred.'}
(out / 'code/paper_i_interface_findings_receipt.json').write_text(json.dumps(receipt, indent=2) + '\n')
with (out / 'PROGRESS_LEDGER.md').open('a') as handle:
    handle.write('\n### Paper I interface findings — ' + receipt['utc'] + '\n\n'
                 'Recorded the same-candidate tensor scope of0318 and the exact normalization normal-bundle formula for030P at n=1. Both target assertions were established in admitted checks; every correction is delivered to the series owner without changing Paper I. The exact current V source and dependency scan have no receiving use.\n')
print(json.dumps(receipt, indent=2))
